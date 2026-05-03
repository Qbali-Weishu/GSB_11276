from ssh_client import SSHClient
import re

class SystemctlManager:
    def __init__(self):
        self.ssh = SSHClient()
    
    def get_all_services(self):
        result = self.ssh.execute_command('systemctl list-units --type=service --all --no-pager')
        services = []
        
        if result['exit_code'] == 0:
            lines = result['output'].strip().split('\n')
            for line in lines[1:]:
                line = line.strip()
                if not line:
                    continue
                
                if line.startswith('Legend:'):
                    continue
                if line.startswith('ACTIVE') and 'SUB' in line:
                    continue
                if line.startswith('SUB') and 'The' in line:
                    continue
                if line.startswith('To') or line.startswith('units') or line.startswith('1'):
                    continue
                
                has_bullet = line.startswith('●')
                if has_bullet:
                    line = line[1:].strip()
                
                parts = line.split()
                if len(parts) >= 4:
                    name = parts[0]
                    
                    if not name.endswith('.service'):
                        continue
                    
                    load = parts[1] if len(parts) > 1 else 'unknown'
                    active = parts[2] if len(parts) > 2 else 'unknown'
                    sub = parts[3] if len(parts) > 3 else 'unknown'
                    description = ' '.join(parts[4:]) if len(parts) > 4 else ''
                    
                    services.append({
                        'name': name,
                        'load': load,
                        'active': active,
                        'sub': sub,
                        'description': description,
                        'has_issue': has_bullet
                    })
        
        return services
    
    def get_service_status(self, service_name):
        result = self.ssh.execute_command(f'systemctl status {service_name} --no-pager')
        return result
    
    def get_service_logs(self, service_name, lines=20):
        result = self.ssh.execute_command(f'journalctl -u {service_name} -n {lines} --no-pager')
        return result
    
    def get_full_service_logs(self, service_name):
        result = self.ssh.execute_command(f'journalctl -u {service_name} --no-pager')
        return result
    
    def get_service_details(self, service_name):
        details = {}
        
        status_result = self.ssh.execute_command(f'systemctl show {service_name} --no-pager')
        if status_result['exit_code'] == 0:
            lines = status_result['output'].strip().split('\n')
            for line in lines:
                if '=' in line:
                    key, value = line.split('=', 1)
                    details[key] = value
        
        status_text_result = self.ssh.execute_command(f'systemctl status {service_name} --no-pager')
        details['status_text'] = status_text_result['output']
        
        logs_result = self.get_service_logs(service_name, 20)
        details['logs'] = logs_result['output']
        
        return details
    
    def start_service(self, service_name):
        result = self.ssh.execute_command(f'systemctl start {service_name}', sudo=True)
        return result
    
    def stop_service(self, service_name):
        result = self.ssh.execute_command(f'systemctl stop {service_name}', sudo=True)
        return result
    
    def restart_service(self, service_name):
        result = self.ssh.execute_command(f'systemctl restart {service_name}', sudo=True)
        return result
    
    def disable_service(self, service_name):
        result = self.ssh.execute_command(f'systemctl disable {service_name}', sudo=True)
        return result
    
    def enable_service(self, service_name):
        result = self.ssh.execute_command(f'systemctl enable {service_name}', sudo=True)
        return result
    
    def close(self):
        self.ssh.close()
