import os
import time
import json
import hashlib
from datetime import datetime, timezone
monitored = '/opt/fim-lab/config.txt'
outside = '/tmp/fim-negative-lab'
results = []
def utc_now():
     return datetime.now(timezone.utc).isoformat()
def sha256(path):
     h = hashlib.sha256()
     with open(path, 'rb') as f:
          for block in iter(lambda: f.read(65536), b''):
            h.update(block)
     return h.hexdigest()
if not os.path.isfile(monitored):
     raise SystemExit('ERROR: config.txt not found')
os.makedirs(outside, exist_ok=True)
baseline_hash = sha256(monitored)
print('=== FIM NEGATIVE TESTS ===')
print('Baseline SHA256:', baseline_hash)
# N1: 10 read-only operations
for i in range(1, 11):
     start = utc_now()
     with open(monitored, 'rb') as f:
          f.read()
     end = utc_now()
     results.append({
          'test': i,
          'group': 'N1',
          'action': 'read_only',
          'path': monitored,
          'start_utc': start,
          'end_utc': end
     })
     print(f'N1-{i:02d}: READ ONLY')
     time.sleep(2)
# N2: 5 file creations + 5 modifications
for i in range(1, 6):
     path = f'{outside}/negative_{i}.txt'
     start = utc_now()
     with open(path, 'x') as f:
          f.write(f'negative test {i}\n')
     end = utc_now()
     results.append({
          'test': 10 + i,
          'group': 'N2',
          'action': 'outside_create',
          'path': path,
          'start_utc': start,
          'end_utc': end
     })
     print(f'N2-{i:02d}: OUTSIDE CREATE')
     time.sleep(2)
for i in range(1, 6):
     path = f'{outside}/negative_{i}.txt'
     start = utc_now()
     with open(path, 'a') as f:
          f.write('modified outside monitored directory\n')
     end = utc_now()
     results.append({
          'test': 15 + i,
          'group': 'N2',
          'action': 'outside_modify',
          'path': path,
          'start_utc': start,
          'end_utc': end
     })
     print(f'N2-{i+5:02d}: OUTSIDE MODIFY')
     time.sleep(2)
final_hash = sha256(monitored)
print('\nFinal SHA256:', final_hash)
print('Monitored file unchanged:', baseline_hash == final_hash)
with open('/tmp/fim_negative_tests.json', 'w') as f:
     json.dump(results, f, indent=2)
print('Total tests:', len(results))
print('Saved: /tmp/fim_negative_tests.json')
