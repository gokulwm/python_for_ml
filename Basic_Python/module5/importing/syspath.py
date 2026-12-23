import sys
from pathlib import Path
print(sys.path)#prints all paths where import system of pyhton does search for a module

p1 = Path()
(p1 / "module_package").mkdir(parents=True, exist_ok=True)
p3 = Path(p1/"module_package"/"calculator.py")
p4 = Path(p1/"module_package"/"main.py")