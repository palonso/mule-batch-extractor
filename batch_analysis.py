import tempfile
import subprocess
from argparse import ArgumentParser
from pathlib import Path
from scooch import Config
from mule.analysis import Analysis
from tqdm import tqdm

# Local imports
config = "supporting_data/configs/mule_embedding_average.yml"


def batch_analysis(filelist, base_dir, output_dir, n_jobs, job_id):
    n_jobs = int(n_jobs)
    job_id = int(job_id)

    with open(filelist, "r") as f:
        input_files = [l.rstrip() for l in f.readlines()]

    print(f"Found {len(input_files)} files to process.")

    # divide input_files into n_jobs chunks
    if n_jobs is not None and n_jobs > 1:
        input_files = input_files[job_id::n_jobs]

    output_dir = Path(output_dir)

    output_files = [output_dir / Path(f).relative_to(base_dir) for f in input_files]

    cfg = Config(config)
    analysis = Analysis(cfg)

    print("Checking for existing files")
    # Remove existing files
    files_to_proces = [
        (i, o)
        for i, o in tqdm(zip(input_files, output_files))
        if not o.with_suffix(".mp3.npy").exists()
    ]

    print(
        f"Processing {len(files_to_proces)} out of {len(input_files)} files in job {job_id}..."
    )
    for i, o in files_to_proces:
        print(o.stem)

    for in_file, out_file in tqdm(
        files_to_proces,
        desc="Processing files",
        unit="file",
    ):
        if out_file.with_suffix(".mp3.npy").exists():
            print(f"Skipping {in_file} as {out_file} already exists.")
            continue

        file_size = Path(in_file).stat().st_size
        try:
            if file_size > 10 * 1024 * 1024:  # 10MB
                print(
                    f"Processing {in_file} (size: {file_size / (1024 * 1024):.2f} MB)"
                )

                with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as tmp:
                    tmp_path = tmp.name
                # Extract first 4 minutes using ffmpeg
                ffmpeg_cmd = [
                    "ffmpeg",
                    "-y",
                    "-i",
                    in_file,
                    "-t",
                    "240",  # 4 minutes = 240 seconds
                    "-acodec",
                    "copy",
                    tmp_path,
                ]
                subprocess.run(ffmpeg_cmd, check=True)
                feat = analysis.analyze(tmp_path)
                Path(tmp_path).unlink(missing_ok=True)

            else:
                feat = analysis.analyze(in_file)

            out_file.parent.mkdir(parents=True, exist_ok=True)
            feat.save(out_file)
        except Exception as e:
            print(f"Error processing {in_file}: {e}")
            continue


#
if __name__ == "__main__":
    parser = ArgumentParser(description="Batch analysis of audio files using MULE.")
    parser.add_argument("--filelist")
    parser.add_argument("--base-dir")
    parser.add_argument("--output-dir")
    parser.add_argument("--n-jobs")
    parser.add_argument("--job-id")

    args = parser.parse_args()

    batch_analysis(
        args.filelist,
        args.base_dir,
        args.output_dir,
        args.n_jobs,
        args.job_id,
    )
