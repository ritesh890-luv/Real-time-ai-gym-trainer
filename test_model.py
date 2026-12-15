
from pathlib import Path
import zipfile
import os

model = Path("ml_models/pose_landmarker_full.task")

print("Exists:", model.exists())
print("Size:", model.stat().st_size)
print("Readable:", os.access(model, os.R_OK))
print("Valid ZIP archive:", zipfile.is_zipfile(model))

try:
    with open(model, "rb") as f:
        header = f.read(20)
    print("File header:", header)
except Exception as e:
    print("File access error:", repr(e))

if zipfile.is_zipfile(model):
    with zipfile.ZipFile(model) as z:
        print("Model contents:", z.namelist()[:10])
