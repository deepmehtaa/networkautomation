"""
Configuration Assessment Module
"""

from netmiko import ConnectHandler

def assess_devices(devices):
    vulnerabilities = []
    for device in devices:
        try:
            net_connect = ConnectHandler(**device)
            config = net_connect.send_command('show running-config')
            net_connect.disconnect()
            vulns = check_config(config, device['type'])
            vulnerabilities.extend(vulns)
        except Exception as e:
            print("Error assessing {}: {}".format(device['ip'], e))
    return vulnerabilities

def check_config(config, device_type):
    vulns = []
    if device_type == 'cisco':
        if 'transport input telnet' in config:
            vulns.append({'device': device, 'issue': 'Telnet enabled'})
        # Add more checks
    elif device_type == 'juniper':
        # Similar checks
        pass
    return vulns