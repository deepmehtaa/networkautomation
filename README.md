# Network Device Security Health Check and Hardening Tool

This tool automates the security health check and hardening of Cisco and Juniper network devices.

## Features

- Device Discovery: Discovers devices in the network using SNMP or manual list.
- Configuration Assessment: Analyzes device configurations for security vulnerabilities.
- Hardening: Applies security hardening changes to devices.
- Safe Operations: Supports dry-run mode to avoid production impact.

## Installation

1. Ensure Python 3.6+ is installed (check with `python --version`).
2. Install dependencies: `pip install -r requirements.txt`

## Standard Operating Procedure (SOP) for Running the Tool

### Prerequisites
- Access to network devices with SSH credentials.
- Python environment set up on jump host.
- Backup of device configurations (recommended).
- Set environment variables for credentials (see below).

### Environment Variables for Security
Set the following environment variables before running:
- `DEVICE_IPS`: Comma-separated list of device IPs (e.g., `192.168.1.1,192.168.1.2`)
- `DEVICE_TYPES`: Comma-separated list of device types (e.g., `cisco,juniper`)
- `DEVICE_USERNAME`: SSH username
- `DEVICE_PASSWORD`: SSH password
- `SEED_DEVICE_IP`: (Optional) For discovery

Example:
```bash
export DEVICE_IPS="10.0.0.1,10.0.0.2"
export DEVICE_TYPES="cisco,juniper"
export DEVICE_USERNAME="admin"
export DEVICE_PASSWORD="securepass"
```

### Step 1: Preparation
1. Copy the project to your jump host.
2. Navigate to the project directory: `cd /path/to/Network Automation`
3. Install dependencies: `pip install -r requirements.txt`
4. Set environment variables for device credentials (see above).
5. Ensure SSH connectivity to devices from the jump host.

### Step 2: Discovery Phase
Run discovery to find devices (optional if devices are known):
```bash
python src/main.py --discover
```
- This will output the number of discovered devices.
- If skipping discovery, the script uses devices from `DEVICE_IPS` environment variable.

### Step 3: Assessment Phase
Assess configurations for vulnerabilities:
```bash
python src/main.py --assess
```
- Connects to devices, retrieves configs, checks for issues.
- Outputs the number of vulnerabilities found.
- Review the assessment results.

### Step 4: Hardening Phase (Dry Run First)
Always perform a dry run to simulate changes:
```bash
python src/main.py --harden --dry-run
```
- This shows what changes would be applied without actually applying them.
- Verify the proposed changes are safe and correct.

### Step 5: Apply Hardening (Production)
If dry run is satisfactory, apply changes:
```bash
python src/main.py --harden
```
- Applies hardening commands to devices.
- Backs up configs before changes.
- Note: Ensure no production impact; run during maintenance windows.

### Step 6: Verification
- After hardening, manually verify device functionality.
- Check logs for any errors.
- If issues, rollback using device-specific commands (e.g., `configure replace` on Cisco).

### Safety Measures
- Always use `--dry-run` first.
- Test on non-production devices if possible.
- Have rollback procedures ready.
- Monitor device performance post-hardening.

## Configuration

Edit device credentials in `src/discovery.py` or create a config file.

## Usage

Run the main script:

```bash
python src/main.py --help
```

Options:
- `--discover`: Discover devices
- `--assess`: Assess configurations
- `--harden`: Apply hardening
- `--dry-run`: Simulate changes without applying

## Safety

Always run in dry-run mode first. Ensure backups are taken. Apply changes during maintenance windows.