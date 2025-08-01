# Deployment Troubleshooting Guide

## Current Issue
The application is failing to start because the Python interpreter path in `passenger_wsgi.py` is incorrect.

## Steps to Fix

### 1. Test Python Path
Run the test script to find the correct Python interpreter:
```bash
python3 test_python_path.py
```

### 2. Update passenger_wsgi.py
Based on the test results, update the `INTERP` variable in `passenger_wsgi.py` with the correct path.

### 3. Alternative Solutions

#### Option A: Use the alternative passenger_wsgi.py
If the main one doesn't work, try using `passenger_wsgi_alternative.py`:
```bash
cp passenger_wsgi_alternative.py passenger_wsgi.py
```

#### Option B: Manual Python Path Detection
Add this to the top of `passenger_wsgi.py`:
```python
import os
import sys

# Try to find Python interpreter
def find_python():
    paths = [
        "/opt/alt/python39/bin/python",
        "/opt/alt/python39/bin/python3",
        "/usr/bin/python3",
        "/usr/bin/python",
        "/opt/python39/bin/python",
        "/opt/python39/bin/python3"
    ]
    for path in paths:
        if os.path.exists(path):
            return path
    return None

INTERP = find_python()
if INTERP and sys.executable != INTERP:
    os.execl(INTERP, INTERP, *sys.argv)
```

### 4. Check File Permissions
Make sure all files have correct permissions:
```bash
chmod 644 *.py
chmod 755 passenger_wsgi.py
```

### 5. Check Dependencies
Ensure all required packages are installed:
```bash
pip install -r requirements.txt
```

### 6. Test Locally
Test the application locally before deploying:
```bash
python app.py
```

### 7. Check Logs
Monitor the error logs for additional information:
- Check `/home/sucu/myapp/stderr.log`
- Check cPanel error logs
- Check Apache/Nginx error logs

## Common Issues and Solutions

### Issue: "No such file or directory"
**Solution**: The Python interpreter path is incorrect. Use the test script to find the correct path.

### Issue: Import errors
**Solution**: Make sure all dependencies are installed in the correct Python environment.

### Issue: Permission denied
**Solution**: Check file permissions and make sure the web server can read the files.

### Issue: Database connection errors
**Solution**: Check database configuration and make sure the database file is accessible.

## Contact Information
If issues persist, contact your hosting provider with:
1. The error logs
2. The output of `test_python_path.py`
3. Your current `passenger_wsgi.py` configuration 