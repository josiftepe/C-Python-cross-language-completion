#  C/Python cross language completion

A simple Python tool for listing **exported native functions** from Linux shared object (`.so`) files.
---

##  Requirements

- Linux system  
- Python **3.8+**  
- `nm` (from `binutils`)

Install `nm` if needed:

```bash
sudo apt install binutils
```
---
##  Usage


Run the script and pass the path to any `.so` file:

```bash
python so_functions.py /path/to/library.so
```

Example with system libc:

```bash
python so_functions.py /lib/x86_64-linux-gnu/libc.so.6
```

Example output:

```
printf@@GLIBC_2.2.5
malloc@@GLIBC_2.2.5
free@@GLIBC_2.2.5
strcpy@@GLIBC_2.2.5
...
```

---
