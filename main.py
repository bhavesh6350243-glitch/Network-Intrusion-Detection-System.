#!/usr/bin/env python3
"""
Network Intrusion Detection System (NIDS)
Main entry point for the NIDS application
"""

import argparse
import sys
import os
import signal
import time
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent / "src"))

from core.nids_engine import NIDSEngine
from dashboard.app import create_app
from utils.config import load_config, save_config
from utils.logger import setup_logger
from utils.network_utils import print_interface_info, update_config_interface

def signal_handler(signum, frame):
    """Handle shutdown signals gracefully"""
    print("\n[INFO] Shutting down NIDS...")
    sys.exit(0)

def setup_directories():
    """Create necessary directories"""
    directories = ['logs', 'data', 'reports']
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)

def parse_arguments():
    """Parse command line arguments"""
    parser = argparse.ArgumentParser(
        description="Network Intrusion Detection System",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --interface eth0
  python main.py --interface eth0 --mode monitor --log-level DEBUG
  python main.py --config custom_config.yaml
        """
    )
    
    parser.add_argument(
        '--interface', '-i',
        type=str,
        help='Network interface to monitor (default: auto-detect)'
    )
    
    parser.add_argument(
        '--mode', '-m',
        choices=['monitor', 'test', 'demo'],
        default='monitor',
        help='Operation mode (default: monitor)'
    )
    
    parser.add_argument(
        '--config', '-c',
        type=str,
        default='config.yaml',
        help='Configuration file path (default: config.yaml)'
    )
    
    parser.add_argument(
        '--log-level', '-l',
        choices=['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL'],
        default='INFO',
        help='Logging level (default: INFO)'
    )
    
    parser.add_argument(
        '--rules-path', '-r',
        type=str,
        help='Path to signature rules directory'
    )
    
    parser.add_argument(
        '--dashboard', '-d',
        action='store_true',
        help='Start web dashboard'
    )
    
    parser.add_argument(
        '--no-capture',
        action='store_true',
        help='Disable packet capture (for testing)'
    )
    
    parser.add_argument(
        '--list-interfaces',
        action='store_true',
        help='List available network interfaces and exit'
    )
    
    return parser.parse_args()

def main():
    """Main entry point"""
    # Setup signal handlers
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    
    # Parse arguments
    args = parse_arguments()
    
    # List interfaces if requested
    if args.list_interfaces:
        print_interface_info()
        return
    
    # Setup directories
    setup_directories()
    
    # Load configuration
    try:
        config = load_config(args.config)
    except Exception as e:
        print(f"[ERROR] Failed to load configuration: {e}")
        sys.exit(1)
    
    # Update interface if specified
    if args.interface:
        config['network']['interface'] = args.interface
    
    # Auto-detect and update interface if needed
    config = update_config_interface(config)
    
    # Update logging level
    config['logging']['level'] = args.log_level
    
    # Update rules path if specified
    if args.rules_path:
        config['signatures']['path'] = args.rules_path
    
    # Setup logging
    try:
        logger = setup_logger(config['logging'])
    except Exception as e:
        print(f"[ERROR] Failed to setup logging: {e}")
        sys.exit(1)
    
    logger.info("Starting Network Intrusion Detection System")
    logger.info(f"Configuration file: {args.config}")
    logger.info(f"Network interface: {config['network']['interface']}")
    logger.info(f"Operation mode: {args.mode}")
    logger.info(f"Log level: {args.log_level}")
    
    # Start dashboard if requested
    if args.dashboard:
        logger.info("Starting web dashboard...")
        try:
            app = create_app(config)
            app.run(
                host=config['dashboard']['host'],
                port=config['dashboard']['port'],
                debug=config['dashboard']['debug']
            )
        except Exception as e:
            logger.error(f"Failed to start dashboard: {e}")
            sys.exit(1)
        return
    
    # Start NIDS engine
    try:
        nids = NIDSEngine(config)
        
        # Disable packet capture if requested
        if args.no_capture:
            logger.info("Packet capture disabled for testing")
            nids.disable_packet_capture()
        
        # Start monitoring
        logger.info("Starting NIDS monitoring...")
        nids.start()
        
        # Keep running
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            logger.info("Received shutdown signal")
        
        # Stop NIDS
        logger.info("Stopping NIDS...")
        nids.stop()
        
    except Exception as e:
        logger.error(f"Failed to start NIDS: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main() 