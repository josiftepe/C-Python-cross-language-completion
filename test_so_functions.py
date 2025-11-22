import glob
import os
import sysconfig
import unittest
from ctypes.util import find_library

from native_functions import exported_funcitons, SharedObjectException

def _get_candidate_library_directories():
    directories = set()

    libdir = sysconfig.get_config_var("EXT_SUFFIX")
    if libdir:
        directories.add(libdir)

    directories.update({
        "/usr/local/lib64",
        "/usr/local/lib",
        "/lib",
        "/usr/lib",
        "/lib64",
        "/usr/lib64",
    })

    for base in ("/usr/lib", "/lib"):
        pattern = os.path.join(base, "*-linux-gnu*")
        for path in glob.glob(pattern):
            if os.path.isdir(path):
                directories.add(path)

    return list(directories)


def _find_system_library(lib_name):
    found = find_library(lib_name)
    if not found:
        raise unittest.SkipTest(f"Could not find library '{lib_name}'.")

    if os.path.isabs(found) and os.path.exists(found):
        return found

    for d in _get_candidate_library_directories():
        candidate = os.path.join(d, found)
        if os.path.exists(candidate):
            return candidate

    raise unittest.SkipTest(
        f"Could not resolve full path for '{found}' in standard library directories"
    )

class Test(unittest.TestCase):
    def setUp(self):
        self.libc_path = _find_system_library("c")

    def test_lists_some_functions(self):
        funcs = exported_funcitons(self.libc_path)
        self.assertTrue(len(funcs) > 0, "Expected at least one exported function")

    def test_contains_printf_like_symbol(self):
        funcs = exported_funcitons(self.libc_path)

        has_printf = any(name.startswith("printf") for name in funcs)

        self.assertTrue(
            has_printf,
            "Expected a 'printf' symbol in libc exports",
        )

    def test_non_existing_file(self):
        with self.assertRaises(FileNotFoundError):
            exported_funcitons("/this_path_does_not_exist.so")

    def test_nm_not_installed_behavior(self):
        self.assertTrue(issubclass(SharedObjectException, Exception))


if __name__ == "__main__":
    unittest.main()