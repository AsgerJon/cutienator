"""Charon asks Qt in C++ for the right answers, and carries them across to
the test file of a class file."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import importlib
import json
import keyword
import os
import re
import sys
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from .charon_experts import ClassFileExpert, MakingExpert, ObjectExpert
from .charon_experts import SampleExpert, TestFileExpert, TwinExpert

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Set, Tuple

  Record = Dict[str, Any]


class Charon:
  """
  Writes the test file of a class file. It judges nothing itself: it asks Qt
  in C++ what each function answers, carries the answers across to Python and
  leaves them in a test file, where each run of the tests judges cutienator
  by them.

    charon = Charon()
    charon.setSourceFolder('src/cutienator')
    charon.setClassFile('QtCore/_q_line_f.py')
    charon.setWorkFolder('/tmp/charon')
    charon.setQtFolder('/home/me/Qt/6.12.0/gcc_64')
    charon.ask()
    charon.write('tests')      # tests/QtCore/test_q_line_f.py
    charon.getLeftOut()        # each call it has no test of, and why

  The name is his, of 2026-12-25: the ferryman, who carries those across he
  is paid for, and leaves the judging to others.

  What it does
  ------------

  1. 'ClassFileExpert' reads the calls out of the class file.
  2. For each, 'SampleExpert' says what is handed over. Each call is made
     twice, on two objects and with other arguments, and once more for each
     argument a program may leave out.
  3. 'TwinExpert' makes the same calls in C++, and says what they gave, what
     has become of the object, and of the arguments Qt writes into.
  4. 'TestFileExpert' writes the calls and the answers as a test.

  The answers come from Qt alone. Where a test fails, cutienator differs from
  Qt: that is looked at, and never is an answer changed to fit.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  The operators, by the name Python has for the function: how both write
  #  them. Those of the second table change the object they are used on.
  __two_sided__ = {
      'eq': '==', 'ne': '!=', 'lt': '<', 'le': '<=', 'gt': '>', 'ge': '>=',
      'add': '+', 'sub': '-', 'mul': '*', 'truediv': '/', 'mod': '%',
      'and': '&', 'or': '|', 'xor': '^', 'lshift': '<<', 'rshift': '>>'}
  __in_place__ = {
      'iadd': '+=', 'isub': '-=', 'imul': '*=', 'itruediv': '/=',
      'imod': '%=', 'iand': '&=', 'ior': '|=', 'ixor': '^=',
      'ilshift': '<<=', 'irshift': '>>='}
  __one_sided__ = {'neg': '-', 'pos': '+', 'invert': '~'}

  #  The names of functions that read, write or remove files, or that start
  #  what does, whatever class has them: none of them is ever called.
  __file_words__ = (
      'save', 'load', 'remove', 'rmdir', 'mkdir', 'rename', 'open', 'write',
      'print', 'exec', 'start', 'launch', 'install', 'download', 'delete',
      'unlink', 'link', 'copyTo', 'moveTo')

  #  The settings that do something as they are set.
  __acting_names__ = frozenset((
      'setVisible', 'setActive', 'setMouseGrabEnabled',
      'setKeyboardGrabEnabled', 'setSocketDescriptor', 'setPermissions',
      'setPriority', 'setEventDispatcher', 'setCurrentWriteChannel'))

  #  The streams an object is written into, as the hint of '__rlshift__' has
  #  them: the function of CharonTest and that of charon.h that gives what
  #  the stream then holds, and what that is in Python.
  __stream_texts__ = {
      'QDataStream': ('self.written', 'charon::written', 'QByteArray'),
      'QDebug': ('self.debugged', 'charon::debugged', 'str')}

  #  What the path of a file is handed over as.
  __text_types__ = ('QString', 'QStringView', 'QAnyStringView', 'QUrl',
                    'QByteArray', 'const char *', 'char *')

  #  Private Variables
  __source_folder__ = None  # type: Optional[str]
  __class_file__ = None  # type: Optional[str]
  __work_folder__ = None  # type: Optional[str]
  __qt_folder__ = None  # type: Optional[str]
  __left_out__ = None  # type: Optional[List[Tuple[str, str]]]
  __found_methods__ = None  # type: Optional[List[Record]]
  __found_answers__ = None  # type: Optional[Dict[int, Dict[str, str]]]
  __about_class__ = None  # type: Optional[Record]
  __sample_expert__ = None  # type: Optional[SampleExpert]
  __object_expert__ = None  # type: Optional[ObjectExpert]
  __making_expert__ = None  # type: Optional[MakingExpert]
  __used_names__ = None  # type: Optional[Dict[str, Dict[str, int]]]
  __ending_steps__ = None  # type: Optional[Dict[int, str]]
  __step_count__ = 0

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getLeftOut(self) -> List[Tuple[str, str]]:
    """Gives the declaration of each call there is no test of, and why. Such
    a one is left to the hand."""
    return [*(self.__left_out__ or ())]

  def getTestFile(self) -> str:
    """Gives the path of the test file under the folder of the tests, as
    'QtCore/test_q_line_f.py'."""
    folder, name = os.path.split(self._need('__class_file__'))
    return os.path.join(folder, 'test%s' % name)

  def getEnding(self) -> List[Record]:
    """
    Gives each call that ended the program in C++, or did not come back: in
    Python none of them may do so.

    A call that left an object such that one of the questions read of it
    ended the program is among them, with that question.

    Each is a dictionary of lines of Python: 'setup' makes the objects,
    'before' are the calls made on them before it, 'call' is the call with
    what it is handed, 'after' reads the objects; 'why' says what C++ did.
    """
    out = []
    about = self.__about_class__ or {'objects': {}, 'readings': {}}
    setup = ['%s = %s' % pair for pair in (
        *about.get('holders', {}).items(), *about['objects'].items())]
    whys = self.__ending_steps__ or {}
    for method in self.__found_methods__ or ():
      before = []  # type: List[str]
      for step in method['steps']:
        why = whys.get(step['number'], '')
        lines = [*('%s = %s' % pair for pair in step['pythonArguments']),
                 step['python']]
        if why.startswith(('it ends', 'it does not', 'the program')):
          words = [*about['objects'], *(['made'] if step['made'] else [])]
          out.append({
              'setup': setup, 'before': [*before], 'call': lines,
              'after': [*words, *('%s.%s' % (word, name) for word in words
                                  for name in about['readings'])],
              'why': why})
        elif not why.startswith('C++ refuses'):
          asked = [word for word, said in (self.__found_answers__ or {}).get(
              step['number'], {}).items() if said == '!ended']
          if asked:
            out.append({
                'setup': setup, 'before': [*before], 'call': lines,
                'after': asked, 'why': "%s ends the program then" % (
                    ', '.join(asked))})
          before.extend(lines)
    return out

  def getOneSided(self) -> List[str]:
    """Gives the declaration of each function that says yes or no, and said
    the same each time Charon asked: one that always says so would pass."""
    out = []
    for method in self.__found_methods__ or ():
      said = dict()  # type: Dict[str, set]
      for step in method['steps']:
        answer = (self.__found_answers__ or {}).get(step['number'], {})
        if answer.get('gives', '') in ('True', 'False'):
          said.setdefault(step['declaration'], set()).add(answer['gives'])
      out.extend(text for text, found in said.items() if len(found) < 2)
    return out

  def getStepCount(self) -> int:
    """Gives how many calls the test file makes."""
    return len(self.__found_answers__ or ())

  def _need(self, name: str) -> str:
    """Gives what a setter took, or says that it was not called."""
    value = getattr(self, name)
    if value is None:
      raise MissingVariable(self, name, str)
    return value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _take(self, name: str, value: str) -> None:
    """Takes a text."""
    if not isinstance(value, str):
      raise TypeException(name.strip('_'), value, str)
    setattr(self, name, value)

  def setSourceFolder(self, folder: str) -> None:
    """Takes the folder of cutienator, with a folder for each package."""
    self._take('__source_folder__', folder)

  def setClassFile(self, classFile: str) -> None:
    """Takes the class file, by its path in the folder of cutienator, as
    'QtCore/_q_line_f.py'."""
    self._take('__class_file__', classFile)

  def setWorkFolder(self, folder: str) -> None:
    """Takes a folder that is there, for the twins."""
    self._take('__work_folder__', folder)

  def setQtFolder(self, folder: str) -> None:
    """Takes the folder of Qt, with 'include' and 'lib'."""
    self._take('__qt_folder__', folder)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def ask(self) -> None:
    """Reads the class file, and has Qt answer to its calls."""
    path = self._need('__class_file__')
    reader = ClassFileExpert()
    reader.setClassFile(os.path.join(self._need('__source_folder__'), path))
    calls, name = reader.getCalls(), reader.getClassName()
    self.__left_out__, self.__step_count__ = [], 0
    package = os.path.dirname(path).replace(os.sep, '.')
    module = importlib.import_module('cutienator.%s' % package)
    cuteClass = getattr(module, name, None)
    if cuteClass is None:
      #  As 'quint128' of QtBluetooth, which is there where C++ has none.
      infoSpec = "'cutienator.%s' has no '%s' on this machine"
      self.__left_out__ = [(name, infoSpec % (package, name))]
      self.__found_answers__ = {}
      return
    parts = self._findParts(package.partition('.')[0])
    folder = os.path.dirname(importlib.import_module('cutienator').__file__)
    homes = (*(part for part in parts if os.path.isdir(
        os.path.join(folder, part))),)
    kinds = MakingExpert.findKinds(cuteClass, module, calls, *homes)
    self.__sample_expert__ = samples = SampleExpert()
    qtClass = vars(cuteClass)['__qt_class__']
    samples.setClassScope(qtClass, kinds)
    self.__making_expert__ = MakingExpert()
    self.__object_expert__ = ObjectExpert()
    self.__object_expert__.setMakingExpert(self.__making_expert__)
    self.__used_names__ = {}
    found = [*zip(('one', 'other'), samples.findObjects(qtClass))]
    from cutienator.QtCore import qVersion
    self.__about_class__ = about = {
        'class': name, 'qtClass': qtClass, 'package': package,
        'objectClass': qtClass, 'cuteClass': cuteClass,
        'version': qVersion(), 'kinds': kinds,
        'objects': {word: text for word, (text, _) in found},
        'cppObjects': {word: text for word, (_, text) in found},
        #  One that is asked of its holder is none, whatever it is else.
        'isValue': samples.isValueClass(qtClass) and (
            qtClass not in self.__object_expert__.getHolders()),
        'readings': {},
        'cppReadings': [], 'holders': {}, 'cppHow': '',
        'signals': vars(cuteClass).get('__qt_signals__', ()),
        #  Whether a function of it is asked by one ritual on an object
        #  Python made, and by another on one Qt made itself.
        'isAskedTwice': reader.isAskedTwice(),
        'severalSignals': {
            call['name'] for call in calls if sum(
                each['name'] == call['name'] for each in calls) > 1},
        'getters': self._findGetters(cuteClass), 'givenClasses': {},
    }
    if about['isValue'] and about['objects'] and any(
        call['name'] == '__init__' and not call['fewest']
        for call in calls):
      about['objects']['empty'] = '%s()' % name
      about['cppObjects']['empty'] = '%s()' % qtClass
    twin = TwinExpert()
    twin.setWorkFolder(self._need('__work_folder__'))
    twin.setQtFolder(self._need('__qt_folder__'))
    twin.setScreenCommand(os.environ.get('CHARON_SCREEN', ''))
    twin.setPartNames(*parts)
    about['homes'] = homes
    self.__making_expert__.setHomes(package, *about['homes'])
    about['application'] = next((
        name for part, name in (('QtWidgets', 'QApplication'),
                                ('QtGui', 'QGuiApplication'),
                                ('QtQml', 'QCoreApplication'))
        if part in parts), '')
    about['settings'] = self._findSettings(calls)
    if not about['isValue']:
      self._findObjects(calls, about)
    self.__found_methods__ = methods = self._createMethods(calls, about)
    stem = os.path.splitext(path)[0].replace(os.sep, '_')
    twin.setHeaderLines(*self._findHeaderLines(path))
    answers = None  # type: Optional[Dict[int, Dict[str, str]]]
    while answers is None:
      try:
        answers = twin.ask(stem, methods)
        if about['objects'] and not answers and any(
            why.startswith('it ends') for why in (
                twin.getRefused().values())):
          answers = None
          raise LookupError('the program ends as they are made, or at once')
      except LookupError as lookupError:
        if not about['objects']:
          raise
        self.__left_out__, self.__used_names__ = [], {}
        if about.get('spareObjects', None):
          #  A constructor may be for Qt's own use, or end the program with
          #  what Charon hands over: the next one is tried.
          about.update(about['spareObjects'].pop(0))
        else:
          #  As of an abstract class: what needs no object is still asked.
          self.__left_out__ = [('an object of %s' % name, str(lookupError))]
          about.update({'objects': {}, 'cppObjects': {}, 'readings': {},
                        'cppReadings': [], 'holders': {}})
        self.__found_methods__ = methods = self._createMethods(calls, about)
    self.__found_answers__ = answers
    steps = {step['number']: step for each in methods
             for step in each['steps']}
    self.__ending_steps__ = twin.getRefused()
    for number, why in twin.getRefused().items():
      self.__left_out__.append((steps[number]['declaration'], why))
    for number in [*answers]:
      if not self._isWritable(steps[number], answers[number]):
        del answers[number]

  def write(self, testFolder: str) -> str:
    """Writes the test file into the folder of the tests, and gives its
    path. 'ask' has to be done. Where Qt answered to nothing none is written,
    and one Charon wrote before is taken away."""
    if self.__found_answers__ is None:
      raise MissingVariable(self, '__found_answers__', dict)
    path = os.path.join(testFolder, self.getTestFile())
    if not self.__found_answers__:
      if os.path.isfile(path):
        with open(path, encoding='utf-8') as file:
          isOurs = 'Written by dev_tooling.Charon' in file.read()
        if isOurs:
          os.remove(path)
      return path
    os.makedirs(os.path.dirname(path), exist_ok=True)
    folder, names = testFolder, []  # type: str, List[str]
    for name in self.__about_class__['package'].split('.'):
      #  A class of a namespace lies one folder deeper.
      folder, names = os.path.join(folder, name), [*names, name]
      package = os.path.join(folder, '__init__.py')
      if os.path.isfile(package):
        continue
      with open(package, 'w', encoding='utf-8') as file:
        file.write(
            '"""The tests of the classes in %s."""\n'
            '#  Apache-2.0 license\n'
            '#  Copyright (c) 2026 Asger Jon Vistisen\n'
            'from __future__ import annotations\n' % '.'.join(names))
    text = TestFileExpert().write(
        self.__about_class__, self.__found_methods__, self.__found_answers__)
    with open(path, 'w', encoding='utf-8') as file:
      file.write(text)
    return path

  def _isWritable(self, step: Record, said: Dict[str, str]) -> bool:
    """Says whether an answer can be written in Python, and notes why where
    it cannot. A call that changes its object is made all the same: what
    comes after it rests on it."""
    try:
      if step['emits'] and said['gives'] == 'emits':
        TestFileExpert.writeEmits(step, said)
      elif not said['gives'].startswith('counted:'):
        TestFileExpert.writeAnswer(
            said['gives'], step['kind'], step['given'])
      for word, _ in step['cppAfter']:
        if said.get(word, '?') != '?' and 'counted:' not in said[word]:
          TestFileExpert.writeAnswer(said[word], None)
    except LookupError as lookupError:
      if step['emits']:
        self.__left_out__.append((step['declaration'], str(lookupError)))
        return False
      if step['isStatement']:
        return True
      self.__left_out__.append((step['declaration'], str(lookupError)))
      if not (step['read'] or step['cppAfter']):
        return False
      step['isStatement'] = True
    return True

  def _findHeaderLines(self, path: str) -> List[str]:
    """Gives the lines that bring in headers, of the ritual files the class
    file names rituals of: not every class is in the one header of its part.
    A line that is there on some systems alone is left away."""
    from cutienator.occult import Rituals
    with open(os.path.join(self._need('__source_folder__'), path),
              encoding='utf-8') as file:
      tree = ast.parse(file.read())
    names = set()  # type: Set[str]
    for node in ast.walk(tree):
      word = getattr(node, 'value', None)
      if isinstance(word, str) and re.match(r'ritual_\w+$', word):
        try:
          names.add(Rituals.getRitualFileOf(
              path.partition(os.sep)[0], word))
        except (LookupError, OSError):
          continue
    out, around = [], []  # type: List[str], List[str]
    for name in sorted(names):
      with open(name, encoding='utf-8') as file:
        for line in file:
          words = line.lstrip('# ').split()[:1] if line[:1] == '#' else []
          if words and words[0].startswith('if'):
            around.append(line)
          elif words == ['endif']:
            around.pop()
          elif line.startswith('#include <Qt') and all(
              'QT_CONFIG(' in each for each in around):
            out.append(line.strip())
    return [*dict.fromkeys(out)]

  def _findSettings(self, calls: List[Record]) -> Set[str]:
    """Gives the names of the settings of a class: of each function that
    gives a value, as 'font' or 'isModal', the one that sets it, and the one
    that sets it back. In a class that is left to the hand as a whole they
    are asked all the same."""
    names = {call['name'] for call in calls if not call['static']}
    getters = {call['name'] for call in calls if call['const'] and not (
        call['static'] or call['parameters'] or call['gives'] == 'void')}
    out = set()  # type: Set[str]
    for name in getters:
      plain = re.sub(r'^(is|has)(?=[A-Z])', '', name)
      plain = plain[:1].upper() + plain[1:]
      setter = 'set%s' % plain
      if setter in names - self.__acting_names__:
        out.update({name, setter}, names & {
            '%s%s' % (word, plain) for word in ('reset', 'unset', 'clear')})
    return out

  def _findGetters(self, cuteClass: type) -> Dict[str, Record]:
    """Gives the functions of a class and of those it is built on that take
    nothing and change nothing, each with its call, by the name."""
    out = dict()  # type: Dict[str, Record]
    source = self._need('__source_folder__')
    for one in cuteClass.__mro__:
      if '__qt_class__' not in vars(one):
        continue
      path = os.path.join(source, *one.__module__.split('.')[1:]) + '.py'
      if not os.path.isfile(path):
        continue
      reader = ClassFileExpert()
      reader.setClassFile(path)
      calls = reader.getCalls()
      kinds = MakingExpert.findKinds(one, importlib.import_module(
          one.__module__.rpartition('.')[0]), calls)
      for call in calls:
        name = call['name']
        if name.startswith('_') or name in out:
          continue
        if call['const'] and not call['parameters'] and not (
            call['static'] or call['gives'] == 'void'):
          out[name] = dict(
              call, kind=kinds.get(call['given'], None),
              given=self._findHint(call['given'], one))
        else:
          #  A name with several forms is none to be read.
          out.setdefault(name, {})
    return {name: call for name, call in out.items() if call}

  @staticmethod
  def _findHint(hint: str, cuteClass: type) -> str:
    """Gives the hint of what a function gives, with a class written inside
    of the class as a program writes it: 'QList[QSortPolicy.SortType]'."""
    def whole(found: Any) -> str:
      """Gives a name with the class it is written in before it."""
      for one in cuteClass.__mro__:
        if isinstance(vars(one).get(found.group(), None), type):
          return '%s.%s' % (one.__name__, found.group())
      return found.group()

    hint = MakingExpert.shortenHint(hint)
    return re.sub(r"(?<![\w.'])[A-Z]\w*(?![\w'])", whole, hint) if (
        '[' in hint) else hint

  def _findGiven(self, call: Record, about: Record) -> str:
    """Gives the class of Qt of the object a call gives, where it gives one
    by value that is no value with words of its own, else ''; what is read of
    such an object is noted in 'givenClasses'."""
    plain, hint = SampleExpert.findPlain(call['gives']), call['given']
    known = about['givenClasses']
    if plain in known:
      return known[plain].get('qtClass', '')
    known[plain] = {}
    if self.__sample_expert__.isValueClass(plain):
      return ''
    cuteClass = self.__making_expert__.findCuteClass(plain)
    if cuteClass is None or cuteClass.__name__ != hint.rpartition('.')[2]:
      return ''
    getters = self._findGetters(cuteClass)
    number = 1 + max((row[0] for rows in (
        about['cppReadings'], *(each.get('cppReadings', ())
                                for each in known.values()))
                      for row in rows), default=0)
    qtClass = vars(cuteClass)['__qt_class__']
    known[plain] = known[qtClass] = {
        'class': cuteClass.__name__, 'qtClass': qtClass,
        'readings': {'%s()' % name: (each['kind'], each['given'])
                     for name, each in getters.items()},
        'cppReadings': [(number + at, '%s()' % name, '%s()' % each['called'])
                        for at, (name, each) in enumerate(getters.items())]}
    return qtClass

  def _findObjects(self, calls: List[Record], about: Record) -> None:
    """Finds how to make two objects of a class that is no value: by the
    constructor that takes the fewest arguments Charon has values for. One
    that Qt alone makes is asked of what hands it out, see 'holders.txt'."""
    made = []
    for call in calls:
      if call['name'] != '__init__' or call['starred'] or (
          about['cuteClass'].isEldritch()):
        continue
      try:
        steps = [self._createStep(
            call, about, [*call['parameters'][:call['fewest']]], turn)
            for turn in (0, 1)]
      except LookupError:
        continue
      if not any(step['pythonArguments'] for step in steps):
        made.append((call['fewest'], steps))
    meant = self._readMeant()
    if 'objects' in meant or '**' in meant or '*' in meant and not (
        about['signals'] or about['settings']):
      about.update({'objects': {}, 'cppObjects': {}})
      return
    spare = [{**each, 'readings': about['readings'],
              'cppReadings': about['cppReadings']}
             for each in self.__object_expert__.findSpare(about['qtClass'])]
    texts = self.__object_expert__.findStandIns(about['qtClass'])
    if about['qtClass'] in self.__object_expert__.getHolders():
      #  What is written there goes before any constructor.
      made, texts = [], ()
      about.update({'objects': {}, 'cppObjects': {}})
    elif about['cuteClass'].isEldritch():
      texts = ()
    elif not (texts or about['objects'] or MakingExpert.isObjectClass(
        about['cuteClass'])):
      #  One that holds something, and one that does not, or holds less.
      rich, plain = (self.__making_expert__.findMakings(
          about['cuteClass'], each) for each in (True, False))
      texts = (rich[0], plain[1]) if rich and plain else ()
      if texts and rich[0] != plain[0]:
        about['spareObjects'] = [{
            'objects': {'one': plain[0][0], 'other': plain[1][0]},
            'cppObjects': {'one': plain[0][1], 'other': plain[1][1]}}]
    if not (texts or about['objects'] or made or spare):
      texts = self.__making_expert__.findMakings(about['cuteClass'])
    if texts:
      for word, (python, cpp) in (('one', texts[0]), ('other', texts[-1])):
        about['objects'][word] = python
        about['cppObjects'][word] = cpp
      about['objectClass'] = ObjectExpert.findClassName(texts[0][1])
      about.setdefault('spareObjects', []).extend(spare)
    elif not about['objects']:
      if not (made or spare):
        return
      found = [{
          'objects': {word: step['python'] for word, step in zip(
              ('one', 'other'), steps)},
          'cppObjects': {word: '%s(%s)' % (about['qtClass'], ', '.join(
              text for _, _, text in step['cppArguments']))
                         for word, step in zip(('one', 'other'), steps)}}
               for _, steps in sorted(made, key=lambda pair: pair[0])]
      found.extend(spare)
      about.update(found[0])
      about['spareObjects'] = found[1:]
    elif len(about['objects']) < 2:
      #  Of one there is but one: made twice.
      about['objects']['other'] = about['objects']['one']
      about['cppObjects']['other'] = about['cppObjects']['one']
    if 'readings' in meant:
      return
    told = [(name, call) for name, call in about['getters'].items()
            if call['declaration'] not in meant and (
                '*' not in meant or name in about['settings'])]
    for number, (name, call) in enumerate(told, 1):
      about['cppReadings'].append((
          number, '%s()' % name, '%s()' % call['called']))
      about['readings']['%s()' % name] = call['kind'], call['given']

  def _createMethods(self, calls: List[Record],
                     about: Record) -> List[Record]:
    """Gives the methods of the test: one for each name, in the order of the
    class file, with the steps it makes."""
    methods = dict()  # type: Dict[str, Record]
    how = about['cppHow'] or '%s ' % about['objectClass']
    setup = ['%s%s = %s;' % (how, word, text)
             for word, text in about['cppObjects'].items()]
    meant = self._readMeant()
    for call in calls:
      method = methods.setdefault(call['name'], {
          'name': call['name'], 'title': self._findTitle(call, about),
          'qtClass': about['objectClass'],
          'cppSetup': setup, 'steps': [], 'cppReadings': (
              about['cppReadings'] if about['objects'] else [])})
      try:
        isHarmless = not call['static'] and (
            call['name'] == '__init__' or call['name'] in about['signals']
            or call['name'] in about['settings'])
        for word in ('**', '*', call['declaration']):
          #  To emit a signal does nothing by itself, nor to set a value or
          #  to make an object.
          if word in meant and not (word == '*' and isHarmless):
            raise LookupError('by hand: %s' % meant[word])
        steps = self._createSteps(call, about)
      except LookupError as lookupError:
        self.__left_out__.append((call['declaration'], str(lookupError)))
        continue
      for step in steps:
        if step['python'] in meant:
          self.__left_out__.append((
              step['python'], 'by hand: %s' % meant[step['python']]))
        else:
          method['steps'].append(step)
    return [*methods.values()]

  @staticmethod
  def _findParts(partName: str) -> Tuple[str, ...]:
    """Gives the parts of Qt a twin for a part is joined to: those it stands
    on, 'QtCore' first, and itself."""
    from cutienator.occult import Rituals
    needed = {partName, *Rituals.getQtDependencies(partName)}
    return (*(part for part in ('QtCore', 'QtGui', 'QtWidgets')
              if part in needed or part == 'QtCore'),
            *(part for part in sorted(needed, key=lambda each: (
                each == partName, each))
              if part not in ('QtCore', 'QtGui', 'QtWidgets')))

  def _readMeant(self) -> Dict[str, str]:
    """Gives the calls of the class file cutienator answers otherwise and is
    meant to, each with the reason, from 'meant_so.txt'."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        'charon_experts', 'meant_so.txt')
    out = dict()
    with open(path, encoding='utf-8') as file:
      for line in file:
        parts = [part.strip() for part in line.split(' | ')]
        if len(parts) == 3 and parts[0] == self._need('__class_file__'):
          out[parts[1]] = parts[2]
    return out

  @staticmethod
  def _findTitle(call: Record, about: Record) -> str:
    """Gives what the docstring of a method calls the function."""
    if call['name'] == '__init__':
      return "a new %s" % about['class']
    return "'%s'" % (
        call['called'] if call['name'].startswith('__') else call['name'])

  def _createSteps(self, call: Record, about: Record) -> List[Record]:
    """
    Gives the steps for one function of C++: two whole calls, and one for
    each argument that may be left out. A function that takes nothing is
    asked of an empty object too, and one that says yes or no four times in
    all, once with the object itself where it takes one of its class.

    Raises
    ------

    LookupError
      Charon cannot make the call: the words say why.
    """
    name, word = call['name'], call['name'].strip('_')
    isOperator = name.startswith('__') and name != '__init__'
    needsObject = isOperator or not (call['static'] or name == '__init__')
    if needsObject and len(about['objects']) < 2:
      raise LookupError('Charon has no two objects of the class')
    if call['static'] and call['gives'] == 'void':
      raise LookupError('it changes what the whole program shares')
    if call['starred']:
      raise LookupError('Python takes any arguments there')
    if not about['isValue'] and any(
        SampleExpert.findPlain(each[0]) in self.__text_types__
        for each in call['parameters']) and any(
        re.match(r'%s(?![a-z])' % each, name)
        for each in self.__file_words__):
      raise LookupError('its name says that it works on files')
    taken = [*call['parameters']]
    if name in about['signals'] and taken and (
        'QPrivateSignal' in taken[-1][0]):
      taken.pop()
    if call['friend']:
      taken.pop(-1 if word[1:] in self.__two_sided__ and word[0] == 'r'
                else 0)
    if len(taken) != len(call['hints']):
      taken = self._findHandedBack(call, taken)
    counts = [(len(taken), 0), (len(taken), 1)]
    if not taken and not needsObject:
      counts.pop()
    if not taken and needsObject and 'empty' in about['objects']:
      counts.append((0, 4))
    if taken and call['gives'] == 'bool':
      counts.extend([(len(taken), 2), (len(taken), 3)])
    counts.extend((count, 0) for count in range(call['fewest'], len(taken)))
    return [self._createStep(call, about, taken[:count], turn)
            for count, turn in counts
            if count == len(taken) or not taken[count][0].endswith('*!')]

  @staticmethod
  def _findHandedBack(call: Record, taken: List) -> List:
    """
    Gives the parameters of a function that writes a number through an
    address, as the 'bool *ok' of 'toInt': Python hands no argument for it,
    and is given it beside the answer. Each such one is marked by a type that
    ends in '*!'.

    Raises
    ------

    LookupError
      Python takes other arguments than C++ for another reason.
    """
    out = [(('%s!' % written) if re.match(
        r'(bool|int|qsizetype|uint|double|qreal|float) \*$', written)
            else written, *rest) for written, *rest in taken]
    count = sum(written.endswith('*!') for written, *_ in out)
    isOther = 'List[' in call['given'] or (
        'Tuple[' not in call['given'] and call['gives'] != 'void')
    if isOther or not count or len(out) - count != len(call['hints']):
      raise LookupError('Python takes other arguments than C++')
    return out

  def _createStep(self, call: Record, about: Record, taken: List,
                  turn: int) -> Record:
    """Gives one step: the call as Python and as C++ write it, and what is
    asked after it. 'turn' says on which object, and which values."""
    read = ''
    target, second = (
        ('one', 'other'), ('other', 'one'), ('one', 'one'),
        ('other', ''), ('empty', ''))[turn]
    if call['name'] == '__rlshift__' and call['hints'][0] in (
        self.__stream_texts__):
      return self._createWritten(call, about, target)
    used, python, cpp = dict(), [], []
    cppArguments, pythonArguments, after = [], [], []
    hints, numbers = iter(call['hints']), []
    for written, name, _ in taken:
      if written.endswith('*!'):
        place = 'a%d' % len(cpp)
        numbers.append(place)
        cppArguments.append((place, written[:-2], '{}'))
        cpp.append('&%s' % place)
        continue
      hint = next(hints)
      plain = SampleExpert.findPlain(written)
      isText = written == 'const char *'
      isPointer = plain.endswith('*') and not isText
      if plain == 'Qt::Initialization':
        raise LookupError('what is not initialized may hold anything')
      plain = written if isText else SampleExpert.findPlain(
          plain.rstrip('*'))
      isWritten = written.rstrip()[-1:] in ('*', '&') and (
          not written.startswith('const ')) and '&&' not in written
      if plain == about['qtClass'] and not about['isValue'] and (
          second and about['objects'] and not isWritten):
        python.append(second)
        cpp.append('&%s' % second if isPointer else second)
        continue
      if plain == about['qtClass'] and call['name'] == 'swap' and (
          not about['isValue'] and second and about['objects']):
        #  Both hold what the other did, in C++ and in Python.
        python.append(second)
        cpp.append(second)
        continue
      handed = self.__object_expert__.findHanded(
          plain, turn) if isPointer and not (
              self.__sample_expert__.isHandedByAddress(plain)) else None
      if handed is not None:
        place = 'a%d' % len(cpp)
        cppArguments.append((place, 'auto &', '*new %s' % handed[1]))
        cpp.append('&%s' % place)
        word = self._findName(call['name'], name or 'handed')
        pythonArguments.append((word, handed[0]))
        python.append(word)
        after.append((word, place))
        continue
      samples = self.__sample_expert__.findSamples(plain, hint)
      isMade = not samples
      if isMade and not isPointer:
        samples = self.__making_expert__.findValues(
            self.__sample_expert__, plain, hint)
      if not samples or isPointer and not (
          self.__sample_expert__.isHandedByAddress(plain)) or (
              isWritten and not isPointer and not (
                  self.__sample_expert__.isWrittenInto(plain))):
        raise LookupError("Charon has nothing to hand over for a '%s'" % (
            written,))
      count = used.get(plain, 0)
      used[plain] = count + 1
      if plain == about['qtClass'] and not isWritten:
        if second and not count and not call['static'] and (
            call['name'] != '__init__'):
          python.append(second)
          cpp.append('&%s' % second if isPointer else second)
          continue
        count += 1
      text, value = samples[(count + turn) % len(samples)]
      place = 'a%d' % len(cpp)
      typeName = 'auto' if isMade or '(' in value and '::' in value else (
          plain)
      cppArguments.append((place, typeName, value))
      cpp.append('&%s' % place if isPointer else place)
      if isWritten:
        word = name or place
        if word in ('one', 'other', 'empty', 'made', 'self'):
          word = 'given'
        pythonArguments.append((word, text))
        python.append(word)
        after.append((word, place))
      else:
        python.append(text)
    pythonText, cppText, isStatement = self._writeCall(
        call, about, target, python, cpp)
    made = ()
    if call['name'] == '__init__' and about['objects'] and (
        not about['isValue']):
      made = about['qtClass'], ', '.join(cpp)
      pythonText = 'made = %s' % pythonText
    if not made and 'compare' in call['name'].lower() and (
        call['gives'] == 'int'):
      pythonText = 'self.sign(%s)' % pythonText
      cppText = 'charon::sign(%s)' % cppText
    if isStatement or not (
        call['static'] or call['const'] or call['friend'] or (
            call['name'] == '__init__')):
      if about['isValue']:
        after.insert(0, (target, target))
      else:
        read = target
    emits, signal = '', ()
    if call['name'] in about['signals'] and not call['static']:
      emits, cppText = self._writeSignal(call, about, target, cpp)
      #  Of a signal with several forms the one that is meant is named.
      form = '[%s]' % ', '.join(
          about['kinds'].get(each, (each,))[0]
          for each in call['hints']) if (
              call['name'] in about['severalSignals']) else ''
      signal = '%s.%s%s' % (target, call['name'], form), python, [
          (about['kinds'].get(each, None), each) for each in call['hints']]
      read, after, isStatement = target, [], False
    self.__step_count__ += 1
    asked = '' if made or numbers or isStatement else self._findGiven(
        call, about)
    return {
        'emits': emits, 'signal': signal,
        'asked': asked, 'cppAsked': about['givenClasses'].get(
            asked, {}).get('cppReadings', []),
        'number': self.__step_count__, 'declaration': call['declaration'],
        'python': pythonText, 'cpp': cppText, 'isStatement': isStatement,
        'cppArguments': cppArguments, 'pythonArguments': pythonArguments,
        'cppAfter': after, 'read': read, 'made': made, 'cppNumbers': numbers,
        'given': about['class'] if call['name'] == '__init__' else (
            self._findHint(call['given'], about['cuteClass'])),
        'kind': about['kinds'].get(call['given'], None)}

  def _createWritten(self, call: Record, about: Record,
                     target: str) -> Record:
    """
    Gives the step that writes an object into a stream, and asks what the
    stream holds then: the very bytes, or the very text.

    Raises
    ------

    LookupError
      It is the address of an object that is written, which is another one
      each time.
    """
    if call['parameters'][-1][0].rstrip().endswith('*'):
      raise LookupError('it writes an address')
    python, cpp, given = self.__stream_texts__[call['hints'][0]]
    self.__step_count__ += 1
    return {
        'emits': '', 'signal': (), 'asked': '', 'cppAsked': [],
        'number': self.__step_count__, 'declaration': call['declaration'],
        'python': '%s(%s)' % (python, target),
        'cpp': '%s(%s)' % (cpp, target), 'isStatement': False,
        'cppArguments': [], 'pythonArguments': [], 'cppAfter': [],
        'read': '', 'made': (), 'cppNumbers': [], 'given': given,
        'kind': None}

  @staticmethod
  def _writeSignal(call: Record, about: Record, target: str,
                   cpp: List[str]) -> Tuple[str, str]:
    """Gives a signal of C++, as '&QDial::sliderMoved', and the line that
    emits it. One only Qt's own class may emit is emitted by its name."""
    name, types = call['called'], [each[0] for each in call['parameters']]
    signal = '&%s::%s' % (about['qtClass'], name)
    if call['name'] in about['severalSignals']:
      signal = 'QOverload<%s>::of(%s)' % (', '.join(types), signal)
    if types and 'QPrivateSignal' in types[-1]:
      return signal, 'QMetaObject::invokeMethod(&%s, %s)' % (
          target, ', '.join(
              ['"%s"' % name, 'Qt::DirectConnection', *cpp]))
    return signal, '%s.%s(%s)' % (target, name, ', '.join(cpp))

  def _findName(self, method: str, name: str) -> str:
    """Gives the name of an object that is handed over: another one each
    time in a method, so that each object stays until the method ends."""
    if name in ('one', 'other', 'empty', 'made', 'given', 'self') or (
        keyword.iskeyword(name)):
      name = 'handed'
    used = self.__used_names__.setdefault(method, {})
    used[name] = count = used.get(name, 0) + 1
    return name if count < 2 else '%s%d' % (name, count)

  def _writeCall(self, call: Record, about: Record, target: str,
                 python: List[str], cpp: List[str]) -> Tuple[str, str, bool]:
    """
    Gives a call as Python writes it, as C++ does, and whether it is a
    statement in Python, as 'one += other'.

    Raises
    ------

    LookupError
      It is a function of Python's own that Charon has no call for.
    """
    name, handed = call['name'], ', '.join(python)
    inside, word = ', '.join(cpp), name.strip('_')
    if name == '__init__':
      return '%s(%s)' % (about['class'], handed), '%s(%s)' % (
          about['qtClass'], inside), False
    if not name.startswith('__'):
      if call['static']:
        return '%s.%s(%s)' % (about['class'], name, handed), '%s::%s(%s)' % (
            about['qtClass'], call['called'], inside), False
      shown = 'std::as_const(%s)' % target if call['const'] else target
      return '%s.%s(%s)' % (target, name, handed), '%s.%s(%s)' % (
          shown, call['called'], inside), False
    if word in self.__two_sided__ and len(cpp) == 1:
      sign = self.__two_sided__[word]
      return '%s %s %s' % (target, sign, handed), '(%s %s %s)' % (
          target, sign, inside), False
    if word[1:] in self.__two_sided__ and word[0] == 'r' and len(cpp) == 1:
      sign = self.__two_sided__[word[1:]]
      return '%s %s %s' % (handed, sign, target), '(%s %s %s)' % (
          inside, sign, target), False
    if word in self.__in_place__ and len(cpp) == 1:
      sign = self.__in_place__[word]
      return '%s %s %s' % (target, sign, handed), '(%s %s %s)' % (
          target, sign, inside), True
    if word in self.__one_sided__ and not cpp:
      sign = self.__one_sided__[word]
      return '%s%s' % (sign, target), '(%s%s)' % (sign, target), False
    called = '%s.%s()' % (target, call['called'])
    isNamed = 'operator' not in call['called']
    if name in ('__bool__', '__int__', '__float__') and not cpp:
      return '%s(%s)' % (word, target), called if isNamed else (
          '%s(%s)' % (word, target)), False
    if name == '__index__' and not cpp:
      return '%s.__index__()' % target, called if isNamed else (
          'int(%s)' % target), False
    if name == '__getitem__' and len(cpp) == 1:
      return '%s[%s]' % (target, handed), '%s[%s]' % (
          'std::as_const(%s)' % target if call['const'] else target,
          inside), False
    if name == '__call__':
      return '%s(%s)' % (target, handed), '%s(%s)' % (
          target, inside), False
    raise LookupError("Charon has no call for Python's '%s'" % name)


