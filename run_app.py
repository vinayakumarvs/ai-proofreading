#!/usr/bin/env python3
"""
Startup script for the AI Proofreading Tool.
Provides easy options to run the Streamlit app or MCP server.
"""

import sys
import subprocess
import argparse
import os

def run_streamlit():
    """Run the Streamlit web interface."""
    print("🚀 Starting AI Proofreading Tool (Streamlit)...")
    print("📝 Open your browser to http://localhost:8501")
    print("⏹️  Press Ctrl+C to stop")
    print("-" * 50)
    
    try:
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "streamlit_app.py",
            "--server.port", "8501",
            "--server.headless", "true"
        ])
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
    except Exception as e:
        print(f"❌ Error starting Streamlit: {e}")

def run_mcp_server():
    """Run the MCP server."""
    print("🔧 Starting MCP Server...")
    print("📡 Server running on stdio")
    print("⏹️  Press Ctrl+C to stop")
    print("-" * 50)
    
    try:
        subprocess.run([sys.executable, "mcp_server.py"])
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
    except Exception as e:
        print(f"❌ Error starting MCP server: {e}")

def test_system():
    """Test the system components."""
    print("🧪 Testing system components...")
    
    # Test imports
    try:
        import streamlit
        print("✅ Streamlit: OK")
    except ImportError:
        print("❌ Streamlit: Not installed")
    
    try:
        import mcp
        print("✅ MCP: OK")
    except ImportError:
        print("❌ MCP: Not installed")
    
    # Test rules
    try:
        from rules import apply_all_rules
        test_text = "Its a test."
        result = apply_all_rules(test_text)
        print(f"✅ Rules: OK (test: '{test_text}' -> '{result}')")
    except Exception as e:
        print(f"❌ Rules: Error - {e}")
    
    print("-" * 50)
    print("🎉 System test complete!")

def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description="AI Proofreading Tool")
    parser.add_argument(
        "mode",
        choices=["web", "server", "test"],
        help="Mode to run: 'web' for Streamlit UI, 'server' for MCP server, 'test' for system test"
    )
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("📝 AI Proofreading Tool")
    print("=" * 60)
    
    if args.mode == "web":
        run_streamlit()
    elif args.mode == "server":
        run_mcp_server()
    elif args.mode == "test":
        test_system()

if __name__ == "__main__":
    main()
