# Network Intrusion Detection System (NIDS)

A comprehensive Network Intrusion Detection System built with Python for real-time network traffic monitoring and threat detection.

## Features

- **Real-time Packet Capture**: Monitors network traffic in real-time
- **Signature-based Detection**: Detects known attack patterns
- **Anomaly Detection**: Identifies unusual network behavior
- **Web Dashboard**: Real-time monitoring interface
- **Alert System**: Immediate notifications for detected threats
- **Log Management**: Comprehensive logging and reporting
- **Rule-based Filtering**: Customizable detection rules

## Project Structure

```
nids/
├── src/
│   ├── core/
│   │   ├── models.py              # Data models
│   │   ├── nids_engine.py         # Main NIDS engine
│   │   ├── packet_capture.py      # Packet capture module
│   │   ├── signature_detector.py  # Signature-based detection
│   │   ├── anomaly_detector.py    # Anomaly detection
│   │   └── alert_manager.py       # Alert management
│   ├── dashboard/
│   │   ├── app.py                 # Flask web app
│   │   └── templates/
│   │       └── index.html         # Dashboard UI
│   ├── utils/
│   │   ├── logger.py              # Logging utilities
│   │   └── config.py              # Configuration management
│   └── rules/
│       └── signatures.json        # Signature rules
├── tests/
├── logs/
├── requirements.txt
├── config.yaml
├── main.py
├── install.py
├── test_nids.py
└── test_imports.py
```

## Quick Start

### 1. Test the System
First, verify that all components work correctly:
```bash
python test_imports.py
```

### 2. Install Dependencies
```bash
python install.py
```

### 3. Run the NIDS
```bash
# Basic mode
python main.py

# With web dashboard
python main.py --dashboard

# Demo mode
python main.py --mode demo
```

### 4. Access the Dashboard
Open your browser and navigate to `http://localhost:5000`

## Installation

### Prerequisites
- Python 3.7 or higher
- Administrator/root privileges (for packet capture)
- Network interface access

### Step-by-step Installation

1. **Clone or download the project**
```bash
git clone <repository-url>
cd nids
```

2. **Test the system**
```bash
python test_imports.py
```

3. **Install dependencies**
```bash
python install.py
```

4. **Configure the system**
Edit `config.yaml` to customize:
- Network interface settings
- Detection thresholds
- Alert configurations
- Dashboard settings

## Usage

### Basic Usage
```bash
python main.py --interface eth0 --mode monitor
```

### Advanced Options
```bash
python main.py --interface eth0 --mode monitor --log-level DEBUG --rules-path ./rules/
```

### Command Line Options
- `--interface, -i`: Network interface to monitor (default: eth0)
- `--mode, -m`: Operation mode (monitor, test, demo)
- `--config, -c`: Configuration file path
- `--log-level, -l`: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
- `--dashboard, -d`: Start web dashboard
- `--no-capture`: Disable packet capture (for testing)

### Testing
Run the test script to verify functionality:
```bash
python test_nids.py demo
```

## Configuration

The system is highly configurable through `config.yaml`:

### Network Settings
```yaml
network:
  interface: "eth0"
  promiscuous: true
  timeout: 1
  buffer_size: 65536
```

### Detection Settings
```yaml
detection:
  signature_based: true
  anomaly_detection: true
  threshold:
    packet_rate: 1000
    connection_rate: 100
    alert_cooldown: 60
```

### Dashboard Settings
```yaml
dashboard:
  host: "0.0.0.0"
  port: 5000
  debug: false
```

## Detection Capabilities

### Signature-based Detection
- **Port Scanning**: Detects rapid connection attempts to multiple ports
- **DDoS Attacks**: Identifies high packet rates and connection floods
- **SQL Injection**: Pattern matching for SQL commands in payloads
- **XSS Attacks**: Detects script injection attempts
- **Command Injection**: Identifies shell command patterns
- **Directory Traversal**: Detects path manipulation attempts

### Anomaly Detection
- **Traffic Rate Anomalies**: Unusual packet rates
- **Protocol Anomalies**: Unusual protocol usage patterns
- **Connection Flooding**: Excessive connection attempts
- **Payload Size Anomalies**: Unusually large payloads
- **Port Scan Detection**: Statistical analysis of port access patterns

## Security Considerations

- **Run with appropriate permissions** for packet capture
- **Regularly update signature database** with new threat patterns
- **Monitor system resources** to prevent performance issues
- **Implement proper access controls** for the dashboard
- **Use HTTPS** in production environments
- **Regular backups** of alert databases and configurations

## Troubleshooting

### Common Issues

1. **Import Errors**
   ```bash
   python test_imports.py
   ```

2. **Permission Denied for Packet Capture**
   - On Linux: `sudo usermod -a -G wireshark $USER`
   - On Windows: Run as Administrator
   - On macOS: Grant network access permissions

3. **Interface Not Found**
   - Check available interfaces: `ipconfig` (Windows) or `ifconfig` (Linux/macOS)
   - Update `config.yaml` with correct interface name

4. **Dashboard Not Accessible**
   - Check if port 5000 is available
   - Verify firewall settings
   - Try different host/port in config

### Log Files
- System logs: `logs/nids.log`
- Alert database: `data/alerts.db`
- Configuration: `config.yaml`

## Development

### Project Structure
- `src/core/`: Core NIDS components
- `src/utils/`: Utility modules
- `src/dashboard/`: Web interface
- `src/rules/`: Detection rules

### Adding New Signatures
1. Edit `src/rules/signatures.json`
2. Add new signature patterns
3. Restart the NIDS system

### Extending Detection
1. Modify `src/core/signature_detector.py`
2. Add new detection methods
3. Update configuration as needed

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

MIT License - see LICENSE file for details

## Support

For issues and questions:
1. Check the troubleshooting section
2. Review the logs in `logs/nids.log`
3. Run `python test_imports.py` to verify setup
4. Create an issue with detailed error information 