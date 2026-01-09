#!/usr/bin/env python3
"""
Network Device Security Health Check and Hardening Tool
"""

import argparse
from discovery import discover_devices, get_known_devices
from assessment import assess_devices
from hardening import harden_devices

def main():
    parser = argparse.ArgumentParser(description="Network Device Security Tool")
    parser.add_argument('--discover', action='store_true', help='Discover devices')
    parser.add_argument('--assess', action='store_true', help='Assess configurations')
    parser.add_argument('--harden', action='store_true', help='Apply hardening changes')
    parser.add_argument('--dry-run', action='store_true', help='Dry run mode')
    args = parser.parse_args()

    devices = []
    if args.discover:
        devices = discover_devices()
        print("Discovered {} devices".format(len(devices)))
    else:
        devices = get_known_devices()  # Use known devices if not discovering

    if args.assess:
        if not devices:
            # Load from file or something
            pass
        vulnerabilities = assess_devices(devices)
        print("Found {} vulnerabilities".format(len(vulnerabilities)))

    if args.harden:
        if not devices:
            pass
        harden_devices(devices, dry_run=args.dry_run)

if __name__ == "__main__":
    main()