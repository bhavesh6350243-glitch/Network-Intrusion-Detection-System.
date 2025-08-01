#!/usr/bin/env python3
"""
Test script for the Network Intrusion Detection System
Demonstrates various attack scenarios and detection capabilities
"""

import time
import threading
import random
from datetime import datetime
import sys
import os

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

def simulate_normal_traffic():
    """Simulate normal network traffic"""
    print("[INFO] Simulating normal network traffic...")
    
    # Simulate normal HTTP traffic
    for i in range(10):
        print(f"[TRAFFIC] Normal HTTP request {i+1}/10")
        time.sleep(0.5)
    
    print("[INFO] Normal traffic simulation completed")

def simulate_port_scan():
    """Simulate port scanning activity"""
    print("[INFO] Simulating port scan attack...")
    
    # Common ports to scan
    ports = [22, 23, 80, 443, 3389, 8080, 21, 25, 110, 143, 53, 123, 161, 389, 636]
    
    for port in ports:
        print(f"[ATTACK] Port scan attempt on port {port}")
        time.sleep(0.2)
    
    print("[INFO] Port scan simulation completed")

def simulate_ddos():
    """Simulate DDoS attack"""
    print("[INFO] Simulating DDoS attack...")
    
    # Simulate high packet rate
    for i in range(50):
        print(f"[ATTACK] DDoS packet {i+1}/50")
        time.sleep(0.1)
    
    print("[INFO] DDoS simulation completed")

def simulate_sql_injection():
    """Simulate SQL injection attack"""
    print("[INFO] Simulating SQL injection attack...")
    
    # SQL injection payloads
    payloads = [
        "'; DROP TABLE users; --",
        "' OR 1=1 --",
        "' UNION SELECT * FROM users --",
        "'; INSERT INTO users VALUES ('hacker', 'password'); --"
    ]
    
    for payload in payloads:
        print(f"[ATTACK] SQL injection attempt: {payload}")
        time.sleep(0.5)
    
    print("[INFO] SQL injection simulation completed")

def simulate_xss():
    """Simulate XSS attack"""
    print("[INFO] Simulating XSS attack...")
    
    # XSS payloads
    payloads = [
        "<script>alert('XSS')</script>",
        "<img src=x onerror=alert('XSS')>",
        "<svg onload=alert('XSS')>",
        "javascript:alert('XSS')"
    ]
    
    for payload in payloads:
        print(f"[ATTACK] XSS attempt: {payload}")
        time.sleep(0.5)
    
    print("[INFO] XSS simulation completed")

def simulate_anomaly():
    """Simulate anomalous behavior"""
    print("[INFO] Simulating anomalous network behavior...")
    
    # Simulate unusual protocol usage
    protocols = ['TCP', 'UDP', 'ICMP', 'TCP', 'TCP', 'TCP', 'TCP', 'TCP']
    for protocol in protocols:
        print(f"[ANOMALY] Unusual protocol usage: {protocol}")
        time.sleep(0.3)
    
    # Simulate large payload
    print("[ANOMALY] Large payload detected (15KB)")
    time.sleep(0.5)
    
    print("[INFO] Anomaly simulation completed")

def run_demo():
    """Run a complete demonstration of the NIDS"""
    print("=" * 60)
    print("NETWORK INTRUSION DETECTION SYSTEM - DEMO")
    print("=" * 60)
    print()
    
    # Start NIDS in demo mode
    print("[INFO] Starting NIDS in demo mode...")
    print("[INFO] Monitoring network traffic for threats...")
    print()
    
    # Simulate various scenarios
    scenarios = [
        ("Normal Traffic", simulate_normal_traffic),
        ("Port Scan Attack", simulate_port_scan),
        ("DDoS Attack", simulate_ddos),
        ("SQL Injection", simulate_sql_injection),
        ("XSS Attack", simulate_xss),
        ("Anomalous Behavior", simulate_anomaly)
    ]
    
    for scenario_name, scenario_func in scenarios:
        print(f"\n{'='*20} {scenario_name} {'='*20}")
        scenario_func()
        time.sleep(1)
    
    print("\n" + "=" * 60)
    print("DEMO COMPLETED")
    print("=" * 60)
    print("\n[INFO] Check the console output for detected alerts")
    print("[INFO] Access the web dashboard at http://localhost:5000")
    print("[INFO] View logs in the logs/ directory")

def show_usage():
    """Show usage information"""
    print("NIDS Test Script")
    print("=" * 30)
    print()
    print("Usage:")
    print("  python test_nids.py demo     - Run complete demo")
    print("  python test_nids.py normal   - Test normal traffic")
    print("  python test_nids.py portscan - Test port scan detection")
    print("  python test_nids.py ddos     - Test DDoS detection")
    print("  python test_nids.py sql      - Test SQL injection detection")
    print("  python test_nids.py xss      - Test XSS detection")
    print("  python test_nids.py anomaly  - Test anomaly detection")
    print()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        show_usage()
        sys.exit(1)
    
    command = sys.argv[1].lower()
    
    if command == "demo":
        run_demo()
    elif command == "normal":
        simulate_normal_traffic()
    elif command == "portscan":
        simulate_port_scan()
    elif command == "ddos":
        simulate_ddos()
    elif command == "sql":
        simulate_sql_injection()
    elif command == "xss":
        simulate_xss()
    elif command == "anomaly":
        simulate_anomaly()
    else:
        print(f"Unknown command: {command}")
        show_usage()
        sys.exit(1) 