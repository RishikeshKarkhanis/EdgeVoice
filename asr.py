import os

# Configure environment before importing PyTorch
os.environ["HF_HUB_OFFLINE"] = "1"
os.environ["TRANSFORMERS_OFFLINE"] = "1"
os.environ["PYTORCH_ENABLE_MPS_FALLBACK"] = "1"

import torch

from qwen_asr import Qwen3ASRModel

from config import MODEL_PATH
from transliterator import to_roman

_model = None


def get_device():

    if torch.cuda.is_available():
        return "cuda:0", torch.float16

    if torch.backends.mps.is_available():
        return "mps", torch.float16

    return "cpu", torch.float32


def load_model():

    global _model

    if _model is not None:
        return _model

    if not (MODEL_PATH / "model.safetensors").is_file():
        raise FileNotFoundError(f"Local model not found at: {MODEL_PATH}")

    device, dtype = get_device()

    print("Loading offline Qwen3-ASR model...")
    print(f"Device: {device}")
    print(f"Precision: {dtype}")

    _model = Qwen3ASRModel.from_pretrained(
        str(MODEL_PATH), dtype=dtype, device_map=device
    )

    print(f"Model loaded successfully on {device}")

    return _model


@torch.inference_mode()
def transcribe(audio_path):

    model = load_model()

    result = model.transcribe(audio=str(audio_path), language=None)

    if not result:
        return ""

    transcript = result[0].text.strip()

    return to_roman(transcript)
