
import os
import re
import subprocess
import tempfile
from pathlib import Path

import pandas as pd
import torch

from transformers import pipeline
from langchain_core.runnables import RunnableLambda
from jiwer import wer


# -------------------------------
# CONFIGURATION
# -------------------------------

# MODEL_ID = "abhishekgautamm/whisper-tiny-hinglish-v2"
# MODEL_ID = "abhishekgautamm/whisper-base-hinglish"
# MODEL_ID = "openai/whisper-base"
# MODEL_ID = "openai/whisper-small"
MODEL_ID = "acran/whisper-small-hinglish-3way-call-asr"

ROOT = Path(__file__).resolve().parent
AUDIO_DIR = ROOT / "dataset" / "audio"
CSV_PATH = ROOT / "dataset" / "references.csv"
OUTPUT_PATH = ROOT / "acran_hinglish_results.csv"
# OUTPUT_PATH = ROOT / "evaluation_results.csv"
# OUTPUT_PATH = ROOT / "base_hinglish_results.csv"
# OUTPUT_PATH = ROOT / "openai_whisper_base_results.csv"
# OUTPUT_PATH = ROOT / "openai_whisper_small_results.csv"

DEVICE = 0 if torch.cuda.is_available() else -1
DTYPE = torch.float16 if DEVICE == 0 else torch.float32


# -------------------------------
# NORMALIZATION
# -------------------------------

def normalize(text):
    text = str(text).lower()
    text = re.sub(r"[^\w\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


# -------------------------------
# LOAD MODEL
# -------------------------------

print("\nLoading Hinglish STT model...")

asr = pipeline(
    "automatic-speech-recognition",
    model=MODEL_ID,
    token=os.getenv("HF_TOKEN"),
    device=DEVICE,
    torch_dtype=DTYPE
)

print("Model loaded!")

if torch.cuda.is_available():
    print("GPU:", torch.cuda.get_device_name(0))


# -------------------------------
# AUDIO CONVERSION
# -------------------------------

def prepare_audio(audio_path):

    suffix = audio_path.suffix.lower()

    if suffix == ".wav":
        return str(audio_path), None

    temp = tempfile.NamedTemporaryFile(
        suffix=".wav",
        delete=False
    )
    temp.close()

    subprocess.run(
        [
            "ffmpeg", "-y",
            "-i", str(audio_path),
            "-ac", "1",
            "-ar", "16000",
            temp.name
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE
    )

    return temp.name, temp.name


# -------------------------------
# LANGCHAIN TRANSCRIPTION
# -------------------------------

def transcribe(data):

    audio_path = Path(data["audio_path"])

    wav_path, temp_path = prepare_audio(audio_path)

    try:
        result = asr(
            wav_path,
            generate_kwargs={
                "language": "en",
                "task": "transcribe"
            }
        )

        return {
            "audio_path": str(audio_path),
            "prediction": result["text"].strip()
        }

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)


stt_chain = RunnableLambda(transcribe)


# -------------------------------
# LOAD REFERENCES
# -------------------------------

df = pd.read_csv(CSV_PATH)

required = {"audio_path", "reference"}

if not required.issubset(df.columns):
    raise ValueError("CSV needs audio_path and reference columns")

references = {
    Path(str(row.audio_path)).name: str(row.reference)
    for row in df.itertuples(index=False)
}


# -------------------------------
# FIND AUDIO FILES
# -------------------------------

audio_files = sorted(
    p for p in AUDIO_DIR.iterdir()
    if p.is_file() and p.suffix.lower() in
    [".m4a", ".wav", ".mp3", ".flac"]
)

print(f"\nFound {len(audio_files)} audio files.")

if not audio_files:
    raise RuntimeError("No audio files found!")

results = []
all_refs = []
all_preds = []


# -------------------------------
# BATCH EVALUATION
# -------------------------------

for index, audio in enumerate(audio_files, start=1):

    print(f"\n[{index}/{len(audio_files)}] {audio.name}")

    if audio.name not in references:
        print("Skipping: No reference found.")
        continue

    try:
        output = stt_chain.invoke({
            "audio_path": str(audio)
        })

        prediction = output["prediction"]
        reference = references[audio.name]

        ref_norm = normalize(reference)
        pred_norm = normalize(prediction)

        sample_wer = wer(
            ref_norm,
            pred_norm
        ) * 100

        print("Reference :", reference)
        print("Prediction:", prediction)
        print(f"WER       : {sample_wer:.2f}%")

        results.append({
            "audio": audio.name,
            "reference": reference,
            "prediction": prediction,
            "WER_percent": round(sample_wer, 2)
        })

        all_refs.append(ref_norm)
        all_preds.append(pred_norm)

    except Exception as error:
        print("ERROR:", error)


# -------------------------------
# FINAL REPORT
# -------------------------------

if not results:
    raise RuntimeError("No recordings were successfully evaluated.")

overall_wer = wer(all_refs, all_preds) * 100

pd.DataFrame(results).to_csv(
    OUTPUT_PATH,
    index=False,
    encoding="utf-8-sig"
)

print("\n================================")
print("       FINAL EVALUATION")
print("================================")

print("Total recordings:", len(audio_files))
print("Successfully evaluated:", len(results))
print(f"Overall Corpus WER: {overall_wer:.2f}%")

print("\nResults saved:", OUTPUT_PATH)
print("================================")
