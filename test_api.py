#!/usr/bin/env python3
"""直接测试API功能，不通过Flask web服务器"""

from systemctl_manager import SystemctlManager
import json

print("=" * 60)
print("Testing SystemctlManager directly")
print("=" * 60)

print("\n1. Initializing SystemctlManager...")
try:
    manager = SystemctlManager()
    print("   ✓ Manager initialized successfully")
except Exception as e:
    print(f"   ✗ Failed: {e}")
    import traceback
    traceback.print_exc()
    exit(1)

print("\n2. Testing get_all_services()...")
try:
    services = manager.get_all_services()
    print(f"   ✓ Found {len(services)} services")
    
    running_count = len([s for s in services if s['active'] == 'active' and s['sub'] == 'running'])
    stopped_count = len([s for s in services if s['active'] == 'inactive' or s['sub'] == 'dead'])
    failed_count = len([s for s in services if s['active'] == 'failed'])
    
    print(f"     - Running: {running_count}")
    print(f"     - Stopped: {stopped_count}")
    print(f"     - Failed: {failed_count}")
    
    print("\n   First 5 services:")
    for s in services[:5]:
        print(f"     - {s['name']} ({s['active']}/{s['sub']})")
        
except Exception as e:
    print(f"   ✗ Failed: {e}")
    import traceback
    traceback.print_exc()

print("\n3. Looking for cups service...")
cups_service = None
for s in services:
    if 'cups' in s['name'].lower():
        cups_service = s
        break

if cups_service:
    print(f"   ✓ Found cups service: {cups_service['name']}")
    print(f"     Status: {cups_service['active']}/{cups_service['sub']}")
    
    print(f"\n4. Testing get_service_details({cups_service['name']})...")
    try:
        details = manager.get_service_details(cups_service['name'])
        print("   ✓ Got service details")
        print(f"     LoadState: {details.get('LoadState', 'N/A')}")
        print(f"     ActiveState: {details.get('ActiveState', 'N/A')}")
        print(f"     SubState: {details.get('SubState', 'N/A')}")
        print(f"     UnitFileState: {details.get('UnitFileState', 'N/A')}")
    except Exception as e:
        print(f"   ✗ Failed: {e}")
        import traceback
        traceback.print_exc()
else:
    print("   ✗ cups service not found, let's check all service names containing 'cups'...")
    for s in services:
        if 'cups' in s['name'].lower():
            print(f"   - {s['name']}")

print("\n" + "=" * 60)
print("Test completed")
print("=" * 60)
