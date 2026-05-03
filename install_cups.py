#!/usr/bin/env python3
from ssh_client import SSHClient
import time

print("=" * 70)
print("Installing cups service on remote server")
print("=" * 70)

ssh = SSHClient()

print("\n1. Updating apt packages...")
result = ssh.execute_command('apt-get update', sudo=True)
print(f"   Exit code: {result['exit_code']}")

print("\n2. Installing cups...")
result = ssh.execute_command('DEBIAN_FRONTEND=noninteractive apt-get install -y cups', sudo=True)
print(f"   Exit code: {result['exit_code']}")
if result['exit_code'] != 0:
    print(f"   Error: {result['error']}")
else:
    print("   ✓ cups installed successfully")

print("\n3. Checking cups service status...")
time.sleep(2)
result = ssh.execute_command('systemctl status cups.service --no-pager')
print(f"   Exit code: {result['exit_code']}")
print(f"   Output:\n{result['output']}")

print("\n4. Enabling and starting cups service...")
result = ssh.execute_command('systemctl enable cups.service', sudo=True)
print(f"   Enable exit code: {result['exit_code']}")

result = ssh.execute_command('systemctl start cups.service', sudo=True)
print(f"   Start exit code: {result['exit_code']}")

time.sleep(2)
print("\n5. Verifying cups service is running...")
result = ssh.execute_command('systemctl status cups.service --no-pager')
print(f"   Exit code: {result['exit_code']}")
print(f"   Output:\n{result['output']}")

ssh.close()
print("\n" + "=" * 70)
