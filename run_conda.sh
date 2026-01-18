#!/bin/bash
# Start script for North Pacific Stratification Flask App using Conda

echo "Starting North Pacific Stratification Analysis Application..."
echo "=============================================================="
echo ""

# Check if conda is available
if ! command -v conda &> /dev/null; then
    echo "Error: conda is not installed or not in PATH"
    echo "Please install Anaconda or Miniconda first:"
    echo "  https://docs.conda.io/en/latest/miniconda.html"
    exit 1
fi

# Check if environment exists
if ! conda env list | grep -q "^oceanography-app "; then
    echo "Creating conda environment 'oceanography-app' with Python 3.9..."
    conda env create -f environment.yml
    if [ $? -ne 0 ]; then
        echo "Error creating conda environment"
        exit 1
    fi
    echo "Environment created successfully!"
else
    echo "Conda environment 'oceanography-app' already exists"
fi

# Activate conda environment
echo "Activating conda environment..."
source $(conda info --base)/etc/profile.d/conda.sh
conda activate oceanography-app

if [ $? -ne 0 ]; then
    echo "Error activating conda environment"
    exit 1
fi

# Run the application
echo ""
echo "Starting Flask application..."
echo "Access the app at: http://localhost:5000"
echo "Press Ctrl+C to stop the server"
echo ""

python app.py
