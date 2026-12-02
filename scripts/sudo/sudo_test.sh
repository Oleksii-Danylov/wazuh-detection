#!/bin/bash
for i in $(seq 1 10); do
   echo "=== TEST $i ==="
   date -u '+%Y-%m-%dT%H:%M:%S.%NZ'
   sudo -n whoami
   sleep 3
done
