"""Exercise the Arabic text hooks with synthetic glyphs."""
import os
from pathlib import Path
import shlex
import subprocess
import tempfile

root = Path(__file__).resolve().parents[1]
cxx = shlex.split(os.environ.get('CXX', 'clang++'))
with tempfile.TemporaryDirectory() as directory:
    for test in ['test_arabic']:
        exe = Path(directory) / (test + ('.exe' if os.name == 'nt' else ''))
        subprocess.run([*cxx, '-std=c++17', '-Wall', '-Werror', '-O2', '-Iruntime', f'tools/{test}.cpp', '-o', exe],
                       cwd=root, check=True)
        subprocess.run([exe], check=True, timeout=60)
