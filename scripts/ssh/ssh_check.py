#!/usr/bin/env python3
import argparse
import os
import subprocess
import time
from datetime import datetime, timezone

HOST = "192.168.72.211"
USER = "lab-invalid-user"
TESTS = [3, 5, 10, 15]
DELAY = 2
TEST_PAUSE = 150
PASSWORD = "InvalidLabPassword123!"

def timestamp():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

def ssh_attempt(number, total):
    print(f"\n[{timestamp()}] Спроба {number}/{total}")
    command = [
        "sshpass", "-e", "ssh",
        "-o", "PreferredAuthentications=password",
        "-o", "PubkeyAuthentication=no",
        "-o", "NumberOfPasswordPrompts=1",
        "-o", "ConnectTimeout=5",
        "-o", "ConnectionAttempts=1",
        "-o", "StrictHostKeyChecking=accept-new",
        f"{USER}@{HOST}", "exit"
    ]
    env = os.environ.copy()
    env["SSHPASS"] = PASSWORD
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=15, env=env)
        print(f"SSH exit code: {result.returncode}")
        output = (result.stderr or result.stdout).strip()
        if output:
            print(output[:300])
        return result.returncode
    except subprocess.TimeoutExpired:
        print("SSH timeout")
        return -1

def run_test(attempts):
    print("\n" + "=" * 60)
    print(f"ТЕСТ: {attempts} SSH-спроб")
    print(f"Ціль: {USER}@{HOST}")
    print(f"Інтервал: {DELAY} секунд")
    print(f"Початок: {timestamp()}")
    print("=" * 60)
    results = []
    for number in range(1, attempts + 1):
        result = ssh_attempt(number, attempts)
        results.append(result)
        if number < attempts:
            time.sleep(DELAY)
    print("\nРЕЗУЛЬТАТ ТЕСТУ")
    print(f"Завершено: {timestamp()}")
    print(f"Виконано підключень: {len(results)}")
    print(f"Код 5 (помилка автентифікації): {results.count(5)}")
    print(f"Інші коди: {len(results) - results.count(5)}")
    return results

def main():
    parser = argparse.ArgumentParser(description="Контрольоване тестування SSH-автентифікації для Wazuh")
    parser.add_argument("--attempts", type=int, choices=TESTS, help="Кількість SSH-спроб: 3, 5, 10 або 15")
    parser.add_argument("--all", action="store_true", help="Послідовно виконати всі чотири сценарії")
    args = parser.parse_args()
    if args.all:
        scenarios = TESTS
    elif args.attempts:
        scenarios = [args.attempts]
    else:
        parser.error("Вкажи --attempts або --all")
    print("SSH AUTHENTICATION TEST")
    print(f"Початок експерименту: {timestamp()}")
    for index, attempts in enumerate(scenarios):
        run_test(attempts)
        if index < len(scenarios) - 1:
            print(f"\nОчікування {TEST_PAUSE} секунд перед наступним тестом...")
            time.sleep(TEST_PAUSE)
    print(f"\nУсі тести завершено: {timestamp()}")

if __name__ == "__main__":
    main()
