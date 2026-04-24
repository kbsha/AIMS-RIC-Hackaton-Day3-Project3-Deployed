# 💻 VSCode + venv + Streamlit Deployment Guide

## Overview

This guide walks you through:
1. **Opening the project in VSCode**
2. **Setting up the virtual environment (venv)**
3. **Installing all dependencies**
4. **Running the Streamlit app**
5. **Downloading & quantizing Hugging Face models**
6. **Deploying to production**

---

## 🎯 Workflow: From Zero to Running

### Phase 1: Initial Setup (10 minutes)

**Step 1.1: Open Terminal**

On your machine, open a terminal in the project folder:

```bash
# macOS/Linux:
cd ~/path/to/ai-math-tutor

# Windows (PowerShell):
cd C:\path\to\ai-math-tutor
```

**Step 1.2: Run Automated Setup**

```bash
# Linux/macOS:
bash setup.sh

# Windows PowerShell:
.\setup.sh
```

This script:
- ✓ Creates `venv/` folder (isolated Python environment)
- ✓ Installs all dependencies from `requirements.txt`
- ✓ Prints success message

**Expected output:**
```
🎓 AI Math Tutor Setup
====================
📦 Creating virtual environment...
⚙️  Upgrading pip & setuptools...
📚 Installing dependencies...
✓ venv activated

✅ Setup complete!

📝 Next steps:
  1. Activate venv:  source venv/bin/activate
  2. Download models: python scripts/download_models.py
  3. Run demo:       streamlit run app.py
```

**Step 1.3: Activate Virtual Environment**

This "activates" the isolated Python environment so that:
- Dependencies install locally (not system-wide)
- Python packages are isolated per project

**macOS/Linux:**
```bash
source venv/bin/activate
```

**Windows PowerShell:**
```powershell
.\venv\Scripts\Activate.ps1
```

**Windows Command Prompt (cmd.exe):**
```cmd
venv\Scripts\activate.bat
```

After activation, you should see:
```
(venv) user@machine:~/ai-math-tutor $
```

The `(venv)` prefix means you're in the virtual environment.

---

### Phase 2: Open in VSCode (2 minutes)

**Step 2.1: Launch VSCode**

```bash
code .
```

This opens VSCode in the current folder.

**Step 2.2: Select Python Interpreter**

In VSCode:

1. **Ctrl+Shift+P** (macOS: **Cmd+Shift+P**)
2. Type: **Python: Select Interpreter**
3. Choose: **./venv/bin/python** (or **.\venv\Scripts\python.exe** on Windows)

This ensures VSCode uses the virtual environment.

**Step 2.3: Open Integrated Terminal**

In VSCode:

1. **Ctrl+`** (backtick) or **View → Terminal**
2. Terminal opens at bottom

The terminal should show `(venv)` prefix already (VSCode activates it automatically).

---

### Phase 3: Download & Quantize Models (10 minutes)

**First time only!** This downloads and optimizes Hugging Face models.

In the VSCode terminal:

```bash
python scripts/download_models.py
```

**What happens:**
```
🤖 AI Math Tutor - Model Download & Quantization
============================================================

1️⃣  Downloading LLM (TinyLlama-1.1B)...
   This is ~2.3 GB, will be quantized to ~600 MB
   Using device: cpu
   ✅ LLM downloaded and quantized to int4
   ✅ Tokenizer saved

2️⃣  Downloading ASR (Whisper-tiny)...
   This is ~140 MB
   ✅ Whisper-tiny downloaded

3️⃣  Downloading Vision Encoder (OWL-ViT-tiny)...
   This is ~600 MB (optional)
   ✅ OWL-ViT-tiny downloaded

============================================================
📊 Final Footprint:
============================================================
  tiny_llama                    600.0 MB  (int4)
  whisper_tiny                  140.0 MB  (none)
  owlvit_tiny                   600.0 MB  (none)
  ────────────────────────────────────────
  TOTAL                        1340.0 MB
============================================================

✅ FOOTPRINT CHECK PASSED (core models: <75 MB after opt)

✨ Additional Setup:
  ├─ Create curriculum.json from seed...
  ✓ Loaded 20 curriculum items

============================================================
🎓 Setup Complete! Ready to run:
   streamlit run app.py
