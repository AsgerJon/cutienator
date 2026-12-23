"""
The program 'test_library_walk' starts once for each class file of
cutienator, and once more for the survey: it walks the cute classes of
one class file and says, line by line, what each call did.

  python library_walk.py QtCore _q_margins     walks one class file
  python library_walk.py --survey              the names and the rituals

Walking a class file: every cute class the file declares, the nested
ones too, is made with no arguments, and every function its class body
declares is called with no arguments, each on an object of its own. A
signal is connected to a Python function and disconnected again. What
a call did is one word:

- 'ok': it came back.
- 'args': it takes arguments, so nothing reached C++.
- 'stub': it raised NotImplementedError, as a stub does, or a ritual
  this machine has not.
- 'abstract': the class leaves abstract methods to a subclass.
- 'nomake': no ritual makes an object of the class from Python, or
  not with no arguments.
- 'refused': the cute function refused the call in words, with a
  TypeError, ValueError, RuntimeError, LookupError or OSError, as a
  function written by hand does where C++ would read through nullptr.
- 'raised': anything else it raised, with the exception: a fault in
  the class file.

Before each call it says 'step', after it 'over', and 'free' once the
object is gone. So when the program dies or hangs, the one who started
it knows at which call, and starts it again with that call on the list
of calls to skip, which it sends on the standard input.

The survey: every name every part's '__init__.py' lists is asked for,
and every ritual a class file names is looked up: a sigil file lists
it, and the target file of this machine offers it.

It runs in an empty folder of its own with a home folder of its own,
which the one who started it gives it: a call with no arguments may
write, as 'QDir().removeRecursively()' removes the folder it stands
in.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import gc
import importlib
import json
import os
import re
import sys
import types
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Iterator, List, Optional, Set, Tuple

#  The functions Python calls by a name of its own that take nothing
#  but the object.
DUNDERS = (
    '__len__', '__bool__', '__hash__', '__repr__', '__str__', '__iter__',
    '__copy__', '__neg__', '__pos__', '__invert__', '__abs__', '__int__',
    '__float__', '__index__',
)

#  What a cute function raises to refuse a call in words, as 'value()
#  of an iterator standing on nothing': these very classes, none based
#  on them. Anything else a call raises, as AttributeError, KeyError or
#  worktoy's MissingVariable, is a fault in the class file.
REFUSALS = (TypeError, ValueError, RuntimeError, LookupError, OSError)

#  The name of a ritual, and nothing more.
RITUAL_NAME = re.compile(r'ritual_[A-Za-z0-9_]+$')

#  Where the lines go: the standard output as it was at the start, kept
#  apart so that nothing a call prints lands among them.
__lines__ = None  # type: Any


def _openLines() -> None:
  """Keeps the standard output for the lines and points the standard
  output of everything else at the standard error."""
  global __lines__
  __lines__ = os.fdopen(os.dup(1), 'w')
  os.dup2(2, 1)


def _say(**words: Any) -> None:
  """Writes one line of what happened and sends it at once."""
  __lines__.write('%s\n' % json.dumps(words))
  __lines__.flush()


def _textOf(exception: BaseException) -> str:
  """Gives the first 300 letters an exception says, on one line."""
  return ' '.join(str(exception).split())[:300]


def _sortRaised(exception: BaseException) -> Tuple[str, str]:
  """
  Gives the word for what a call raised, and what the exception says.

  Parameters
  ----------

  exception : BaseException
    What the call raised.

  Returns
  -------

  Tuple[str, str]
    The word, one of 'args', 'stub', 'abstract', 'nomake', 'refused'
    and 'raised', and the name of the exception with what it says.
  """
  from worktoy.waitaminute.dispatch import DispatchException
  from worktoy.waitaminute.meta import MissingImplementation
  name = type(exception).__name__
  if isinstance(exception, DispatchException):
    return 'args', name
  said = '%s: %s' % (name, _textOf(exception))
  if isinstance(exception, NotImplementedError):
    return 'stub', said
  if isinstance(exception, MissingImplementation):
    return 'abstract', said
  if name == 'EldritchError':
    #  An eldritch class: a program may use one and may not make one.
    return 'nomake', said
  if isinstance(exception, TypeError):
    text = str(exception)
    if 'required positional argument' in text:
      return 'args', said
    if 'cannot be made' in text or 'is of one kind' in text:
      return 'nomake', said
  if type(exception) is IndexError and (
      'stands in no container' in str(exception)):
    #  An iterator or a reference into a container, made with nothing.
    return 'nomake', said
  if type(exception) in REFUSALS:
    return 'refused', said
  return 'raised', said


def _findClasses(module: Any) -> List[Tuple[str, type]]:
  """
  Gives every cute class a class file declares, the nested ones too,
  each with its name as Python qualifies it. Left out is '_Function', which
  stands behind a function of Qt that belongs to no class: no program makes
  an object of it, and its functions have a test of their own (P125).

  Parameters
  ----------

  module : Any
    The class file, brought in.
  """
  from cutienator.cute import MetaCute
  found, waiting = [], []
  for held in vars(module).values():
    if isinstance(held, MetaCute) and held.__module__ == module.__name__:
      if '.' not in held.__qualname__ and held.__name__ != '_Function':
        waiting.append(held)
  while waiting:
    cuteClass = waiting.pop(0)
    if any(cuteClass is other for _, other in found):
      continue
    found.append((cuteClass.__qualname__, cuteClass))
    for held in vars(cuteClass).values():
      if not isinstance(held, MetaCute):
        continue
      if held.__module__ == module.__name__:
        waiting.append(held)
  return found


def _findNames(cuteClass: type) -> List[Tuple[str, str]]:
  """
  Gives the name of everything the body of a cute class declares that
  the walk calls, each with how: 'static' through the class, 'bound'
  on an object, or 'signal'. What the class only has from the classes
  it is based on is walked there: worktoy gives a class a dispatcher
  of its own for each overloaded name it has from them, and those are
  left out here.

  Parameters
  ----------

  cuteClass : type
    The cute class.
  """
  from cutienator.cute import Signal
  from worktoy.dispatch import Dispatcher
  space = vars(cuteClass)['__namespace__']
  own = {*dict.keys(space)}
  for registry in (
      space.getOverloads(), space.getFlexes(), space.getVariadics(),
      space.getFallbacks(),
  ):
    own.update(registry)
  names = []
  for name in sorted(own):
    if name.startswith('_') and name not in DUNDERS:
      continue
    if name not in vars(cuteClass):
      continue
    held = vars(cuteClass)[name]
    if isinstance(held, Signal):
      names.append((name, 'signal'))
    elif isinstance(held, (staticmethod, classmethod)):
      names.append((name, 'static'))
    elif isinstance(held, Dispatcher):
      if held.getMethodKind() is None:
        names.append((name, 'bound'))
      else:
        names.append((name, 'static'))
    elif isinstance(held, types.FunctionType):
      names.append((name, 'bound'))
  return names


def _heard(*args: Any) -> None:
  """The Python function each signal is connected to."""


def _make(cuteClass: type) -> Any:
  """Makes an object of a cute class with no arguments, and its C++
  object with it, which is otherwise made at the first use."""
  made = cuteClass()
  made.uglySide
  return made


def _callOne(cuteClass: type, name: str, how: str) -> None:
  """
  Calls one function of a cute class with no arguments, on an object of
  its own unless it is called through the class.

  Parameters
  ----------

  cuteClass : type
    The cute class.

  name : str
    The function, or the signal.

  how : str
    'static', 'bound' or 'signal'.
  """
  target = cuteClass if how == 'static' else _make(cuteClass)
  if how == 'signal':
    signal = getattr(target, name)
    signal.connect(_heard)
    signal.disconnect(_heard)
    return
  given = getattr(target, name)()
  if name == '__iter__':
    for _ in range(3):
      try:
        next(given)
      except StopIteration:
        break


def _step(key: List[str], skip: Set[str], call: Any, *args: Any) -> str:
  """
  Runs one call between the lines 'step', 'over' and 'free', and gives
  the word for what it did; nothing is run and 'skip' is given for a
  key on the list of calls to skip.

  Parameters
  ----------

  key : List[str]
    The qualified name of the class, and the name of the function, or
    '*' for making an object alone.

  skip : Set[str]
    The keys not to run, each as its two names with a tab between.

  call : Any
    The function that makes the call, called with 'args'.
  """
  if '\t'.join(key) in skip:
    return 'skip'
  _say(step=key)
  try:
    call(*args)
  except BaseException as exception:
    out, said = _sortRaised(exception)
  else:
    out, said = 'ok', ''
  _say(over=key, out=out, said=said)
  gc.collect(0)
  _say(free=key)
  return out


def _walkClass(qualName: str, cuteClass: type, skip: Set[str]) -> None:
  """
  Walks one cute class: makes an object, then calls every function its
  body declares. Where no object can be made with no arguments, the
  functions called through the class are still called.

  Parameters
  ----------

  qualName : str
    The name of the class as Python qualifies it.

  cuteClass : type
    The cute class.

  skip : Set[str]
    The keys not to run.
  """
  names = _findNames(cuteClass)
  bound = [name for name, how in names if how != 'static']
  _say(cuteClass=qualName, names=len(names), bound=len(bound))
  made = _step([qualName, '*'], skip, _make, cuteClass)
  for name, how in names:
    if how != 'static' and made != 'ok':
      continue
    _step([qualName, name], skip, _callOne, cuteClass, name, how)


def _createApplication() -> Any:
  """Makes the QApplication the walk runs under, and a timer that ends
  every loop of events a call starts, so that 'exec' comes back."""
  from cutienator.QtCore import QCoreApplication, QStandardPaths, QTimer
  from cutienator.QtWidgets import QApplication
  QStandardPaths.setTestModeEnabled(True)
  application = QApplication(['library_walk'])
  timer = QTimer()

  def endLoops() -> None:
    """Ends the loops of events running."""
    QCoreApplication.exit(0)

  timer.timeout.connect(endLoops)
  timer.start(100)
  return application, timer, endLoops


def walkFile(partName: str, stem: str) -> int:
  """
  Walks one class file and says what each call did.

  Parameters
  ----------

  partName : str
    The part of Qt, as 'QtCore'.

  stem : str
    The name of the class file without its ending, as '_q_margins';
    with the package of its namespace and a dot before it where it
    lies in one, as 'QQmlSA._binding' of QtQmlCompiler.

  Returns
  -------

  int
    0 when the walk came to its end, 3 when the class file or the
    application could not be had.
  """
  skip = set(json.loads(sys.stdin.read() or '[]'))
  try:
    kept = _createApplication()
  except BaseException as exception:
    _say(broken='application', said=_sortRaised(exception)[1])
    return 3
  try:
    module = importlib.import_module('cutienator.%s.%s' % (partName, stem))
  except BaseException as exception:
    _say(broken='import', said=_sortRaised(exception)[1])
    return 3
  classes = _findClasses(module)
  _say(classes=[qualName for qualName, _ in classes])
  for qualName, cuteClass in classes:
    _walkClass(qualName, cuteClass, skip)
  _say(end=True)
  del kept
  return 0


def _readRituals(path: str) -> List[str]:
  """Gives the rituals a class file names, each once: every text in
  its code that is the name of a ritual and nothing more. Python reads
  the file, so a name written in two pieces on two lines is one. The
  beginning of names, 'ritual_cute_q_abstract_form_builder_', is none."""
  with open(path, encoding='utf-8') as file:
    tree = ast.parse(file.read())
  names = set()
  for node in ast.walk(tree):
    held = getattr(node, 'value', None)
    if not isinstance(node, ast.Constant) or not isinstance(held, str):
      continue
    if RITUAL_NAME.match(held) and not (
        held.startswith('ritual_cute_') and held.endswith('_')):
      names.add(held)
  return sorted(names)


def _surveyNames(partName: str) -> None:
  """Asks for every name the '__init__.py' of one part lists, and the
  '__init__.py' of each namespace inside it, however deep, and says
  how many there are and which could not be had. A name of a namespace
  is said with the namespaces around it, as 'Qt.AlignLeft'."""
  module = importlib.import_module('cutienator.%s' % partName)
  count, failed = 0, []
  waiting = [('', module)]
  while waiting:
    before, package = waiting.pop(0)
    for name in getattr(package, '__all__', ()):
      count += 1
      try:
        held = getattr(package, name)
      except BaseException as exception:
        said = _sortRaised(exception)[1][:160]
        failed.append(['%s%s' % (before, name), said])
        continue
      inside = '%s.' % package.__name__
      if isinstance(held, type(os)) and held.__name__.startswith(inside):
        waiting.append(('%s%s.' % (before, name), held))
  _say(part=partName, names=count, failed=failed)


def _surveyRituals(partName: str, folder: str) -> None:
  """
  Looks up every ritual the class files of one part name, and says
  which no sigil file lists, which the compiler or the linker refused
  here, and how many the target file of this machine does not offer.

  Parameters
  ----------

  partName : str
    The part of Qt, as 'QtCore'.

  folder : str
    The folder of its class files.
  """
  from cutienator.occult import Rituals
  ritualParts = Rituals.getRitualParts()
  installed = Rituals.getInstalledParts()
  missing, leftOut = {}, {}  # type: Dict[str, Any], Dict[str, Any]
  unlisted, refused, files, named, absent = [], [], 0, 0, 0
  paths = []
  for here, inner, names in os.walk(folder):
    inner[:] = sorted(name for name in inner if name != '__pycache__')
    paths.extend(
        os.path.relpath(os.path.join(here, name), folder)
        for name in sorted(names)
        if name.endswith('.py') and name != '__init__.py')
  for fileName in paths:
    files += 1
    for name in _readRituals(os.path.join(folder, fileName)):
      named += 1
      parts = Rituals.getPartsOf(name)
      if not parts:
        unlisted.append([fileName, name])
        continue
      part = partName if partName in parts else parts[0]
      if part not in ritualParts or part not in installed:
        absent += 1
        continue
      if part not in missing:
        missing[part] = Rituals.getMissing(part)
        leftOut[part] = Rituals.getLeftOut(part)
      if name in leftOut[part]:
        refused.append([fileName, name, str(leftOut[part][name])[:200]])
      elif name in missing[part]:
        absent += 1
  _say(
      rituals=partName, files=files, named=named, unlisted=unlisted,
      refused=refused, absent=absent,
  )


def survey() -> int:
  """
  Asks for every name every part lists, and looks up every ritual
  every class file names.

  Returns
  -------

  int
    0 when the survey came to its end.
  """
  import cutienator
  root = os.path.dirname(os.path.abspath(cutienator.__file__))
  parts = []
  for name in sorted(os.listdir(root)):
    if not name.startswith('Qt'):
      continue
    if os.path.isfile(os.path.join(root, name, '__init__.py')):
      parts.append(name)
  _say(parts=parts)
  for partName in parts:
    try:
      _surveyNames(partName)
    except BaseException as exception:
      _say(part=partName, broken=_sortRaised(exception)[1])
  for partName in parts:
    try:
      _surveyRituals(partName, os.path.join(root, partName))
    except BaseException as exception:
      _say(rituals=partName, broken=_sortRaised(exception)[1])
  _say(end=True)
  return 0


def main(*args: str) -> int:
  """Runs the walk of one class file, or the survey, as the arguments
  say, and gives the code the program ends with."""
  _openLines()
  if args == ('--survey',):
    return survey()
  if len(args) != 2:
    sys.stderr.write('%s\n' % __doc__)
    return 2
  return walkFile(*args)


if __name__ == '__main__':
  sys.exit(main(*sys.argv[1:]))
