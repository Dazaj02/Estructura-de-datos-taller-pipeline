# Troubleshooting Guide - CI/CD Pipeline Simulator

## Common Issues and Solutions

### 1. ❌ ModuleNotFoundError: No module named 'streamlit'

**Error Message:**
```
ModuleNotFoundError: No module named 'streamlit'
```

**Cause:** Streamlit and other dependencies are not installed.

**Solution:**
```bash
# Install all dependencies
pip install -r requirements.txt

# Or install individually
pip install streamlit>=1.28.0
pip install pandas>=2.0.0
pip install python-dateutil>=2.8.2
```

---

### 2. ❌ ModuleNotFoundError: No module named 'data_structures'

**Error Message:**
```
ModuleNotFoundError: No module named 'data_structures'
```

**Cause:** Running Python from wrong directory.

**Solution:**
```bash
# Make sure you're in the project root directory
cd "path/to/Taller Pipeline"

# Then run the app
python -m streamlit run main.py
```

---

### 3. ❌ Port 8501 already in use

**Error Message:**
```
Error: Port 8501 is already in use. Try a different port.
```

**Cause:** Another Streamlit app (or another process) is using port 8501.

**Solution:**
```bash
# Option 1: Use a different port
python -m streamlit run main.py --server.port 8502

# Option 2: Kill the process on port 8501 (Windows)
netstat -ano | findstr :8501
taskkill /PID <PID> /F

# Option 3: Kill the process (Mac/Linux)
lsof -ti:8501 | xargs kill -9
```

---

### 4. ❌ Import Error: cannot import name 'PipelineSimulator'

**Error Message:**
```
ImportError: cannot import name 'PipelineSimulator' from 'pipeline.simulator'
```

**Cause:** The `pipeline` module path is incorrect or there's a naming conflict.

**Solution:**
```bash
# Verify the project structure
ls -R

# Run the verification script
python verify.py

# If verify.py fails, check for syntax errors
python -m py_compile pipeline/simulator.py
```

---

### 5. ❌ Streamlit command not found

**Error Message:**
```
streamlit : El término 'streamlit' no se reconoce...
```

**Cause:** Streamlit is not in the system PATH or wasn't installed properly.

**Solution:**
```bash
# Use python -m instead of streamlit directly
python -m streamlit run main.py

# Or reinstall streamlit
pip install --upgrade streamlit
```

---

### 6. ❌ No module named '__main__'

**Error Message:**
```
No module named __main__
```

**Cause:** Running Python incorrectly or main.py is corrupted.

**Solution:**
```bash
# Verify the main.py file is valid
python -m py_compile main.py

# Run verification first
python verify.py

# Then run the app
python -m streamlit run main.py
```

---

### 7. ❌ Cannot connect to localhost:8501

**Error Message:**
```
Unable to connect to http://localhost:8501
```

**Cause:** Streamlit server didn't start or crashed.

**Solution:**
```bash
# Check terminal output for errors
# Look for error messages in the terminal where streamlit is running

# If you see "ERROR" messages, scroll up to see full error

# Try running with verbose output
python -m streamlit run main.py --logger.level=debug

# Verify port is accessible
netstat -an | findstr LISTENING
```

---

### 8. ❌ SyntaxError or IndentationError

**Error Message:**
```
SyntaxError: invalid syntax
  or
IndentationError: unexpected indent
```

**Cause:** Code has syntax errors.

**Solution:**
```bash
# Check for syntax errors in all files
python -m py_compile **/*.py

# Run verification
python verify.py

# Check specific file
python -m py_compile data_structures/array.py
```

---

## Complete Setup Guide

If you encounter multiple issues, follow this complete setup:

### Step 1: Verify Python Installation
```bash
python --version  # Should be 3.8 or higher
pip --version
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 4: Run Verification
```bash
python verify.py
```

### Step 5: Run the Application
```bash
python -m streamlit run main.py
```

---

## Testing Without Streamlit

If you want to test the backend without Streamlit UI:

```bash
# Run the test script
python test.py
```

This will verify all functionality without needing a web browser.

---

## Performance Issues

### Issue: Streamlit is slow or freezes

**Solution:**
```bash
# Run with reduced logger level
python -m streamlit run main.py --logger.level=warning

# Use client-side caching for better performance
# (Already implemented in main.py)

# Check system resources
# - Free up RAM
# - Close other applications
```

---

## Debugging Tips

### Enable Debug Mode
```bash
# Set debug environment variable
set PYTHONDEBUG=1  # Windows
export PYTHONDEBUG=1  # Mac/Linux

python -m streamlit run main.py
```

### Check Logs
```bash
# View Streamlit logs with timestamps
python -m streamlit run main.py --logger.level=debug 2>&1 | tee app.log
```

### Verify Modules Individually
```bash
# Test each module separately
python -c "from data_structures.array import ExecutionAgentArray; print('✓ Array OK')"
python -c "from data_structures.queue import JobQueue; print('✓ Queue OK')"
python -c "from data_structures.stack import RollbackStack; print('✓ Stack OK')"
python -c "from data_structures.linked_list import PipelineLinkedList; print('✓ Pipeline OK')"
python -c "from data_structures.log_viewer import LogViewer; print('✓ Logs OK')"
python -c "from pipeline.simulator import PipelineSimulator; print('✓ Simulator OK')"
```

---

## Still Having Issues?

1. **Check Project Structure:**
   ```bash
   python verify.py
   ```

2. **Run the Test Script:**
   ```bash
   python test.py
   ```

3. **Check Logs:**
   - Look for error messages in terminal
   - Check for specific file path issues
   - Verify all files exist in correct directories

4. **Clean Installation:**
   ```bash
   pip uninstall streamlit pandas python-dateutil -y
   pip install -r requirements.txt
   ```

5. **Use Different Python Version:**
   ```bash
   python3 -m streamlit run main.py
   ```

---

## Quick Reference Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Verify installation
python verify.py

# Test without UI
python test.py

# Run application
python -m streamlit run main.py

# Debug mode
python -m streamlit run main.py --logger.level=debug

# Alternative port
python -m streamlit run main.py --server.port 8502

# Check Python version
python --version

# Check package versions
pip show streamlit
pip show pandas
```

---

**Last Updated:** 2026-03-27

For more help, check:
- README.md
- GETTING_STARTED.md
- ARCHITECTURE.md
