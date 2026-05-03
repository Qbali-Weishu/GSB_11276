#!/usr/bin/env python3
from systemctl_manager import SystemctlManager

manager = SystemctlManager()
services = manager.get_all_services()

print("All services (183 total):")
print("-" * 60)

for i, s in enumerate(services):
    print(f"{i+1:3d}. {s['name']:40s} [{s['active']}/{s['sub']}]")

print("\n" + "-" * 60)
print("\nSearching for 'cups' or 'print' related services:")
for s in services:
    if 'cups' in s['name'].lower() or 'print' in s['name'].lower():
        print(f"  - {s['name']} [{s['active']}/{s['sub']}]")
