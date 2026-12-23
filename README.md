# Hinglish STT + LangChain + WER

This project wraps a local Hugging Face Whisper Hinglish ASR pipeline in a LangChain `RunnableLambda`.

**Important:** LangChain is orchestration, not the speech recognition model. Whisper performs ASR. No LLM translation or transcript rewriting is performed.

## Requirements
- Python 3.10 or 3.11 recommended
- FFmpeg installed and available on PATH for M4A decoding
- Internet for first model download
- NVIDIA GPU optional; CPU is supported

## Setup (Windows PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install a PyTorch build suitable for your machine. For NVIDIA GPU, use the selector at https://pytorch.org/get-started/locally/.

Then:

```powershell
pip install -r requirements.txt
```

Install FFmpeg if needed:

```powershell
winget install Gyan.FFmpeg
```

Restart terminal and check:

```powershell
ffmpeg -version
```

## Hugging Face token

The model is public; token is optional. If you want to use yours:

```powershell
$env:HF_TOKEN="hf_your_token_here"
```

Do not hardcode or share your token.

## Dataset

Place audio files, including `.m4a` files, in `dataset/audio/`.

Edit `dataset/references.csv`:

```csv
audio_path,reference
dataset/audio/recording.m4a,Bhai kal mujhe college jaana hai
```

Use the actual spoken words in Roman Hinglish as the reference, not an English translation. Reference and prediction should follow the same spelling convention.

## Run

```powershell
python evaluate.py
```

First run downloads the model. Results are written to `predictions.csv`, with per-file WER and a corpus-level WER.

## WER

WER = (substitutions + deletions + insertions) / number of reference words.

The script lowercases and removes punctuation before scoring. WER is an error rate, not an accuracy percentage, and can exceed 100%.
