import sys
from pathlib import Path
import subprocess
from typing import List


class SharedObjectException(Exception):
    pass

def exported_funcitons(so_file_path):
    path = Path(so_file_path)

    if not path.is_file():
        raise FileNotFoundError(f".so file not found {so_file_path}")

    result = None
    try:
        result = subprocess.run(["nm", "-D", "--defined-only", str(path)], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

    except FileNotFoundError as error:
        raise SharedObjectException("Install binutils and try again!") from error

    except subprocess.CalledProcessError as error:
        raise SharedObjectException(f"nm failed for {so_file_path}: {error.stderr.strip()}")


    funcs: List[str] = []
    for line in result.stdout.splitlines():
        l = line.strip()
        if not l:
            continue

        parts = l.split()
        if len(parts) < 3:
            continue

        _, sum_type, name = parts[0], parts[1], parts[2]

        if sum_type in {"w", "W", "t", "T"}:
            funcs.append(name)

    return funcs


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} (INSERT PATH TO .so FILE HERE).so")
        sys.exit(1)

    func = exported_funcitons(sys.argv[1])
    if func:
        for f in func:
            print(f)
