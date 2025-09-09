# Quick Start Guide

## 🚀 Get Started in 3 Steps

### 1. Install Dependencies
```bash
pip3 install -r requirements.txt
```

### 2. Test the System
```bash
python run_app.py test
```

### 3. Start the Web Interface
```bash
python run_app.py web
```

Then open your browser to `http://localhost:8501`

## 📝 What You Get

- **Web Interface**: Beautiful Streamlit UI with real-time proofreading
- **MCP Server**: Command-line server for integration with other tools
- **Smart Rules**: Corrects grammar, spelling, and style issues
- **Change Highlighting**: Visual feedback on corrections made

## 🎯 Example Usage

```python
from rules import apply_all_rules

text = "Its a beautiful day and there going to the park."
corrected = apply_all_rules(text)
print(corrected)  # "It's a beautiful day and they're going to the park."
```

## 🔧 Available Commands

- `python run_app.py web` - Start web interface
- `python run_app.py server` - Start MCP server
- `python run_app.py test` - Test system components
- `python demo.py` - Run demonstration

## 📚 Full Documentation

See `README.md` for complete documentation and API reference.

---

**Happy Proofreading! 📝✨**
