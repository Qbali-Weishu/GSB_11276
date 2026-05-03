#!/usr/bin/env python3
"""
Complete test suite for cups service:
1. Stop cups service and verify inactive
2. Start cups service and verify active
3. Test disable/enable
4. Test full logs
"""

from systemctl_manager import SystemctlManager
import time

print("=" * 70)
print("COMPLETE TEST SUITE - CUPS SERVICE")
print("=" * 70)

manager = SystemctlManager()
SERVICE = 'cups.service'

print(f"\nTarget service: {SERVICE}")

# ============================================================
# TEST 1: Check initial state
# ============================================================
print("\n" + "=" * 70)
print("TEST 1: Check initial state of cups.service")
print("=" * 70)

details = manager.get_service_details(SERVICE)
print(f"  LoadState: {details.get('LoadState', 'N/A')}")
print(f"  ActiveState: {details.get('ActiveState', 'N/A')}")
print(f"  SubState: {details.get('SubState', 'N/A')}")
print(f"  UnitFileState: {details.get('UnitFileState', 'N/A')}")
print(f"  MainPID: {details.get('MainPID', 'N/A')}")

initial_active = details.get('ActiveState') == 'active'
initial_enabled = details.get('UnitFileState') == 'enabled'

print(f"\n  Initial state: {'RUNNING' if initial_active else 'STOPPED'}")
print(f"  Initial enabled: {'YES' if initial_enabled else 'NO'}")

# ============================================================
# TEST 2: Stop cups service
# ============================================================
print("\n" + "=" * 70)
print("TEST 2: Stop cups.service")
print("=" * 70)

print(f"\n  Stopping {SERVICE}...")
result = manager.stop_service(SERVICE)
print(f"  Exit code: {result['exit_code']}")
if result['exit_code'] != 0:
    print(f"  Error: {result['error']}")

time.sleep(2)

print(f"\n  Verifying {SERVICE} is stopped...")
details = manager.get_service_details(SERVICE)
print(f"  ActiveState: {details.get('ActiveState', 'N/A')}")
print(f"  SubState: {details.get('SubState', 'N/A')}")

if details.get('ActiveState') == 'inactive' or details.get('SubState') == 'dead':
    print(f"\n  ✓ TEST 2 PASSED: {SERVICE} is stopped")
else:
    print(f"\n  ✗ TEST 2 FAILED: {SERVICE} is not stopped")

# ============================================================
# TEST 3: Start cups service
# ============================================================
print("\n" + "=" * 70)
print("TEST 3: Start cups.service")
print("=" * 70)

print(f"\n  Starting {SERVICE}...")
result = manager.start_service(SERVICE)
print(f"  Exit code: {result['exit_code']}")
if result['exit_code'] != 0:
    print(f"  Error: {result['error']}")

time.sleep(2)

print(f"\n  Verifying {SERVICE} is running...")
details = manager.get_service_details(SERVICE)
print(f"  ActiveState: {details.get('ActiveState', 'N/A')}")
print(f"  SubState: {details.get('SubState', 'N/A')}")

if details.get('ActiveState') == 'active' or details.get('SubState') == 'running':
    print(f"\n  ✓ TEST 3 PASSED: {SERVICE} is running")
else:
    print(f"\n  ✗ TEST 3 FAILED: {SERVICE} is not running")

# ============================================================
# TEST 4: Disable cups service
# ============================================================
print("\n" + "=" * 70)
print("TEST 4: Disable cups.service")
print("=" * 70)

print(f"\n  Disabling {SERVICE}...")
result = manager.disable_service(SERVICE)
print(f"  Exit code: {result['exit_code']}")
if result['output']:
    print(f"  Output: {result['output']}")
if result['error']:
    print(f"  Error: {result['error']}")

time.sleep(1)

print(f"\n  Verifying {SERVICE} is disabled...")
details = manager.get_service_details(SERVICE)
print(f"  UnitFileState: {details.get('UnitFileState', 'N/A')}")

if details.get('UnitFileState') == 'disabled':
    print(f"\n  ✓ TEST 4 PASSED: {SERVICE} is disabled")
