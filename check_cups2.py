#!/usr/bin/env python3
from ssh_client import SSHClient

print("=" * 70)
print("Checking all cups-related services")
print("=" * 70)

ssh = SSHClient()

print("\n1. Listing all cups services via systemctl:")
result = ssh.execute_command('systemctl list-units --type=service --all --no-pager | grep -i cup')
print(f"   Output:\n{result['output']}")

print("\n2. Checking cups.service status directly:")
result = ssh.execute_command('systemctl status cups.service --no-pager')
print(f"   Exit code: {result['exit_code']}")
print(f"   Output:\n{result['output']}")

print("\n3. Checking cups.service via systemctl show:")
result = ssh.execute_command('systemctl show cups.service --property=LoadState,ActiveState,SubState,UnitFileState --no-pager')
print(f"   Output:\n{result['output']}")

print("\n4. Listing all unit files with cups:")
result = ssh.execute_command('systemctl list-unit-files --type=service --no-pager | grep -i cup')
print(f"   Output:\n{result['output']}")

print("\n5. Checking cupsd process:")
result = ssh.execute_command('ps aux | grep cupsd | grep -v grep')
print(f"   Output:\n{result['output']}")

ssh.close()
print("\n" + "=" * 70)
