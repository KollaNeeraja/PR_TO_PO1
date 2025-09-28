#!/usr/bin/env python3
"""
Multi-Application Launcher for AI-Powered Procurement Automation System
Launches both the index page and main dashboard
"""

import subprocess
import sys
import time
import webbrowser
import os
from pathlib import Path
import threading
import signal

class ProcurementSystemLauncher:
    def __init__(self):
        self.processes = []
        self.base_path = Path(__file__).parent
        
    def check_requirements(self):
        """Check if required packages are installed"""
        required_packages = ['streamlit', 'pandas', 'plotly', 'numpy', 'requests']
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
            print("   pip install -r requirements_frontend.txt")
            return False
        
        print("✅ All required packages are installed!")
        return True
    
    def start_index_page(self):
        """Start the index/landing page"""
        print("🌐 Starting Index Page on port 8500...")
        try:
            process = subprocess.Popen([
                sys.executable, "-m", "streamlit", "run",
                str(self.base_path / "index_app.py"),
                "--server.port=8500",
                "--server.address=localhost",
                "--browser.gatherUsageStats=false",
                "--server.headless=true"
            ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            
            self.processes.append(('Index Page', process))
            return process
        except Exception as e:
            print(f"❌ Error starting index page: {e}")
            return None
    
    def start_main_dashboard(self):
        """Start the main dashboard"""
        print("📊 Starting Main Dashboard on port 8501...")
        try:
            process = subprocess.Popen([
                sys.executable, "-m", "streamlit", "run",
                str(self.base_path / "frontend_app.py"),
                "--server.port=8501",
                "--server.address=localhost",
                "--browser.gatherUsageStats=false",
                "--server.headless=true"
            ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            
            self.processes.append(('Main Dashboard', process))
            return process
        except Exception as e:
            print(f"❌ Error starting main dashboard: {e}")
            return None
    
    def wait_for_startup(self, port, timeout=30):
        """Wait for a service to start on given port"""
        import socket
        
        start_time = time.time()
        while time.time() - start_time < timeout:
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(1)
                result = sock.connect_ex(('localhost', port))
                sock.close()
                
                if result == 0:
                    return True
                    
            except Exception:
                pass
            
            time.sleep(1)
        
        return False
    
    def open_browsers(self):
        """Open browsers for both applications"""
        print("🌐 Opening web browsers...")
        
        # Wait a bit for services to fully start
        time.sleep(3)
        
        try:
            # Open index page first
            webbrowser.open('http://localhost:8500')
            print("✅ Index page opened: http://localhost:8500")
            
            # Wait a moment then open main dashboard
            time.sleep(2)
            webbrowser.open('http://localhost:8501')
            print("✅ Main dashboard opened: http://localhost:8501")
            
        except Exception as e:
            print(f"⚠️ Could not open browsers automatically: {e}")
            print("📱 Please manually open:")
            print("   Index Page: http://localhost:8500")
            print("   Main Dashboard: http://localhost:8501")
    
    def monitor_processes(self):
        """Monitor running processes"""
        while True:
            try:
                for name, process in self.processes:
                    if process.poll() is not None:
                        print(f"⚠️ {name} has stopped unexpectedly")
                
                time.sleep(5)
                
            except KeyboardInterrupt:
                break
    
    def signal_handler(self, signum, frame):
        """Handle shutdown signals"""
        print(f"\n📡 Received signal {signum}, shutting down...")
        self.shutdown()
        sys.exit(0)
    
    def shutdown(self):
        """Shutdown all processes"""
        print("\n🛑 Shutting down all services...")
        
        for name, process in self.processes:
            if process.poll() is None:
                print(f"   Stopping {name}...")
                process.terminate()
                
                # Wait for graceful shutdown
                try:
                    process.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    process.kill()
                    print(f"   Force killed {name}")
        
        print("✅ All services stopped")
    
    def launch(self):
        """Launch the complete system"""
        print("=" * 70)
        print("🚀 AI-Powered Procurement Automation System Launcher")
        print("=" * 70)
        
        # Check requirements
        if not self.check_requirements():
            return False
        
        # Set up signal handlers
        signal.signal(signal.SIGINT, self.signal_handler)
        signal.signal(signal.SIGTERM, self.signal_handler)
        
        print("\n🔄 Starting services...")
        
        # Start index page
        index_process = self.start_index_page()
        if not index_process:
            return False
        
        # Wait for index page to start
        print("   Waiting for index page...")
        if not self.wait_for_startup(8500):
            print("❌ Index page failed to start")
            return False
        print("   ✅ Index page is ready")
        
        # Start main dashboard
        dashboard_process = self.start_main_dashboard()
        if not dashboard_process:
            return False
        
        # Wait for main dashboard to start
        print("   Waiting for main dashboard...")
        if not self.wait_for_startup(8501):
            print("❌ Main dashboard failed to start")
            return False
        print("   ✅ Main dashboard is ready")
        
        # Open browsers
        browser_thread = threading.Thread(target=self.open_browsers)
        browser_thread.daemon = True
        browser_thread.start()
        
        print("\n" + "=" * 70)
        print("✅ SYSTEM READY!")
        print("=" * 70)
        print("🌐 Index Page:      http://localhost:8500")
        print("📊 Main Dashboard:  http://localhost:8501")
        print("🛑 Press Ctrl+C to stop all services")
        print("=" * 70)
        
        try:
            # Monitor processes
            self.monitor_processes()
        except KeyboardInterrupt:
            print("\n👋 Shutdown initiated by user")
        finally:
            self.shutdown()
        
        return True

def main():
    """Main function"""
    launcher = ProcurementSystemLauncher()
    
    try:
        success = launcher.launch()
        if not success:
            sys.exit(1)
    except Exception as e:
        print(f"❌ Launcher failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
