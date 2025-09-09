# AI Proofreading Tool with MCP Server

A comprehensive proofreading tool that uses a Model Context Protocol (MCP) server to provide grammar, spelling, and style corrections. The tool includes both a command-line MCP server and a beautiful Streamlit web interface.

## Features

### 🔧 Grammar & Style Corrections
- **A/An Articles**: Corrects usage based on vowel/consonant sounds
- **Its/It's**: Distinguishes between possessive and contraction
- **There/Their/They're**: Context-aware corrections
- **You're/Your**: Handles possessive vs contraction
- **Double Spaces**: Normalizes whitespace
- **Apostrophes**: Fixes common contraction mistakes
- **Common Mistakes**: Corrects frequent spelling errors

### 🎨 User Interface
- **Streamlit Web UI**: Interactive web interface with real-time corrections
- **Change Highlighting**: Visual highlighting of corrections made
- **Detailed Analysis**: Step-by-step breakdown of changes
- **Statistics**: Word count and change metrics
- **Rule Selection**: Choose which rules to apply

### 🚀 MCP Server
- **Tool-based Architecture**: Modular proofreading tools
- **JSON-RPC Protocol**: Standard MCP communication
- **Async Support**: High-performance async operations
- **Error Handling**: Robust error management

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup

1. **Clone or download the project files**
   ```bash
   cd ai-proofreading
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify installation**
   ```bash
   python -c "import streamlit, mcp; print('Dependencies installed successfully!')"
   ```

## Usage

### 🌐 Streamlit Web Interface (Recommended)

1. **Start the web interface**
   ```bash
   streamlit run streamlit_app.py
   ```

2. **Open your browser**
   - Navigate to `http://localhost:8501`
   - Enter your text in the left text area
   - View corrected text with highlighting in the right area
   - Use sidebar options to customize behavior

### 🔧 MCP Server (Command Line)

1. **Start the MCP server**
   ```bash
   python mcp_server.py
   ```

2. **Test with the client**
   ```bash
   python mcp_client.py
   ```

### 📝 Direct Python Usage

```python
from rules import apply_all_rules

# Correct text using all rules
text = "Its a beautiful day and there going to the park."
corrected = apply_all_rules(text)
print(corrected)  # "It's a beautiful day and they're going to the park."
```

## File Structure

```
ai-proofreading/
├── rules.py              # Core proofreading rules and functions
├── mcp_server.py         # MCP server implementation
├── streamlit_app.py      # Streamlit web interface
├── mcp_client.py         # Test client for MCP server
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## API Reference

### MCP Server Tools

#### `proofread_text`
Applies all proofreading rules to the input text.

**Parameters:**
- `text` (string): Text to proofread

**Returns:**
- Corrected text with all rules applied

#### `correct_a_an`
Corrects a/an article usage.

**Parameters:**
- `text` (string): Text to correct

**Returns:**
- Text with corrected a/an usage

#### `correct_its_it_is`
Corrects its/it's usage.

**Parameters:**
- `text` (string): Text to correct

**Returns:**
- Text with corrected its/it's usage

#### `correct_there_their_theyre`
Corrects there/their/they're usage.

**Parameters:**
- `text` (string): Text to correct

**Returns:**
- Text with corrected there/their/they're usage

#### `correct_youre_your`
Corrects you're/your usage.

**Parameters:**
- `text` (string): Text to correct

**Returns:**
- Text with corrected you're/your usage

#### `correct_double_spaces`
Normalizes whitespace.

**Parameters:**
- `text` (string): Text to normalize

**Returns:**
- Text with normalized whitespace

#### `correct_apostrophes`
Corrects apostrophe usage in contractions.

**Parameters:**
- `text` (string): Text to correct

**Returns:**
- Text with corrected apostrophes

#### `correct_common_mistakes`
Corrects common spelling and grammar mistakes.

**Parameters:**
- `text` (string): Text to correct

**Returns:**
- Text with corrected common mistakes

#### `get_changes`
Analyzes changes made during proofreading.

**Parameters:**
- `original_text` (string): Original text
- `corrected_text` (string): Corrected text

**Returns:**
- Information about changes made

## Examples

### Example 1: Basic Proofreading
```python
from rules import apply_all_rules

text = "Its a beautiful day and there going to the park. You're going to have a great time!"
corrected = apply_all_rules(text)
print(corrected)
# Output: "It's a beautiful day and they're going to the park. You're going to have a great time!"
```

### Example 2: Specific Rule Application
```python
from rules import correct_a_an, correct_its_it_is

text = "Its a university and an hour away."
text = correct_its_it_is(text)  # "It's a university and an hour away."
text = correct_a_an(text)       # "It's a university and an hour away."
print(text)
```

### Example 3: MCP Server Request
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "proofread_text",
    "arguments": {
      "text": "Its a beautiful day and there going to the park."
    }
  }
}
```

## Configuration

### Streamlit Configuration
The Streamlit interface can be configured through the sidebar:
- **Rule Selection**: Choose which rules to apply
- **Display Options**: Control highlighting and detailed changes
- **Statistics**: View word counts and change metrics

### MCP Server Configuration
The MCP server runs on stdio by default. For production use, consider:
- Adding authentication
- Implementing rate limiting
- Adding logging
- Using a different transport layer

## Troubleshooting

### Common Issues

1. **Import Errors**
   - Ensure all dependencies are installed: `pip install -r requirements.txt`
   - Check Python version (3.8+ required)

2. **Streamlit Not Starting**
   - Check if port 8501 is available
   - Try: `streamlit run streamlit_app.py --server.port 8502`

3. **MCP Server Issues**
   - Ensure the server is running before testing
   - Check for syntax errors in the code

4. **Performance Issues**
   - For large texts, consider processing in chunks
   - Monitor memory usage with very long documents

### Debug Mode

Enable debug logging:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Add your improvements
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For issues and questions:
1. Check the troubleshooting section
2. Review the examples
3. Create an issue with detailed information

## Changelog

### Version 1.0.0
- Initial release
- MCP server implementation
- Streamlit web interface
- Core proofreading rules
- Change highlighting
- Detailed analysis features

---

**Happy Proofreading! 📝✨**
