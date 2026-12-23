
import os
import re
import time
import subprocess
import tempfile
from pathlib import Path

import pandas as pd
import torch

from qwen_asr import Qwen3ASRModel
from langchain_core.runnables import RunnableLambda
from jiwer import wer


# ==========================================
# CONFIGURATION
# ==========================================

MODEL_ID = "moorlee/qwen3-asr-0.6b-hinglish"

ROOT = Path(__file__).resolve().parent

AUDIO_DIR = ROOT / "dataset" /"audio"
CSV_PATH = ROOT / "dataset" /"references.csv"

OUTPUT_PATH = ROOT / "srota_results.csv"

DEVICE = "cuda:0" if torch.cuda.is_available() else "cpu"

if DEVICE == "cuda:0":
    DTYPE = (
        torch.bfloat16
        if torch.cuda.is_bf16_supported()
        else torch.float16
    )
else:
    DTYPE = torch.float32


# ==========================================
# NORMALIZATION
# ==========================================

def normalize(text):
    text = str(text).lower()
    text = re.sub(r"[^\w\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


# ==========================================
# LOAD MODEL
# ==========================================

print("\n================================")
print("       LOADING SROTA")
print("================================")

load_start = time.perf_counter()

asr = Qwen3ASRModel.from_pretrained(
    MODEL_ID,
    dtype=DTYPE,
    device_map=DEVICE
)

if torch.cuda.is_available():
    torch.cuda.synchronize()

model_load_time = time.perf_counter() - load_start

print("Model loaded successfully!")
print(f"Model loading time: {model_load_time:.2f} seconds")

if torch.cuda.is_available():
    print("GPU:", torch.cuda.get_device_name(0))


# ==========================================
# AUDIO CONVERSION
# ==========================================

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
            "ffmpeg",
            "-y",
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


# ==========================================
# LANGCHAIN TRANSCRIPTION
# ==========================================

def transcribe(data):

    audio_path = Path(data["audio_path"])

    wav_path, temp_path = prepare_audio(audio_path)

    try:

        result = asr.transcribe(
            audio=wav_path,
            language=None
        )

        prediction = result[0].text.strip()

        return {
            "audio_path": str(audio_path),
            "prediction": prediction
        }

    finally:

        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)


srota_chain = RunnableLambda(transcribe)


# ==========================================
# LOAD REFERENCES
# ==========================================

df = pd.read_csv(CSV_PATH)

required = {"audio_path", "reference"}

if not required.issubset(df.columns):
    raise ValueError(
        "CSV must contain audio_path and reference columns"
    )

references = {
    Path(str(row.audio_path)).name: str(row.reference)
    for row in df.itertuples(index=False)
}


# ==========================================
# FIND AUDIO FILES
# ==========================================

audio_files = sorted(
    p for p in AUDIO_DIR.iterdir()
    if p.is_file()
    and p.suffix.lower() in [
        ".m4a", ".wav", ".mp3", ".flac"
    ]
)

print(f"\nFound {len(audio_files)} audio files.")

if not audio_files:
    raise RuntimeError("No audio files found!")


# ==========================================
# BATCH EVALUATION
# ==========================================

results = []
all_refs = []
all_preds = []
inference_times = []

total_start = time.perf_counter()

for index, audio in enumerate(audio_files, start=1):

    print(f"\n[{index}/{len(audio_files)}] {audio.name}")

    if audio.name not in references:
        print("Skipping: No reference found.")
        continue

    try:

        if torch.cuda.is_available():
            torch.cuda.synchronize()

        start = time.perf_counter()

        output = srota_chain.invoke({
            "audio_path": str(audio)
        })

        if torch.cuda.is_available():
            torch.cuda.synchronize()

        elapsed = time.perf_counter() - start

        inference_times.append(elapsed)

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
        print(f"Time      : {elapsed:.3f} seconds")

        results.append({
            "audio": audio.name,
            "reference": reference,
            "prediction": prediction,
            "WER_percent": round(sample_wer, 2),
            "inference_time_seconds": round(elapsed, 3)
        })

        all_refs.append(ref_norm)
        all_preds.append(pred_norm)

    except Exception as error:
        print("ERROR:", error)


# ==========================================
# FINAL REPORT
# ==========================================

if not results:
    raise RuntimeError(
        "No recordings were successfully evaluated."
    )

total_processing_time = time.perf_counter() - total_start

overall_wer = wer(all_refs, all_preds) * 100

average_time = sum(inference_times) / len(inference_times)

pd.DataFrame(results).to_csv(
    OUTPUT_PATH,
    index=False,
    encoding="utf-8-sig"
)

print("\n================================")
print("       SROTA EVALUATION")
print("================================")

print("Total recordings:", len(audio_files))
print("Successfully evaluated:", len(results))

print(f"Corpus WER: {overall_wer:.2f}%")

print(f"Model loading time: {model_load_time:.2f} seconds")
print(f"Total processing time: {total_processing_time:.2f} seconds")
print(f"Total transcription time: {sum(inference_times):.2f} seconds")
print(f"Average time per recording: {average_time:.3f} seconds")

print(f"Fastest recording: {min(inference_times):.3f} seconds")
print(f"Slowest recording: {max(inference_times):.3f} seconds")

if torch.cuda.is_available():
    peak_memory = torch.cuda.max_memory_allocated() / (1024 ** 3)
    print(f"Peak GPU memory: {peak_memory:.2f} GB")

print("\nResults saved:", OUTPUT_PATH)
print("================================")