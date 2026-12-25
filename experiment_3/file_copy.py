from pathlib import Path


script_dir = Path(__file__).resolve().parent
source = script_dir / "source.txt"
destination = script_dir / "destination.txt"

with source.open("r") as src, destination.open("w") as dst:
    dst.write(src.read())
 
print("File copied successfully")

