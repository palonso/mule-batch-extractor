#!/bin/bash

#SBATCH --job-name=mtt_batch
#SBATCH --output=logs/magnatagatune_batch_%A_%a.out
#SBATCH --error=logs/magnatagatune_batch_%A_%a.err
#SBATCH --array=0-63
#SBATCH --time=08:00:00
#SBATCH --mem=6G
#SBATCH --cpus-per-task=1
#SBATCH --exclude=node027

# Load modules and activate environment
source ~/.bashrc

# IMPA node deps
# module load Anaconda3/2024.02-1
# module load FFmpeg/7.0.2-GCCcore-13.3.0

module load Anaconda3/2023.09-1
module load FFmpeg/4.3.2-GCCcore-10.2.0

conda activate mule

# Run the analysis script with job-specific ID
python batch_analysis.py \
  --filelist filelist_magnatagatune \
  --base-dir /gpfs/projects/mtg/audio/stable/magnatagatune/audio/mp3/ \
  --output-dir embeddings/magnatagatune/ \
  --n-jobs 64 \
  --job-id ${SLURM_ARRAY_TASK_ID}
