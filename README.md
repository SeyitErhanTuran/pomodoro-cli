# Pomodoro CLI

A modern and minimal **Pomodoro Timer CLI** application built with Python.
Designed to improve focus and productivity using a clean and user-friendly terminal interface powered by **Rich**.

---

## Features

* Clean and modern terminal UI
* User-defined focus time, break time, and session count
* Live progress bars for focus and break phases
* Screen is fully cleared once the pomodoro starts
* Stable layout during the entire session
* Graceful exit with `Ctrl + C`
* Lightweight and dependency-minimal

---

## Requirements

* Python 3.9 or higher

Python dependencies:

* typer
* rich

---

## Installation

Clone the repository:

```bash
git clone https://github.com/SeyitErhanTuran/pomodoro-cli.git
cd pomodoro-cli
```

Virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment:

**Linux / macOS**

```bash
source .venv/bin/activate
```

**Windows (PowerShell)**

```powershell
.venv\Scripts\Activate.ps1
```

**Windows (Command Prompt)**

```cmd
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage

Start the pomodoro timer:

```bash
python main.py start
```

You will be prompted for:

* Focus time (minutes)
* Break time (minutes)
* Number of sessions

Once the input is provided, the terminal is cleared and the pomodoro session begins.

---

## Exit

You can stop the pomodoro session at any time by pressing:

```text
Ctrl + C
```

The application will exit safely.

---
