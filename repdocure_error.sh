source ~/.bashrc

# IMPA node deps
# module load Anaconda3/2024.02-1
# module load FFmpeg/7.0.2-GCCcore-13.3.0

module load Anaconda3/2023.09-0
module load FFmpeg/4.3.2-GCCcore-10.2.0

conda activate mule

mule analyze --config ./supporting_data/configs/mule_embedding_timeline.yml \
  -i /gpfs/projects/mtg/projects/genome/genome_audio/nKp/nKpd1MEVrzg.mp3 \
  -o /path/to/output/embedding.npy
