# Virtual Environment: Purpose & Creation

Purpose:
- Isolate project dependencies so global Python isn't affected.

Create (Windows):

```
python -m venv .venv
```

Quick check example (run inside the venv):

```
# test_env.py
import sys
print('Python executable:', sys.executable)
```

This shows the venv's Python path, confirming isolation.
