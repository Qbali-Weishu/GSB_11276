import paramiko
import os
from dotenv import load_dotenv
import time

load_dotenv()

class SSHClient:
    def __init__(self):
        self.host = os.getenv('host')
        self.username = os.getenv('username')
        self.password = os.getenv('password')
        self.client = None
        self._connect()
    
    def _connect(self):
        if self.client is not None:
            try:
                self.client.exec_command('echo test', timeout=2)
                return
            except:
                pass
        
        self.client = paramiko.SSHClient()
        self.client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        self.client.connect(
            hostname=self.host,
            username=self.username,
            password=self.password,
            timeout=10,
            banner_timeout=10
        )
    
    def execute_command(self, command, sudo=False):
        self._connect()
        if sudo:
            command = f"echo '{self.password}' | sudo -S {command}"
        
        stdin, stdout, stderr = self.client.exec_command(command)
        exit_code = stdout.channel.recv_exit_status()
        output = stdout.read().decode('utf-8', errors='replace')
        error = stderr.read().decode('utf-8', errors='replace')
        
        return {
            'exit_code': exit_code,
            'output': output,
            'error': error
        }
    
    def close(self):
        if self.client:
            self.client.close()
            self.client = None