def main(*arguments: str) -> int:
  """
  Writes the test files of some class files, and says of each how many calls
  it makes and which it leaves to the hand.

  Parameters
  ----------

  *arguments : str
    The folder of cutienator, that of the tests, a work folder, the folder of
    Qt, and then the class files, as 'QtCore/_q_line_f.py'.
  """
  if len(arguments) < 5:
    print('usage: python -m dev_tooling._charon SOURCE TESTS WORK QT '
          'CLASS_FILE...')
    return 1
  for classFile in arguments[4:]:
    charon = Charon()
    charon.setSourceFolder(arguments[0])
    charon.setWorkFolder(arguments[2])
    charon.setQtFolder(arguments[3])
    charon.setClassFile(classFile)
    charon.ask()
    path = charon.write(arguments[1])
    leftOut = charon.getLeftOut()
    print('%s: %d calls; %d left to the hand' % (
        path, charon.getStepCount(), len(leftOut)))
    for declaration, why in leftOut:
      print('  %s\n    %s' % (declaration, why))
    for declaration in charon.getOneSided():
      print('  %s\n    it said the same each time' % declaration)
    for ending in charon.getEnding():
      print('ENDING\t%s\t%s' % (classFile, json.dumps(ending)))
  return 0


if __name__ == '__main__':
  sys.exit(main(*sys.argv[1:]))
