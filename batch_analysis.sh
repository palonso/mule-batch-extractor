source ~/.bashrc

# IMPA node deps
# module load Anaconda3/2024.02-1
# module load FFmpeg/7.0.2-GCCcore-13.3.0

module load Anaconda3/2023.09-0
module load FFmpeg/4.3.2-GCCcore-10.2.0

conda activate mule

python batch_analysis.py \
  --filelist filelist_genome \
  --base-dir /gpfs/projects/mtg/projects/genome/genome_audio \
  --output-dir embeddings/genome/ \
  --n-jobs 1 \
  --job-id 0
