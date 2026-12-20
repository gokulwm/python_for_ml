from pathlib import Path

"""Create a Python file named path_practice.py.

Your program must:
1. Create a directory named MLProject.
2. Inside it, create datasets, models, and outputs.
3. Create a text file named info.txt inside datasets.
4. Write a few lines describing the dataset into that file.
5. Print its absolute path.
6. Print its filename, extension and parent directory.
7. Check whether it exists and whether it is a file.
8. List all .txt files inside the MLProject directory recursively.
Use pathlib for the implementation."""

p = Path("MLProject")
print(p.cwd())
print(p.resolve())
(p / "datasets").mkdir(parents=True, exist_ok=True)
(p / "models").mkdir(parents=True, exist_ok=True)
(p / "outputs").mkdir(parents=True, exist_ok=True)
p = Path("MLProject/datasets/info.txt")
p.write_text("Hi\nIam Gokul M", encoding="utf-8")
print(p.resolve())  #absolute path
print(p.stem)#filename without extension
print(p.suffix)#extension
print(p.parent)#parent of that file
print(p.exists(), p.is_file())
for file in p.rglob("*.txt"):
    print(file)

lines = p.read_text(encoding="utf-8")
print(lines)
print(lines.splitlines())