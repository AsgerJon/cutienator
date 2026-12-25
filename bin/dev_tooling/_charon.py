"""Charon asks Qt in C++ for the right answers, and carries them across to
the test file of a class file."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
import os
import re
import sys
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from .charon_experts import ClassFileExpert, SampleExpert
from .charon_experts import TestFileExpert, TwinExpert

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple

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
    cuteClass = getattr(module, name)
    kinds = self._findKinds(cuteClass, module, calls)
    self.__sample_expert__ = samples = SampleExpert()
    qtClass = vars(cuteClass)['__qt_class__']
    samples.setClassScope(qtClass, kinds)
    found = [*zip(('one', 'other'), samples.findObjects(qtClass))]
    from cutienator.QtCore import qVersion
    self.__about_class__ = about = {
        'class': name, 'qtClass': qtClass, 'package': package,
        'version': qVersion(), 'kinds': kinds,
        'objects': {word: text for word, (text, _) in found},
        'cppObjects': {word: text for word, (_, text) in found},
        'isValue': samples.isValueClass(qtClass), 'readings': {},
        'cppReadings': [],
        'signals': vars(cuteClass).get('__qt_signals__', ()),
        'getters': self._findGetters(cuteClass),
    }
    if about['isValue'] and about['objects'] and any(
        call['name'] == '__init__' and not call['fewest']
        for call in calls):
      about['objects']['empty'] = '%s()' % name
      about['cppObjects']['empty'] = '%s()' % qtClass
    twin = TwinExpert()
    twin.setWorkFolder(self._need('__work_folder__'))
    twin.setQtFolder(self._need('__qt_folder__'))
    twin.setPartNames(*dict.fromkeys(('QtCore', package.partition('.')[0])))
    if not about['isValue']:
      self._findObjects(calls, about)
    self.__found_methods__ = methods = self._createMethods(calls, about)
    stem = os.path.splitext(os.path.basename(path))[0].strip('_')
    try:
      answers = twin.ask(stem, methods)
    except LookupError as lookupError:
      #  As of an abstract class: what needs no object is still asked.
      self.__left_out__ = [('an object of %s' % name, str(lookupError))]
      about.update({'objects': {}, 'cppObjects': {}, 'readings': {},
                    'cppReadings': []})
      self.__found_methods__ = methods = self._createMethods(calls, about)
      answers = twin.ask(stem, methods)
    self.__found_answers__ = answers
    steps = {step['number']: step for each in methods
             for step in each['steps']}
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
    folder = os.path.dirname(path)
    os.makedirs(folder, exist_ok=True)
    package = os.path.join(folder, '__init__.py')
    if not os.path.isfile(package):
      with open(package, 'w', encoding='utf-8') as file:
        file.write(
            '"""The tests of the class files of %s."""\n'
            '#  Apache-2.0 license\n'
            '#  Copyright (c) 2026 Asger Jon Vistisen\n'
            'from __future__ import annotations\n' % (
                self.__about_class__['package'],))
    text = TestFileExpert().write(
        self.__about_class__, self.__found_methods__, self.__found_answers__)
    with open(path, 'w', encoding='utf-8') as file:
      file.write(text)
    return path

  def _isWritable(self, step: Record, said: Dict[str, str]) -> bool:
    """Says whether an answer can be written in Python, and notes why where
    it cannot."""
    try:
      TestFileExpert.writeAnswer(said['gives'], step['kind'], step['given'])
      for word, _ in step['cppAfter']:
        if said[word] != '?':
          TestFileExpert.writeAnswer(said[word], None)
    except LookupError as lookupError:
      self.__left_out__.append((step['declaration'], str(lookupError)))
      return False
    return True

  @staticmethod
  def _findKinds(cuteClass: type, module: Any,
                 calls: List[Record]) -> Record:
    """Gives the enumerating classes the hints of a class file name, by the
    hint: how a program writes each, and the class."""
    from cutienator.cute import CuteFlags, CuteNum
    out = dict()
    for hint in {each for call in calls
                 for each in (*call['hints'], call['given'])}:
      words = hint.split('.')
      for root, text in ((cuteClass, '%s.%s' % (cuteClass.__name__, hint)),
                         (module, hint)):
        found = root
        for word in words:
          found = getattr(found, word, None) if word.isidentifier() else None
        if isinstance(found, type) and issubclass(
            found, (CuteNum, CuteFlags)):
          out[hint] = text, found
          break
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
      kinds = self._findKinds(one, importlib.import_module(
          one.__module__.rpartition('.')[0]), calls)
      for call in calls:
        name = call['name']
        if name.startswith('_') or name in out:
          continue
        if call['const'] and not call['parameters'] and not (
            call['static'] or call['gives'] == 'void'):
          out[name] = dict(call, kind=kinds.get(call['given'], None))
        else:
          #  A name with several forms is none to be read.
          out.setdefault(name, {})
    return {name: call for name, call in out.items() if call}

  def _findObjects(self, calls: List[Record], about: Record) -> None:
    """Finds how to make two objects of a class that is no value: by the
    constructor that takes the fewest arguments Charon has values for."""
    made = []
    for call in calls:
      if call['name'] != '__init__' or call['starred']:
        continue
      try:
        steps = [self._createStep(
            call, about, [*call['parameters'][:call['fewest']]], turn)
            for turn in (0, 1)]
      except LookupError:
        continue
      if not any(step['pythonArguments'] for step in steps):
        made.append((call['fewest'], steps))
    if {'*', 'objects'} & {*self._readMeant()}:
      about.update({'objects': {}, 'cppObjects': {}})
      return
    if not about['objects']:
      if not made:
        return
      _, steps = min(made, key=lambda pair: pair[0])
      for word, step in zip(('one', 'other'), steps):
        about['objects'][word] = step['python']
        about['cppObjects'][word] = '%s(%s)' % (about['qtClass'], ', '.join(
            text for _, _, text in step['cppArguments']))
    elif len(about['objects']) < 2:
      #  Of one there is but one: made twice.
      about['objects']['other'] = about['objects']['one']
      about['cppObjects']['other'] = about['cppObjects']['one']
    if 'readings' in self._readMeant():
      return
    for number, (name, call) in enumerate(about['getters'].items(), 1):
      about['cppReadings'].append((
          number, '%s()' % name, '%s()' % call['called']))
      about['readings']['%s()' % name] = call['kind'], call['given']

  def _createMethods(self, calls: List[Record],
                     about: Record) -> List[Record]:
    """Gives the methods of the test: one for each name, in the order of the
    class file, with the steps it makes."""
    methods = dict()  # type: Dict[str, Record]
    setup = ['%s %s = %s;' % (about['qtClass'], word, text)
             for word, text in about['cppObjects'].items()]
    meant = self._readMeant()
    for call in calls:
      method = methods.setdefault(call['name'], {
          'name': call['name'], 'title': self._findTitle(call, about),
          'cppSetup': setup, 'steps': [], 'cppReadings': (
              about['cppReadings'] if about['objects'] else [])})
      try:
        for word in ('*', call['declaration']):
          if word in meant:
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
    if name in about['signals']:
      raise LookupError('it is a signal')
    taken = [*call['parameters']]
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
    if not count or len(out) - count != len(call['hints']) or (
        'Tuple[' not in call['given'] and call['gives'] != 'void'):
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
      samples = self.__sample_expert__.findSamples(plain, hint)
      if not samples or (isWritten or isPointer) and not (
          self.__sample_expert__.isHandedByAddress(plain)):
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
      typeName = 'auto' if '(' in value and '::' in value else plain
      cppArguments.append((place, typeName, value))
      cpp.append('&%s' % place if isPointer else place)
      if isWritten:
        word = name or place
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
    self.__step_count__ += 1
    return {
        'number': self.__step_count__, 'declaration': call['declaration'],
        'python': pythonText, 'cpp': cppText, 'isStatement': isStatement,
        'cppArguments': cppArguments, 'pythonArguments': pythonArguments,
        'cppAfter': after, 'read': read, 'made': made, 'cppNumbers': numbers,
        'given': about['class'] if call['name'] == '__init__' else (
            call['given']),
        'kind': about['kinds'].get(call['given'], None)}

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
  return 0


if __name__ == '__main__':
  sys.exit(main(*sys.argv[1:]))
