"""The 'yolo' function receives any number of callables and runs them."""
#  Apache-2.0 license
#  Copyright (c) 2025-2026 Asger Jon Vistisen
from __future__ import annotations

import unittest
import os
import sys
import time
from math import log
from typing import Callable

sys.dont_write_bytecode = True

from worktoy.utilities import stringList  # noqa: E402
from worktoy.waitaminute import TypeException  # noqa: E402


def _repoRoot() -> str:
  """Walk up from this file to the directory holding 'pyproject.toml'."""
  current = os.path.abspath(os.path.dirname(__file__))
  while current != os.path.dirname(current):
    if os.path.isfile(os.path.join(current, 'pyproject.toml')):
      return current
    current = os.path.dirname(current)
  raise RuntimeError('Could not locate the repository root!')


def _yolo(*args: Callable) -> None:
  """
  The 'yolo' function receives any number of callables and runs them,
  each whatever the one before did, and exits with the first return
  code other than 0: what a callable gave, None counting as 0, or -1
  for one that raised.

  Raises
  ------

  TypeException
    A callable gave something other than a whole number or None.
  """
  tic = time.perf_counter_ns()
  startTime = time.ctime()
  majorPython = sys.version_info.major
  minorPython = sys.version_info.minor
  microPython = sys.version_info.micro
  pythonVersion = """%d.%d.%d""" % (majorPython, minorPython, microPython)
  print(sys.version)
  print([startTime, pythonVersion])
  print('Running python script located at: \n%s' % sys.argv[0])
  print('Started at: %s' % time.ctime())
  print(77 * '-')
  retCode = 0
  for callMeMaybe in args:
    print('\nRunning: %s\n' % callMeMaybe.__name__)
    try:
      given = callMeMaybe()
    except BaseException as exception:
      exceptionTypeName = exception.__class__.__name__
      exceptionMessage = str(exception)
      print('ENCOUNTERED!\n  %s: %s' % (exceptionTypeName, exceptionMessage))
      tb = exception.__traceback__
      while True:
        fileName = tb.tb_frame.f_code.co_filename
        if fileName == __file__:
          tb = tb.tb_next
          if tb is None:
            break
          continue
        lineNumber = tb.tb_lineno
        print("""In file: '%s', at line: %d""" % (fileName, lineNumber))
        with open(fileName, 'r') as file:
          data = file.readlines()
        for i in range(lineNumber - 3, lineNumber + 3):
          if 0 < i < len(data):
            line = data[i].replace(os.linesep, '')
            if i - lineNumber + 1:
              print('  %03d:    %s   ' % (i, line))
            else:
              print('  %03d: >> %s << ' % (i, line))
        if getattr(tb, 'tb_next', None):
          tb = tb.tb_next
        else:
          break

      given = -1
    given = 0 if given is None else given
    if not isinstance(given, int):
      raise TypeException('given', given, int)
    #  A failure is kept, whatever the callables after it give.
    retCode = retCode or given
  print(77 * '-')
  print('Return Code: %s' % retCode)
  toc = int(time.perf_counter_ns() - tic)
  n = int(log(toc) / log(1e03))
  prefixes = stringList("""nano, micro, milli""")
  if n < 3:
    prefix = prefixes[n]
    msg = """Runtime: %d %s-seconds"""
    print(msg % (int(toc * 1e-03 ** n), prefix))
    sys.exit(retCode)
  toc *= 1e-09
  seconds = int(toc) % 60
  toc = int(toc - seconds)
  minutes = toc % 60
  toc = int(toc - minutes)
  hours = toc % 24
  if hours:
    msg = """Runtime: %d hours, %d minutes, %d seconds - Completed on %s"""
    print(msg % (hours, minutes, seconds, time.ctime()))
  elif minutes:
    msg = """Runtime: %d minutes, %d seconds - Completed on %s"""
    print(msg % (minutes, seconds, time.ctime()))
  else:
    msg = """Runtime: %d seconds - Completed on %s"""
    print(msg % (seconds, time.ctime()))
  sys.exit(retCode)


def yolo(*args: Callable) -> None:
  """The 'yolo' function receives any number of callables and runs them."""
  os.environ['DEVELOPMENT_ENVIRONMENT'] = '1'
  try:
    _yolo(*args)
  finally:
    try:
      del os.environ['DEVELOPMENT_ENVIRONMENT']
    except KeyError:
      pass


def runTests(verbosity: int = 0) -> int:
  """Runs every test in the folder 'tests' of the repository, and gives
  0 when every one passed, else 1."""
  loader = unittest.TestLoader()
  testRoot = os.path.normpath(os.path.join(_repoRoot(), 'tests'))
  suite = loader.discover(start_dir=testRoot, )
  runner = unittest.TextTestRunner(verbosity=verbosity)
  result = runner.run(suite)
  print(result)
  return 0 if result.wasSuccessful() else 1


def runTest(testCase: type, verbosity: int = 0) -> int:
  """Runs a single TestCase subclass"""
  loader = unittest.TestLoader()
  suite = loader.loadTestsFromTestCase(testCase)
  runner = unittest.TextTestRunner(verbosity=verbosity)
  result = runner.run(suite)
  return 0 if result.wasSuccessful() else 1
