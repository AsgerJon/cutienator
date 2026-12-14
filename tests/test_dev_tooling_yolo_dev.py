"""Regression tests of yolo_dev, finding 98: the exit code 'yolo' gives
and what 'runTests' gives, each run in a process of its own, on scripts
the tests write into a folder of their own."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from typing import Tuple

#  The repository, and its 'bin', where the tooling lives, beside 'src'.
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BIN = os.path.join(REPO, 'bin')

#  The scripts the tests run, by the path of each in the folder; 'BIN' in
#  them stands for where the tooling lives.
RUN_ONE = '''"""yolo of the callables named on the command line."""
from __future__ import annotations

import sys

sys.path.insert(0, BIN)
from dev_tooling.yolo_dev import yolo  # noqa: E402


def bad() -> None:
  """Raises."""
  raise ValueError('bad')


def good() -> None:
  """Passes."""


def three() -> int:
  """Gives 3."""
  return 3


def text() -> str:
  """Gives text."""
  return 'text'


if __name__ == '__main__':
  yolo(*(globals()[name] for name in sys.argv[1:]))
'''
RUN_TESTS = '''"""runTests on the folder named on the command line."""
from __future__ import annotations

import os
import sys

sys.path.insert(0, BIN)
from dev_tooling import yolo_dev  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))

if __name__ == '__main__':
  yolo_dev._repoRoot = lambda: os.path.join(HERE, sys.argv[1])
  print('runTests gave', yolo_dev.runTests())
'''
ONE_TEST = '''"""One test, which %s."""
from __future__ import annotations

import unittest


class TestOne(unittest.TestCase):
  """One test."""

  def test_one(self) -> None:
    """%s."""
    self.assertTrue(%s)
'''
SCRIPTS = {
    'run_one.py': RUN_ONE.replace('BIN)', '%r)' % BIN),
    'run_tests.py': RUN_TESTS.replace('BIN)', '%r)' % BIN),
    os.path.join('green', 'tests', 'test_green.py'): ONE_TEST % (
        'passes', 'Passes', 'True'),
    os.path.join('red', 'tests', 'test_red.py'): ONE_TEST % (
        'fails', 'Fails', 'False'),
}


class TestYolo(unittest.TestCase):
  """Finding 98."""

  @classmethod
  def setUpClass(cls) -> None:
    """Writes the scripts into a folder of the tests' own."""
    cls.here = tempfile.mkdtemp()
    for name, text in SCRIPTS.items():
      path = os.path.join(cls.here, name)
      os.makedirs(os.path.dirname(path), exist_ok=True)
      with open(path, 'w') as file:
        file.write(text)

  @classmethod
  def tearDownClass(cls) -> None:
    """Removes the folder of the scripts, file by file."""
    for here, dirs, names in os.walk(cls.here, topdown=False):
      for name in names:
        os.remove(os.path.join(here, name))
      for name in dirs:
        os.rmdir(os.path.join(here, name))
    os.rmdir(cls.here)

  def _run(self, script: str, *args: str) -> Tuple[int, str]:
    """Runs a script of the folder with the arguments, and gives its
    exit code and all it printed."""
    env = dict(os.environ, PYTHONPATH=os.path.join(REPO, 'src'))
    done = subprocess.run(
        [sys.executable, '-B', os.path.join(self.here, script), *args],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        universal_newlines=True, env=env, cwd=self.here)
    return done.returncode, done.stdout + done.stderr

  def test_failure_is_kept(self) -> None:
    """A callable that raised gives -1, whatever the ones after give."""
    code, said = self._run('run_one.py', 'bad', 'good')
    self.assertEqual(code, 255, said)
    self.assertIn('Return Code: -1', said)

  def test_success_exits_0(self) -> None:
    """Callables giving None exit with 0."""
    code, said = self._run('run_one.py', 'good', 'good')
    self.assertEqual(code, 0, said)
    self.assertIn('Return Code: 0', said)

  def test_code_given(self) -> None:
    """The first code other than 0 a callable gives is the exit code."""
    code, said = self._run('run_one.py', 'good', 'three', 'good')
    self.assertEqual(code, 3, said)

  def test_not_a_number_raises(self) -> None:
    """A callable giving something other than a whole number or None
    raises worktoy's TypeException."""
    code, said = self._run('run_one.py', 'text')
    self.assertNotEqual(code, 0, said)
    self.assertIn('TypeException', said)

  def test_run_tests(self) -> None:
    """'runTests' gives 0 where every test passed, 1 where one
    failed."""
    code, said = self._run('run_tests.py', 'green')
    self.assertIn('runTests gave 0', said)
    code, said = self._run('run_tests.py', 'red')
    self.assertIn('runTests gave 1', said)


if __name__ == '__main__':
  unittest.main()
