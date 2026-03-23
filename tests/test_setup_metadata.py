import os
import subprocess
import sys
import zipfile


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


def test_wheel_contains_generated_builtin_headers(tmp_path):
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    cmd = [sys.executable, 'setup.py', 'bdist_wheel', '--dist-dir', str(tmp_path)]

    proc = subprocess.run(
        cmd,
        cwd=root,
        capture_output=True,
        text=True,
    )

    output = proc.stdout + proc.stderr

    assert proc.returncode == 0, output

    wheels = sorted(tmp_path.glob('pyrobuf-*.whl'))
    assert wheels, output

    with zipfile.ZipFile(str(wheels[0])) as archive:
        names = set(archive.namelist())

    assert 'pyrobuf/src/pyrobuf_list.pxd' in names
    assert 'pyrobuf/src/pyrobuf_list.pyx' in names