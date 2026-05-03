#!/usr/bin/env python3
"""Test Flask API endpoints"""

import requests
import json
import time

BASE_URL = 'http://127.0.0.1:5002'
SERVICE = 'cups.service'

print("=" * 70)
print("Testing Flask API Endpoints")
print("=" * 70)

# ============================================================
# TEST 1: Get services list
# ============================================================
print("\n" + "=" * 70)
print("TEST 1: GET /api/services")
print("=" * 70)

response = requests.get(f'{BASE_URL}/api/services')
print(f"  Status code: {response.status_code}")

if response.status_code == 200:
    data = response.json()
    print(f"  Success: {data.get('success')}")
    print(f"  Services count: {len(data.get('services', []))}")
    
    cups_found = False
    for s in data.get('services', []):
        if s['name'] == SERVICE:
            cups_found = True
            print(f"\n  {SERVICE} found:")
            print(f"    LOAD: {s['load']}")
            print(f"    ACTIVE: {s['active']}")
            print(f"    SUB: {s['sub']}")
            print(f"    Description: {s['description']}")
            break
    
    if cups_found:
        print(f"\n  ✓ TEST 1 PASSED")
    else:
        print(f"\n  ⚠  {SERVICE} not found in list")
        print("\n  Searching for cups in services...")
        for s in data.get('services', []):
            if 'cup' in s['name'].lower():
                print(f"    - {s['name']}")
else:
    print(f"  Error: {response.text}")

# ============================================================
# TEST 2: Get service details
# ============================================================
print("\n" + "=" * 70)
print(f"TEST 2: GET /api/services/{SERVICE}")
print("=" * 70)

response = requests.get(f'{BASE_URL}/api/services/{SERVICE}')
print(f"  Status code: {response.status_code}")

if response.status_code == 200:
    data = response.json()
    print(f"  Success: {data.get('success')}")
    
    if data.get('success'):
        details = data.get('details', {})
        print(f"\n  Service details:")
        print(f"    LoadState: {details.get('LoadState', 'N/A')}")
        print(f"    ActiveState: {details.get('ActiveState', 'N/A')}")
        print(f"    SubState: {details.get('SubState', 'N/A')}")
        print(f"    UnitFileState: {details.get('UnitFileState', 'N/A')}")
        print(f"    MainPID: {details.get('MainPID', 'N/A')}")
        
        print(f"\n  ✓ TEST 2 PASSED")
else:
    print(f"  Error: {response.text}")

# ============================================================
# TEST 3: Stop service
# ============================================================
print("\n" + "=" * 70)
print(f"TEST 3: POST /api/services/{SERVICE}/stop")
print("=" * 70)

response = requests.post(f'{BASE_URL}/api/services/{SERVICE}/stop')
print(f"  Status code: {response.status_code}")

if response.status_code == 200:
    data = response.json()
    print(f"  Success: {data.get('success')}")
    print(f"  Output: {data.get('output', '')}")
    print(f"  Error: {data.get('error', '')}")
    
    time.sleep(2)
    
    # Verify stopped
    response = requests.get(f'{BASE_URL}/api/services/{SERVICE}')
    if response.status_code == 200:
        details = response.json().get('details', {})
        print(f"\n  Verification:")
        print(f"    ActiveState: {details.get('ActiveState', 'N/A')}")
        print(f"    SubState: {details.get('SubState', 'N/A')}")
        
        if details.get('ActiveState') == 'inactive' or details.get('SubState') == 'dead':
            print(f"\n  ✓ TEST 3 PASSED: Service stopped")
        else:
            print(f"\n  ⚠  Service may not be stopped")
else:
    print(f"  Error: {response.text}")

# ============================================================
# TEST 4: Start service
# ============================================================
print("\n" + "=" * 70)
print(f"TEST 4: POST /api/services/{SERVICE}/start")
print("=" * 70)

response = requests.post(f'{BASE_URL}/api/services/{SERVICE}/start')
print(f"  Status code: {response.status_code}")

if response.status_code == 200:
    data = response.json()
    print(f"  Success: {data.get('success')}")
    print(f"  Output: {data.get('output', '')}")
    print(f"  Error: {data.get('error', '')}")
    
    time.sleep(2)
    
    # Verify started
    response = requests.get(f'{BASE_URL}/api/services/{SERVICE}')
    if response.status_code == 200:
        details = response.json().get('details', {})
        print(f"\n  Verification:")
        print(f"    ActiveState: {details.get('ActiveState', 'N/A')}")
        print(f"    SubState: {details.get('SubState', 'N/A')}")
        
        if details.get('ActiveState') == 'active' or details.get('SubState') == 'running':
            print(f"\n  ✓ TEST 4 PASSED: Service started")
        else:
            print(f"\n  ⚠  Service may not be running")
