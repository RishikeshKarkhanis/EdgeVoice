# EdgeAI — Module 1

Offline Automatic Speech Recognition (ASR) and pipeline orchestration module for the EdgeAI Voice Assistant.

## Overview

Module 1 captures microphone input, detects speech, performs local speech recognition using Qwen3-ASR, and converts Devanagari transcripts into Roman Hindi.

It communicates with Module 2 for command interpretation and Module 3 for system action execution.

## Features

- Fully local speech recognition
- English, Hindi and Hinglish speech support
- Automatic speech and silence detection
- Audio pre-roll buffering
- Hindi-to-Roman transliteration
- Apple Silicon MPS, NVIDIA CUDA and CPU support
- REST API integration
- Dry-run and live execution modes
- Processing latency measurement

## Technology Stack

- Python
- PyTorch
- Qwen3-ASR
- SoundDevice
- SoundFile
- NumPy
- Indic Transliteration
- Requests

## Installation

Create and activate a virtual environment.

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Place the downloaded Qwen3-ASR model inside:

```text
models/qwen3-asr-0.6b-hinglish/
```

## Running the Assistant

Ensure the Module 2 and Module 3 API servers are running.

Dry-run mode:

```bash
python main.py
```

Live execution mode:

```bash
python main.py --live
```

## API Integration

| Module | Endpoint |
|---|---|
| Module 2 | `http://127.0.0.1:8000/interpret` |
| Module 3 | `http://127.0.0.1:8001/execute` |

## Benchmarking

The benchmarks directory contains Whisper and Qwen3-ASR evaluation scripts.

```bash
pip install -r benchmarks/requirements.txt
python benchmarks/evaluate.py
python benchmarks/srota_evaluate.py
```

Benchmarking requires the corresponding audio dataset and reference CSV. FFmpeg is required for converting non-WAV recordings.

## Security

Dry-run mode is enabled by default. Live mode executes recognized system commands. API services should remain bound to localhost during development.

## Project Status

End-to-end voice recognition, command interpretation and system action execution have been demonstrated locally. Further performance optimization and cross-platform regression testing are ongoing.