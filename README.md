# EdgeAI — Offline Voice Assistant

A privacy-focused, multilingual voice assistant that executes
desktop commands using locally running AI models.

EdgeAI processes speech, interprets natural language commands,
and performs desktop operations without relying on cloud-based
AI inference.

## Features

- Fully offline inference after initial installation
- English, Hindi and Hinglish voice commands
- Local speech recognition and language models
- Desktop application control
- Volume and brightness adjustment
- Keyboard automation and text input
- Spreadsheet automation
- Structured command validation
- Dry-run execution mode
- Automated installation and model downloads
- Unified application launcher

## Architecture

```mermaid
flowchart TD
    A[Microphone] --> B[Module 1: Speech Recognition]
    B --> C[Module 2: Command Interpretation]
    C --> D[Command Validation]
    D --> E[Module 3: Desktop Execution]
    E --> F[Operating System]
```

| Module | Responsibility | Technology |
|--------|---------------|------------|
| Module 1 | Speech recognition | Qwen3-ASR, PyTorch |
| Module 2 | Command interpretation | Qwen2.5, llama.cpp, LangChain, FastAPI |
| Module 3 | Desktop execution | Python, PyAutoGUI, Native OS APIs |

## System Requirements

- macOS (Apple Silicon tested)
- Minimum 8 GB RAM recommended
- 10–15 GB available disk space recommended
- Working microphone
- Internet connection for initial installation

Windows support is under development.

## Installation

### macOS

Install Homebrew if it is not already installed:

https://brew.sh

Navigate to the downloaded project directory and run:

```bash
chmod +x setup.sh
./setup.sh
```

The installer automatically:

1. Installs required system dependencies.
2. Creates isolated Python environments.
3. Installs Python dependencies.
4. Downloads the required AI models.
5. Configures the application launcher.

Approximately 5 GB of model weights will be downloaded.

No Hugging Face account or manual model download is required
for publicly accessible, ungated models.

## macOS Permissions

Open:

System Settings > Privacy & Security

Grant the terminal application the following permissions:

- Microphone
- Accessibility

Restart the terminal after granting permissions.

Accessibility access is required for desktop automation,
including keyboard input and brightness control.

## Running EdgeAI

### Dry-run mode

```bash
./start.sh
```

Interprets commands without executing desktop actions.

### Live mode

```bash
./start.sh --live
```

Interprets and executes supported voice commands.

Press Ctrl+C to stop the application and its backend services.

## Supported Commands

| Category | Example |
|----------|---------|
| Applications | Open Chrome |
| Applications | Open Calculator |
| Volume | Increase volume by 20 percent |
| Brightness | Decrease brightness by 25 percent |
| Keyboard | Press Enter |
| Keyboard | Press Backspace |
| Text input | Type Hello World |
| Spreadsheet | Enter 500 in cell B5 |
| Hinglish | Volume thoda badha do |
| Hindi | Calculator kholo |

Keyboard and spreadsheet commands require the appropriate
application to be active.

## Internal Services

| Service | Port |
|---------|------|
| llama.cpp inference server | 8080 |
| Module 2 API | 8000 |
| Module 3 API | 8001 |

All services are intended to run locally on 127.0.0.1.

Do not expose the desktop execution API to external networks.

## Project Structure

```text
edge-ai-voice-assistant/
├── module-1/
├── module-2/
├── module-3/
├── scripts/
│   └── download_models.py
├── logs/
├── setup.sh
├── start.sh
├── .gitignore
└── README.md
```

## Troubleshooting

### Brightness or keyboard commands do not work

Verify that Accessibility permission has been granted
to the terminal application.

### Microphone does not detect speech

Verify microphone permissions and the selected input device.

### Port already in use

Ensure that another instance of EdgeAI is not running.

### Model not found

Run the installation script again:

```bash
./setup.sh
```

### Backend service fails to start

Inspect the corresponding log files:

```bash
tail -n 50 logs/llama.log
tail -n 50 logs/module2.log
tail -n 50 logs/module3.log
```

## Privacy

Speech recognition, language model inference and command
execution are performed locally.

Internet access is required during initial installation
to download dependencies and model weights.

## AI Models

- moorlee/qwen3-asr-0.6b-hinglish
- Qwen/Qwen2.5-3B-Instruct-GGUF (Q8_0)

Model weights are downloaded separately and are subject
to their respective upstream licences.

## Contributors

Developed collaboratively under EdgeAI Lab, Acropolis.

## Project Status

- macOS integration: Tested
- Offline inference: Tested
- Automated installation: Pending clean-install validation
- Windows compatibility: Under development