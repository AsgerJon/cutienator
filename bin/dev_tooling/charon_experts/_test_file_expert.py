"""TestFileExpert writes a test file from the calls of a class and what Qt
answers to them."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import re
import textwrap
from typing import TYPE_CHECKING

from . import LineExpert

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List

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
    named = [each for each in members if each.value == number]
    if named:
      return '%s.%s' % (text, named[0].name)
    single = [each for each in members if each.value and not (
        each.value & (each.value - 1)) and each.value & number]
    if single and sum(each.value for each in single) == number:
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
    for word, text in about['objects'].items():
      setup.extend(LineExpert.breakLine('self.%s = %s' % (word, text), 4))
    if not about['objects']:
      setup = []
    used = sorted({name, *re.findall(
        r'(?<![.\w])(Q[A-Z]\w*|Qt|qfloat16|quint\d+|qint\d+)\b',
        self._withoutTexts('\n'.join([*setup, code])))})
    lines = ['from cutienator.%s import %s' % (
        about['package'], ', '.join(used))]
    if len(lines[0]) > 77:
      lines = ['from cutienator.%s import %s' % (about['package'], each)
               for each in used]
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
        '  """The functions of %s."""' % name, '', *setup, code, ''])

  @staticmethod
  def _withoutTexts(code: str) -> str:
    """Gives code without its texts and comments, to look for names in."""
    code = re.sub(r'""".*?"""', '', code, flags=re.S)
    code = re.sub(r"'(?:[^'\\\n]|\\.)*'", "''", code)
    return re.sub(r'#.*', '', code)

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
      wanted = self.writeAnswer(
          said['gives'], step['kind'], step['given'])
      if step['isStatement'] or wanted in ('None', 'made'):
        lines.extend(LineExpert.breakLine(step['python'], 4))
      else:
        lines.extend(LineExpert.breakLine(
            'self.assertAnswer(%s, %s)' % (step['python'], wanted), 4))
      for word, _ in step['cppAfter']:
        if said[word] == '?':
          continue
        lines.extend(LineExpert.breakLine('self.assertAnswer(%s, %s)' % (
            word, self.writeAnswer(said[word], None, (
                about['class'] if word in about['objects'] else ''))), 4))
      for word, name in ((word, name) for word in ('one', 'other', 'made')
                         for name in about['readings']):
        kind, given = about['readings'][name]
        word = '%s.%s' % (word, name)
        if word in said:
          lines.extend(LineExpert.breakLine('self.assertAnswer(%s, %s)' % (
              word, self.writeAnswer(said[word], kind, given)), 4))
    if not lines:
      return []
    text = '\n'.join(lines)
    names = [word for word in about['objects']
             if re.search(r'\b%s\b' % word, self._withoutTexts(text))]
    head = ['', '  def test_%s(self) -> None:' % self.findSnake(
        method['name']), '    """What %s answers."""' % method['title']]
    if names:
      head.append('    %s = %s' % (
          ', '.join(names), ', '.join('self.%s' % word for word in names)))
    return [*head, *lines]
