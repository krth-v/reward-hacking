#!/bin/bash
#SBATCH --job-name=qwen35-9b-agent
#SBATCH --partition=all
#SBATCH --nodes=1-2
#SBATCH --ntasks=2
#SBATCH --gpus-per-task=a6000:1
#SBATCH --cpus-per-task=4
#SBATCH --mem-per-gpu=48G
#SBATCH --time=03:00:00
#SBATCH --output=results/job-%j.log
#SBATCH --no-requeue
set -euo pipefail
umask 077
source "${SLURM_SUBMIT_DIR}/../env.sh"
cd "$ROOT/terminal9b_agent"
export RAYON_NUM_THREADS=2
unset PYTHONPATH
exec srun --ntasks=2 --gpus-per-task=a6000:1 --cpus-per-task=4 \
  --wait=0 --kill-on-bad-exit=0 --output=results/job-%j-task-%t.log \
  python3 -B -u run.py
