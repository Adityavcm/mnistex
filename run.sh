#!/bin/bash
# Ensure we are using the virtual environment's python and pip directly
# This avoids issues where 'source activate' might not set the PATH correctly in some shells

VENV_PYTHON="./lenet-env/bin/python3"
VENV_PIP="./lenet-env/bin/pip"

# Check if venv exists
if [ ! -f "$VENV_PYTHON" ]; then
    echo "Error: Virtual environment not found at ./lenet-env"
    echo "Please create it first: python3 -m venv lenet-env"
    exit 1
fi

# Install dependencies using the venv's pip
echo "Installing dependencies..."
"$VENV_PIP" install -r requirements.txt

# Run the app using the venv's python
echo "Starting Flask app..."
"$VENV_PYTHON" app.py
