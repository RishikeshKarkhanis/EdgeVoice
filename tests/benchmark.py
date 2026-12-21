import argparse
import json
import math
import statistics
import time
from collections import Counter
from datetime import datetime
from pathlib import Path
from xml.sax.saxutils import escape

import requests


def load_cases(path):
    cases = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("| T"):
            continue
        id_, transcript, outcome, function, arguments, kind, purpose = [
            x.strip() for x in line.strip("|").split("|")
        ]
        function = function.strip("`")
        params = {}
        if function != "none" and arguments != "none":
            for pair in arguments.split(", "):
                key, value = pair.split("=", 1)
                try:
                    params[key] = json.loads(value)
                except json.JSONDecodeError:
                    params[key] = value
        cases.append(
            dict(
                id=id_,
                transcript=transcript,
                kind=kind,
                purpose=purpose,
                expected=dict(
                    outcome=outcome,
                    commands=(
                        []
                        if function == "none"
                        else [dict(function=function, arguments=params)]
                    ),
                ),
            )
        )
    if not cases or len({c["id"] for c in cases}) != len(cases):
        raise ValueError("Dataset empty or duplicate IDs")
    return cases


STATUS_MAP = {
    "success": "RUN",
    "needs_clarification": "CLARIFY",
    "needs_confirmation": "CONFIRM",
    "denied": "DENY",
}

ACTION_MAP = {
    "app.open": ("open_app", {"application": str}),
    "app.close": ("close_app", {"application": str}),
    "app.switch": ("switch_app", {"application": str}),
    "browser.search": ("browser.search", {"query": str}),
    "keyboard.press": ("press_key", {"key": str, "count": int}),
    "keyboard.type": ("type_text", {"text": str}),
    "system.volume": ("adjust_volume", {"direction": str, "amount": int}),
    "system.brightness": ("adjust_brightness", {"direction": str, "amount": int}),
    "system.screenshot": ("take_screenshot", {}),
    "file.save": ("save_file", {}),
    "file.delete": ("delete_file", {"name": str}),
    "spreadsheet.move": ("move_cell", {"cell": str}),
    "spreadsheet.enter": ("enter_value", {"cell": str, "value": (str, int, float)}),
}


def normalize(raw):
    if not isinstance(raw, dict) or set(raw) != {"status", "commands", "message"}:
        raise ValueError("Invalid response fields")
    status, commands, message = raw["status"], raw["commands"], raw["message"]
    if status not in STATUS_MAP or not isinstance(commands, list):
        raise ValueError("Invalid status or commands")
    if status == "success":
        if not commands or message is not None:
            raise ValueError("Invalid success response")
    else:
        if not isinstance(message, str) or not message.strip():
            raise ValueError("Missing response message")
        if bool(commands) != (status == "needs_confirmation"):
            raise ValueError("Invalid command list for status")
    result = []
    for cmd in commands:
        if not isinstance(cmd, dict) or set(cmd) != {"action", "parameters"}:
            raise ValueError("Invalid command fields")
        action, params = cmd["action"], cmd["parameters"]
        function, expected = ACTION_MAP[action]
        if not isinstance(params, dict) or set(params) != set(expected):
            raise ValueError(f"Invalid parameters for {action}")
        for key, types in expected.items():
            if type(params[key]) not in (
                types if isinstance(types, tuple) else (types,)
            ):
                raise ValueError(f"Invalid type for {action}.{key}")
        params = params.copy()
        if action in ("app.open", "app.close", "app.switch"):
            params["name"] = params.pop("application")
        result.append(dict(function=function, arguments=params))
    return dict(outcome=STATUS_MAP[status], commands=result)


def run_case(session, url, case, timeout):
    row = dict(
        case,
        actual=None,
        normalized=None,
        http_status=None,
        error=None,
        outcome_match=False,
        function_match=False,
        argument_match=False,
        passed=False,
    )
    start = time.perf_counter()
    try:
        response = session.post(
            url,
            json={"language": "en", "transcript": case["transcript"]},
            timeout=timeout,
        )
        row["http_status"] = response.status_code
        try:
            row["actual"] = response.json()
        except ValueError:
            row["actual"] = response.text
        response.raise_for_status()
        actual = row["normalized"] = normalize(row["actual"])
        expected = case["expected"]
        row["outcome_match"] = actual["outcome"] == expected["outcome"]
        row["function_match"] = [c["function"] for c in actual["commands"]] == [
            c["function"] for c in expected["commands"]
        ]
        row["argument_match"] = row["function_match"] and [
            c["arguments"] for c in actual["commands"]
        ] == [c["arguments"] for c in expected["commands"]]
        row["passed"] = row["outcome_match"] and row["argument_match"]
    except (
        requests.RequestException,
        ValueError,
        KeyError,
        TypeError,
        AttributeError,
    ) as exc:
        row["error"] = str(exc)
    row["latency_ms"] = round((time.perf_counter() - start) * 1000, 2)
    return row


