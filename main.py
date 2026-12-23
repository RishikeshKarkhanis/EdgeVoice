import json
import tempfile
import time
import argparse
import requests

from pathlib import Path

from recorder import record_audio
from asr import transcribe
from client import send_to_module2, send_to_module3


def print_json(title, payload):

    print(f"\n{title}:")

    print(json.dumps(payload, indent=4, ensure_ascii=False))


def listen():

    with tempfile.TemporaryDirectory() as directory:

        audio_path = Path(directory) / "recording.wav"

        if not record_audio(audio_path):
            print("No speech detected.")
            return None

        start = time.perf_counter()

        transcript = transcribe(audio_path)

        elapsed = time.perf_counter() - start

        print(f"ASR inference time: {elapsed:.2f}s")

        if not transcript:
            return None

        return {"language": "hinglish", "transcript": transcript}


def run_pipeline(payload, dry_run=True):

    pipeline_start = time.perf_counter()

    # ==========================================
    # MODULE 1 OUTPUT
    # ==========================================

    print_json("MODULE 1 OUTPUT", payload)

    # ==========================================
    # MODULE 2 - INTERPRETATION
    # ==========================================

    print("\nSending to Module 2...")

    start = time.perf_counter()

    interpreted = send_to_module2(payload)

    print_json("MODULE 2 OUTPUT", interpreted)

    print(f"Module 2 response time: " f"{time.perf_counter() - start:.2f}s")

    if interpreted.get("status") != "success":
        print("\nExecution skipped.")
        return

    # ==========================================
    # MODULE 3 - EXECUTION
    # ==========================================

    print("\nSending to Module 3...")

    start = time.perf_counter()

    executed = send_to_module3(interpreted, dry_run=dry_run)

    print_json("MODULE 3 OUTPUT", executed)

    print(f"Module 3 response time: " f"{time.perf_counter() - start:.2f}s")

    print(
        f"\nModule 2 + 3 processing time: "
        f"{time.perf_counter() - pipeline_start:.2f}s"
    )


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument("--live", action="store_true")

    args = parser.parse_args()

    dry_run = not args.live

    print("\n================================")
    print("     EdgeAI Voice Assistant")
    print("================================")

    print(f"Mode: {'DRY RUN' if dry_run else 'LIVE'}")
    print("Press Ctrl+C to exit.\n")

    try:

        while True:

            payload = listen()

            if not payload:
                continue

            try:

                run_pipeline(payload, dry_run=dry_run)

            except requests.RequestException as error:

                print(f"\nAPI communication failed: {error}")

            print("\n" + "=" * 40 + "\n")

    except KeyboardInterrupt:

        print("\nVoice assistant stopped.")
