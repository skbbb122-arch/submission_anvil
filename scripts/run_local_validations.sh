#!/usr/bin/env bash
set -euo pipefail
ROOT="$PWD"

if [ ! -d "dist/base_repo_clean" ] || [ ! -d "dist/oracle_repo" ]; then
  echo "Required dist/base_repo_clean or dist/oracle_repo missing."
  exit 1
fi

echo "Linking base -> /app/my-repo and running NULL (base) tests"
sudo rm -rf /app/my-repo || true
sudo ln -s "$ROOT/dist/base_repo_clean" /app/my-repo
for i in $(seq 1 10); do
  echo "\n== TASK $i (BASE) =="
  pytest -q my-dataset/my-dataset.task-$i/task_tests.py || true
done

echo "\nLinking oracle -> /app/my-repo and running ORACLE (patched) tests"
sudo rm -rf /app/my-repo || true
sudo ln -s "$ROOT/dist/oracle_repo" /app/my-repo
for i in $(seq 1 10); do
  echo "\n== TASK $i (ORACLE) =="
  pytest -q my-dataset/my-dataset.task-$i/task_tests.py || true
done

echo "Local validation finished."
