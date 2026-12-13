"""
TestIntegrate20261212Other6 tests what the integration of 2026-12-12
(group other6) changed in the tooling: ClassTester finds a ritual of
another ritual file as 'Rituals.callFrom' finds it, in the one part
whose sigil files list it; RitualGenerator keeps apart the entries of
the functions once more with a list that get no ritual, and
RitualTester counts the functions of the header exactly with them. It
needs no target file and compiles nothing. The tooling is found in
'bin' of the repository.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import json
import os
import sys
import tempfile
import textwrap
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException
from worktoy.work_test import BaseTest

#  The tooling lives in 'bin' of the repository, beside 'src'.
BIN = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'bin')
if BIN not in sys.path:
  sys.path.insert(0, BIN)

from dev_tooling import (ClassTester, DependencyTree,  # noqa: E402
                         RitualGenerator, RitualTester)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple


def _plan(name: str, kind: str, **more: Any) -> Dict[str, Any]:
  """A plan of a ritual, named after the function it stands for."""
  return dict(ritualName=name, kind=kind, function=name, **more)


class _Tree(DependencyTree):
  """Gives one record, and says no class is copied by C++."""

  __the_record__ = None  # type: Optional[Dict[str, Any]]

  def getClassRecord(self, className: str, partName: str) -> Dict:
    """Gives the record."""
    return self.__the_record__

  def getClassKey(self, className: str, partName: str) -> Tuple:
    """Gives the key of the class."""
    return partName, className

  def getCopyableNames(self, **kwargs: Any) -> frozenset:
    """Gives none."""
    return frozenset()

  def getAnonymousPlace(self, className: str, partName: str) -> Any:
    """Gives no place: the class is in no anonymous namespace."""
    return None


class _Generator(RitualGenerator):
  """Gives what it is told it wrote, and did not write."""

  __the_tree__ = None  # type: Optional[_Tree]
  __the_written__ = ()  # type: Tuple
  __the_unwritten__ = ()  # type: Tuple
  __the_listed__ = ()  # type: Any

  def getDependencyTree(self) -> Any:
    """Gives the tree."""
    return self.__the_tree__

  def getClassName(self) -> str:
    """Gives the class."""
    return 'QPainter'

  def getPartName(self) -> str:
    """Gives the part."""
    return 'QtGui'

  def getWritten(self, **kwargs: Any) -> Tuple:
    """Gives the plans written."""
    return self.__the_written__

  def getNotWritten(self) -> Tuple:
    """Gives the functions not written."""
    return self.__the_unwritten__

  def getNotWrittenListed(self) -> Any:
    """Gives the entries of a function once more with a list."""
    return self.__the_listed__


class TestIntegrate20261212Other6(BaseTest):
  """The tooling changed by group other6."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  ClassTester: a ritual of another ritual file # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  source = textwrap.dedent('''
      class QThing:
        def width(self):
          return self.uglySide.call('ritual_width')
        def freed(self, address):
          Rituals.callFrom('QtDBus', 'ritual_free', address, 10)
        def freedWrong(self, address):
          Rituals.callFrom('QtDBus', 'ritual_free', address)
        def sibling(self, n):
          return self.uglySide.call('ritual_sibling', n)
        def siblingWrong(self):
          return self.uglySide.call('ritual_sibling')
        def shared(self):
          return Rituals.callFrom('QtDBus', 'ritual_shared')
        def sharedHere(self):
          return Rituals.callFrom('QtGui', 'ritual_shared')
        def nowhere(self):
          return Rituals.callFrom('QtDBus', 'ritual_nowhere')
        def nowhereOnObject(self):
          return self.uglySide.call('ritual_nowhere_either')
        def noPart(self):
          return Rituals.callFrom('QtNone', 'ritual_free', 1, 2)
  ''')

  def _package(self) -> str:
    """A package folder with sigil files of QtCore, QtGui and QtWidgets,
    and an empty folder of QtDBus, which goes when the test ends."""
    folder = tempfile.TemporaryDirectory()
    self.addCleanup(folder.cleanup)
    rituals = os.path.join(folder.name, 'occult', 'rituals')
    files = {
        ('QtCoreRituals', 'cute_slot_object.json'): dict(
            ritual_free=['nothing', 'address', 'int']),
        ('QtCoreRituals', 'q_sibling.json'): dict(
            ritual_sibling=['int', 'address', 'int']),
        ('QtGuiRituals', 'q_shared.json'): dict(
            ritual_shared=['nothing']),
        ('QtWidgetsRituals', 'q_shared.json'): dict(
            ritual_shared=['nothing']),
    }
    for (partFolder, name), sigils in files.items():
      os.makedirs(os.path.join(rituals, partFolder), exist_ok=True)
      with open(os.path.join(rituals, partFolder, name), 'w') as file:
        json.dump(dict(about=[], sigils=sigils), file)
    os.makedirs(os.path.join(rituals, 'QtDBusRituals'))
    return folder.name

  @staticmethod
  def _classTester(partName: str, kept: Optional[str]) -> ClassTester:
    """A ClassTester whose generator has one ritual, 'ritual_width', of
    the part given, and the package folder given."""

    class Rituals:
      """Gives the plans."""

      def getWritten(self) -> List[Dict[str, Any]]:
        """Gives the one plan."""
        return [dict(kind='method', ritualName='ritual_width',
                     sigil=['int', 'address'], function='width')]

    class Generator:
      """Answers what '_checkCalls' asks."""

      def getClassName(self) -> str:
        """Gives the class."""
        return 'QThing'

      def getPartName(self) -> str:
        """Gives the part."""
        return partName

      def getAllGenerators(self) -> List[Any]:
        """Gives itself."""
        return [self]

      def getRitualGenerator(self) -> Any:
        """Gives the plans."""
        return Rituals()

      def getFurtherBaseNames(self) -> List[str]:
        """Gives none."""
        return []

      def getLeftOut(self) -> List[Tuple[str, str]]:
        """Gives none."""
        return []

      def getKeptFolder(self) -> Optional[str]:
        """Gives the package folder."""
        return kept

    tester = ClassTester()
    tester.__class_generator__ = Generator()
    return tester

  def test_a_ritual_one_other_part_lists(self) -> None:
    """A ritual the part named does not list, and one other part does,
    is found there, as 'Rituals.callFrom' finds it: no fault, save a
    count unlike its sigil. So is a hand ritual of another ritual file
    of the class's part called on the object."""
    faults = []  # type: List[str]
    tester = self._classTester('QtCore', self._package())
    tester._checkCalls(ast.parse(self.source), faults)
    said = '\n'.join(faults)
    self.assertNotIn("'ritual_free' as", said)
    self.assertIn("hands the ritual 'ritual_free' of the part 'QtCore' 1 "
                  "things, and its sigil says it takes 2", said)
    self.assertNotIn("'ritual_sibling' as", said)
    self.assertIn("hands the ritual 'ritual_sibling' of the part "
                  "'QtCore' 1 things, and its sigil says it takes 2", said)
    self.assertEqual(
        len([one for one in faults if "'ritual_free'" in one]), 1, said)
    self.assertEqual(
        len([one for one in faults if "'ritual_sibling'" in one]), 1, said)

  def test_a_ritual_no_part_lists(self) -> None:
    """A ritual no part lists is a fault, called through
    'Rituals.callFrom' or on the object."""
    faults = []  # type: List[str]
    tester = self._classTester('QtCore', self._package())
    tester._checkCalls(ast.parse(self.source), faults)
    said = '\n'.join(faults)
    self.assertIn("calls the ritual 'ritual_nowhere' as the part 'QtDBus' "
                  "sees it, and no ritual file of that part has it, nor "
                  "one of another part", said)
    self.assertIn("calls the ritual 'ritual_nowhere_either' as the part "
                  "'QtCore' sees it, and no ritual file of that part has "
                  "it, nor one of another part", said)

  def test_a_ritual_several_parts_list(self) -> None:
    """A ritual several parts list, the part named none of them, is a
    fault saying which part runs it cannot be known; seen from one of
    them it is that part's."""
    faults = []  # type: List[str]
    tester = self._classTester('QtCore', self._package())
    tester._checkCalls(ast.parse(self.source), faults)
    said = '\n'.join(faults)
    shared = [one for one in faults if "'ritual_shared'" in one]
    self.assertEqual(len(shared), 1, said)
    self.assertIn("as the part 'QtDBus' sees it, which does not list it, "
                  "and QtGui and QtWidgets each list it", shared[0])
    self.assertIn('cannot be known here', shared[0])

  def test_a_part_with_no_folder(self) -> None:
    """A part named that has no folder of ritual files is no fault where
    one other part lists the ritual, as 'Rituals.callFrom' runs it
    there; the count is checked against that part's sigil."""
    faults = []  # type: List[str]
    tester = self._classTester('QtCore', self._package())
    tester._checkCalls(ast.parse(self.source), faults)
    said = '\n'.join(faults)
    self.assertNotIn("'QtNone'", said)
    self.assertEqual(len(faults), 5, said)

  def test_no_package_folder(self) -> None:
    """With no package folder set, a ritual of another ritual file is a
    fault naming 'ClassGenerator.setKeptFolder', on the object too."""
    faults = []  # type: List[str]
    tester = self._classTester('QtCore', None)
    tester._checkCalls(ast.parse(self.source), faults)
    said = '\n'.join(faults)
    self.assertIn("calls the ritual 'ritual_sibling' as the part 'QtCore' "
                  "sees it, which is not of the class's ritual file", said)
    self.assertIn("'ClassGenerator.setKeptFolder'", said)
    self.assertNotIn("'ritual_width'", said)

  def test_listing_refuses_other_types(self) -> None:
    """'_findListing' and '_checkElsewhere' refuse arguments not of
    their types."""
    tester = self._classTester('QtCore', self._package())
    with self.assertRaises(TypeException):
      tester._findListing(7, dict())
    with self.assertRaises(TypeException):
      tester._findListing('ritual_free', [])
    with self.assertRaises(TypeException):
      tester._checkElsewhere('ritual_free', 'QtCore', True, dict())
    with self.assertRaises(TypeException):
      tester._checkElsewhere('ritual_free', None, 1, dict())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  RitualGenerator: the listed rituals taken out  # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_listed_taken_out_are_found(self) -> None:
    """Of each listed plan no longer written, the first entry added with
    its words not given already is given: the very entry."""
    kept = _plan('drawPoints(const QList<QPointF> &)', 'method')
    lost = _plan('drawLines(const QList<QLineF> &)', 'method')
    lostToo = _plan('drawRects(const QList<QRectF> &)', 'method')
    header = ('drawLines(const QList<QLineF> &)', 'refused, header')
    listed = ('drawLines(const QList<QLineF> &)', 'refused, listed')
    rects = ('drawRects(const QList<QRectF> &)', 'refused')
    other = ('end()', 'refused')
    added = [other, header, rects, listed]
    found = RitualGenerator.findListedTakenOut(
        [kept, lost, lostToo], [kept], added)
    self.assertEqual(len(found), 2)
    self.assertIs(found[0], header)
    self.assertIs(found[1], rects)
    found = RitualGenerator.findListedTakenOut(
        [lost, lost], [], added)
    self.assertIs(found[0], header)
    self.assertIs(found[1], listed)
    self.assertEqual(
        RitualGenerator.findListedTakenOut([kept], [kept], []), [])

  def test_listed_taken_out_with_no_entry_raises(self) -> None:
    """A listed plan taken out with no entry saying why is raised, and
    so is an argument that is no list."""
    lost = _plan('drawLines(const QList<QLineF> &)', 'method')
    with self.assertRaises(RuntimeError) as caught:
      RitualGenerator.findListedTakenOut(
          [lost], [], [('end()', 'refused')])
    self.assertIn('drawLines', str(caught.exception))
    with self.assertRaises(TypeException):
      RitualGenerator.findListedTakenOut((lost,), [], [])
    with self.assertRaises(TypeException):
      RitualGenerator.findListedTakenOut([lost], [], ())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  RitualTester: the count, exact # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _painter() -> Dict[str, Any]:
    """The record of a QPainter with a plain constructor, a destructor,
    'drawPoints' of an address and a count, and 'end'."""
    points = dict(
        kind='CXXMethodDecl', name='drawPoints',
        mangledName='_ZN8QPainter10drawPointsEPK7QPointFi',
        type=dict(qualType='void (const QPointF *, int)'),
        inner=[dict(kind='ParmVarDecl', name='points',
                    type=dict(qualType='const QPointF *')),
               dict(kind='ParmVarDecl', name='pointCount',
                    type=dict(qualType='int'))])
    end = dict(kind='CXXMethodDecl', name='end',
               mangledName='_ZN8QPainter3endEv',
               type=dict(qualType='bool ()'))
    destructor = dict(kind='CXXDestructorDecl', name='~QPainter',
                      mangledName='_ZN8QPainterD1Ev')
    plain = dict(kind='CXXConstructorDecl', name='QPainter',
                 mangledName='_ZN8QPainterC1Ev',
                 type=dict(qualType='void ()'))
    return dict(kind='CXXRecordDecl', name='QPainter',
                definitionData=dict(defaultCtor=dict(exists=True)),
                inner=[plain, destructor, points, end])

  def _accountingFaults(self, written: List[Dict[str, Any]],
                        unwritten: List[Tuple[str, str]],
                        listed: Any) -> List[str]:
    """The faults of checks 4 and 5 for a QPainter of the plans given."""
    tree = _Tree()
    tree.__the_record__ = self._painter()
    generator = _Generator()
    generator.__the_tree__ = tree
    generator.__the_written__ = (*written,)
    generator.__the_unwritten__ = (*unwritten,)
    generator.__the_listed__ = listed
    tester = RitualTester()
    tester.setRitualGenerator(generator)
    return tester._findAccountingFaults()

  def _painterWritten(self, end: bool = True) -> List[Dict[str, Any]]:
    """The plans of the constructor, the destructor, 'drawPoints' and,
    where asked, 'end'."""
    written = [
        _plan('ritual_ZN8QPainterC1Ev', 'constructor'),
        _plan('ritual_ZN8QPainterD1Ev', 'destructor'),
        _plan('ritual_ZN8QPainter10drawPointsEPK7QPointFi', 'method'),
    ]
    if end:
      written.append(_plan('ritual_ZN8QPainter3endEv', 'method'))
    return written

  def test_listed_not_written_counts_nothing(self) -> None:
    """The entry of a function once more with a list that gets no
    ritual counts nothing, as one written counts nothing."""
    listed = ('void QPainter::drawPoints(const QList<QPointF> &points)',
              'no cute class yet')
    faults = self._accountingFaults(
        self._painterWritten(), [listed], (listed,))
    self.assertEqual(faults, [])
    written = [*self._painterWritten(), _plan(
        'ritual_listed_ZN8QPainter10drawPointsEPK7QPointFi', 'method',
        listedFrom='ritual_ZN8QPainter10drawPointsEPK7QPointFi')]
    self.assertEqual(self._accountingFaults(written, [], ()), [])

  def test_left_out_function_and_listed_not_written(self) -> None:
    """'end' left out, and the function once more with a list not
    written: the count is short by one, and that is a fault. Before,
    the one stood in for the other."""
    listed = ('void QPainter::drawPoints(const QList<QPointF> &points)',
              'no cute class yet')
    faults = self._accountingFaults(
        self._painterWritten(end=False), [listed], (listed,))
    self.assertEqual(len(faults), 1, faults)
    self.assertIn('declares 4 functions', faults[0])
    self.assertIn('accounts for 3', faults[0])

  def test_an_extra_entry_is_a_fault(self) -> None:
    """An entry of those not written that is no function of the header
    and not given as listed is a fault of the count."""
    listed = ('void QPainter::drawPoints(const QList<QPointF> &points)',
              'no cute class yet')
    faults = self._accountingFaults(
        self._painterWritten(), [listed], ())
    self.assertEqual(len(faults), 1, faults)
    self.assertIn('accounts for 5', faults[0])

  def test_listed_given_wrong(self) -> None:
    """A listed entry that is no entry of those not written, more listed
    rituals than functions of an address and a count, and no tuple, are
    each refused."""
    listed = ('void QPainter::drawPoints(const QList<QPointF> &points)',
              'no cute class yet')
    alike = (listed[0], listed[1])
    faults = self._accountingFaults(
        self._painterWritten(), [listed], (alike,))
    self.assertTrue(any('is no entry of those not written' in one
                        for one in faults), faults)
    written = [*self._painterWritten(), _plan(
        'ritual_listed_ZN8QPainter10drawPointsEPK7QPointFi', 'method',
        listedFrom='ritual_ZN8QPainter10drawPointsEPK7QPointFi')]
    faults = self._accountingFaults(written, [listed], (listed,))
    self.assertTrue(any('take an address and a count' in one
                        for one in faults), faults)
    with self.assertRaises(TypeException):
      self._accountingFaults(self._painterWritten(), [], None)
