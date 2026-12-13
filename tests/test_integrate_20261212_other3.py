"""
TestIntegrate20261212Other3 tests what the integration of group "other3"
of the review of 2026-12-12 changed beside 'Signal': the sorting of
bin/dev_tooling/gap_categories.py (the row of what is not a gap, as the
functions naming Qt Designer's Dom classes, and the row of the constants
of enums with no name). The tooling is found in 'bin' of the repository.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import contextlib
import importlib.util
import io
import os
import sys
import tempfile
import unittest
from typing import TYPE_CHECKING
from unittest import mock

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List

HERE = os.path.dirname(os.path.abspath(__file__))
REPOSITORY = os.path.dirname(HERE)
TOOLING = os.path.join(REPOSITORY, 'bin', 'dev_tooling')


def _load(name: str, path: str) -> Any:
  """Gives the module of a file of Python, loaded by its path under a
  name of its own, so that no module of the same name is taken."""
  spec = importlib.util.spec_from_file_location(name, path)
  module = importlib.util.module_from_spec(spec)
  spec.loader.exec_module(module)
  return module


GAPS = _load('gap_categories_other3',
             os.path.join(TOOLING, 'gap_categories.py'))

#  A class file of a part of a package made for the tests: a class of a
#  program's own making, whose docstring says in RitualGenerator's words
#  what Qt keeps out of its public API, and whose body leaves out two
#  functions Qt calls itself.
BUILDER = '''\
"""
QBuilder binding of the Qt C++
"""
from __future__ import annotations


class QBuilder(QObject, metaclass=MetaCute):
  """
  - Qt's 'QWidget *QBuilder::create(DomUI *ui, QWidget *parentWidget)':
    not a gap: names 'DomUI', which Qt keeps out of its public API, and
    cutienator covers that alone.
  - A class of a program cannot write 'resourceSet' anew, as
    '__virtual_left_out__' says: it names 'QtResourceSet', a class of Qt
    Designer's private header 'qtresourcemodel_p.h', which Qt keeps out
    of its public API. It hands a 'QObject', which Qt keeps out of its
    public API.
  """

  __virtual_left_out__ = {
      'create': (
          'QWidget *QBuilder::create(DomUI *, QWidget *)',
      ),
      'resourceSet': (
          'QtResourceSet *QBuilder::resourceSet() const',
      ),
      'other': (
          'void QBuilder::other(DomUIs *)',
      ),
  }

  Type = 1
'''
OBJECT = '''\
"""
QObject binding of the Qt C++
"""


class QObject(metaclass=MetaCute):
  """The cute side of Qt's QObject."""
