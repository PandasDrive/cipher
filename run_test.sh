#!/bin/bash
# Quick test script for Linux/Mac

echo "Installing Python dependencies..."
pip install -r requirements.txt

echo ""
echo "Running Python test suite..."
python3 test_omega.py

