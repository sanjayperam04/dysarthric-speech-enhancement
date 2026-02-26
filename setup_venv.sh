#!/bin/bash
# Setup virtual environment for HINT Dysarthric Speech Enhancement

echo "=========================================="
echo "Creating Virtual Environment"
echo "=========================================="
echo ""

# Create virtual environment
python3 -m venv hint_venv

echo "✓ Virtual environment 'hint_venv' created"
echo ""

# Activate virtual environment
source hint_venv/bin/activate

echo "✓ Virtual environment activated"
echo ""

echo "=========================================="
echo "Installing Dependencies"
echo "=========================================="
echo ""

# Upgrade pip
pip install --upgrade pip

# Install requirements
pip install -r requirements.txt

echo ""
echo "=========================================="
echo "Setup Complete!"
echo "=========================================="
echo ""
echo "Virtual environment: hint_venv"
echo ""
echo "To activate in future sessions, run:"
echo "  source hint_venv/bin/activate"
echo ""
echo "To deactivate, run:"
echo "  deactivate"
echo ""
echo "✅ Ready to proceed!"
