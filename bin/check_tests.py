"""
Runs every test file of 'tests', each in a program of its own, and says
which pass.

  python bin/check_tests.py [--jobs N] [--log LOG_FILE] [NAME ...]

With no NAME, every file 'tests/test_*.py' is run but
'test_library_walk.py', the test of every class, which takes its own
settings and far longer; a NAME, as 'test_cute_signal' or
'tests/test_cute_signal.py', runs that file and no other.

Why a program each: 'python -m unittest discover' runs every test in
one program, and one test that ends its program ends them all, as a
test does that makes a widget where another test file made a
QCoreApplication before. Each file here gets a new program, 'python -B
-m unittest tests.NAME', with 'bin' and 'src' on PYTHONPATH and
QT_QPA_PLATFORM set to 'offscreen' unless the caller set it.

N programs run at a time, 1 unless '--jobs' says more. As it works it
prints a line of progress as each file ends: a bar, how many of the
files are done, the time gone and the time it should still take at the
pace so far, as

  PROGRESS  34% [######..............] 62 of 183 test files, 1m43s
  gone, about 3m21s left

For a file that does not pass it prints the last lines the file's
program wrote. LOG_FILE, when given, gets one line for each file: its
name and the last line of its program. It ends with code 0 where every
file passes, and with 1 otherwise.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Optional, Tuple

#  The folder of the repository: this file lies in its 'bin'.
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
#  The test of every class: run apart, by its own settings.
APART = ('test_library_walk',)
#  How many of the last lines of a program are shown where it fails.
SHOWN = 25


def readArguments(args: List[str]) -> Tuple[int, Optional[str], List[str]]:
  """
  Gives what the command line says: how many programs run at a time,
  the log file or None, and the names of the test files.

  Raises
  ------

  SystemExit
    An option has no value, or '--jobs' is no whole number above 0.
  """
  jobs, log, names = 1, None, []
  rest = [*args]
  while rest:
    arg = rest.pop(0)
    if arg in ('--jobs', '--log'):
      if not rest:
        raise SystemExit("'%s' takes a value" % arg)
      value = rest.pop(0)
      if arg == '--log':
        log = value
        continue
      if not value.isdigit() or int(value) < 1:
        raise SystemExit("'--jobs' takes a whole number above 0")
      jobs = int(value)
      continue
    names.append(arg)
  return jobs, log, names


def findModules(names: List[str]) -> List[str]:
  """
  Gives the modules to run, as 'tests.test_cute_signal': those named, or
  every test file of 'tests' but those run apart.

  Raises
  ------

  SystemExit
    A name is no test file of 'tests'.
  """
  folder = os.path.join(ROOT, 'tests')
  if not names:
    found = sorted(
        name[:-3] for name in os.listdir(folder)
        if name.startswith('test_') and name.endswith('.py'))
    return ['tests.%s' % name for name in found if name not in APART]
  modules = []
  for name in names:
    stem = os.path.basename(name)
    stem = stem[:-3] if stem.endswith('.py') else stem
    stem = stem[len('tests.'):] if stem.startswith('tests.') else stem
    if not os.path.isfile(os.path.join(folder, '%s.py' % stem)):
      raise SystemExit("'%s' is no test file of 'tests'" % name)
    modules.append('tests.%s' % stem)
  return modules


def runModule(module: str) -> Tuple[str, bool, str]:
  """Runs one test file in a program of its own, and gives its module,
  whether it passed, and everything its program wrote."""
  env = dict(os.environ)
  paths = [os.path.join(ROOT, 'bin'), os.path.join(ROOT, 'src')]
  if env.get('PYTHONPATH'):
    paths.append(env['PYTHONPATH'])
  env['PYTHONPATH'] = os.pathsep.join(paths)
  env.setdefault('QT_QPA_PLATFORM', 'offscreen')
  ran = subprocess.run(
      [sys.executable, '-B', '-m', 'unittest', module], cwd=ROOT, env=env,
      stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
  written = ran.stdout.decode(errors='replace')
  lines = written.rstrip().splitlines()
  last = lines[-1] if lines else ''
  passed = True if ran.returncode == 0 and last.startswith('OK') else False
  return module, passed, written


def showTime(seconds: float) -> str:
  """Gives a time as minutes and seconds, as '3m07s'."""
  return '%dm%02ds' % (int(seconds) // 60, int(seconds) % 60)


def showProgress(done: int, total: int, began: float) -> str:
  """Gives the line of progress: a bar, the files done of all, the time
  gone and the time left at the pace so far."""
  gone = time.time() - began
  left = gone / done * (total - done) if done else 0.0
  filled = 20 * done // total
  bar = '#' * filled + '.' * (20 - filled)
  infoSpec = ('PROGRESS %3d%% [%s] %d of %d test files, %s gone, '
              'about %s left')
  return infoSpec % (
      100 * done // total, bar, done, total, showTime(gone), showTime(left))


def main() -> int:
  """Runs the test files and gives the code the program ends with."""
  jobs, log, names = readArguments(sys.argv[1:])
  modules = findModules(names)
  began = time.time()
  results = dict()
  with ThreadPoolExecutor(max_workers=jobs) as pool:
    waiting = [pool.submit(runModule, module) for module in modules]
    for future in as_completed(waiting):
      module, passed, written = future.result()
      results[module] = (passed, written)
      if not passed:
        print('=== %s does not pass; its last lines:' % module)
        print('\n'.join(written.rstrip().splitlines()[-SHOWN:]))
      print(showProgress(len(results), len(modules), began), flush=True)
  if log:
    with open(log, 'w') as file:
      for module in modules:
        lines = results[module][1].rstrip().splitlines()
        file.write('%s %s\n' % (module, lines[-1] if lines else ''))
  failing = [module for module in modules if not results[module][0]]
  skipping = sum(
      1 for module in modules
      if results[module][0] and 'skipped' in (
          results[module][1].rstrip().splitlines() or [''])[-1])
  print('%d of %d test files pass (%d of them skip something), in %s' % (
      len(modules) - len(failing), len(modules), skipping,
      showTime(time.time() - began)))
  for module in failing:
    print('does not pass: %s' % module)
  return 1 if failing else 0


if __name__ == '__main__':
  sys.exit(main())
