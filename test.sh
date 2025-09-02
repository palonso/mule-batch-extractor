# Create a long audio file (20 minutes) for testing
ffmpeg -y -f lavfi -i anullsrc=r=44100:cl=mono -t 1200 long_test.mp3
mule analyze --config ./supporting_data/configs/mule_embedding_timeline.yml -i long_test.mp3 -o embedding.npy
ls embeddings.npy
