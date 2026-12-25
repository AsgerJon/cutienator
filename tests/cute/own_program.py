"""'runProgram' runs a program of its own for a test whose question only a
new one answers: what is asked first, or what is done as Python ends."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import subprocess
import sys


def runProgram(code: str, *args: str) -> str:
  """
  Gives what a program wrote, its errors too where it failed.

  Parameters
  ----------

  code : str
    The program, as 'python -c' takes it.

  *args : str
    What it finds in 'sys.argv' after its name.

  Raises
  ------

  AssertionError
    It ended with another number than 0.
  """
  env = dict(os.environ, PYTHONPATH=os.pathsep.join(
      each for each in sys.path if each))
  done = subprocess.run(
      [sys.executable, '-B', '-c', code, *args], stdout=subprocess.PIPE,
      stderr=subprocess.PIPE, timeout=100, env=env)
  said = done.stdout.decode(errors='replace')
  if done.returncode:
    raise AssertionError('The program ended with %d.\n%s\n%s' % (
        done.returncode, said, done.stderr.decode(errors='replace')[-2000:]))
  return said
