import os
import json
import time
from datetime import datetime, timezone
base = '/opt/fim-lab'
results = []
print('Starting FIM TTD tests...', flush=True)
for i in range(1, 11):
   path = f'{base}/ttd_{i:02d}.txt'
   start_ns = time.time_ns()
   with open(path, 'x') as f:
       f.write(f'FIM TTD test {i}\n')
   end_ns = time.time_ns()
   record = {
       'test': i,
       'path': path,
       'start_ns': start_ns,
       'end_ns': end_ns,
       'start_utc': datetime.fromtimestamp(
         start_ns / 1e9, timezone.utc
       ).isoformat(),
       'end_utc': datetime.fromtimestamp(
         end_ns / 1e9, timezone.utc
       ).isoformat()
   }
   results.append(record)
   print(
       f"{i:02d}: {path} "
       f"start={record['start_utc']}",
       flush=True
   )
   time.sleep(3)
with open('/tmp/fim_ttd_agent.json', 'w') as out:
   json.dump(results, out, indent=2)
print('Saved: /tmp/fim_ttd_agent.json')