'''


class TestIntegrate20261212Other3(unittest.TestCase):
  """The sorting of gap_categories.py, and the skips of the gap tests."""

  def _package(self) -> str:
    """A package of one part, QtDesigner, holding QBuilder and QObject,
    removed when the test ends."""
    folder = tempfile.TemporaryDirectory()
    self.addCleanup(folder.cleanup)
    part = os.path.join(folder.name, 'QtDesigner')
    os.makedirs(part)
    for name, text in (('_q_builder.py', BUILDER),
                       ('_q_object.py', OBJECT)):
      with open(os.path.join(part, name), 'w') as file:
        file.write(text)
    return folder.name

  def test_not_a_gap_stub(self) -> None:
    """A stub whose reason starts 'not a gap', RitualGenerator's words,
    is sorted into the row of what is not a gap, never 'Unsorted'."""
    info = ("not a gap: takes a list of 'DomProperty', a class of Qt's "
            "private header 'ui4_p.h', which Qt keeps out of its public "
            "API, and cutienator covers that alone")
    func = ('void QAbstractFormBuilder::applyProperties(QObject *o, const '
            'QList<DomProperty *> &properties)')
    self.assertEqual(GAPS.categoryOfStub(func, info), GAPS.NOT_A_GAP)

  def test_closed_names_read(self) -> None:
    """The classes named in quotes before 'which Qt keeps out of its
    public API', back to the colon or full stop before: a cute class
    and a file name are passed by."""
    package = self._package()
    cuteNames = set(GAPS.readAncestors(package))
    self.assertIn('QObject', cuteNames)
    closed = GAPS.readClosedNames(package, cuteNames)
    self.assertEqual(closed, {'DomUI', 'QtResourceSet'})

  def test_names_closed_whole_words(self) -> None:
    """A declaration names a closed class only by the whole name, with
    or without the scope written before it."""
    closed = {'DomUI'}
    self.assertTrue(GAPS.namesClosed('void f(DomUI *)', closed))
    self.assertTrue(GAPS.namesClosed('void f(Ns::DomUI *)', closed))
    self.assertFalse(GAPS.namesClosed('void f(DomUIs *)', closed))
    self.assertFalse(GAPS.namesClosed('void f(QDomUI *)', closed))

  def _run(self, package: str, *more: str) -> str:
    """Gives what 'main' prints for the package and an empty list of
    stubs, with the words 'more' after them."""
    stubs = os.path.join(package, 'stubs.tsv')
    with open(stubs, 'w') as file:
      file.write('')
    printed = io.StringIO()
    words = ['gap_categories.py', package, stubs, *more]
    with mock.patch.object(sys, 'argv', words):
      with contextlib.redirect_stdout(printed):
        GAPS.main()
    return printed.getvalue()

  def _row(self, printed: str, start: str) -> List[str]:
    """The words of the row of the table starting with 'start'."""
    for line in printed.splitlines():
      if line.startswith(start):
        return line[len(start):].split()
    self.fail('no row %r in:\n%s' % (start, printed))

  def test_virtual_naming_a_closed_class_not_in_total(self) -> None:
    """A function Qt calls itself naming a closed class is counted in the
    row of what is not a gap, and not in the total; one naming none is
    counted as before; the constants of enums with no name are said to
    be not measured without '--work'."""
    printed = self._run(self._package())
    self.assertEqual(self._row(printed, GAPS.NOT_A_GAP), ['2', '0', '2'])
    self.assertEqual(self._row(printed, GAPS.VIRTUAL_UNSORTED),
                     ['1', '0', '1'])
    self.assertEqual(self._row(printed, 'Total'), ['1', '0', '1'])
    row = self._row(printed, GAPS.ANONYMOUS_CATEGORY)
    self.assertEqual(row[:3], ['-', '-', '-'])
    self.assertIn('not measured', printed)

  def test_arguments(self) -> None:
    """'--work' takes two folders wherever it stands; any other number
    of words is refused with the use of the script."""
    self.assertEqual(
        GAPS.readArguments(['p', 's', '--work', 'w', 'q', 'u']),
        ('p', 's', 'u', 'w', 'q'))
    self.assertEqual(GAPS.readArguments(['p', 's']),
                     ('p', 's', None, None, None))
    for wrong in (['p'], ['p', 's', 'u', 'x'], ['p', 's', '--work', 'w']):
      with self.assertRaises(SystemExit):
        GAPS.readArguments(wrong)

  def test_anonymous_constants_counted(self) -> None:
    """Of the enums with no name the tree knows, a constant counts where
    its class has a class file whose body sets no class value of that
    name; a private enum, an enum in a namespace and a class with no
    class file count nothing."""
    package = self._package()
    work = os.path.join(package, 'work')
    os.makedirs(os.path.join(work, 'readings', 'QtDesigner'))
    records = {
        ('QtDesigner', 'QBuilder'): [
            {'insideClass': True, 'access': 'public',
             'members': [('Type', 1), ('UserType', 65536)]},
            {'insideClass': True, 'access': 'private',
             'members': [('Hidden', 2)]}],
        ('QtDesigner', 'QtDesigner'): [
            {'insideClass': False, 'access': 'public',
             'members': [('Loose', 3)]}],
        ('QtDesigner', 'QGone'): [
            {'insideClass': True, 'access': 'public',
             'members': [('Type', 4)]}],
    }  # type: Dict[Any, List[Dict[str, Any]]]

    class Folder:
      """Stands for HeaderFolder."""

      def setSourceFolder(self, folder: str) -> None:
        """Takes the source folder."""

      def setFolder(self, folder: str) -> None:
        """Takes the folder of the headers."""

    class Reader:
      """Stands for HeaderReader: every part is read."""

      @staticmethod
      def setHeaderFolder(folder: Any) -> None:
        """Takes the header folder."""

      def setPartName(self, name: str) -> None:
        """Takes the part."""

      def setPrivate(self, private: bool) -> None:
        """Takes whether private headers are read."""

      def setWorkFolder(self, folder: str) -> None:
        """Takes the folder of the readings."""

      def isRead(self) -> bool:
        """Every part is read."""
        return True

    if os.path.join(REPOSITORY, 'bin') not in sys.path:
      sys.path.insert(0, os.path.join(REPOSITORY, 'bin'))
    import dev_tooling

    class Tree(dev_tooling.DependencyTree):
      """Stands for DependencyTree, knowing 'records' alone. It is one,
      as ClassGenerator, which says where a class file lies, takes no
      other."""

      def setHeaderReaders(self, *parts: Any) -> None:
        """Takes the parts."""

      def getClassKey(self, className: str, partName: str) -> Any:
        """Every name without '::' is a class of the part asked."""
        if '::' in className:
          raise LookupError(className)
        return partName, className

      def getAnonymousOwners(self) -> List[Any]:
        """The owners of 'records'."""
        return [*records]

      def getAnonymousRecords(self, owner: str, part: str) -> List[Any]:
        """The records of an owner."""
        return records[part, owner]

    with mock.patch.object(dev_tooling, 'HeaderFolder', Folder), (
        mock.patch.object(dev_tooling, 'HeaderReader', Reader)), (
        mock.patch.object(dev_tooling, 'DependencyTree', Tree)):
      with contextlib.redirect_stdout(io.StringIO()):
        found = GAPS.countAnonymous(package, work, 'qtbase')
    path = os.path.join(package, 'QtDesigner', '_q_builder.py')
    self.assertEqual(found, [(True, path, 'QBuilder::UserType')])
    with self.assertRaises(FileNotFoundError):
      GAPS.countAnonymous(package, os.path.join(package, 'none'), 'q')


if __name__ == '__main__':
  unittest.main()
