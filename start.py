#!/usr/bin/env python3
"""
Startup script for NewsSense - AI News Intelligence Agent
"""
import sys
import subprocess
import os
from pathlib import Path

def check_requirements():
    """Check if requirements are installed"""
    try:
        import streamlit
        return True
    except ImportError:
        return False

def main():
    print("🧠 Starting NewsSense - AI News Intelligence Agent...")
    print("="*60)
    
    # Check if we're in the right directory
    if not Path("app.py").exists():
        print("❌ app.py not found. Please run this script from the project directory.")
        return
    
    # Check if requirements are installed
    if not check_requirements():
        print("📦 Installing requirements...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        except subprocess.CalledProcessError:
            print("❌ Failed to install requirements. Please run manually:")
            print("   pip install -r requirements.txt")
            return
    
    # Create data directory if it doesn't exist
    data_dir = Path("data/vector_db")
    data_dir.mkdir(parents=True, exist_ok=True)
    
    print("🚀 Launching NewsSense...")
    print("📱 The app will open in your default browser")
    print("🌐 URL: http://localhost:8501")
    print("⏹️  Press Ctrl+C to stop the application")
    print("="*60)
    
    try:
        # Run streamlit
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"])
    except KeyboardInterrupt:
        print("\n👋 NewsSense stopped. Goodbye!")
    except Exception as e:
        print(f"❌ Error starting application: {e}")

if __name__ == "__main__":
    main()
