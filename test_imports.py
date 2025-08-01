#!/usr/bin/env python3
"""
Test script to verify that all imports work correctly
"""

import sys
import os
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent / "src"))

def test_imports():
    """Test all critical imports"""
    print("Testing imports...")
    
    try:
        # Test core imports
        from core.models import PacketInfo, Alert
        print("✓ Core models imported successfully")
        
        from core.nids_engine import NIDSEngine
        print("✓ NIDS Engine imported successfully")
        
        from core.packet_capture import PacketCapture
        print("✓ Packet Capture imported successfully")
        
        from core.signature_detector import SignatureDetector
        print("✓ Signature Detector imported successfully")
        
        from core.anomaly_detector import AnomalyDetector
        print("✓ Anomaly Detector imported successfully")
        
        from core.alert_manager import AlertManager
        print("✓ Alert Manager imported successfully")
        
        # Test utility imports
        from utils.config import load_config
        print("✓ Config utility imported successfully")
        
        from utils.logger import setup_logger
        print("✓ Logger utility imported successfully")
        
        # Test dashboard imports
        from dashboard.app import create_app
        print("✓ Dashboard app imported successfully")
        
        print("\n🎉 All imports successful!")
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def test_config_loading():
    """Test configuration loading"""
    print("\nTesting configuration loading...")
    
    try:
        from utils.config import load_config
        config = load_config()
        
        required_sections = ['network', 'detection', 'dashboard', 'logging', 'alerts']
        for section in required_sections:
            if section in config:
                print(f"✓ Configuration section '{section}' found")
            else:
                print(f"❌ Configuration section '{section}' missing")
                return False
        
        print("✓ Configuration loading successful!")
        return True
        
    except Exception as e:
        print(f"❌ Configuration loading failed: {e}")
        return False

def test_model_creation():
    """Test data model creation"""
    print("\nTesting data model creation...")
    
    try:
        from core.models import PacketInfo, Alert
        from datetime import datetime
        
        # Test PacketInfo creation
        packet_info = PacketInfo(
            timestamp=datetime.now(),
            src_ip="192.168.1.1",
            dst_ip="192.168.1.2",
            src_port=12345,
            dst_port=80,
            protocol="TCP",
            length=100,
            payload=b"test payload",
            flags={}
        )
        print("✓ PacketInfo created successfully")
        
        # Test Alert creation
        alert = Alert(
            timestamp=datetime.now(),
            alert_type="Test Alert",
            severity="medium",
            source_ip="192.168.1.1",
            destination_ip="192.168.1.2",
            source_port=12345,
            destination_port=80,
            protocol="TCP",
            description="Test alert description",
            signature="Test Signature"
        )
        print("✓ Alert created successfully")
        
        print("✓ Data model creation successful!")
        return True
        
    except Exception as e:
        print(f"❌ Data model creation failed: {e}")
        return False

def main():
    """Run all tests"""
    print("=" * 50)
    print("NIDS Import and Configuration Tests")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_config_loading,
        test_model_creation
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print("\n" + "=" * 50)
    print(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The NIDS system is ready to use.")
        print("\nNext steps:")
        print("1. Run: python install.py")
        print("2. Run: python main.py --dashboard")
        print("3. Open http://localhost:5000 in your browser")
    else:
        print("❌ Some tests failed. Please check the errors above.")
    
    print("=" * 50)

if __name__ == "__main__":
    main() 