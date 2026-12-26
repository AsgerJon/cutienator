"""TestFileExpert writes a test file from the calls of a class and what Qt
answers to them."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import importlib
import os
import re
import textwrap
from typing import TYPE_CHECKING

import cutienator
from . import LineExpert

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Tuple

  Record = Dict[str, Any]
  Answers = Dict[int, Dict[str, str]]


class TestFileExpert:
  """
  Writes the test file of a class: a method for each name of the class, in
  the order of the class file, and in it a line for each answer,

    self.assertAnswer(one.angleTo(other), 34.695153531233927)

  Two objects of the class, 'one' and 'other', are made anew for each method,
  and a call that changes one of them is followed by what Qt has made of it.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findSnake(name: str) -> str:
    """Gives the name of a function as one of a test: 'angle_to' for
    'angleTo', 'eq' for '__eq__', and 'made' for '__init__'."""
    if name == '__init__':
      return 'made'
    return re.sub(r'(?<=[a-z0-9])(?=[A-Z])', '_', name).strip('_').lower()

  @staticmethod
  def writeAnswer(said: str, kind: Any, given: str = '') -> str:
    """
    Gives an answer of a twin as Python writes it.

    Parameters
    ----------

    said : str
      What the twin said, as 'QPoint(3, -4)', '"abc"' or 'member:2'.

    kind : Any
      For a member: how a program writes its enumerating class, and the
      class. None for anything else.

    given : str
      The hint of what the function gives in Python: a list of the twin is
      one of the class it names, as 'QList[int]([1, 2])'.

    Raises
    ------

    LookupError
      The twin said a member, and the class file names no enumerating class,
      or it met a value it has no words for.
    """
    if said == '?':
      raise LookupError('Charon has no words for the value it gives')
    chars = re.match(r'chars(b".*")$', said)
    if chars is not None:
      if 'int' in given:
        raise LookupError('it gives an address')
      value = ast.literal_eval(chars.group(1))
      return '%r' % (value if 'bytes' in given else value.decode(
          'utf-8', 'replace'),)
    given = re.sub(r'^Optional\[(.*)\]$', r'\1', given)
    if said.startswith('time:') and given == 'int':
      return said[5:]
    if 'time:' in said or 'counted:' in said:
      raise LookupError('Charon has no words for the value it gives')
    said = re.sub(
        r'(?<![\w])b?"(?:[^"\\]|\\.)*"',
        lambda found: '%r' % (ast.literal_eval(found.group()),), said)
    if re.match(r'member:-?\d+$', said) is None:
      if 'member:' in said:
        raise LookupError('Charon writes no member inside of another value')
      if given in ('QString', 'QStringView', 'QAnyStringView') and (
          said[0] in '\'"'):
        return '%s(%s)' % (given, said)
      if said[0] in '[{' and re.match(r'Q\w+\[', given):
        return '%s(%s)' % (given, said)
      return said
    if kind is None:
      raise LookupError('Python says no enumerating class for it')
    text, members = kind
    number = int(said[7:])
    if 1 << 31 <= number < 1 << 32 and all(
        each.value != number for each in members):
      #  A number below none, as C++ has it of an enumeration with no sign.
      number -= 1 << 32
    named = [each for each in members if each.value == number]
    if named:
      return '%s.%s' % (text, named[0].name)
    single = [each for each in members if each.value and not (
        each.value & (each.value - 1)) and each.value & number]
    from cutienator.cute import CuteFlags
    if issubclass(members, CuteFlags) and single and (
        sum(each.value for each in single) == number):
      return ' | '.join('%s.%s' % (text, each.name) for each in single)
    return '%s(%d)' % (text, number)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def write(self, about: Record, methods: List[Record],
            answers: Answers) -> str:
    """
    Gives the text of the test file.

    Parameters
    ----------

    about : Record
      'class', the name of the class, 'package', that of its package,
      'version', that of Qt, 'objects', how Python writes the objects the
      calls are made on, by their names, and 'readings', what is read of them
      after a call: the enumerating class and the hint of each.

    methods : List[Record]
      The methods, each with its 'name', its 'declarations' and its 'steps'.

    answers : Answers
      What the twin said of each step.
    """
    body = []  # type: List[str]
    for method in methods:
      body.extend(self._writeMethod(method, answers, about))
    name, code = about['class'], '\n'.join(body)
    setup = ['  def setUp(self) -> None:',
             '    """The objects the calls are made on."""']
    for word, text in about['holders'].items():
      setup.extend(LineExpert.breakLine(
          '%s = self.%s = %s' % (word, word, text), 4))
    for word, text in about['objects'].items():
      setup.extend(LineExpert.breakLine('self.%s = %s' % (word, text), 4))
    if not about['objects']:
      setup = []
    used = sorted({name, *re.findall(
        r'(?<![.\w])([A-Z]\w*|qfloat16|quint\d+|qint\d+)\b',
        self._withoutTexts('\n'.join([*setup, code])))})
    application = about['application']
    if application:
      used = sorted({*used, application})
    lines = self._writeImports(used, about['package'], about['homes'])
    info = """Written by dev_tooling.Charon: the answers are those of Qt %s,
    asked in C++. Changes made here are lost.""" % about['version']
    return '\n'.join([
        '"""', *textwrap.wrap(
            'Test%s asks each function of %s what Qt answers in C++.' % (
                name, name), 77), '"""',
        '#  Apache-2.0 license',
        '#  Copyright (c) 2026 Asger Jon Vistisen',
        *('#  %s' % line for line in textwrap.wrap(
            ' '.join(info.split()), 74)),
        'from __future__ import annotations', '', *lines, '',
        'from tests.charon_test import CharonTest', '', '',
        'class Test%s(CharonTest):' % name,
        '  """The functions of %s."""' % name, *(
            ['', '  __needed_application__ = %s' % application]
            if application else []), '', *setup, code,
        *self._writeSecond(about), ''])

  @staticmethod
  def _writeSecond(about: Record) -> List[str]:
    """Gives a second class for the tests of one whose functions a class of
    a program can take over: the same calls, on objects taken for such as Qt
    made itself, which another ritual asks. An object of a holder is one."""
    if not (about['isAskedTwice'] and about['objects']) or about['cppHow']:
      return []
    name = about['class']
    words = ', '.join('self.%s' % word for word in about['objects'])
    head = 'class Test%sOfQt(Test%s):' % (name, name)
    return ['', *([head] if len(head) < 78 else [
        'class Test%sOfQt(' % name, '    Test%s):' % name]),
            '  """The same of objects Qt made itself, which another ritual '
            'asks."""', '', '  def setUp(self) -> None:',
            '    """Has them taken for such."""', '    super().setUp()',
            '    self.takeForQts(%s)' % words]

  @staticmethod
  def _writeImports(names: List[str], package: str,
                    parts: Tuple[str, ...]) -> List[str]:
    """Gives the lines that bring names in, each from the package it is of:
    that of the class, or one of a part Qt has under it."""
    homes = dict()  # type: Dict[str, List[str]]
    for name in names:
      for home in (package, *parts):
        module = importlib.import_module('cutienator.%s' % home)
        if hasattr(module, name):
          homes.setdefault(home, []).append(name)
          break
    lines = []
    for home, found in sorted(homes.items()):
      line = ''
      for name in found:
        longer = '%s, %s' % (line, name) if line else (
            'from cutienator.%s import %s' % (home, name))
        if len(longer) > 77:
          lines.append(line)
          longer = 'from cutienator.%s import %s' % (home, name)
        line = longer
      lines.append(line)
    #  One name may be too long for the line of its package.
    return [part for line in lines for part in (
        [line] if len(line) < 78 else [
            '%s import (' % line.partition(' import ')[0],
            '    %s,' % line.partition(' import ')[2], ')'])]

  @staticmethod
  def _withoutTexts(code: str) -> str:
    """Gives code without its texts and comments, to look for names in."""
    code = re.sub(r'""".*?"""', '', code, flags=re.S)
    code = re.sub(r"'(?:[^'\\\n]|\\.)*'", "''", code)
    return re.sub(r'#.*', '', code)

  @staticmethod
  def writeEmits(step: Record, said: Dict[str, str]) -> str:
    """
    Gives the line that emits a signal and compares what arrives.

    Raises
    ------

    LookupError
      What arrives has no words, and is no object that was handed over.
    """
    signal, handed, hints = step['signal']
    wanted = []
    for at in range(len(hints)):
      words = said.get('emits%d' % at, '?')
      if words == '?' and at < len(handed) and handed[at].isidentifier():
        wanted.append(handed[at])
      else:
        kind, hint = hints[at]
        wanted.append(TestFileExpert.writeAnswer(words, kind, hint))
    texts = [('(%s,)' if len(each) == 1 else '(%s)') % ', '.join(each)
             for each in (handed, wanted)]
    return 'self.assertEmits(%s, %s, %s)' % (signal, *texts)

  def _writeGiven(self, step: Record, said: Dict[str, str],
                  about: Record) -> List[str]:
    """Gives the lines for an object a call gives: its class, and what it
    tells otherwise than a new one."""
    readings = about['givenClasses'][step['asked']]
    lines = [*LineExpert.breakLine('given = %s' % step['python'], 4),
             *LineExpert.breakLine('self.assertIs(type(given), %s)' % (
                 readings['class'],), 4)]
    for name, (kind, given) in readings['readings'].items():
      word = 'given.%s' % name
      if said.get(word, '!ended') != '!ended':
        lines.extend(self._writeRead(word, said[word], kind, given))
    return lines

  @staticmethod
  def _writeCounted(python: str, said: str) -> List[str]:
    """Gives the line that compares how many items a list has, where what
    they are has no words, or none for anything else."""
    found = re.match(r'counted:(\d+)$', said)
    if found is None:
      return []
    return LineExpert.breakLine(
        'self.assertEqual(len(%s), %s)' % (python, found.group(1)), 4)

  def _writeRead(self, word: str, said: str, kind: Any,
                 given: str) -> List[str]:
    """Gives the line that compares what an object tells of itself, or none
    where that has no words."""
    counted = self._writeCounted(word, said)
    if counted:
      return counted
    try:
      wanted = self.writeAnswer(said, kind, given)
    except LookupError:
      return []
    return LineExpert.breakLine(
        'self.assertAnswer(%s, %s)' % (word, wanted), 4)

  @staticmethod
  def _writePointed(python: str, wanted: str, about: Record) -> List[str]:
    """Gives the lines for the address of an object: None where there is
    none; the class of the object, the first of those Qt names that
    cutienator has."""
    if wanted == 'nothing':
      return LineExpert.breakLine('self.assertIsNone(%s)' % python, 4)
    folder = os.path.dirname(cutienator.__file__)
    homes = [importlib.import_module('cutienator.%s' % home)
             for home in (about['package'], *about['homes'])]
    for written in wanted.split(' ')[1:]:
      #  Of one in a namespace, as 'Qt3DCore::QEntity', the part is told.
      space, _, name = written.rpartition('::')
      found = [getattr(home, name) for home in homes if hasattr(home, name)]
      if space and os.path.isdir(os.path.join(
          folder, *space.split('::'))):
        own = getattr(importlib.import_module(
            'cutienator.%s' % space.replace('::', '.')), name, None)
        if own is not None and own not in found[:1]:
          #  A name another part has too, as 'QTransform'.
          break
      if '::' in space and not found:
        #  As 'Qt3DCore::Quick::QQmlAspectEngine', which lies in the package
        #  of another part: it is no class these homes have.
        break
      if found and isinstance(found[0], type):
        return LineExpert.breakLine(
            'self.assertIs(type(%s), %s)' % (python, name), 4)
    return LineExpert.breakLine('self.assertIsNotNone(%s)' % python, 4)

  def _writeMethod(self, method: Record, answers: Answers,
                   about: Record) -> List[str]:
    """Gives the lines of one method, or none where Qt answered to none of
    its steps."""
    lines, declared = [], None
    for step in method['steps']:
      said = answers.get(step['number'], None)
      if said is None:
        continue
      if step['declaration'] != declared:
        declared = step['declaration']
        lines.extend('    #  %s' % line for line in textwrap.wrap(
            declared, 70, subsequent_indent='    '))
      for word, text in step['pythonArguments']:
        lines.extend(LineExpert.breakLine('%s = %s' % (word, text), 4))
      if step['emits']:
        lines.extend(LineExpert.breakLine(
            self.writeEmits(step, said), 4))
      counted = [] if step['isStatement'] or step['emits'] else (
          self._writeCounted(step['python'], said['gives']))
      wanted = '' if step['isStatement'] or step['emits'] or counted else (
          self.writeAnswer(said['gives'], step['kind'], step['given']))
      python = step['python']
      if re.match(r'(int|qreal|double|float) &', step['declaration']):
        #  A number in place, as 'int &QPoint::rx()': what lies there.
        python = '%s.value' % python
      if step['emits']:
        pass
      elif counted:
        lines.extend(counted)
      elif step['isStatement'] or wanted in ('None', 'made'):
        lines.extend(LineExpert.breakLine(step['python'], 4))
      elif wanted == 'given':
        lines.extend(self._writeGiven(step, said, about))
      elif re.match(r'(no|some)thing\b', wanted):
        lines.extend(self._writePointed(step['python'], wanted, about))
      else:
        lines.extend(LineExpert.breakLine(
            'self.assertAnswer(%s, %s)' % (python, wanted), 4))
      for word, _ in step['cppAfter']:
        if said.get(word, '?') == '?' or 'counted:' in said[word]:
          continue
        lines.extend(LineExpert.breakLine('self.assertAnswer(%s, %s)' % (
            word, self.writeAnswer(said[word], None, (
                about['class'] if word in about['objects'] else ''))), 4))
      for word, name in ((word, name) for word in ('one', 'other', 'made')
                         for name in about['readings']):
        kind, given = about['readings'][name]
        word = '%s.%s' % (word, name)
        if said.get(word, '!ended') != '!ended':
          lines.extend(self._writeRead(word, said[word], kind, given))
    if not lines:
      return []
    text = '\n'.join(lines)
    names = [word for word in about['objects']
             if re.search(r'\b%s\b' % word, self._withoutTexts(text))]
    defined = '  def test_%s(self) -> None:' % self.findSnake(
        method['name'])
    head = ['', *([defined] if len(defined) < 78 else [
        defined.partition('self')[0], '      self) -> None:'])]
    title = '    """What %s answers."""' % method['title']
    head.extend([title] if len(title) < 78 else [
        '    """What %s' % method['title'], '    answers."""'])
    if names:
      head.append('    %s = %s' % (
          ', '.join(names), ', '.join('self.%s' % word for word in names)))
    return [*head, *lines]