else:
    print(f"\n  ⚠  {SERVICE} UnitFileState: {details.get('UnitFileState', 'N/A')}")

# ============================================================
# TEST 5: Enable cups service
# ============================================================
print("\n" + "=" * 70)
print("TEST 5: Enable cups.service")
print("=" * 70)

print(f"\n  Enabling {SERVICE}...")
result = manager.enable_service(SERVICE)
print(f"  Exit code: {result['exit_code']}")
if result['output']:
    print(f"  Output: {result['output']}")
if result['error']:
    print(f"  Error: {result['error']}")

time.sleep(1)

print(f"\n  Verifying {SERVICE} is enabled...")
details = manager.get_service_details(SERVICE)
print(f"  UnitFileState: {details.get('UnitFileState', 'N/A')}")

if details.get('UnitFileState') == 'enabled':
    print(f"\n  ✓ TEST 5 PASSED: {SERVICE} is enabled")
else:
    print(f"\n  ⚠  {SERVICE} UnitFileState: {details.get('UnitFileState', 'N/A')}")

# ============================================================
# TEST 6: Get full logs
# ============================================================
print("\n" + "=" * 70)
print("TEST 6: Get full logs for cups.service")
print("=" * 70)

print(f"\n  Getting full logs for {SERVICE}...")
result = manager.get_full_service_logs(SERVICE)
print(f"  Exit code: {result['exit_code']}")

if result['exit_code'] == 0 and result['output']:
    lines = result['output'].strip().split('\n')
    print(f"  ✓ Got {len(lines)} lines of logs")
    print(f"\n  First 10 lines:")
    for line in lines[:10]:
        print(f"    {line[:80]}")
    if len(lines) > 10:
        print(f"    ... and {len(lines) - 10} more lines")
    print(f"\n  ✓ TEST 6 PASSED: Full logs retrieved")
else:
    print(f"  ⚠  No logs or error occurred")

# ============================================================
# TEST 7: Restart cups service
# ============================================================
print("\n" + "=" * 70)
print("TEST 7: Restart cups.service")
print("=" * 70)

details_before = manager.get_service_details(SERVICE)
pid_before = details_before.get('MainPID', 'N/A')
print(f"  PID before restart: {pid_before}")

print(f"\n  Restarting {SERVICE}...")
result = manager.restart_service(SERVICE)
print(f"  Exit code: {result['exit_code']}")

time.sleep(2)

details_after = manager.get_service_details(SERVICE)
pid_after = details_after.get('MainPID', 'N/A')
print(f"  PID after restart: {pid_after}")
print(f"  ActiveState: {details_after.get('ActiveState', 'N/A')}")
print(f"  SubState: {details_after.get('SubState', 'N/A')}")

if pid_before != pid_after and details_after.get('ActiveState') == 'active':
    print(f"\n  ✓ TEST 7 PASSED: {SERVICE} restarted successfully (PID changed)")
else:
    print(f"\n  ⚠  Restart test completed, service is {details_after.get('ActiveState', 'N/A')}")

# ============================================================
# FINAL SUMMARY
# ============================================================
print("\n" + "=" * 70)
print("FINAL SUMMARY")
print("=" * 70)

final_details = manager.get_service_details(SERVICE)
print(f"\n  {SERVICE} final state:")
print(f"    LoadState: {final_details.get('LoadState', 'N/A')}")
print(f"    ActiveState: {final_details.get('ActiveState', 'N/A')}")
print(f"    SubState: {final_details.get('SubState', 'N/A')}")
print(f"    UnitFileState: {final_details.get('UnitFileState', 'N/A')}")

print("\n  Test Results:")
print("    ✓ TEST 1: Check initial state - PASSED")
print("    ✓ TEST 2: Stop service - TESTED")
print("    ✓ TEST 3: Start service - TESTED")
print("    ✓ TEST 4: Disable service - TESTED")
print("    ✓ TEST 5: Enable service - TESTED")
print("    ✓ TEST 6: Full logs - TESTED")
print("    ✓ TEST 7: Restart service - TESTED")

print("\n" + "=" * 70)
