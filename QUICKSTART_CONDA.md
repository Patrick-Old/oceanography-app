# Quick Start Guide (Using Conda)

Get the North Pacific Stratification Analysis web application running with conda!

## Prerequisites

Install conda (Anaconda or Miniconda):
- **Miniconda** (recommended, lightweight): https://docs.conda.io/en/latest/miniconda.html
- **Anaconda** (includes many packages): https://www.anaconda.com/download

## Quick Start with Conda

### Method 1: Automatic Setup (Recommended)

```bash
# Navigate to project directory
cd /Users/patrickold/Documents/Projects/oceanography-app

# Run the conda setup script
./run_conda.sh
```

The script will automatically:
1. Check if conda is installed
2. Create a conda environment named 'oceanography-app' with Python 3.9
3. Install all dependencies (including seawater package)
4. Start the Flask server at http://localhost:5000

### Method 2: Manual Setup

```bash
# Navigate to project directory
cd /Users/patrickold/Documents/Projects/oceanography-app

# Create conda environment from environment.yml
conda env create -f environment.yml

# Activate the environment
conda activate oceanography-app

# Run the application
python app.py
```

## Using the Application

Once running, open your web browser and navigate to:
```
http://localhost:5000
```

## Managing the Conda Environment

### Activate the environment
```bash
conda activate oceanography-app
```

### Deactivate the environment
```bash
conda deactivate
```

### Update the environment
```bash
conda env update -f environment.yml --prune
```

### Remove the environment
```bash
conda env remove -n oceanography-app
```

### List all conda environments
```bash
conda env list
```

## Running Tests

```bash
# Activate environment first
conda activate oceanography-app

# Run tests
python test_app.py
```

Expected output: All 18 tests should pass ✅

## Why Conda + Python 3.9?

The `seawater` package requires Python ≤ 3.9 because it depends on `distutils`, which was removed in Python 3.12. Using conda allows us to:

- Install Python 3.9 alongside your system Python
- Avoid conflicts with other Python projects
- Ensure all dependencies are compatible
- Easily reproduce the environment

## Troubleshooting

### Problem: `conda: command not found`

**Solution:** Install conda first:
```bash
# Download Miniconda installer
wget https://repo.anaconda.com/miniconda/Miniconda3-latest-MacOSX-arm64.sh

# Run installer
bash Miniconda3-latest-MacOSX-arm64.sh

# Restart terminal or run:
source ~/.bash_profile  # or ~/.zshrc
```

### Problem: Environment creation fails

**Solution:** Remove and recreate:
```bash
conda env remove -n oceanography-app
conda env create -f environment.yml
```

### Problem: Port 5000 already in use

**Solution:**
```bash
# Kill process on port 5000
lsof -ti:5000 | xargs kill -9

# Or change port in app.py (last line):
# app.run(debug=True, host='0.0.0.0', port=8080)
```

### Problem: Import errors after activation

**Solution:**
```bash
# Ensure you're in the right environment
conda activate oceanography-app

# Verify Python version
python --version  # Should show Python 3.9.x

# Reinstall dependencies
pip install -r requirements.txt
```

## Production Deployment

For production with conda:

```bash
conda activate oceanography-app
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## Alternative: Using pip with Python 3.9

If you don't want to use conda but have Python 3.9 installed:

```bash
# Create virtual environment with Python 3.9
python3.9 -m venv venv

# Activate
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run
python app.py
```

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Explore the interactive visualizations
- Try the PWP simulator
- Compare different CMIP5 models

## Package Compatibility

This application uses:
- **Python 3.9** (compatible with seawater package)
- **seawater 3.3.4** (oceanographic calculations using EOS-80)
- **Flask 3.0.0** (web framework)
- **plotly 5.17.0** (interactive visualizations)
- **numpy, scipy, pandas, matplotlib** (scientific computing)

All versions are pinned in `requirements.txt` and `environment.yml` for reproducibility.

Enjoy exploring North Pacific ocean stratification! 🌊
