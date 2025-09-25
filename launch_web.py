#!/usr/bin/env python3
"""
Launch script for Personal Finance Dashboard Web Application
"""

import os
import sys
import subprocess
import webbrowser
import time
from threading import Timer

def install_requirements():
    """Install required packages"""
    print("Installing required packages...")
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ])
        print("✅ All requirements installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing requirements: {e}")
        return False

def check_data_setup():
    """Check if sample data exists, if not run setup"""
    data_dir = "data"
    if not os.path.exists(data_dir) or not os.listdir(data_dir):
        print("Setting up sample data...")
        try:
            subprocess.check_call([sys.executable, "setup.py"])
            print("✅ Sample data setup completed!")
        except subprocess.CalledProcessError as e:
            print(f"❌ Error setting up data: {e}")
            return False
    return True

def open_browser():
    """Open browser after a short delay"""
    time.sleep(2)
    webbrowser.open('http://localhost:5000')

def main():
    """Main launcher function"""
    print("🚀 Personal Finance Dashboard Web Launcher")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not os.path.exists("web_app/app.py"):
        print("❌ Please run this script from the personal_finance_dashboard directory")
        sys.exit(1)
    
    # Install requirements
    if not install_requirements():
        sys.exit(1)
    
    # Setup data if needed
    if not check_data_setup():
        sys.exit(1)
    
    print("\n🌐 Starting Flask web application...")
    print("📊 Dashboard will be available at: http://localhost:5000")
    print("⏹️  Press Ctrl+C to stop the server")
    
    # Schedule browser opening
    Timer(3.0, open_browser).start()
    
    try:
        # Change to web_app directory and run Flask app
        os.chdir("web_app")
        subprocess.run([sys.executable, "app.py"])
    except KeyboardInterrupt:
        print("\n\n🛑 Server stopped by user")
    except Exception as e:
        print(f"\n❌ Error running application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()