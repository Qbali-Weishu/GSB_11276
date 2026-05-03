#!/usr/bin/env python3
from ssh_client import SSHClient

print("=" * 70)
print("Checking cups service on remote server")
print("=" * 70)

ssh = SSHClient()

print("\n1. Checking if cups is installed:")
result = ssh.execute_command('which cupsd')
print(f"   which cupsd: exit_code={result['exit_code']}")
print(f"   Output: {result['output']}")

print("\n2. Checking systemctl list-units for cups:")
result = ssh.execute_command('systemctl list-units --type=service --all --no-pager | grep -i cups')
print(f"   Output:\n{result['output']}")
print(f"   Error: {result['error']}")

print("\n3. Checking systemctl list-unit-files for cups:")
result = ssh.execute_command('systemctl list-unit-files --type=service --no-pager | grep -i cups')
print(f"   Output:\n{result['output']}")
print(f"   Error: {result['error']}")

print("\n4. Trying systemctl status cups directly:")
result = ssh.execute_command('systemctl status cups --no-pager')
print(f"   Exit code: {result['exit_code']}")
print(f"   Output:\n{result['output']}")
print(f"   Error: {result['error']}")

print("\n5. Checking cups.service specifically:")
result = ssh.execute_command('systemctl status cups.service --no-pager')
print(f"   Exit code: {result['exit_code']}")
print(f"   Output:\n{result['output']}")

print("\n6. Checking if cups package is installed:")
result = ssh.execute_command('dpkg -l | grep -i cups')
print(f"   Output:\n{result['output']}")

print("\n7. Listing all services with '●' (not-found) to understand the format:")
result = ssh.execute_command('systemctl list-units --type=service --all --no-pager | head -50')
print(f"   Output:\n{result['output']}")

ssh.close()
print("\n" + "=" * 70)
