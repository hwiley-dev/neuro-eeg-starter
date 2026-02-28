from pathlib import Path
from mne.datasets import sample

raw_dir = Path("data/raw")
raw_dir.mkdir(exist_ok=True, parents=True)

sample_path = sample.data_path(download=True)  # first call fetches dataset to ~/mne_data
meg_path = Path(sample_path) / "MEG" / "sample"
src_fif = meg_path / "sample_audvis_raw.fif"
dest_fif = raw_dir / src_fif.name
dest_fif.write_bytes(src_fif.read_bytes())
print(f"Copied {dest_fif}")