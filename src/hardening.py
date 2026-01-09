"""
Hardening Module
"""

from netmiko import ConnectHandler

def harden_devices(devices, dry_run=False):
    for device in devices:
        try:
            net_connect = ConnectHandler(**device)
            # Backup config
            backup = net_connect.send_command('show running-config')
            # Generate hardening commands
            commands = generate_hardening_commands(device['type'])
            if not dry_run:
                net_connect.send_config_set(commands)
                # Verify
                # If issue, rollback
            else:
                print("Dry run: Would apply {} to {}".format(commands, device['ip']))
            net_connect.disconnect()
        except Exception as e:
            print("Error hardening {}: {}".format(device['ip'], e))

def generate_hardening_commands(device_type):
    if device_type == 'cisco':
        return [
            'no service tcp-small-servers',
            'no service udp-small-servers',
            'service password-encryption',
            # etc.
        ]
    elif device_type == 'juniper':
        return [
            'set system services ssh',
            'delete system services telnet',
            # etc.
        ]
    return []