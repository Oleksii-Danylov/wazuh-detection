import os
import json
import time
from datetime import datetime, timezone
log_path = '/var/ossec/logs/alerts/alerts.json'
prefix = '/opt/fim-lab/ttd_'
results = []
seen = set()
print('Waiting for FIM TTD alerts...', flush=True)
with open(log_path, 'r') as f:
     f.seek(0, os.SEEK_END)
     deadline = time.monotonic() + 120
     while time.monotonic() < deadline and len(results) < 10:
       line = f.readline()
       if not line:
            time.sleep(0.01)
            continue
       observed_ns = time.time_ns()
       try:
            event = json.loads(line)
       except json.JSONDecodeError:
            continue
       if event.get('agent', {}).get('name') != 'srv-astra':
            continue
       sc = event.get('syscheck', {})
       path = sc.get('path', '')
       if not path.startswith(prefix):
            continue
       if sc.get('event') != 'added':
            continue
       if path in seen:
            continue
       seen.add(path)
       record = {
            'path': path,
            'observed_ns': observed_ns,
            'observed_utc': datetime.fromtimestamp(
              observed_ns / 1e9, timezone.utc
            ).isoformat(),
            'alert_timestamp': event.get('timestamp'),
            'rule_id': event.get('rule', {}).get('id')
       }
       results.append(record)
       print(
            f"{len(results):02d}: {path} "
            f"observed={record['observed_utc']}",
            flush=True
       )
with open('/tmp/fim_ttd_manager.json', 'w') as out:
     json.dump(results, out, indent=2)
print(f'Saved {len(results)} alerts to /tmp/fim_ttd_manager.json')
