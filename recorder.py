import time
import numpy as np
import sounddevice as sd
import soundfile as sf

SAMPLE_RATE = 16000
CHANNELS = 1
BLOCK_SIZE = 1600

SILENCE_THRESHOLD = 0.015
SILENCE_DURATION = 1.0

MAX_RECORDING_TIME = 15
WAIT_TIMEOUT = 10


def record_audio(output_path):

    frames = []

    speech_started = False
    last_speech = None
    start_time = time.monotonic()

    print("Listening...")

    with sd.InputStream(
        samplerate=SAMPLE_RATE, channels=CHANNELS, dtype="float32", blocksize=BLOCK_SIZE
    ) as stream:

        while True:

            audio, overflowed = stream.read(BLOCK_SIZE)

            now = time.monotonic()

            volume = np.sqrt(np.mean(audio**2))

            if volume > SILENCE_THRESHOLD:

                if not speech_started:
                    print("Speech detected!")

                speech_started = True
                last_speech = now

            if speech_started:

                frames.append(audio.copy())

                if now - last_speech >= SILENCE_DURATION:
                    break

            elif now - start_time >= WAIT_TIMEOUT:
                return False

            if now - start_time >= MAX_RECORDING_TIME:
                break

    if not frames:
        return False

    recording = np.concatenate(frames, axis=0)

    sf.write(output_path, recording, SAMPLE_RATE, subtype="PCM_16")

    print("Recording complete.")

    return True
