"""
Tells which calls of the walk of the library end the program by Qt's
own doing: for each call that ended its program or hung in the walk
('test_library_walk'), it writes the same call in C++, a twin, compiles
it against Qt, runs it, and notes how the twin ended.

  python library_twin.py WALK_REPORT library_walk_qt_ends.json

WALK_REPORT is the file the walk wrote ('CUTIE_WALK_OUT'). The twin of
'QString().back()' is

  QString *made = new QString(); (void) made->back(); delete made;

(with 'made' seen as 'const QString *' where Qt declares the function
for such an object, as a ritual calls it)

under a QApplication. The object is made as a ritual makes it, and
the twin is compiled as the rituals are: by Summon's own command for
the part, so with access control off, since a ritual may call what
C++ keeps protected. Where making the object alone ended the program,
the twin makes the object alone, and the calls on it are left out:
they never got that far. Each twin ends one of four ways:

- 'ends': the twin ends its program too, by a signal or by leaving
  before the call is over. Qt does that itself, as it reads through
  the nullptr an object made of nothing holds: no fault of cutienator.
- 'hangs': the twin does not come back within 'TWIN_TIME' seconds
  either, as 'QSemaphore().acquire()' waits for ever.
- 'comes back': the twin comes back, so the end of the program is
  cutienator's own doing.
- 'refused': the compiler refuses the twin, so C++ cannot make that
  call at all, and Python should not make it either.

The file it writes lists all four, and keeps the calls it listed
before under 'ends' and 'hangs'. 'test_library_walk' reads it and
leaves the calls under 'ends' and 'hangs' out of the walk; a call
under 'comes back' or 'refused', and a call the file does not know,
fails that test.

It needs the compiler and Qt's headers, as Summon does, so it runs
where Summon runs, by hand, after the walk found new ends. It runs as
many compilers at once as the cores it may use.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
import json
import os
import platform
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple

  Key = Tuple[str, str, str]

#  The seconds a twin may run before it is taken to hang.
TWIN_TIME = 75

#  The C++ of the calls a cute function makes with no arguments where
#  Qt's function takes some: the cute function makes them itself.
HAND_CALLS = {
  'glGetPolygonStipple':
    'GLubyte mask[128]; made->glGetPolygonStipple(mask);',
  'cursorToX': 'int at = 0; (void) made->cursorToX(&at);',
}

#  The C++ every twin starts with: 'take' makes a call and copies what
#  it gives where C++ can copy that, as a ritual gives Python a copy.
#  The copy is what reads through the nullptr of a function giving a
#  reference into an object made of nothing.
TAKE = (
  'template <typename F> void take(F call) {',
  '  using Given = std::decay_t<decltype(call())>;',
  '  if constexpr (std::is_void_v<Given>) {',
  '    call();',
  '  } else if constexpr (std::is_copy_constructible_v<Given>) {',
  '    Given *copy = new Given(call());',
  '    delete copy;',
  '  } else {',
  '    (void) call();',
  '  }',
  '}',
)

#  What a twin prints once its call is over.
CAME_BACK = 'the call came back'


def _readEnds(reportFile: str) -> Tuple[Dict[Any, List[str]], set]:
  """
  Gives the calls of the walk to twin: for each part and class file,
  the names as the walk has them, the class and the function with a
  tab between; and, apart, the suspects among them.

  A call to twin ended its program or hung. Where a program ended
  badly only after its walk, as Python and Qt went, any call that came
  back may be why, as 'QThread().start()' leaves a thread running that
  Qt refuses to remove: each call of that class file that came back is
  a suspect, twinned too, and listed only where its twin ends.

  Parameters
  ----------

  reportFile : str
    The file the walk wrote.
  """
  with open(reportFile, encoding='utf-8') as file:
    report = json.load(file)
  ends = dict()  # type: Dict[Tuple[str, str], List[str]]
  suspects = set()
  for found in report['files']:
    names = []
    unmade = [death[0] for death in found['deaths'] if death[1] == '*']
    for death in found['deaths']:
      if death[0] in unmade and death[1] != '*':
        continue
      name = '%s\t%s' % (death[0], death[1])
      if name not in names:
        names.append(name)
    if found['ending']:
      for call in found['calls']:
        name = '%s\t%s' % (call[0], call[1])
        if call[2] == 'ok' and name not in names:
          names.append(name)
          suspects.add((found['part'], call[0], call[1]))
    if names:
      ends[(found['part'], found['stem'])] = names
  return ends, suspects


def _readEarlier(outFile: str) -> List[List[str]]:
  """Gives the calls the file of twins lists, as it is before this run,
  whose twin ended its program or hung, each as the part, the class,
  the function and how its twin ended; none where the file is not
  there. Those not twinned again are kept: the walk leaves them out,
  so its report cannot hold them. A call whose twin came back, or that
  the compiler refused, is walked each time: it is in the report as
  long as it ends its program, and is forgotten once it does not."""
  try:
    with open(outFile, encoding='utf-8') as file:
      held = json.load(file)
  except FileNotFoundError:
    return []
  return [*held['ends'], *held['hangs']]


def _findClass(partName: str, stem: str, qualName: str) -> type:
  """Gives the cute class of that qualified name in a class file."""
  module = importlib.import_module('cutienator.%s.%s' % (partName, stem))
  held = module  # type: Any
  for word in qualName.split('.'):
    held = vars(held)[word]
  return held


def _writeCall(qtClass: str, name: str, how: str, number: int) -> List[str]:
  """
  Gives the C++ of one call of the walk: the lines of what it needs
  before 'main', and last the line of the call itself.

  A function of an object is called as a ritual calls it: through the
  object as C++ may not change it ('const') where Qt declares the
  function so, since a cute function of two such forms calls that one;
  else through the object as it is. The two templates written before
  'main' choose: the compiler leaves out the first where the function
  cannot be called on such an object.

  Parameters
  ----------

  qtClass : str
    The class as C++ names it.

  name : str
    The function as the cute class names it, or '*' for making an
    object alone.

  how : str
    'static', 'bound' or 'signal', as the walk calls it.

  number : int
    The number of the call in its twin, which names its templates.
  """
  cppName = name[:-1] if name.endswith('_') else name
  if how == 'static':
    return ['(void) %s::%s();' % (qtClass, cppName)]
  make = '%s *made = new %s();' % (qtClass, qtClass)
  if name == '*' or how == 'signal':
    return ['%s delete made;' % make]
  if name in HAND_CALLS:
    return ['%s %s delete made;' % (make, HAND_CALLS[name])]
  call = 'call_%d' % number
  return [
    'template <typename T> auto %s(const T *seen, T *, int)' % call,
    '    -> decltype((void) seen->%s(), void()) {' % cppName,
    '  take([&]() -> decltype(auto) { return seen->%s(); });' % cppName,
    '}',
    'template <typename T> void %s(const T *, T *made, long) {' % call,
    '  take([&]() -> decltype(auto) { return made->%s(); });' % cppName,
    '}',
    '%s %s(static_cast<const %s *>(made), made, 0); delete made;' % (
        make, call, qtClass),
  ]


def _writeTwin(
    headers: List[str],
    calls: List[Tuple[str, List[str]]],
) -> str:
  """
  Gives the text of a twin: a program that makes the call its first
  argument names and prints 'CAME_BACK' once the call is over.

  Parameters
  ----------

  headers : List[str]
    The headers it reads.

  calls : List[Tuple[str, List[str]]]
    Each call as the word naming it and its C++, as '_writeCall'
    gives it.
  """
  lines = ['#include <%s>' % header for header in headers]
  lines += [
    '#include <QtWidgets/QApplication>',
    '#include <cstdio>',
    '#include <cstring>',
    '#include <type_traits>',
    *TAKE,
  ]
  for _, call in calls:
    lines += call[:-1]
  lines += [
    'int main(int argc, char **argv) {',
    '  QApplication application(argc, argv);',
    '  const char *which = argc > 1 ? argv[1] : "";',
  ]
  for word, call in calls:
    lines += [
      '  if (!std::strcmp(which, "%s")) {' % word,
      '    { %s }' % call[-1],
      '    std::puts("%s"); std::fflush(stdout);' % CAME_BACK,
      '    return 0;',
      '  }',
    ]
  lines += ['  return 9;', '}', '']
  return '\n'.join(lines)


def _findHeaders(
    headerFolder: str,
    partName: str,
    qtClass: str,
) -> List[str]:
  """Gives the headers a twin reads: the one of the whole part, and
  the one of the class where Qt has one by its name."""
  headers = []
  for header in (
      '%s/%s' % (partName, partName),
      '%s/%s' % (partName, qtClass.split('::')[0]),
      '%s/%s' % (partName, qtClass.split('::')[-1]),
  ):
    if os.path.isfile(os.path.join(headerFolder, header)):
      if header not in headers:
        headers.append(header)
  return headers


def _build(
    partName: str,
    text: str,
    folder: str,
    stem: str,
) -> Optional[str]:
  """
  Compiles and joins one twin, and gives None, or what the compiler or
  the linker said where it refused.

  Parameters
  ----------

  partName : str
    The part of Qt the class is of.

  text : str
    The text of the twin.

  folder : str
    The folder the twin is written and built in.

  stem : str
    The name of its files without an ending.
  """
  from cutienator.occult import Rituals
  summon = Rituals.createPartSummon(partName)
  source = os.path.join(folder, '%s.cpp' % stem)
  with open(source, 'w', encoding='utf-8') as file:
    file.write(text)
  objectFile = os.path.join(folder, '%s.o' % stem)
  command = list(summon._getCompileCommand(source, objectFile, 'c++17'))
  if '-include-pch' in command:
    at = command.index('-include-pch')
    del command[at:at + 2]
  command[command.index('-O2')] = '-O0'
  ran = subprocess.run(
      command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
  if ran.returncode:
    return _firstError(ran.stdout.decode('utf-8', 'replace'))
  shared = []
  for part in (partName, 'QtWidgets', 'QtGui', 'QtCore'):
    for path in Rituals.getPartSharedObjects(part):
      if path not in shared:
        shared.append(path)
  qtFolder = summon.getQtSharedObjectFolder()
  ran = subprocess.run(
      ['clang++', objectFile, '-o', os.path.join(folder, stem),
       '-Wl,-rpath,%s' % qtFolder, '-Wl,--allow-shlib-undefined', *shared],
      stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
  if ran.returncode:
    return _firstError(ran.stdout.decode('utf-8', 'replace'))
  return None


def _firstError(said: str) -> str:
  """Gives the first line of what a compiler said that names an error,
  or the first 200 letters where none does."""
  for line in said.splitlines():
    if 'error' in line:
      return ' '.join(line.split())[:300]
  return ' '.join(said.split())[:200]


def _run(program: str, word: str, folder: str) -> str:
  """
  Runs one call of a twin and gives how it ended: 'comes back', 'hangs',
  or 'ends' with the signal or the code.

  Parameters
  ----------

  program : str
    The twin.

  word : str
    The word naming the call.

  folder : str
    An empty folder the call runs in, with a home folder of its own.
  """
  home = os.path.join(folder, 'home')
  os.makedirs(os.path.join(home, 'run'), mode=0o700, exist_ok=True)
  work = os.path.join(folder, 'work_%s' % word.replace('*', 'make'))
  os.makedirs(work, exist_ok=True)
  environment = dict(os.environ)
  environment.update(
      HOME=home, XDG_RUNTIME_DIR=os.path.join(home, 'run'),
      QT_QPA_PLATFORM='offscreen', QTWEBENGINE_DISABLE_SANDBOX='1',
  )
  try:
    ran = subprocess.run(
        [program, word], cwd=work, env=environment, timeout=TWIN_TIME,
        stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
  except subprocess.TimeoutExpired:
    return 'hangs'
  if CAME_BACK in ran.stdout.decode('utf-8', 'replace'):
    return 'comes back'
  if ran.returncode < 0:
    return 'ends: signal %d' % -ran.returncode
  return 'ends: code %d before the call was over' % ran.returncode


def twinFile(partName: str, stem: str, names: List[str]) -> List[List[str]]:
  """
  Builds and runs the twins of the calls of one class file.

  Parameters
  ----------

  partName : str
    The part of Qt.

  stem : str
    The class file without its ending.

  names : List[str]
    The calls, each as its class and its function with a tab between.

  Returns
  -------

  List[List[str]]
    Each call as the part, the class, the function and how its twin
    ended; 'refused' comes with what the compiler said.
  """
  sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
  from library_walk import _findNames
  from cutienator.occult import Rituals
  headerFolder = Rituals.createPartSummon(partName).getQtHeaderFolder()
  found = []
  byClass = dict()  # type: Dict[str, List[str]]
  for name in names:
    qualName, function = name.split('\t')
    byClass.setdefault(qualName, []).append(function)
  with tempfile.TemporaryDirectory(prefix='cutie_twin_') as folder:
    for number, (qualName, functions) in enumerate(byClass.items()):
      cuteClass = _findClass(partName, stem, qualName)
      qtClass = vars(cuteClass)['__qt_class__']
      hows = dict(_findNames(cuteClass))
      headers = _findHeaders(headerFolder, partName, qtClass)
      calls = [
        (name, _writeCall(qtClass, name, hows.get(name, 'bound'), index))
        for index, name in enumerate(functions)
      ]
      groups = [calls]
      twin = '%s_%d' % (stem, number)
      if _build(partName, _writeTwin(headers, calls), folder, twin):
        groups = [[call] for call in calls]
      for index, group in enumerate(groups):
        one = twin if len(groups) == 1 else '%s_%d' % (twin, index)
        refused = None
        if len(groups) > 1:
          refused = _build(partName, _writeTwin(headers, group), folder, one)
        for word, _ in group:
          if refused is not None:
            ended = 'refused: %s' % refused
          else:
            ended = _run(os.path.join(folder, one), word, folder)
          found.append([partName, qualName, word, ended])
  return found


def main(*args: str) -> int:
  """Builds and runs the twin of every call that ended its program in
  the walk, and writes how each twin ended; gives the code the program
  ends with."""
  if len(args) != 2:
    sys.stderr.write('%s\n' % __doc__)
    return 2
  reportFile, outFile = args
  ends, suspects = _readEnds(reportFile)
  try:
    workers = max(1, len(os.sched_getaffinity(0)))
  except AttributeError:
    workers = max(1, os.cpu_count() or 1)
  found, done = [], 0
  with ThreadPoolExecutor(workers) as pool:
    twins = [
      pool.submit(twinFile, partName, stem, names)
      for (partName, stem), names in sorted(ends.items())
    ]
    for (key, _), twin in zip(sorted(ends.items()), twins):
      try:
        found.extend(twin.result())
      except Exception as exception:
        said = ' '.join(str(exception).split())[:300]
        found.append([
          key[0], key[1], '(the class file)',
          'refused: %s: %s' % (type(exception).__name__, said),
        ])
      done += 1
      print('PROGRESS %d of %d class files' % (done, len(twins)), flush=True)
  found = [
    entry for entry in found
    if (*entry[:3],) not in suspects or entry[3].startswith('ends')
  ]
  twinned = {(*entry[:3],) for entry in found}
  for entry in _readEarlier(outFile):
    if (*entry[:3],) not in twinned:
      found.append(entry)
  sorted_ = dict(ends=[], hangs=[], comesBack=[], refused=[])
  for entry in sorted(found):
    if entry[3].startswith('ends'):
      sorted_['ends'].append(entry)
    elif entry[3] == 'hangs':
      sorted_['hangs'].append(entry)
    elif entry[3] == 'comes back':
      sorted_['comesBack'].append(entry[:3])
    else:
      sorted_['refused'].append(entry)
  from cutienator.QtCore import QLibraryInfo
  out = dict(
      system=platform.system(), qt=QLibraryInfo.version().toString(),
      **sorted_,
  )
  with open(outFile, 'w', encoding='utf-8') as file:
    json.dump(out, file, indent=1, sort_keys=True)
    file.write('\n')
  print({key: len(value) for key, value in sorted_.items()})
  return 0


if __name__ == '__main__':
  sys.exit(main(*sys.argv[1:]))
