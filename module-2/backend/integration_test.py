import os
import json
import argparse
import requests


MODULE_2_URL = "http://127.0.0.1:8000/interpret"
MODULE_3_URL = "http://127.0.0.1:8001/execute"


def run_pipeline(transcript, language="en", dry_run=True):

    # Module 2: Interpret the transcript
    response = requests.post(
        MODULE_2_URL,
        json={
            "language": language,
            "transcript": transcript
        },
        timeout=180
    )

    response.raise_for_status()

    interpreted = response.json()

    print("\nModule 2 Response:")
    print(json.dumps(interpreted, indent=4, ensure_ascii=False))

    if interpreted["status"] != "success":
        return

    # Module 3: Execute the interpreted commands
    response = requests.post(
        MODULE_3_URL,
        params={"dry_run": dry_run},
        json=interpreted,
        timeout=180
    )

    response.raise_for_status()

    print("\nModule 3 Response:")
    print(json.dumps(response.json(), indent=4, ensure_ascii=False))


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument("transcript")
    parser.add_argument("--language", default="en")
    parser.add_argument("--live", action="store_true")

    args = parser.parse_args()

    try:
        run_pipeline(
            args.transcript,
            args.language,
            dry_run=not args.live
        )

    except requests.RequestException as e:
        print(f"API communication failed: {e}")