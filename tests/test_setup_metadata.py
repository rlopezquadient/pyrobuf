import os
import subprocess
import sys


def test_setup_dist_info_succeeds(tmp_path):
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    cmd = [sys.executable, 'setup.py', 'egg_info', '--egg-base', str(tmp_path)]

    proc = subprocess.run(
        cmd,
        cwd=root,
        capture_output=True,
        text=True,
    )

    output = proc.stdout + proc.stderr

    assert proc.returncode == 0, output
    assert "rendering 'pyrobuf_list.pyx'" not in output
    assert 'Cythonizing pyrobuf/src' not in output