"""Regression tests of EnumGenerator's widths, finding 73 and its
verifier's nit, on a tree that stands in for the real one."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import os
import sys
import unittest
from typing import Any, Dict, List, Optional, Tuple

#  The tooling lives in 'bin' of the repository, beside 'src'.
BIN = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'bin')
if BIN not in sys.path:
  sys.path.insert(0, BIN)

from dev_tooling import DependencyTree, EnumGenerator  # noqa: E402

LONG = 'TranslateBrowsePathsToNodeIdsRequest_Encoding_DefaultBinary'


class _Tree(DependencyTree):
  """Gives one enum record."""

  __the_record__ = None
  __fixed__ = dict()

  def getEnumRecord(self, enumName: str, partName: str = '') -> Dict:
    """Gives the one enum record."""
    return self.__the_record__

  def getEnumTypes(self, partName: str) -> Dict:
    """Gives the fixed types of the enums of the part."""
    return self.__fixed__

  def isPublicEnum(self, enumName: str, partName: str) -> bool:
    """Says every enum is public."""
    return True


class _Generator(EnumGenerator):
  """Gives the flags name it is told."""

  __the_flags__ = None

  def getFlagsName(self) -> Optional[str]:
    """Gives the flags name it was told."""
    return self.__the_flags__


def _generator(
    members: List[Tuple[str, int]],
    flags: Optional[str] = None,
    scoped: bool = False,
    fixed: Optional[str] = None,
    ownName: str = 'Things',
) -> Any:
  """Gives an EnumGenerator of one enum of the members given."""
  tree = _Tree()
  tree.__the_record__ = dict(
      members=members, scoped=scoped, unsure=None, ownerName='QOpcUa',
      insideClass=False, partName='QtOpcUa', ownName=ownName)
  if fixed:
    tree.__fixed__ = {'QOpcUa::Things': ('x', fixed)}
  generator = _Generator()
  generator.setDependencyTree(tree)
  generator.setEnumName('QOpcUa::Things')
  generator.setPartName('QtOpcUa')
  generator.__the_flags__ = flags
  return generator


def _fileText(generator: Any) -> str:
  """Gives the text of the file of an enumerating class as
  'EnumGenerator.getFileText' does, the version of Qt given: no header
  folder says it here."""
  return EnumGenerator.writeFileText(
      generator.getNestedLines(79), generator.getEnumName(),
      generator.getPartName(), generator.getBesideFlagsName(), '6.12.0')


def _check(case: unittest.TestCase, lines: List[str], width: int) -> None:
  """Every line fits, and the lines are a class Python reads."""
  for line in lines:
    case.assertLessEqual(len(line), width, line)
  body = '\n'.join(line[2:] for line in lines)
  ast.parse(body)


def _values(
    case: unittest.TestCase,
    lines: List[str],
    expected: Dict[str, int],
) -> None:
  """The names of the class body are bound to the numbers expected."""
  body = '\n'.join(line[2:] for line in lines)
  tree = ast.parse(body)
  found = dict()  # type: Dict[str, int]
  for node in tree.body[0].body:
    if isinstance(node, ast.Assign):
      value = node.value
      if isinstance(value, ast.Call):
        value = value.args[0]
      found[node.targets[0].id] = ast.literal_eval(value)
  case.assertEqual(found, expected)


class TestEnumGenerator(unittest.TestCase):
  """Finding 73."""

  def test_long_member_at_77(self) -> None:
    """A name that fits two letters in but not four is wrapped."""
    generator = _generator([(LONG, 554), ('B', 1)])
    _check(self, generator.getNestedLines(), 77)

  def test_long_member_nested(self) -> None:
    """In a class written inside another, two letters shorter."""
    generator = _generator([(LONG, 554), (LONG[:-3] + 'Abc', 1)])
    _check(self, generator.getNestedLines(75), 75)

  def test_flags_member(self) -> None:
    """A long member of a flags enum is wrapped as well."""
    generator = _generator(
        [(LONG + 'Flags', 0xffffffffffffffff), ('B', 1)],
        flags='QOpcUa::ThingsFlags', fixed='unsigned long long')
    _check(self, generator.getNestedLines(), 77)

  def test_class_statement(self) -> None:
    """A class statement too long for one line takes two."""
    generator = _generator(
        [('A', 1), ('B', 2)], flags='QOpcUa::InterceptorCapabilities',
        scoped=True, fixed='unsigned long long',
        ownName='InterceptorCapability')
    lines = generator.getNestedLines()
    _check(self, lines, 77)
    self.assertIn("number='unsigned long long', scoped=True):", lines[1])

  def test_name_too_long_for_any_line(self) -> None:
    """A name too long for any line stands alone on the first, with a
    backslash after it, and the value on the second."""
    name = 'N' * 80
    generator = _generator([(name, 1)])
    lines = generator.getNestedLines()
    self.assertIn('    %s \\' % name, lines)
    self.assertIn('        = Kee[int](1)', lines)
    _values(self, lines, {name: 1})

  def test_name_fits_after_backslash(self) -> None:
    """The verifier's nit of 73: a name of 70 or 71 letters, too long
    for 'name = (' at 77, fits as 'name \\' and '= value'; and a flags
    member the same way."""
    for length in (70, 71):
      name = 'N' * length
      generator = _generator([(name, 7), ('B', 1)])
      lines = generator.getNestedLines()
      _check(self, lines, 77)
      self.assertIn('    %s \\' % name, lines)
      _values(self, lines, {name: 7, 'B': 1})
      flags = _generator(
          [(name, 0x10), ('B', 1)], flags='QOpcUa::ThingsFlags',
          fixed='unsigned int')
      lines = flags.getNestedLines()
      _check(self, lines, 77)

  def test_paren_form_kept_where_it_fits(self) -> None:
    """A name too long for 'name = Kee[int](' but short enough for
    'name = (' keeps that form."""
    name = 'N' * 66
    lines = _generator([(name, 3)]).getNestedLines()
    _check(self, lines, 77)
    self.assertIn('    %s = (' % name, lines)

  def test_top_enums_width(self) -> None:
    """At 79, as 'TopEnumGenerator' asks, the lines two letters out fit
    in 77."""
    generator = _generator([(LONG + 'Ab', 554)])
    lines = [line[2:] for line in generator.getNestedLines(79)]
    for line in lines:
      self.assertLessEqual(len(line), 77, line)

  def test_file_of_an_enumerating_class_of_a_namespace(self) -> None:
    """An enum of a namespace gets a file of its own, in the package of
    that namespace: its class statement says the namespace, its imports
    count one folder more, and the name Qt has for its combinations is
    bound after the class (his rule of 2026-12-13)."""
    generator = _generator(
        [('A', 1), ('B', 2)], flags='QOpcUa::ThingsFlags')
    self.assertEqual(generator.getFileStem(), '_things')
    self.assertEqual(generator.getSpaceFolders(), ('QOpcUa',))
    self.assertEqual(generator.getHandedNames(), ('A', 'B'))
    self.assertEqual(generator.getBesideFlagsName(), 'QOpcUa::ThingsFlags')
    lines = _fileText(generator).split('\n')
    for line in lines:
      self.assertLessEqual(len(line), 77, line)
    self.assertIn("class Things(CuteFlags, inside='QOpcUa'):", lines)
    self.assertIn('from ...cute import CuteFlags', lines)
    self.assertIn('ThingsFlags = Things', lines)
    self.assertIn('  A = 0x1', lines)
    self.assertNotIn('from worktoy.keenum import Kee', lines)

  def test_file_of_a_scoped_enumerating_class(self) -> None:
    """C++ keeps the names of a scoped enum inside it, so none is handed
    out by the package; a class statement too long for a line takes
    two."""
    generator = _generator([('A', 1)], scoped=True)
    self.assertEqual(generator.getHandedNames(), ())
    text = _fileText(generator)
    self.assertIn("class Things(CuteNum, scoped=True, inside='QOpcUa'):",
                  text.split('\n'))
    self.assertIn('from worktoy.keenum import Kee', text.split('\n'))
    long = EnumGenerator.writeNestedLines(
        'N' * 40, "CuteFlags, number='unsigned long long', scoped=True",
        'About.', (('A', 1),), 79)
    made = EnumGenerator.writeFileText(
        long, 'QOpcUa::%s' % ('N' * 40), 'QtOpcUa', None, '6.12.0')
    for line in made.split('\n'):
      self.assertLessEqual(len(line), 77, line)
    self.assertIn("inside='QOpcUa'):", made)

  def test_file_at_the_top_of_a_part(self) -> None:
    """An enum Qt writes in no class and no namespace has its file in
    the package of its part, and says no namespace; so has one of the
    namespace that has the name of its part."""
    nested = EnumGenerator.writeNestedLines(
        'QtMsgType', 'CuteNum', 'About.', (('QtDebugMsg', 0),), 79)
    lines = EnumGenerator.writeFileText(
        nested, 'QtMsgType', 'QtCore', None, '6.12.0').split('\n')
    self.assertIn('class QtMsgType(CuteNum):', lines)
    self.assertIn('from ..cute import CuteNum', lines)
    self.assertIn('  QtDebugMsg = Kee[int](0)', lines)
    lines = EnumGenerator.writeFileText(
        nested, 'QtCore::QtMsgType', 'QtCore', None, '6.12.0').split('\n')
    self.assertIn("class QtMsgType(CuteNum, inside='QtCore'):", lines)
    self.assertIn('from ..cute import CuteNum', lines)


if __name__ == '__main__':
  unittest.main()
