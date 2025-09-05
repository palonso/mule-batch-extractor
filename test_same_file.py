import os

import numpy as np
from scooch import Config

from mule.analysis import Analysis

# Local imports
config = "supporting_data/configs/mule_embedding_average.yml"

in_file = "/scratch/mtg/genome_audio_rest/2Lx/2LxeMZm8pMw.mp3"
emb_ref_file = "/gpfs/home/palonso/reps/mule_inference/music-audio-representations/embeddings/genome_rest/2Lx/2LxeMZm8pMw.mp3.npy"
out_file = "tmp.npy"


def analysis():
    cfg = Config(config)
    analysis = Analysis(cfg)

    for i in range(3):
        print(f"Run {i + 1}/3")
        feat = analysis.analyze(in_file)
        feat.save(out_file)

        emb_ref = np.load(emb_ref_file)
        print(f"Reference embedding min: {emb_ref.min()}, max: {emb_ref.max()}")

        emb_new = np.load(out_file)
        print(f"New embedding min: {emb_new.min()}, max: {emb_new.max()}")

        try:
            np.testing.assert_allclose(emb_ref, emb_new)
        except AssertionError as e:
            print("Embeddings do not match!")
            print(e)
            continue

        print("Embeddings match!")

        # Clean up
        os.remove(out_file)


if __name__ == "__main__":
    analysis()