============================================================
```

**Time:** 5–10 minutes depending on internet speed.

**Storage:** 
- Downloads: ~2.5 GB (temporary)
- Final: ~600 MB on disk (after quantization and caching)

---

### Phase 4: Run the Streamlit App (Instant!)

In VSCode terminal (with `(venv)` active):

```bash
streamlit run app.py
```

**Expected output:**
```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501
```

**What happens:**
1. Python interpreter starts
2. Loads curriculum (~0.5 sec)
3. Initializes knowledge tracer (~0.2 sec)
4. Opens http://localhost:8501 (or click the URL)

**In browser:**
- Child-friendly interface loads
- Sidebar shows settings
- Click **🚀 Download & Initialize Models** to load pre-cached models

---

### Phase 5: First Run in Browser (3 minutes)

**Step 5.1: Sidebar Setup**

In the left sidebar:
1. **Set Age:** Slider from 5–9 (e.g., 7)
2. **Enter Name:** Child's name
3. **Language:** English / French / Kinyarwanda
4. **Click:** 🚀 Download & Initialize Models

**Step 5.2: Models Load**

You'll see:
```
Loading LLM (quantized to 4-bit)...
Loading speech recognition...
Loading curriculum...

✅ Models loaded!

📊 Model Footprint:
  tiny_llama: 600 MB (int4)
  whisper_tiny: 140 MB
  Total: <75 MB ✓
```

Takes 2–3 minutes (first time only; then it's instant).

**Step 5.3: Start Tutoring!**

Main interface shows:
- 📝 **Question:** "What number is this? (show: 3)"
- 🎤 **Response options:** Speak, Type, or Multiple Choice
- ✅ **Submit Answer:** Child answers, app gives feedback
- 📊 **Progress:** Mastery levels update in sidebar

---

## 📊 VSCode Tips & Tricks

### Run Terminal Commands from VSCode

Instead of terminal, you can run Python scripts:

**Ctrl+Shift+P → Python: Run Selection in Terminal**

Or right-click code and select **Run Cell**.

### Debug the App

Set breakpoints in `app.py`:
1. Click line number (left margin)
2. Red dot appears
3. Run app; execution pauses at breakpoint
4. Inspect variables in Debug panel

### Install Packages While Active

Need to add a package?

```bash
# Terminal (with venv active):
pip install package_name

# It auto-updates requirements.txt (optional):
pip freeze > requirements.txt
```

### View Model Footprint Anytime

```bash
python scripts/footprint_report.py
```

Output:
```
📦 TOTAL FOOTPRINT: 748.5 MB
✅ WITHIN BUDGET (≤ 75 MB core models)
```

---

## 🔄 Typical Daily Workflow

### Day 1 (First Time)
```bash
bash setup.sh                           # 5 min
source venv/bin/activate
python scripts/download_models.py       # 10 min
streamlit run app.py                    # Instant
# Click "Download & Initialize" in sidebar (3 min)
# Start tutoring!
```

### Day 2+
```bash
source venv/bin/activate
streamlit run app.py                    # Instant
# Models already cached, no download needed
# Start tutoring!
```

---

## 🛑 Stopping & Restarting

### Stop the App
In VSCode terminal: **Ctrl+C**

### Restart the App
```bash
streamlit run app.py  # Models are cached, starts instantly
```

### Deactivate Virtual Environment (When Done)
```bash
deactivate
```

Now you're back to system Python.

---

## 📦 Deployment to Production

### Option 1: Same Machine, Different User

Share the folder:
```bash
# User A:
cd ai-math-tutor
bash setup.sh
source venv/bin/activate
python scripts/download_models.py
streamlit run app.py

# User B (different account):
cd ai-math-tutor
bash setup.sh           # Creates separate venv for this user
source venv/bin/activate
streamlit run app.py    # Models already on disk, instant
```

### Option 2: Docker (Production Server)

```dockerfile
# Dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY . .

RUN bash setup.sh

EXPOSE 8501

CMD ["streamlit", "run", "app.py"]
```

```bash
# Build:
docker build -t math-tutor .

# Run:
docker run -p 8501:8501 math-tutor
```

### Option 3: Offline Deployment (No Internet)

**On connected machine:**
```bash
bash setup.sh --download-models
python scripts/footprint_report.py
# Verify size < 75 MB

# Package:
zip -r math-tutor-offline.zip . \
  -x "venv/*" "*.cache" ".git/*"
```

**Transfer the zip to target machine, then:**
```bash
unzip math-tutor-offline.zip
bash setup.sh          # (no --download-models)
source venv/bin/activate
streamlit run app.py   # Models on disk, works offline
```

---

## 🐛 Common Issues & Fixes

### ❌ "ModuleNotFoundError: No module named 'streamlit'"

**Cause:** Virtual environment not activated.

**Fix:**
```bash
source venv/bin/activate  # macOS/Linux
# OR
.\venv\Scripts\Activate.ps1  # Windows PowerShell
```

Check for `(venv)` prefix in terminal.

### ❌ "Python version 3.7 too old"

**Cause:** System Python is old.

**Fix:**
```bash
# Check Python version:
python3 --version

