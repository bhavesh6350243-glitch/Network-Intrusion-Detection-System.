#!/usr/bin/env python3
"""
Installation script for the Network Intrusion Detection System
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("[ERROR] Python 3.7 or higher is required")
        sys.exit(1)
    print(f"[INFO] Python version: {sys.version}")

def install_dependencies():
    """Install required Python packages"""
    print("[INFO] Installing dependencies...")
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("[SUCCESS] Dependencies installed successfully")
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] Failed to install dependencies: {e}")
        sys.exit(1)

def create_directories():
    """Create necessary directories"""
    print("[INFO] Creating directories...")
    
    directories = [
        "logs",
        "data",
        "src/dashboard/templates",
        "src/dashboard/static",
        "tests"
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"[INFO] Created directory: {directory}")

def check_permissions():
    """Check if user has necessary permissions for packet capture"""
    print("[INFO] Checking permissions...")
    
    # On Windows, check if running as administrator
    if os.name == 'nt':
        try:
            import ctypes
            is_admin = ctypes.windll.shell32.IsUserAnAdmin()
            if not is_admin:
                print("[WARNING] Running without administrator privileges")
                print("[WARNING] Some features may not work properly")
                print("[INFO] Consider running as administrator for full functionality")
        except ImportError:
            print("[WARNING] Could not check administrator privileges")
    
    # On Unix-like systems, check if user is in the right groups
    else:
        try:
            import grp
            groups = [g.gr_name for g in grp.getgrall() if os.getlogin() in g.gr_mem]
            if 'wireshark' in groups or 'pcap' in groups:
                print("[INFO] User has packet capture permissions")
            else:
                print("[WARNING] User may not have packet capture permissions")
                print("[INFO] Consider adding user to wireshark group: sudo usermod -a -G wireshark $USER")
        except ImportError:
            print("[WARNING] Could not check group permissions")

def create_sample_config():
    """Create sample configuration if it doesn't exist"""
    config_file = "config.yaml"
    if not os.path.exists(config_file):
        print("[INFO] Creating sample configuration...")
        
        # Copy the existing config.yaml
        if os.path.exists("config.yaml"):
            print("[INFO] Configuration file already exists")
        else:
            print("[WARNING] Configuration file not found")
            print("[INFO] Please create config.yaml with appropriate settings")

def run_tests():
    """Run basic tests to verify installation"""
    print("[INFO] Running installation tests...")
    
    try:
        # Test imports
        import yaml
        print("[SUCCESS] PyYAML import test passed")
        
        import flask
        print("[SUCCESS] Flask import test passed")
        
        # Test configuration loading
        from src.utils.config import load_config
        config = load_config()
        print("[SUCCESS] Configuration loading test passed")
        
        print("[SUCCESS] All tests passed")
        
    except ImportError as e:
        print(f"[ERROR] Import test failed: {e}")
        return False
    except Exception as e:
        print(f"[ERROR] Test failed: {e}")
        return False
    
    return True

def show_next_steps():
    """Show next steps for using the NIDS"""
    print("\n" + "=" * 60)
    print("INSTALLATION COMPLETED SUCCESSFULLY")
    print("=" * 60)
    print()
    print("Next steps:")
    print("1. Configure the system:")
    print("   - Edit config.yaml with your network settings")
    print("   - Set up email/webhook notifications if desired")
    print()
    print("2. Start the NIDS:")
    print("   - Basic mode: python main.py")
    print("   - With dashboard: python main.py --dashboard")
    print("   - Demo mode: python main.py --mode demo")
    print()
    print("3. Access the dashboard:")
    print("   - Open http://localhost:5000 in your browser")
    print()
    print("4. Test the system:")
    print("   - Run: python test_nids.py demo")
    print()
    print("5. Monitor logs:")
    print("   - Check logs/nids.log for system activity")
    print()
    print("Documentation:")
    print("   - README.md contains detailed usage instructions")
    print("   - config.yaml contains all configuration options")
    print()
    print("Security Notes:")
    print("   - Run with appropriate permissions for packet capture")
    print("   - Regularly update signature database")
    print("   - Monitor system resources")
    print("   - Implement proper access controls")
    print()

def main():
    """Main installation function"""
    print("=" * 60)
    print("NETWORK INTRUSION DETECTION SYSTEM - INSTALLER")
    print("=" * 60)
    print()
    
    # Check Python version
    check_python_version()
    
    # Create directories
    create_directories()
    
    # Install dependencies
    install_dependencies()
    
    # Check permissions
    check_permissions()
    
    # Create sample config
    create_sample_config()
    
    # Run tests
    if run_tests():
        show_next_steps()
    else:
        print("[ERROR] Installation tests failed")
        print("[ERROR] Please check the error messages above")
        sys.exit(1)

if __name__ == "__main__":
    main() 