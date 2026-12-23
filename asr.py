import os

# Configure environment before importing ML libraries
os.environ["HF_HUB_OFFLINE"] = "1"
os.environ["TRANSFORMERS_OFFLINE"] = "1"
os.environ["PYTORCH_ENABLE_MPS_FALLBACK"] = "1"

import torch

from pathlib import Path
from qwen_asr import Qwen3ASRModel
from transliterator import to_roman

# ==========================================
# CONFIGURATION
# ==========================================

ROOT = Path(__file__).resolve().parent

MODEL_PATH = ROOT / "models" / "qwen3-asr-0.6b-hinglish"


# ==========================================
# DEVICE SELECTION
# ==========================================

if torch.cuda.is_available():

    DEVICE = "cuda:0"
    DTYPE = torch.float16

elif torch.backends.mps.is_available():

    DEVICE = "mps"
    DTYPE = torch.float16

else:

    DEVICE = "cpu"
    DTYPE = torch.float32


# ==========================================
# VERIFY LOCAL MODEL
# ==========================================

if not (MODEL_PATH / "model.safetensors").is_file():

    raise FileNotFoundError(f"Local model not found at: {MODEL_PATH}")


# ==========================================
# LOAD OFFLINE MODEL
# ==========================================

print("Loading offline Qwen3-ASR model...")
print(f"Device: {DEVICE}")
print(f"Precision: {DTYPE}")

model = Qwen3ASRModel.from_pretrained(str(MODEL_PATH), dtype=DTYPE, device_map=DEVICE)

print(f"Model loaded successfully on {DEVICE}")


# ==========================================
# TRANSCRIPTION
# ==========================================


@torch.inference_mode()
def transcribe(audio_path):

    result = model.transcribe(audio=str(audio_path), language=None)

    if not result:
        return ""

    transcript = result[0].text.strip()

    return to_roman(transcript)
