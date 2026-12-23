"""
The walk of the whole library: every class file of every part of
cutienator is brought in, every cute class in it is made with no
arguments, and every function its body declares is called with no
arguments; 'library_walk.py' beside this file does it, one program for
each class file, and says how it works. Here the programs are started,
several at once, and what they said is judged:

- every class file is brought in, and every name every part's
  '__init__.py' lists is there;
- every ritual a class file names is listed by a sigil file, and none
  was refused by the compiler or the linker of this machine;
- no call ends the program or hangs, at the call or as its object is
  removed, and no program ends badly once its walk is done;
- no call raises anything but what says it takes arguments, is a stub,
  is abstract, cannot be made from Python, or is refused in words.

Qt ends the program itself in many of these calls: an object made of
nothing holds nullptr, and 'QString().back()' reads through it in C++
as well. 'library_twin.py' beside this file finds those: it writes the
C++ twin of each call that ended its program, runs it, and lists how
it ended in 'library_walk_qt_ends.json'. The walk leaves out the calls
whose twin ends or hangs too; a call whose twin comes back, or that
C++ refuses to compile, fails the test, as one with no twin does.

A call that takes arguments reaches no C++: the walk does not cover
it, and says how many there are. So this is the floor under the whole
library, not the test of each function; the tests written by hand are
that.

It takes about two seconds of one core for each class file, some
2,100 of them: four minutes on thirty cores, over an hour on one. It
runs as many programs at once as the cores this program may use, so
'taskset -c 7' makes it one. The environment says more:

  CUTIE_LIBRARY_WALK=0      leaves the walk out (the tests are skipped)
  CUTIE_WALK_WORKERS=30     the programs run at once
  CUTIE_WALK_PARTS=QtCore,QtGui   walks these parts only
  CUTIE_WALK_OUT=walk.json  where everything found is written; without
                            it, 'cutienator_library_walk.json' in the
                            folder of temporary files
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple

#  The program walking one class file.
WALK = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), 'library_walk.py',
)

#  The seconds a program may stay silent before it is taken to hang.
SILENCE = 60

#  The times one class file is started again after a call ended its
#  program or hung, before the rest of it is given up.
RESTARTS = 40

#  The seconds the survey may take.
SURVEY_TIME = 900

#  How the C++ twin of each call ended that once ended its program or
#  hung in the walk: written by 'library_twin.py' beside this file.
QT_ENDS = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), 'library_walk_qt_ends.json',
)


def _readQtEnds() -> Dict[Tuple[str, str, str], str]:
  """
  Gives how the C++ twin of each call in 'QT_ENDS' ended, by the part,
  the class and the function ('*' for making an object): 'ends: ...'
  or 'hangs' where Qt does the same in C++, 'comes back' where the
  twin comes back, 'refused: ...' where the compiler refuses the twin.
  Empty where the file is not there.
  """
  try:
    with open(QT_ENDS, encoding='utf-8') as file:
      held = json.load(file)
  except FileNotFoundError:
    return dict()
  ends = dict()
  for entry in (*held['ends'], *held['hangs'], *held['refused']):
    ends[(entry[0], entry[1], entry[2])] = entry[3]
  for entry in held['comesBack']:
    ends[(entry[0], entry[1], entry[2])] = 'comes back'
  return ends


def _isQtsOwn(ended: Optional[str]) -> bool:
  """Says whether a twin that ended so shows the end to be Qt's own
  doing: it ended its program too, or hung too."""
  if ended is None:
    return False
  return True if ended.startswith('ends') or ended == 'hangs' else False


def _findSourceFolder() -> str:
  """Gives the folder holding the package 'cutienator'."""
  import cutienator
  package = os.path.dirname(os.path.abspath(cutienator.__file__))
  return os.path.dirname(package)


def _createEnvironment(home: str) -> Dict[str, str]:
  """
  Gives the environment of a walking program: Python finds cutienator
  and worktoy by whole paths, since the program runs in another folder,
  and the home folder is one of its own.

  Parameters
  ----------

  home : str
    The home folder of the program.
  """
  import worktoy
  paths = [_findSourceFolder()]
  paths.append(os.path.dirname(os.path.dirname(
      os.path.abspath(worktoy.__file__))))
  for path in os.environ.get('PYTHONPATH', '').split(os.pathsep):
    if path and os.path.abspath(path) not in paths:
      paths.append(os.path.abspath(path))
  environment = dict(os.environ)
  environment['PYTHONPATH'] = os.pathsep.join(paths)
  environment['HOME'] = home
  environment['XDG_RUNTIME_DIR'] = os.path.join(home, 'run')
  environment['QT_QPA_PLATFORM'] = 'offscreen'
  environment['QTWEBENGINE_DISABLE_SANDBOX'] = '1'
  environment['PYTHONFAULTHANDLER'] = '1'
  return environment


def _readTail(path: str) -> str:
  """Gives the end of what a program wrote to the standard error, on
  one line: 600 letters from where Python says what ended it, or the
  last 600 where it does not; '' when the file cannot be read."""
  try:
    with open(path, 'rb') as file:
      text = file.read().decode('utf-8', 'replace')
  except OSError:
    return ''
  start = text.rfind('Fatal Python error')
  if start < 0:
    return ' '.join(text[-600:].split())
  return ' '.join(text[start:start + 600].split())


def _runOnce(
    arguments: List[str],
    skip: List[str],
    silence: int,
) -> Dict[str, Any]:
  """
  Runs the walking program once and gives every line it said, the code
  it ended with, whether it was stopped for hanging, and the end of
  what it wrote to the standard error.

  Parameters
  ----------

  arguments : List[str]
    What the program is started with, after its own path.

  skip : List[str]
    The calls it is not to make, sent on its standard input.

  silence : int
    The seconds it may stay silent before it is stopped.
  """
  with tempfile.TemporaryDirectory(prefix='cutie_walk_') as folder:
    home = os.path.join(folder, 'home')
    work = os.path.join(folder, 'work')
    os.makedirs(os.path.join(home, 'run'), mode=0o700)
    os.makedirs(work)
    errors = os.path.join(folder, 'errors.txt')
    with open(errors, 'wb') as errorFile:
      program = subprocess.Popen(
          [sys.executable, '-B', WALK, *arguments],
          stdin=subprocess.PIPE, stdout=subprocess.PIPE,
          stderr=errorFile, cwd=work, env=_createEnvironment(home),
      )
      hung = []

      def stop() -> None:
        """Stops the program for hanging."""
        hung.append(True)
        program.kill()

      watch = threading.Timer(silence, stop)
      watch.start()
      lines = []
      try:
        program.stdin.write(json.dumps(skip).encode('utf-8'))
        program.stdin.close()
        for line in program.stdout:
          watch.cancel()
          watch = threading.Timer(silence, stop)
          watch.start()
          try:
            lines.append(json.loads(line))
          except ValueError:
            continue
        code = program.wait()
      finally:
        watch.cancel()
        program.stdout.close()
    return dict(
        lines=lines, code=code, hung=bool(hung), tail=_readTail(errors),
    )


def _walkFile(partName: str, stem: str) -> Dict[str, Any]:
  """
  Walks one class file to its end, starting its program again after
  each call that ended it or hung, and gives what was found.

  Parameters
  ----------

  partName : str
    The part of Qt, as 'QtCore'.

  stem : str
    The name of the class file without its ending.

  Returns
  -------

  Dict[str, Any]
    'classes', the classes walked; 'calls', each call as its class,
    its function and the word for what it did, with what was raised
    (an object that could be made is made again after each new start,
    and listed once);
    'deaths', each call that ended the program or hung, with the
    phase ('call' or 'removal'), 'hung' or the code, and the end of
    the standard error; 'broken', what kept the walk from running;
    'ending', the code the program ended with once its walk was done.
  """
  found = dict(
      part=partName, stem=stem, classes=[], calls=[], deaths=[],
      broken=None, ending=0,
  )
  skip = [
    '%s\t%s' % (key[1], key[2]) for key, ended in _readQtEnds().items()
    if key[0] == partName and _isQtsOwn(ended)
  ]
  seen = set()
  for _ in range(RESTARTS + 1):
    ran = _runOnce([partName, stem], skip, SILENCE)
    pending, over = None, False
    for line in ran['lines']:
      if 'classes' in line:
        found['classes'] = line['classes']
      elif 'broken' in line:
        found['broken'] = '%s: %s' % (line['broken'], line['said'])
      elif 'step' in line:
        pending, over = line['step'], False
      elif 'over' in line:
        over = True
        name = '\t'.join(line['over'])
        if name not in seen:
          seen.add(name)
          found['calls'].append((*line['over'], line['out'], line['said']))
        if line['over'][1] != '*' or line['out'] != 'ok':
          skip.append(name)
      elif 'free' in line:
        pending = None
      elif 'end' in line:
        found['ending'] = 'hung' if ran['hung'] else ran['code']
        if found['ending']:
          found['endingTail'] = ran['tail']
        return found
    if found['broken'] is not None:
      return found
    if pending is None:
      how = 'hung' if ran['hung'] else ran['code']
      found['broken'] = 'the program ended (%s) outside a call: %s' % (
          how, ran['tail'])
      return found
    found['deaths'].append((
        *pending, 'removal' if over else 'call',
        'hung' if ran['hung'] else ran['code'], ran['tail'],
    ))
    if not over:
      skip.append('\t'.join(pending))
  found['broken'] = 'given up after %d starts' % (RESTARTS + 1)
  return found


def _findClassFiles() -> List[Tuple[str, str]]:
  """Gives every class file of cutienator as its part and its name
  without the ending, of the parts 'CUTIE_WALK_PARTS' names or of all.
  A file in the package of a namespace inside a part is named with
  that package and a dot, as 'QQmlSA._binding' of QtQmlCompiler, which
  is how Python names it after the part."""
  root = os.path.join(_findSourceFolder(), 'cutienator')
  wanted = [
    name for name in os.environ.get('CUTIE_WALK_PARTS', '').split(',')
    if name
  ]
  files = []
  for partName in sorted(os.listdir(root)):
    folder = os.path.join(root, partName)
    if not partName.startswith('Qt') or not os.path.isdir(folder):
      continue
    if wanted and partName not in wanted:
      continue
    for here, inner, names in os.walk(folder):
      inner[:] = sorted(name for name in inner if name != '__pycache__')
      for fileName in sorted(names):
        if fileName.endswith('.py') and fileName != '__init__.py':
          path = os.path.relpath(os.path.join(here, fileName), folder)
          files.append((partName, path[:-3].replace(os.sep, '.')))
  return files


def _countWorkers() -> int:
  """Gives the number of programs to run at once: what
  'CUTIE_WALK_WORKERS' says, or the cores this program may use."""
  said = os.environ.get('CUTIE_WALK_WORKERS', '')
  if said:
    return max(1, int(said))
  try:
    return max(1, len(os.sched_getaffinity(0)))
  except AttributeError:
    return max(1, os.cpu_count() or 1)


class LibraryWalkTest(unittest.TestCase):
  """Walks every class file of cutienator once and judges what the
  walk found."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  What the walk found, one entry for each class file.
  __walked_files__ = None  # type: Optional[List[Dict[str, Any]]]

  #  What the survey said, line by line, and how its program ended.
  __survey_lines__ = None  # type: Optional[List[Dict[str, Any]]]
  __survey_ending__ = None  # type: Any

  #  Where everything found is written.
  __report_file__ = None  # type: Optional[str]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """Runs the survey and the walk of every class file, and writes
    everything found to the report file."""
    if os.environ.get('CUTIE_LIBRARY_WALK', '1') == '0':
      raise unittest.SkipTest("CUTIE_LIBRARY_WALK=0 leaves the walk out")
    files = _findClassFiles()
    with ThreadPoolExecutor(_countWorkers()) as pool:
      survey = pool.submit(_runOnce, ['--survey'], [], SURVEY_TIME)
      walks = [pool.submit(_walkFile, *entry) for entry in files]
      cls.__walked_files__ = [walk.result() for walk in walks]
      ran = survey.result()
    cls.__survey_lines__ = ran['lines']
    ended = any('end' in line for line in ran['lines'])
    cls.__survey_ending__ = None if ended and not ran['code'] else (
        'hung' if ran['hung'] else ran['code'], ran['tail'])
    cls.__report_file__ = os.environ.get('CUTIE_WALK_OUT', '') or (
        os.path.join(tempfile.gettempdir(), 'cutienator_library_walk.json'))
    with open(cls.__report_file__, 'w', encoding='utf-8') as file:
      json.dump(dict(
          files=cls.__walked_files__, survey=cls.__survey_lines__,
          surveyEnding=cls.__survey_ending__, counts=cls._count(),
      ), file, indent=1)

  @classmethod
  def _count(cls) -> Dict[str, int]:
    """Gives how many class files and classes were walked, and how many
    calls did what."""
    counts = dict(files=len(cls.__walked_files__), classes=0, deaths=0)
    for found in cls.__walked_files__:
      counts['classes'] += len(found['classes'])
      counts['deaths'] += len(found['deaths'])
      for call in found['calls']:
        word = 'made:%s' % call[2] if call[1] == '*' else call[2]
        counts[word] = counts.get(word, 0) + 1
    return counts

  def _refuse(self, what: str, entries: List[Any]) -> None:
    """
    Fails the test when there are entries, naming how many, the first
    forty of them, and the report file holding them all.

    Parameters
    ----------

    what : str
      What the entries are.

    entries : List[Any]
      What was found, each a tuple of words.
    """
    if not entries:
      return
    shown = '\n'.join(
        '  %s' % ' | '.join(str(word)[:300] for word in entry)
        for entry in entries[:40]
    )
    infoSpec = """%d %s; the first of them:\n%s\nEverything found is in
    '%s'."""
    self.fail(infoSpec % (len(entries), what, shown, self.__report_file__))

  def _surveyed(self, key: str) -> List[Dict[str, Any]]:
    """Gives the lines of the survey holding one key, and fails when
    the survey did not come to its end."""
    if self.__survey_ending__ is not None:
      self.fail('The survey did not come to its end: %s' % (
          self.__survey_ending__,))
    return [line for line in self.__survey_lines__ if key in line]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  TESTS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_walk_covers_the_library(self) -> None:
    """The walk found class files, made objects and called functions:
    an empty walk would pass every other test."""
    counts = self._count()
    whole = not os.environ.get('CUTIE_WALK_PARTS', '')
    self.assertGreater(counts['files'], 1000 if whole else 0, counts)
    self.assertGreater(counts['classes'], 1000 if whole else 0, counts)
    self.assertGreater(counts.get('made:ok', 0), 300 if whole else 0, counts)
    self.assertGreater(counts.get('ok', 0), 5000 if whole else 0, counts)

  def test_every_class_file_is_walked(self) -> None:
    """Every class file is brought in and walked to its end."""
    self._refuse('class files were not walked to the end', [
      (found['part'], found['stem'], found['broken'])
      for found in self.__walked_files__ if found['broken'] is not None
    ])

  def test_every_listed_name_is_there(self) -> None:
    """Every name every part's '__init__.py' lists can be had."""
    entries = []
    for line in self._surveyed('part'):
      if 'broken' in line:
        entries.append((line['part'], '(the part)', line['broken']))
        continue
      for name, said in line['failed']:
        entries.append((line['part'], name, said))
    self._refuse("names a part's '__init__.py' lists cannot be had", entries)

  def test_every_ritual_named_is_listed(self) -> None:
    """Every ritual a class file names is listed by a sigil file, but for
    the one of HTTP, which is deferred (the ledger's P60)."""
    entries = []
    for line in self._surveyed('rituals'):
      if 'broken' in line:
        entries.append((line['rituals'], '(the part)', line['broken']))
        continue
      for fileName, name in line['unlisted']:
        if name.startswith('ritual_ZN11QHttpServer12sendResponseEO'):
          continue
        entries.append((line['rituals'], fileName, name))
    self._refuse('rituals named by class files are listed by no sigil file',
                 entries)

  def test_no_ritual_named_was_refused(self) -> None:
    """No ritual a class file names was refused by the compiler or the
    linker of this machine."""
    entries = []
    for line in self._surveyed('rituals'):
      for fileName, name, said in line.get('refused', ()):
        entries.append((line['rituals'], fileName, name, said))
    self._refuse('rituals named by class files were left out by Summon',
                 entries)

  def _findDeaths(self, hung: bool) -> List[Any]:
    """Gives the calls that ended their program, or those that hung,
    each with how its C++ twin ended where 'QT_ENDS' knows it."""
    twins = _readQtEnds()
    deaths = []
    for found in self.__walked_files__:
      for death in found['deaths']:
        if (death[3] == 'hung') is not hung:
          continue
        twin = twins.get((found['part'], death[0], death[1]), None)
        said = 'no twin yet: run library_twin.py' if twin is None else (
            'its C++ twin %s' % twin)
        deaths.append((found['part'], *death[:4], said, death[4]))
    return deaths

  def test_no_call_ends_the_program(self) -> None:
    """No call ends its program, at the call or as its object goes,
    but those Qt ends in C++ too, which the walk leaves out."""
    self._refuse('calls ended the program', self._findDeaths(False))

  def test_no_call_hangs(self) -> None:
    """No call stays silent for longer than 'SILENCE' seconds, but
    those that wait for ever in C++ too, which the walk leaves out."""
    self._refuse('calls hung', self._findDeaths(True))

  def test_the_twins_are_current(self) -> None:
    """Every call 'QT_ENDS' lists is still a call of the walk: a class
    or a function that is gone leaves no entry behind."""
    walked = dict()
    for found in self.__walked_files__:
      walked.setdefault(found['part'], set()).update(found['classes'])
    self._refuse("calls of the file of Qt's ends name no class walked", [
      key for key in sorted(_readQtEnds())
      if key[0] in walked and key[1] not in walked[key[0]]
    ])

  def test_no_call_raises_unexpectedly(self) -> None:
    """A call with no arguments comes back, or says that it takes
    arguments, is a stub, is abstract, cannot be made from Python, or
    is refused in words; it raises nothing else."""
    self._refuse('calls raised something unexpected', [
      (found['part'], *call) for found in self.__walked_files__
      for call in found['calls'] if call[2] == 'raised'
    ])

  def test_every_program_ends_well(self) -> None:
    """Each walking program ends with code 0 once its walk is done:
    nothing breaks as Python and Qt go."""
    self._refuse('walking programs ended badly after their walk', [
      (found['part'], found['stem'], found['ending'],
       found.get('endingTail', ''))
      for found in self.__walked_files__ if found['ending']
    ])
