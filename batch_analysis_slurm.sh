#!/bin/bash

#SBATCH --job-name=genome_batch
#SBATCH --output=logs/genome_batch_%A_%a.out
#SBATCH --error=logs/genome_batch_%A_%a.err
#SBATCH --array=0-7
#SBATCH --time=08:00:00
#SBATCH --mem=10G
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
  --filelist filelist_genome_new \
  --base-dir /gpfs/projects/mtg/projects/genome/genome_audio \
  --output-dir embeddings/genome_new/ \
  --n-jobs 8 \
  --job-id ${SLURM_ARRAY_TASK_ID}
