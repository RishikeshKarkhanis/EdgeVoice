from pathlib import Path

# ==========================================
# PROJECT PATHS
# ==========================================

ROOT = Path(__file__).resolve().parent

MODEL_PATH = ROOT / "models" / "qwen3-asr-0.6b-hinglish"


# ==========================================
# AUDIO CONFIGURATION
# ==========================================

SAMPLE_RATE = 16000
CHANNELS = 1
BLOCK_SIZE = 1600

SILENCE_THRESHOLD = 0.015
SILENCE_DURATION = 1.0

MAX_RECORDING_TIME = 15
WAIT_TIMEOUT = 10


# ==========================================
# API CONFIGURATION
# ==========================================

MODULE_2_URL = "http://127.0.0.1:8000/interpret"
MODULE_3_URL = "http://127.0.0.1:8001/execute"

REQUEST_TIMEOUT = 180


# ==========================================
# DEFAULT SETTINGS
# ==========================================

DEFAULT_LANGUAGE = "hinglish"
