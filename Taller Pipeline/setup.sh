#!/bin/bash
# CI/CD Pipeline Simulator - Quick Start Script

clear

echo ""
echo "============================================================"
echo "CI/CD Pipeline Simulator - Setup & Run"
echo "============================================================"
echo ""

# Check Python version
python_version=$(python3 --version 2>&1 || python --version 2>&1)
echo "[1/4] Python: $python_version"

# Check if pip is available
if ! python3 -m pip --version &> /dev/null && ! python -m pip --version &> /dev/null; then
    echo "ERROR: pip not found. Please install Python with pip."
    exit 1
fi

echo "[2/4] Installing dependencies..."
echo ""

# Install requirements
if ! python3 -m pip install --upgrade pip > /dev/null 2>&1; then
    python -m pip install --upgrade pip > /dev/null 2>&1
fi

if ! python3 -m pip install -r requirements.txt > /dev/null 2>&1; then
    python -m pip install -r requirements.txt > /dev/null 2>&1
fi

if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi

echo "[3/4] Running verification..."
echo ""

# Run verification
if ! python3 verify.py; then
    python verify.py
fi

if [ $? -ne 0 ]; then
    echo ""
    echo "ERROR: Verification failed"
    exit 1
fi

echo ""
echo "[4/4] Running test simulation..."
python3 test.py || python test.py

echo ""
echo "============================================================"
echo "SUCCESS: All checks passed! Ready to run the application!"
echo "============================================================"
echo ""
echo "Start the web interface with:"
echo ""
echo "  python3 -m streamlit run main.py"
echo ""
echo "The app will open at: http://localhost:8501"
echo ""
echo "For troubleshooting: See TROUBLESHOOTING.md"
echo "============================================================"
echo ""

