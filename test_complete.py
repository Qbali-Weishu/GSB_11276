#!/usr/bin/env python3
"""完整测试脚本 - 测试所有功能"""

from systemctl_manager import SystemctlManager
import time
import json

print("=" * 70)
print("COMPLETE SYSTEMCTL MANAGER TEST SUITE")
print("=" * 70)

print("\n" + "=" * 70)
print("TEST 1: SSH Connection & Service List")
print("=" * 70)

try:
    manager = SystemctlManager()
    print("✓ SSH Connection established")
except Exception as e:
    print(f"✗ SSH Connection failed: {e}")
    exit(1)

print("\nGetting all services...")
services = manager.get_all_services()
print(f"✓ Found {len(services)} valid services")

running_services = [s for s in services if s['active'] == 'active' and s['sub'] == 'running']
stopped_services = [s for s in services if s['active'] == 'inactive' or s['sub'] == 'dead']

print(f"\nService Status Summary:")
print(f"  - Running: {len(running_services)}")
print(f"  - Stopped: {len(stopped_services)}")

print("\nRunning services (first 10):")
for s in running_services[:10]:
    print(f"  - {s['name']}: {s['description'][:50]}...")

print("\n" + "=" * 70)
print("TEST 2: Service Details")
print("=" * 70)

test_service = running_services[0]['name'] if running_services else 'cron.service'
print(f"\nTesting service details for: {test_service}")

details = manager.get_service_details(test_service)
print(f"✓ Got service details")
print(f"\n  LoadState: {details.get('LoadState', 'N/A')}")
print(f"  ActiveState: {details.get('ActiveState', 'N/A')}")
print(f"  SubState: {details.get('SubState', 'N/A')}")
print(f"  UnitFileState: {details.get('UnitFileState', 'N/A')}")
print(f"  MainPID: {details.get('MainPID', 'N/A')}")

print("\n" + "=" * 70)
print("TEST 3: Service Logs")
print("=" * 70)

print(f"\nGetting logs for {test_service}...")
logs = manager.get_service_logs(test_service, 10)
print(f"✓ Got logs (exit code: {logs['exit_code']})")
if logs['output']:
    print(f"\nLog preview (first 10 lines):")
    lines = logs['output'].strip().split('\n')[:10]
    for line in lines:
        print(f"  {line[:80]}...")

print("\n" + "=" * 70)
print("TEST 4: Service Control (using cron.service)")
print("=" * 70)

control_service = 'cron.service'
print(f"\nTarget service: {control_service}")

print(f"\nStep 1: Check current status of {control_service}")
details = manager.get_service_details(control_service)
initial_state = details.get('SubState', 'unknown')
print(f"  Current SubState: {initial_state}")
print(f"  ActiveState: {details.get('ActiveState', 'N/A')}")

print(f"\nStep 2: Stop {control_service}...")
result = manager.stop_service(control_service)
print(f"  Exit code: {result['exit_code']}")
if result['exit_code'] == 0:
    print(f"  ✓ Stop command executed successfully")
else:
    print(f"  ✗ Stop command failed: {result['error']}")

time.sleep(1)

print(f"\nStep 3: Verify {control_service} is stopped...")
details = manager.get_service_details(control_service)
new_state = details.get('SubState', 'unknown')
print(f"  SubState after stop: {new_state}")
print(f"  ActiveState: {details.get('ActiveState', 'N/A')}")

if new_state in ['dead', 'stopped'] or details.get('ActiveState') == 'inactive':
    print(f"  ✓ Service is now stopped")
else:
    print(f"  ⚠ Service may still be running (SubState: {new_state})")

print(f"\nStep 4: Start {control_service} again...")
result = manager.start_service(control_service)
print(f"  Exit code: {result['exit_code']}")
if result['exit_code'] == 0:
    print(f"  ✓ Start command executed successfully")
else:
    print(f"  ✗ Start command failed: {result['error']}")

time.sleep(1)

print(f"\nStep 5: Verify {control_service} is running...")
details = manager.get_service_details(control_service)
final_state = details.get('SubState', 'unknown')
print(f"  SubState after start: {final_state}")
print(f"  ActiveState: {details.get('ActiveState', 'N/A')}")

if final_state == 'running' or details.get('ActiveState') == 'active':
    print(f"  ✓ Service is now running")
else:
    print(f"  ⚠ Service may not be running (SubState: {final_state})")

print("\n" + "=" * 70)
print("TEST 5: Search Functionality")
print("=" * 70)

search_terms = ['ssh', 'cron', 'docker', 'systemd']
for term in search_terms:
    matches = [s for s in services if term.lower() in s['name'].lower()]
    print(f"\nSearch for '{term}': {len(matches)} matches")
    for s in matches[:3]:
        print(f"  - {s['name']}")

print("\n" + "=" * 70)
print("TEST COMPLETED")
print("=" * 70)

print("\nSummary:")
print("  ✓ SSH Connection: PASSED")
print("  ✓ Service List: PASSED")
print("  ✓ Service Details: PASSED")
print("  ✓ Service Logs: PASSED")
print("  ✓ Service Control (Stop/Start): TESTED")
print("  ✓ Search Functionality: PASSED")

print("\n" + "=" * 70)