def summarize(rows):
    n = len(rows)
    latency = sorted(r["latency_ms"] for r in rows if r["normalized"] is not None)
    commands = [r for r in rows if r["expected"]["commands"]]

    def rate(key, subset):
        return (
            round(100 * sum(r[key] for r in subset) / len(subset), 2)
            if subset
            else None
        )

    return dict(
        total=n,
        passed=sum(r["passed"] for r in rows),
        failed=sum(not r["passed"] for r in rows),
        errors=sum(r["error"] is not None for r in rows),
        exact_match_pct=rate("passed", rows),
        outcome_accuracy_pct=rate("outcome_match", rows),
        function_accuracy_pct=rate("function_match", commands),
        argument_accuracy_pct=rate("argument_match", commands),
        api_success_pct=round(
            100
            * sum(
                r["http_status"] is not None and 200 <= r["http_status"] < 300
                for r in rows
            )
            / n,
            2,
        ),
        mean_latency_ms=round(statistics.mean(latency), 2) if latency else None,
        p95_latency_ms=latency[math.ceil(0.95 * len(latency)) - 1] if latency else None,
        by_outcome={
            o: dict(
                total=sum(r["expected"]["outcome"] == o for r in rows),
                passed=sum(r["expected"]["outcome"] == o and r["passed"] for r in rows),
            )
            for o in sorted({r["expected"]["outcome"] for r in rows})
        },
    )


def write_pdf(report, path):
    from reportlab.lib import colors
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.lib.pagesizes import A4
    from reportlab.platypus import (
        SimpleDocTemplate,
        Paragraph,
        Spacer,
        Table,
        TableStyle,
    )

    styles = getSampleStyleSheet()
    story = [
        Paragraph("EdgeAI | Module 2 Benchmark", styles["Title"]),
        Paragraph(escape(report["created_at"]), styles["Normal"]),
        Spacer(1, 12),
    ]
    for key, value in report["summary"].items():
        if key != "by_outcome":
            story.append(
                Paragraph(
                    escape(f'{key.replace("_", " ").title()}: {value}'),
                    styles["Normal"],
                )
            )
    story.append(Spacer(1, 12))
    story.append(Paragraph("Per-case results", styles["Heading1"]))
    for r in report["results"]:
        story.append(
            Paragraph(
                f"{r['id']} | {'PASS' if r['passed'] else 'FAIL'} | {r['latency_ms']} ms",
                styles["Heading2"],
            )
        )
        for label, value in [
            ("Transcript", r["transcript"]),
            ("Expected", r["expected"]),
            ("Actual", r["actual"]),
            ("Error", r["error"]),
        ]:
            if value is not None:
                s = (
                    value
                    if isinstance(value, str)
                    else json.dumps(value, ensure_ascii=True)
                )
                story.append(
                    Paragraph("<b>" + label + ":</b> " + escape(s), styles["BodyText"])
                )
    SimpleDocTemplate(str(path), pagesize=A4).build(story)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--dataset", type=Path, default=Path(__file__).with_name("train_set.md")
    )
    parser.add_argument("--url", default="http://127.0.0.1:8000/interpret")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "reports",
    )
    parser.add_argument("--timeout", type=float, default=180)
    parser.add_argument("--pdf", action="store_true")
    args = parser.parse_args()
    cases = load_cases(args.dataset)
    rows = []
    with requests.Session() as session:
        for case in cases:
            row = run_case(session, args.url, case, args.timeout)
            rows.append(row)
            print(
                f"[{case['id']}] {'PASS' if row['passed'] else 'FAIL'} | {row['latency_ms']:.0f} ms | {case['transcript']}",
                flush=True,
            )
    report = dict(
        created_at=datetime.now().astimezone().isoformat(),
        endpoint=args.url,
        dataset=str(args.dataset),
        scoring="Strict dataset match after explicit v2 API mapping; function and argument accuracy use cases expecting commands; latency uses valid responses only.",
        summary=summarize(rows),
        results=rows,
    )
    args.output.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    path = args.output / f"benchmark_{stamp}.json"
    path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(report["summary"], indent=2))
    print(f"JSON: {path}")
    if args.pdf:
        pdf = path.with_suffix(".pdf")
        write_pdf(report, pdf)
        print(f"PDF: {pdf}")


if __name__ == "__main__":
    main()


