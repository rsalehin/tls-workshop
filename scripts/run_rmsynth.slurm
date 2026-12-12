#!/bin/bash
# Example batch script for running the pipeline on a cluster node.
# Adapt partition, account and module names to YOUR cluster; an AI will
# happily invent plausible-looking ones that do not exist there.
#SBATCH --job-name=rmsynth
#SBATCH --partition=compute          # check: sinfo -s
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=8
#SBATCH --mem=32G                    # FDF block memory + memmapped input pages
#SBATCH --time=02:00:00
#SBATCH --output=logs/%x-%j.out

set -euo pipefail                    # stop at the first error

module purge
module load python                   # check: module avail python
source "$HOME/venvs/rm-workshop/bin/activate"

# NumPy's BLAS matrix product (kernel @ data) uses these threads.
export OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK

python -m rmpipe.pipeline \
    data/field_Q.fits data/field_U.fits results/field \
    --phi-max 1000 --dphi 1 --rows-per-block 32