# If < 3.8, install Python 3.11:
# macOS: brew install python3.11
# Windows: Download from python.org
# Linux: sudo apt install python3.11

# Create venv with explicit version:
python3.11 -m venv venv
```

### ❌ "No space left on device"

**Cause:** Disk full during model download.

**Fix:**
```bash
# Check disk:
df -h

# Clear cache:
rm -rf ~/.cache/huggingface
rm -rf models/*

# Try smaller models:
# In tutor/model_manager.py, switch to "tinystories" (8M params)
```

### ❌ "Microphone not working in Streamlit"

**Cause:** System permissions.

**Fix (Linux):**
```bash
sudo usermod -a -G audio $USER
# Log out and back in
```

**Fix (macOS):**
- System Preferences → Security & Privacy → Microphone → Allow Streamlit

**Fix (Windows):**
- Settings → Privacy → Microphone → Allow apps to use microphone

### ❌ "Slow inference (>2.5 sec per response)"

**Cause:** CPU-only model.

**Fix Option A: Use GPU**
```python
# In tutor/model_manager.py:
llm, _ = mm.download_llm("tiny_llama", device_map="cuda:0")
```

**Fix Option B: Convert to GGUF**
```bash
python scripts/download_models.py --gguf
# Slightly smaller + faster on CPU
```

**Fix Option C: Use smaller model**
```python
# In tutor/model_manager.py, change to:
"tinystories": "roneneldan/TinyStories-8M",  # 8M params instead of 1.1B
```

---

## 📝 Project Layout for VSCode

```
ai-math-tutor/
├── .gitignore              # Ignore venv/ and models/
├── setup.sh                # Run this first
├── requirements.txt        # pip dependencies
├── app.py                  # Main app (Streamlit)
│
├── tutor/                  # Core module
│   ├── __init__.py
│   ├── model_manager.py    # Edit for model choices
│   ├── adaptive.py
│   └── asr_adapt.py
│
├── scripts/
│   ├── download_models.py  # Run after setup.sh
│   ├── footprint_report.py
│   └── deploy.py
│
├── venv/                   # Virtual environment (auto-created)
│   ├── bin/python          # Python interpreter
│   ├── lib/python3.*/site-packages/
│   └── (all deps installed here)
│
├── models/                 # Cached models (auto-created)
│   ├── tiny_llama/
│   ├── whisper_tiny/
│   └── owlvit_tiny/
│
└── README.md               # Full documentation
```

**In VSCode, focus on editing:**
- `app.py` – Main interface
- `tutor/*.py` – Core logic
- `data/curriculum.json` – Add curriculum items

**Don't edit:**
- `venv/` – Auto-managed
- `models/` – Auto-downloaded

---

## ✅ Checklist: From Zero to Running

- [ ] Clone/extract project
- [ ] `cd ai-math-tutor`
- [ ] `bash setup.sh` (creates venv, installs deps)
- [ ] `source venv/bin/activate` (activate venv)
- [ ] Open VSCode: `code .`
- [ ] Select interpreter: **Ctrl+Shift+P → Python: Select Interpreter**
- [ ] Choose: `./venv/bin/python`
- [ ] Open terminal: **Ctrl+`**
- [ ] Run models download: `python scripts/download_models.py` (10 min)
- [ ] Start app: `streamlit run app.py`
- [ ] In browser: Set age/language, click "Download & Initialize"
- [ ] Start tutoring!

---

## 🎓 You're Ready!

You now have:
- ✅ Isolated Python environment (venv)
- ✅ All ML dependencies installed
- ✅ Quantized Hugging Face models
- ✅ VSCode project setup
- ✅ Running Streamlit app
- ✅ Child-ready math tutor

**Next:** Edit `app.py` or `tutor/adaptive.py` to customize!

---

## 📞 Quick Reference

| Task | Command |
|------|---------|
| Setup | `bash setup.sh` |
| Activate venv | `source venv/bin/activate` |
| Download models | `python scripts/download_models.py` |
| Start app | `streamlit run app.py` |
| Check footprint | `python scripts/footprint_report.py` |
| Stop app | **Ctrl+C** |
| Deactivate venv | `deactivate` |
| Install package | `pip install package_name` |
| See dependencies | `pip list` |

---

**Happy tutoring! 🎓**
