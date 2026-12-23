from pathlib import Path
import os

from huggingface_hub import snapshot_download, hf_hub_download

ROOT = Path(__file__).resolve().parent.parent

ASR_DIR = ROOT / "module-1/models/qwen3-asr-0.6b-hinglish"
LLM_DIR = ROOT / "module-2/models"

ASR_REPO = "moorlee/qwen3-asr-0.6b-hinglish"
LLM_REPO = "Qwen/Qwen2.5-3B-Instruct-GGUF"

LLM_FILENAME = "qwen2.5-3b-instruct-q8_0.gguf"


def download_asr():
    print("\n[1/2] Preparing speech recognition model...")

    ASR_DIR.mkdir(parents=True, exist_ok=True)

    snapshot_download(
        repo_id=ASR_REPO,
        local_dir=str(ASR_DIR),
        token=False,
        local_files_only=False,
    )

    print("Speech recognition model ready.")


def download_llm():
    print("\n[2/2] Preparing language model...")

    LLM_DIR.mkdir(parents=True, exist_ok=True)

    target = LLM_DIR / "model.gguf"

    if target.is_file() and target.stat().st_size > 3_000_000_000:
        print("Existing language model found.")
        return

    downloaded = hf_hub_download(
        repo_id=LLM_REPO,
        filename=LLM_FILENAME,
        local_dir=str(LLM_DIR),
        token=False,
        local_files_only=False,
    )

    os.replace(downloaded, target)

    print("Language model ready.")


def main():
    print("=" * 45)
    print("        EdgeVoice Model Installer")
    print("=" * 45)

    download_asr()
    download_llm()

    print("\nAll models are ready.")
    print("EdgeAI can now perform inference offline.")


if __name__ == "__main__":
    main()
