import json
import tempfile
import time
import argparse

from pathlib import Path

import requests

from config import DEFAULT_LANGUAGE
from recorder import record_audio
from asr import load_model, transcribe
from client import send_to_module2, send_to_module3

# ==========================================
# UTILITIES
# ==========================================


def print_json(title, payload):

    print(f"\n{title}:")

    print(json.dumps(payload, indent=4, ensure_ascii=False))


# ==========================================
# MODULE 1 - SPEECH RECOGNITION
# ==========================================


def listen():

    with tempfile.TemporaryDirectory() as directory:

        audio_path = Path(directory) / "recording.wav"

        if not record_audio(audio_path):

            print("No speech detected.")
            return None, 0.0

        start = time.perf_counter()

        transcript = transcribe(audio_path)

        elapsed = time.perf_counter() - start

        print(f"ASR inference time: {elapsed:.2f}s")

        if not transcript:

            print("No transcript generated.")
            return None, elapsed

        payload = {"language": DEFAULT_LANGUAGE, "transcript": transcript}

        return payload, elapsed


# ==========================================
# PIPELINE ORCHESTRATION
# ==========================================


def run_pipeline(payload, asr_time, dry_run=True):

    pipeline_start = time.perf_counter()

    print_json("MODULE 1 OUTPUT", payload)

    # Module 2 - Interpretation

    print("\nSending to Module 2...")

    start = time.perf_counter()

    interpreted = send_to_module2(payload)

    module2_time = time.perf_counter() - start

    print_json("MODULE 2 OUTPUT", interpreted)

    print(f"Module 2 response time: {module2_time:.2f}s")

    if interpreted.get("status") != "success":

        print("\nExecution skipped.")

        message = interpreted.get("message")

        if message:
            print(f"Reason: {message}")

        return

    # Module 3 - Execution

    print("\nSending to Module 3...")

    start = time.perf_counter()

    executed = send_to_module3(interpreted, dry_run=dry_run)

    module3_time = time.perf_counter() - start

    print_json("MODULE 3 OUTPUT", executed)

    # Performance summary

    total_time = asr_time + time.perf_counter() - pipeline_start

    print("\n========== PERFORMANCE ==========")

    print(f"Module 1 (ASR) : {asr_time:.2f}s")
    print(f"Module 2 (LLM) : {module2_time:.2f}s")
    print(f"Module 3 (EXEC): {module3_time:.2f}s")
    print(f"Total          : {total_time:.2f}s")

    print("=================================")


# ==========================================
# APPLICATION ENTRY POINT
# ==========================================


def main():

    parser = argparse.ArgumentParser(description="EdgeAI Offline Voice Assistant")

    parser.add_argument(
        "--live", action="store_true", help="Enable actual system command execution"
    )

    args = parser.parse_args()

    dry_run = not args.live

    print("\n================================")
    print("     EdgeAI Voice Assistant")
    print("================================")

    print(f"Mode: {'DRY RUN' if dry_run else 'LIVE'}")
    print("Press Ctrl+C to exit.\n")

    try:

        # Load ASR model before microphone recording
        load_model()

        while True:

            payload, asr_time = listen()

            if not payload:
                continue

            try:

                run_pipeline(payload, asr_time, dry_run=dry_run)

            except requests.exceptions.ConnectionError:

                print("\nConnection failed.")
                print("Ensure Module 2 and Module 3 are running.")

            except requests.exceptions.Timeout:

                print("\nAPI request timed out.")

            except requests.RequestException as error:

                print(f"\nAPI communication failed: {error}")

            except ValueError as error:

                print(f"\nInvalid response: {error}")

            print("\n" + "=" * 40 + "\n")

    except KeyboardInterrupt:

        print("\nVoice assistant stopped.")


if __name__ == "__main__":

    main()
