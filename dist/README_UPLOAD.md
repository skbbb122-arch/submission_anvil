Upload and validation instructions for submission_anvil dataset

Overview
- Artifacts:
  - dist/base_repo.zip (clean base repository without .git)
  - dist/base_repo_with_git.zip (base repo including .git history)
  - dist/task-1.zip ... dist/task-10.zip (per-task packages)
  - dist/repo.bundle (git bundle of repo)
  - dist/oracle_repo/ (copy of repo with golden patches applied)

Quick local validation (no external LLM):
1. Ensure Python 3.12 and pytest are installed.
2. Create symlink for evaluation mount point and run per-task pytest for base and oracle.

Example commands (run from repository root):

# Link base and run null (base) tests
sudo rm -rf /app/my-repo || true
sudo ln -s "$PWD/dist/base_repo_clean" /app/my-repo
for i in {1..10}; do echo "\n== TASK $i (BASE) =="; pytest -q my-dataset/my-dataset.task-$i/task_tests.py || true; done

# Link oracle and run patched tests
sudo rm -rf /app/my-repo || true
sudo ln -s "$PWD/dist/oracle_repo" /app/my-repo
for i in {1..10}; do echo "\n== TASK $i (ORACLE) =="; pytest -q my-dataset/my-dataset.task-$i/task_tests.py || true; done

Official `anvil` evaluation (requires `anvil` CLI, Docker, and OpenRouter credentials):

export OPENROUTER_API_KEY="sk-..."
export OPENROUTER_MODEL="openrouter/openai/gpt-5.2"
export DOCKERHUB_USERNAME="your-docker-user"
export DOCKERHUB_PASSWORD="your-docker-pass"

echo "$DOCKERHUB_PASSWORD" | docker login -u "$DOCKERHUB_USERNAME" --password-stdin

anvil publish-images --dataset "$PWD/my-dataset" --dockerhub-username "$DOCKERHUB_USERNAME" --repo anvil-images
anvil run-evals --dataset "$PWD/my-dataset" --agent oracle --dockerhub-username "$DOCKERHUB_USERNAME" --dockerhub-repo anvil-images --n-attempts 1 --output ./oracle_validation

Notes
- Never commit or paste secrets into the repository.
- If `anvil` is not installed, install it in your environment before running official evaluation.
