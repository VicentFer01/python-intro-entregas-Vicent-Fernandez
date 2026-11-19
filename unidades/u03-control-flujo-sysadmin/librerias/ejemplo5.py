from pathlib import Path

for archivo in Path(".").iterdir():
    if archivo.is_file() and archivo.suffix == ".py":
        print(archivo.name)