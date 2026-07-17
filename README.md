# Network Configuration Validator

A configuration-compliance CLI that compares a fictional network device export with an approved baseline and reports missing or insecure settings.

## Run

```powershell
python validate_config.py baseline.json sample_device.json
```

## Validates

- SSH version and Telnet state
- NTP and logging destinations
- SNMP community policy
- DNS servers and management VLAN

The project reads JSON only and never connects to or changes a device.
