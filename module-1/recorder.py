import time
from collections import deque

import numpy as np
import sounddevice as sd
import soundfile as sf

from config import (
    SAMPLE_RATE,
    CHANNELS,
    BLOCK_SIZE,
    SILENCE_THRESHOLD,
    SILENCE_DURATION,
    MAX_RECORDING_TIME,
    WAIT_TIMEOUT,
)


def record_audio(output_path):

    frames = []

    speech_started = False
    speech_start_time = None
    last_speech_time = None

    listening_start_time = time.monotonic()

    # Preserve approximately 300 ms before speech detection
    pre_roll = deque(maxlen=max(1, round(0.3 * SAMPLE_RATE / BLOCK_SIZE)))

    print("Listening...")

    with sd.InputStream(
        samplerate=SAMPLE_RATE, channels=CHANNELS, dtype="float32", blocksize=BLOCK_SIZE
    ) as stream:

        while True:

            audio, overflowed = stream.read(BLOCK_SIZE)

            now = time.monotonic()

            if overflowed:
                print("Warning: Audio input overflow.")

            volume = np.sqrt(np.mean(audio**2))

            if not speech_started:

                pre_roll.append(audio.copy())

                if volume > SILENCE_THRESHOLD:

                    print("Speech detected!")

                    speech_started = True
                    speech_start_time = now
                    last_speech_time = now

                    frames.extend(pre_roll)
                    pre_roll.clear()

                elif now - listening_start_time >= WAIT_TIMEOUT:

                    return False

            else:

                frames.append(audio.copy())

                if volume > SILENCE_THRESHOLD:
                    last_speech_time = now

                if now - last_speech_time >= SILENCE_DURATION:
                    break

                if now - speech_start_time >= MAX_RECORDING_TIME:
                    break

    if not frames:
        return False

    recording = np.concatenate(frames, axis=0)

    sf.write(str(output_path), recording, SAMPLE_RATE, subtype="PCM_16")

    print("Recording complete.")

    return True
