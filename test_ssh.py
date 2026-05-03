#!/usr/bin/env python3
from ssh_client import SSHClient

print("Testing SSH connection...")
try:
    ssh = SSHClient()
    print("Connected successfully!")
    
    print("\nTesting command execution...")
    result = ssh.execute_command('echo "Hello from SSH"')
    print(f"Exit code: {result['exit_code']}")
    print(f"Output: {result['output']}")
    
    print("\nTesting systemctl command...")
    result = ssh.execute_command('systemctl list-units --type=service --all --no-pager | head -5')
    print(f"Exit code: {result['exit_code']}")
    print(f"Output: {result['output']}")
    
    ssh.close()
    print("\nAll tests passed!")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
