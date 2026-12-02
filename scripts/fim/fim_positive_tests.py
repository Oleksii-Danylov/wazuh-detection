import os
import time
import json
from datetime import datetime, timezone
base = '/opt/fim-lab'
results = []
tests = (
          [('added', f'add{i}.txt') for i in range(1, 4)]
          + [('modified', f'mod{i}.txt') for i in range(1, 5)]
     + [('deleted', f'del{i}.txt') for i in range(1, 4)]
)
for number, (action, name) in enumerate(tests, 1):
     path = os.path.join(base, name)
     start_ns = time.time_ns()
     if action == 'added':
          with open(path, 'x') as f:
            f.write(f'FIM creation test {number}\n')
     elif action == 'modified':
          with open(path, 'a') as f:
            f.write(f'FIM modification test {number}\n')
     else:
          os.remove(path)
     end_ns = time.time_ns()
     results.append({
          'test': number,
          'event': action,
          'path': path,
          'start_ns': start_ns,
          'end_ns': end_ns,
          'start_utc': datetime.fromtimestamp(
            start_ns / 1e9, timezone.utc
          ).isoformat(),
          'end_utc': datetime.fromtimestamp(
            end_ns / 1e9, timezone.utc
          ).isoformat()
     })
     print(f'{number:02d}: {action:8} {name}')
     time.sleep(3)
with open('/tmp/fim_positive_tests.json', 'w') as f:
     json.dump(results, f, indent=2)
print('Results: /tmp/fim_positive_tests.json')
