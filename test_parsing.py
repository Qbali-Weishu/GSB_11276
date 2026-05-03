#!/usr/bin/env python3
from systemctl_manager import SystemctlManager

print("=" * 70)
print("Testing service list parsing")
print("=" * 70)

manager = SystemctlManager()

print("\n1. Getting all services...")
services = manager.get_all_services()
print(f"   Total services found: {len(services)}")

print("\n2. Looking for cups.service...")
cups_found = False
for s in services:
    if 'cups' in s['name'].lower():
        print(f"   ✓ Found: {s['name']}")
        print(f"     LOAD: {s['load']}")
        print(f"     ACTIVE: {s['active']}")
        print(f"     SUB: {s['sub']}")
        print(f"     Description: {s['description']}")
        cups_found = True
        break

if not cups_found:
    print("   ✗ cups.service not found!")
    print("\n   Listing all services to debug:")
    for s in services:
        print(f"   - {s['name']} [{s['load']}/{s['active']}/{s['sub']}]")

print("\n3. Checking not-found services (with ● marker)...")
not_found_count = 0
for s in services:
    if s['load'] == 'not-found':
        not_found_count += 1
        if not_found_count <= 5:
            print(f"   - {s['name']} [{s['load']}]")
if not_found_count > 0:
    print(f"   ✓ Total not-found services: {not_found_count}")
else:
    print("   ⚠ No not-found services found (maybe parsing issue?)")

print("\n4. Service status summary:")
running = len([s for s in services if s['active'] == 'active' and s['sub'] == 'running'])
exited = len([s for s in services if s['active'] == 'active' and s['sub'] == 'exited'])
inactive = len([s for s in services if s['active'] == 'inactive'])
failed = len([s for s in services if s['active'] == 'failed'])
not_found = len([s for s in services if s['load'] == 'not-found'])

print(f"   - Running: {running}")
print(f"   - Exited: {exited}")
print(f"   - Inactive: {inactive}")
print(f"   - Failed: {failed}")
print(f"   - Not-found: {not_found}")

print("\n" + "=" * 70)