else:
    print(f"  Error: {response.text}")

# ============================================================
# TEST 5: Disable service
# ============================================================
print("\n" + "=" * 70)
print(f"TEST 5: POST /api/services/{SERVICE}/disable")
print("=" * 70)

response = requests.post(f'{BASE_URL}/api/services/{SERVICE}/disable')
print(f"  Status code: {response.status_code}")

if response.status_code == 200:
    data = response.json()
    print(f"  Success: {data.get('success')}")
    print(f"  Output: {data.get('output', '')}")
    print(f"  Error: {data.get('error', '')}")
    
    time.sleep(1)
    
    # Verify disabled
    response = requests.get(f'{BASE_URL}/api/services/{SERVICE}')
    if response.status_code == 200:
        details = response.json().get('details', {})
        print(f"\n  Verification:")
        print(f"    UnitFileState: {details.get('UnitFileState', 'N/A')}")
        
        if details.get('UnitFileState') == 'disabled':
            print(f"\n  ✓ TEST 5 PASSED: Service disabled")
        else:
            print(f"\n  ⚠  Service UnitFileState: {details.get('UnitFileState', 'N/A')}")
else:
    print(f"  Error: {response.text}")

# ============================================================
# TEST 6: Enable service
# ============================================================
print("\n" + "=" * 70)
print(f"TEST 6: POST /api/services/{SERVICE}/enable")
print("=" * 70)

response = requests.post(f'{BASE_URL}/api/services/{SERVICE}/enable')
print(f"  Status code: {response.status_code}")

if response.status_code == 200:
    data = response.json()
    print(f"  Success: {data.get('success')}")
    print(f"  Output: {data.get('output', '')}")
    print(f"  Error: {data.get('error', '')}")
    
    time.sleep(1)
    
    # Verify enabled
    response = requests.get(f'{BASE_URL}/api/services/{SERVICE}')
    if response.status_code == 200:
        details = response.json().get('details', {})
        print(f"\n  Verification:")
        print(f"    UnitFileState: {details.get('UnitFileState', 'N/A')}")
        
        if details.get('UnitFileState') == 'enabled':
            print(f"\n  ✓ TEST 6 PASSED: Service enabled")
        else:
            print(f"\n  ⚠  Service UnitFileState: {details.get('UnitFileState', 'N/A')}")
else:
    print(f"  Error: {response.text}")

# ============================================================
# TEST 7: Get full logs
# ============================================================
print("\n" + "=" * 70)
print(f"TEST 7: GET /api/services/{SERVICE}/full_logs")
print("=" * 70)

response = requests.get(f'{BASE_URL}/api/services/{SERVICE}/full_logs')
print(f"  Status code: {response.status_code}")

if response.status_code == 200:
    data = response.json()
    print(f"  Success: {data.get('success')}")
    
    if data.get('success') and data.get('logs'):
        logs = data.get('logs', '')
        lines = logs.strip().split('\n')
        print(f"\n  Got {len(lines)} lines of logs")
        print(f"\n  First 5 lines:")
        for line in lines[:5]:
            print(f"    {line[:80]}")
        if len(lines) > 5:
            print(f"    ... and {len(lines) - 5} more lines")
        
        print(f"\n  ✓ TEST 7 PASSED: Full logs retrieved")
    else:
        print(f"  ⚠  No logs or error")
else:
    print(f"  Error: {response.text}")

# ============================================================
# FINAL SUMMARY
# ============================================================
print("\n" + "=" * 70)
print("FINAL SUMMARY - Flask API Tests")
print("=" * 70)

response = requests.get(f'{BASE_URL}/api/services/{SERVICE}')
if response.status_code == 200:
    details = response.json().get('details', {})
    print(f"\n  {SERVICE} final state:")
    print(f"    LoadState: {details.get('LoadState', 'N/A')}")
    print(f"    ActiveState: {details.get('ActiveState', 'N/A')}")
    print(f"    SubState: {details.get('SubState', 'N/A')}")
    print(f"    UnitFileState: {details.get('UnitFileState', 'N/A')}")

print("\n  Flask API Test Results:")
print("    ✓ TEST 1: GET /api/services - TESTED")
print("    ✓ TEST 2: GET /api/services/<name> - TESTED")
print("    ✓ TEST 3: POST /api/services/<name>/stop - TESTED")
print("    ✓ TEST 4: POST /api/services/<name>/start - TESTED")
print("    ✓ TEST 5: POST /api/services/<name>/disable - TESTED")
print("    ✓ TEST 6: POST /api/services/<name>/enable - TESTED")
print("    ✓ TEST 7: GET /api/services/<name>/full_logs - TESTED")

print("\n" + "=" * 70)
