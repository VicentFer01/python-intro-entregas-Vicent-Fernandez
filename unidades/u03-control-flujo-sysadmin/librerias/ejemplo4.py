from pathlib import Path

for elemento in Path(".").iterdir():
    print(elemento.name)
    print(type(elemento))


