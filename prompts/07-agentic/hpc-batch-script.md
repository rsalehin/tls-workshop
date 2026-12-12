# HPC batch script

**Lecture notes:** Section 7.6

## Purpose

Generate a batch script for a cluster scheduler (Slurm), with every cluster-specific value marked for checking. Models invent plausible partition names, account names, module names and paths. A script that looks correct may fail on submission, or run on the wrong resources.

## When to use

- When a computation must run on a shared cluster rather than on a login node or a laptop.

## Template

```text
Write a Slurm batch script that runs:
{command}

Resources: {nodes, CPUs, memory, run time}, estimated from: {data size,
memory formula, measured run time on a smaller input}

Cluster-specific values I will fill in myself (do not invent them; leave
them as placeholders and mark each with "# CHECK: <command to look it up>"):
- partition, account
- module names and versions
- paths to the software environment and data

Requirements:
- stop at the first failing command (set -euo pipefail);
- write logs to a file named after the job name and job id;
- set the number of threads for numerical libraries from the allocated CPUs;
- explain in comments how the memory request was derived.
```

## What to check in the output

| Check | Why it matters |
|---|---|
| No partition, account or module name has been invented. | Invented values fail or, worse, run on the wrong resources. |
| Each `# CHECK` comment names a real command (`sinfo -s`, `module avail`, `sacctmgr show assoc user=$USER`). | It makes the check easy to carry out. |
| The memory request follows from a stated calculation. | Over-requesting wastes the allocation; under-requesting kills the job. |
| Thread variables (`OMP_NUM_THREADS`) match `--cpus-per-task`. | Mismatches cause oversubscription or idle cores. |

## Worked example

```text
Write a Slurm batch script that runs:
python -m rmpipe.pipeline data/field_Q.fits data/field_U.fits
results/field --phi-max 1000 --dphi 1 --rows-per-block 32

Resources: 1 node, 8 CPUs, memory and time estimated from: cube shape
(512, 2048, 2048) float32; per-block memory 512 * 32 * 2048 * 8 bytes per
Stokes parameter in float64, plus an FDF block of 2001 * 32 * 2048 * 16
bytes; run time {measure it first on a cube of (512, 256, 256) and scale
by the number of pixels}.

(cluster-specific values and requirements as in the template)
```

The reference script is `scripts/run_rmsynth.slurm`. With these numbers, one block needs about 0.27 GB per Stokes parameter and 2.1 GB for the FDF block. The script therefore requests 32 GB, which leaves room for the memory-mapped pages of the input files.
