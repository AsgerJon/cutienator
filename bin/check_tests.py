"""
Runs every test file of 'tests', each in a program of its own, and says
which pass.

  python bin/check_tests.py [--jobs N] [--limit SECONDS]
      [--log LOG_FILE] [--said FOLDER] [NAME ...]

With no NAME, every file 'test_*.py' of 'tests' and of the folders in it
is run but 'test_library_walk.py', the test of every class, which takes
its own settings and far longer. A NAME, as 'test_cute_signal',
'QtCore.test_q_timer' or 'tests/QtCore/test_q_timer.py', runs that file,
and one of a folder, as 'QtCore', every file in there.

Why a program each: 'python -m unittest discover' runs every test in
one program, and one test that ends its program ends them all, as a
test does that makes a widget where another test file made a
QCoreApplication before. Each file here gets a new program, 'python -B
-m unittest tests.NAME', with 'bin' and 'src' on PYTHONPATH and
QT_QPA_PLATFORM set to 'offscreen' unless the caller set it, and an empty
folder of its own for its home and its temporary files, so that two that
run side by side never meet in one. One that takes longer than SECONDS,
300 if nothing is said, is ended with all it started, and does not pass.

N programs run at a time, 1 unless '--jobs' says more. As it works it
prints a line of progress as each file ends: a bar, how many of the
files are done, the time gone and the time it should still take at the
pace so far, as

  PROGRESS  34% [######..............] 62 of 183 test files, 1m43s
  gone, about 3m21s left

For a file that does not pass it prints the last lines the file's
program wrote, and with a FOLDER writes all of them into a file of its
name there. LOG_FILE, when given, gets one line for each file: its name
and the last line of its program. It ends with code 0 where every file
passes, and with 1 otherwise. A file whose package this Qt has not says so
as it is brought in, and counts as passed.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, List, Optional, Tuple

#  The folder of the repository: this file lies in its 'bin'.
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
#  The test of every class: run apart, by its own settings.
APART = ('test_library_walk',)
#  How many of the last lines of a program are shown where it fails.
SHOWN = 25
#  What a file says whose package this Qt has not, as it is brought in.
ABSENT = 'unittest.case.SkipTest:'


def readArguments(args: List[str]) -> Tuple[Dict[str, str], List[str]]:
  """
  Gives what the command line says: the value of each option, 'jobs' and
  'limit' always among them, and the names of the test files.

  Raises
  ------

  SystemExit
    An option has no value, or a number is none above 0.
  """
  options, names = {'jobs': '1', 'limit': '300'}, []
  rest = [*args]
  while rest:
    arg = rest.pop(0)
    if arg not in ('--jobs', '--limit', '--log', '--said'):
      names.append(arg)
      continue
    if not rest:
      raise SystemExit("'%s' takes a value" % arg)
    options[arg[2:]] = rest.pop(0)
  for name in ('jobs', 'limit'):
    if not options[name].isdigit() or int(options[name]) < 1:
      raise SystemExit("'--%s' takes a whole number above 0" % name)
  return options, names


def findAll() -> List[str]:
  """Gives every test file of 'tests' and of the folders in it, as
  'tests.QtCore.test_q_timer', those of 'tests' itself first."""
  found = []
  for folder, folders, files in os.walk(os.path.join(ROOT, 'tests')):
    folders[:] = sorted(
        name for name in folders
        if os.path.isfile(os.path.join(folder, name, '__init__.py')))
    before = os.path.relpath(folder, ROOT).split(os.sep)
    found.extend('.'.join([*before, name[:-3]]) for name in sorted(files)
                 if name.startswith('test_') and name.endswith('.py'))
  return found


def findModules(names: List[str]) -> List[str]:
  """
  Gives the modules to run, as 'tests.test_cute_signal': those named, those
  in a folder named, or all but those run apart.

  Raises
  ------

  SystemExit
    A name is no test file and no folder of 'tests'.
  """
  known, modules = findAll(), []
  if not names:
    apart = ['tests.%s' % name for name in APART]
    return [module for module in known if module not in apart]
  for name in names:
    stem = name[:-3] if name.endswith('.py') else name
    stem = stem.replace(os.sep, '.').replace('/', '.').strip('.')
    stem = stem if stem.startswith('tests.') else 'tests.%s' % stem
    found = [module for module in known
             if module == stem or module.startswith('%s.' % stem)]
    if not found:
      raise SystemExit("'%s' is no test file of 'tests'" % name)
    modules.extend(module for module in found if module not in modules)
  return modules


def endAll(program: subprocess.Popen) -> None:
  """Ends a program and all it started."""
  if os.name == 'nt':
    subprocess.call(
        ['taskkill', '/F', '/T', '/PID', str(program.pid)],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
  else:
    try:
      os.killpg(program.pid, signal.SIGKILL)
    except (ProcessLookupError, PermissionError):
      #  Nothing of it is left: macOS says so by the second.
      pass
  program.wait()


def runModule(module: str, limit: int) -> Tuple[str, bool, str]:
  """Runs one test file in a program of its own, and gives its module,
  whether it passed, and everything its program wrote."""
  env = dict(os.environ)
  paths = [os.path.join(ROOT, 'bin'), os.path.join(ROOT, 'src')]
  if env.get('PYTHONPATH'):
    paths.append(env['PYTHONPATH'])
  env['PYTHONPATH'] = os.pathsep.join(paths)
  env.setdefault('QT_QPA_PLATFORM', 'offscreen')
  home = tempfile.mkdtemp()
  try:
    for name in ('TMPDIR', 'TEMP', 'TMP'):
      env[name] = home
    if os.name != 'nt':
      env['HOME'] = env['XDG_RUNTIME_DIR'] = home
    #  Into a file: a program that a test left behind would hold a pipe.
    with tempfile.TemporaryFile() as said:
      ran = subprocess.Popen(
          [sys.executable, '-B', '-X', 'faulthandler', '-m', 'unittest',
           module], cwd=ROOT, env=env, stdout=said,
          stderr=subprocess.STDOUT, start_new_session=os.name != 'nt')
      late = ''
      try:
        ran.wait(limit)
      except subprocess.TimeoutExpired:
        late = '\nit took longer than %d seconds and was ended' % limit
      endAll(ran)
      said.seek(0)
      written = said.read().decode(errors='replace') + late
  finally:
    #  What a program left open there Windows does not remove.
    shutil.rmtree(home, ignore_errors=True)
  lines = written.rstrip().splitlines()
  last = lines[-1] if lines else ''
  passed = ran.returncode == 0 and last.startswith('OK')
  if last.startswith(ABSENT):
    passed = True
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
  options, names = readArguments(sys.argv[1:])
  log, folder = options.get('log'), options.get('said')
  modules = findModules(names)
  if folder:
    os.makedirs(folder, exist_ok=True)
  began = time.time()
  results = dict()
  with ThreadPoolExecutor(max_workers=int(options['jobs'])) as pool:
    waiting = [pool.submit(runModule, module, int(options['limit']))
               for module in modules]
    for future in as_completed(waiting):
      module, passed, written = future.result()
      results[module] = (passed, written)
      if not passed:
        print('=== %s does not pass; its last lines:' % module)
        print('\n'.join(written.rstrip().splitlines()[-SHOWN:]))
        if folder:
          path = os.path.join(folder, '%s.txt' % module)
          with open(path, 'w', encoding='utf-8') as file:
            file.write(written)
      print(showProgress(len(results), len(modules), began), flush=True)
  if log:
    with open(log, 'w', encoding='utf-8') as file:
      for module in modules:
        lines = results[module][1].rstrip().splitlines()
        file.write('%s %s\n' % (module, lines[-1] if lines else ''))
  failing = [module for module in modules if not results[module][0]]
  lasts = [(results[module][1].rstrip().splitlines() or [''])[-1]
           for module in modules if results[module][0]]
  skipping = sum('skipped' in last or last.startswith(ABSENT)
                 for last in lasts)
  print('%d of %d test files pass (%d of them skip something), in %s' % (
      len(modules) - len(failing), len(modules), skipping,
      showTime(time.time() - began)))
  for module in failing:
    print('does not pass: %s' % module)
  return 1 if failing else 0


if __name__ == '__main__':
  sys.exit(main())
