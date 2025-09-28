#!/usr/bin/env python3
"""
Launch script for AI-Powered Procurement Automation Frontend
Run this script to start the Streamlit web interface
"""

import subprocess
import sys
import os
from pathlib import Path

def check_requirements():
    """Check if required packages are installed"""
    required_packages = [
        'streamlit',
        'pandas', 
        'plotly',
        'numpy'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("❌ Missing required packages:")
        for package in missing_packages:
            print(f"   - {package}")
        print("\n💡 Install missing packages with:")
        print(f"   pip install -r requirements_frontend.txt")
        return False
    
    print("✅ All required packages are installed!")
    return True

def launch_app():
    """Launch the Streamlit application"""
    app_path = Path(__file__).parent / "frontend_app.py"
    
    if not app_path.exists():
        print(f"❌ Frontend app not found at: {app_path}")
        return False
    
    print("🚀 Launching AI-Powered Procurement Automation Dashboard...")
    print("📱 The web interface will open in your default browser")
    print("🛑 Press Ctrl+C to stop the server")
    print("-" * 60)
    
    try:
        # Launch streamlit
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", 
            str(app_path),
            "--server.port=8501",
            "--server.address=localhost",
            "--browser.gatherUsageStats=false"
        ])
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except Exception as e:
        print(f"❌ Error launching application: {e}")
        return False
    
    return True

def main():
    """Main launcher function"""
    print("=" * 60)
    print("🚀 AI-Powered Procurement Automation System")
    print("📊 Web Dashboard Launcher")
    print("=" * 60)
    
    # Check requirements
    if not check_requirements():
        sys.exit(1)
    
    # Launch app
    if not launch_app():
        sys.exit(1)

if __name__ == "__main__":
    main()
