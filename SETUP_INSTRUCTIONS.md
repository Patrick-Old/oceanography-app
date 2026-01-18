# Setup Instructions for Oceanography App

## Important: Python Version Requirement

This application requires **Python 3.9** because the `seawater` package depends on `distutils`, which was removed in Python 3.12.

**We recommend using conda** to manage the Python version and dependencies.

---

## Option 1: Using Conda (Recommended) ✅

### Step 1: Install Conda

If you don't have conda installed:

**For macOS (ARM64/M1/M2/M3):**
```bash
# Download Miniconda
curl -O https://repo.anaconda.com/miniconda/Miniconda3-latest-MacOSX-arm64.sh

# Install
bash Miniconda3-latest-MacOSX-arm64.sh

# Follow the prompts, then restart terminal or run:
source ~/.zshrc  # or ~/.bash_profile
```

**For macOS (Intel):**
```bash
curl -O https://repo.anaconda.com/miniconda/Miniconda3-latest-MacOSX-x86_64.sh
bash Miniconda3-latest-MacOSX-x86_64.sh
source ~/.zshrc
```

### Step 2: Run the Application

```bash
cd /Users/patrickold/Documents/Projects/oceanography-app
./run_conda.sh
```

That's it! The script handles everything automatically.

### Step 3: Access the Application

Open your browser to: **http://localhost:5000**

---

## Option 2: Manual Conda Setup

```bash
# Navigate to project
cd /Users/patrickold/Documents/Projects/oceanography-app

# Create environment
conda env create -f environment.yml

# Activate environment
conda activate oceanography-app

# Run application
python app.py
```

Access at: http://localhost:5000

---

## Option 3: Using pip with pyenv (Alternative)

If you prefer pyenv to manage Python versions:

### Install pyenv
```bash
# Install pyenv
brew install pyenv

# Add to shell config (~/.zshrc)
echo 'export PYENV_ROOT="$HOME/.pyenv"' >> ~/.zshrc
echo 'command -v pyenv >/dev/null || export PATH="$PYENV_ROOT/bin:$PATH"' >> ~/.zshrc
echo 'eval "$(pyenv init -)"' >> ~/.zshrc

# Restart terminal
```

### Install Python 3.9 and run
```bash
# Install Python 3.9
pyenv install 3.9.18
pyenv local 3.9.18

# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run application
python app.py
```

---

## Verifying Your Setup

After starting the app, test these endpoints:

```bash
# Test home page
curl http://localhost:5000/

# Test API
curl http://localhost:5000/api/stratification/subarctic

# Run tests
python test_app.py
```

All tests should pass! ✅

---

## Project Structure

```
oceanography-app/
├── environment.yml          # Conda environment specification
├── requirements.txt         # Python package requirements
├── run_conda.sh            # Conda startup script (USE THIS!)
├── run.sh                  # Old pip startup script (requires Python 3.9)
├── app.py                  # Main Flask application
├── models/
│   └── oceanographic.py    # Ocean models using seawater package
├── utils/
│   └── calculations.py     # Calculations using seawater package
├── templates/              # HTML pages
├── static/css/            # Styling
└── test_app.py            # Test suite
```

---

## Common Issues and Solutions

### Issue: `seawater` installation fails

**Cause:** Python version is 3.10+ (seawater requires ≤3.9)

**Solution:** Use conda with Python 3.9 (see Option 1 above)

### Issue: `ModuleNotFoundError: No module named 'distutils'`

**Cause:** Python 3.12+ removed distutils

**Solution:** Use conda environment with Python 3.9

### Issue: Port 5000 already in use

**Solution:**
```bash
lsof -ti:5000 | xargs kill -9
```

Or change port in `app.py` (last line):
```python
app.run(debug=True, host='0.0.0.0', port=8080)
```

### Issue: Conda environment activation fails

**Solution:**
```bash
# Initialize conda for your shell
conda init zsh  # or bash

# Restart terminal, then:
conda activate oceanography-app
```

---

## Quick Reference

### Conda Commands
```bash
# Create environment
conda env create -f environment.yml

# Activate
conda activate oceanography-app

# Deactivate
conda deactivate

# Update environment
conda env update -f environment.yml --prune

# Remove environment
conda env remove -n oceanography-app

# List environments
conda env list
```

### Running the App
```bash
# With conda script (easiest)
./run_conda.sh

# Manual
conda activate oceanography-app
python app.py

# Production
conda activate oceanography-app
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Testing
```bash
conda activate oceanography-app
python test_app.py
```

---

## What the App Does

Once running, you can:

1. **View Regional Analysis** - Compare subarctic and subtropical gyres
2. **Explore Stratification** - Interactive T/S profiles and buoyancy frequency
3. **Compare CMIP5 Models** - 21 climate models vs observations
4. **Run PWP Simulations** - Price-Weller-Pinkel mixed layer model
5. **Analyze Power Laws** - H ~ N^α relationships
6. **Learn Methodology** - Understanding the research approach

---

## Documentation

- **QUICKSTART_CONDA.md** - Detailed conda setup guide
- **README.md** - Full application documentation
- **PROJECT_SUMMARY.md** - What was built and why

---

## Need Help?

1. Make sure you're using **Python 3.9** (check with `python --version`)
2. Make sure conda environment is **activated** (check with `conda env list`)
3. Try removing and recreating the environment
4. Check that all tests pass with `python test_app.py`

---

## Recommended: Use the automated script!

```bash
cd /Users/patrickold/Documents/Projects/oceanography-app
./run_conda.sh
```

This handles everything for you! 🎉
