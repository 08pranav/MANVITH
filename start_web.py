#!/usr/bin/env python3
"""
Simple launcher for the Personal Finance Dashboard Web Application
"""

import os
import sys
import subprocess
import webbrowser
import time
from threading import Timer

def open_browser():
    """Open browser after a short delay"""
    time.sleep(3)
    try:
        webbrowser.open('http://localhost:5001')
        print("🌐 Opening browser at: http://localhost:5001")
    except Exception as e:
        print(f"Note: Could not auto-open browser: {e}")
        print("Please manually open: http://localhost:5001")

def main():
    """Main launcher function"""
    print("🚀 Personal Finance Dashboard - Flask Web App")
    print("=" * 50)
    
    # Get the directory of this script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    web_app_dir = os.path.join(script_dir, "web_app")
    app_file = os.path.join(web_app_dir, "app.py")
    
    # Check if we're in the right directory
    if not os.path.exists(app_file):
        print("❌ Error: app.py not found in web_app directory")
        print(f"Expected location: {app_file}")
        sys.exit(1)
    
    print("✅ Found Flask application")
    print("🌐 Starting web server on http://localhost:5001")
    print("📊 Dashboard will open automatically")
    print("⏹️  Press Ctrl+C to stop the server")
    print()
    
    # Schedule browser opening
    Timer(3.0, open_browser).start()
    
    # Get the virtual environment python path
    venv_python = "/Users/pranavkoradiya/Desktop/Manvith_fpti/.venv/bin/python"
    
    try:
        # Run Flask app
        subprocess.run([venv_python, app_file])
    except KeyboardInterrupt:
        print("\n\n🛑 Server stopped by user")
        print("Thank you for using Personal Finance Dashboard!")
    except Exception as e:
        print(f"\n❌ Error running application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()