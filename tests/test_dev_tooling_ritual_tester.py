"""Regression tests of RitualTester's checks 4 and 5, finding 42, on a
generator and a tree that stand in for real ones: nothing is compiled,
the compile step is stopped by a fake '_run'."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest
from typing import Any, Dict, List, Optional, Tuple

#  The tooling lives in 'bin' of the repository, beside 'src'.
BIN = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'bin')
if BIN not in sys.path:
  sys.path.insert(0, BIN)

from dev_tooling import (DependencyTree, RitualGenerator,  # noqa: E402
                         RitualTester)

STOP = 'cutienator test: compiling stopped'


class _Tree(DependencyTree):
  """Gives one record, and says which classes C++ can copy."""

  __the_record__ = None
  __copyable__ = frozenset()
  __anonymous__ = None

  def getClassRecord(self, className: str, partName: str) -> Dict:
    """Gives the one record."""
    return self.__the_record__

  def getClassKey(self, className: str, partName: str) -> Tuple:
    """Gives the part and the class."""
    return partName, className

  def getCopyableNames(self, **kwargs: Any) -> frozenset:
    """Gives the classes it was told C++ can copy."""
    return self.__copyable__

  def getAnonymousPlace(self, className: str, partName: str) -> Any:
    """Gives the place it was told of a class with no name."""
    return self.__anonymous__


class _Generator(RitualGenerator):
  """Gives what it is told it wrote, and files that match."""

  __the_tree__ = None
  __the_class__ = ''
  __the_part__ = 'QtWidgets'
  __the_written__ = ()
  __the_unwritten__ = ()
  __listed_reasons__ = ()
  __the_file__ = ''

  def getDependencyTree(self) -> Any:
    """Gives the tree it was told."""
    return self.__the_tree__

  def getClassName(self) -> str:
    """Gives the class it was told."""
    return self.__the_class__

  def getPartName(self) -> str:
    """Gives the part it was told."""
    return self.__the_part__

  def getWritten(self, **kwargs: Any) -> Tuple:
    """Gives the plans it was told it wrote."""
    return self.__the_written__

  def getNotWritten(self) -> Tuple:
    """Gives the functions it was told it did not write."""
    return self.__the_unwritten__

  def getNotWrittenListed(self) -> Tuple:
    """Gives those of the functions it did not write that are one once
    more with a list: the very entries whose reason it was told."""
    return (*(entry for entry in self.__the_unwritten__
              if entry[1] in self.__listed_reasons__),)

  def getRitualFile(self) -> str:
    """Gives the ritual file the test wrote."""
    return self.__the_file__

  def getRitualText(self) -> str:
    """Gives the text of that ritual file."""
    return 'ritual text'

  def getSigilFile(self) -> str:
    """Gives the sigil file beside it."""
    return self.__the_file__ + '.json'

  def getSigils(self) -> Dict:
    """Gives no sigil."""
    return dict()

  def getSigilText(self) -> str:
    """Gives the text of a sigil file of no sigil."""
    return json.dumps(dict(sigils=dict()))

  def getFileConditions(self) -> Tuple:
    """Gives no condition."""
    return ()


class _Tester(RitualTester):
  """Stops before compiling."""

  def getCommand(self) -> Tuple[str, ...]:
    """Gives no command."""
    return ()

  @staticmethod
  def _run(*command: str, **kwargs: Any) -> Tuple[int, str, str]:
    """Stops the compiling, saying so."""
    return 1, '', STOP


def _plan(name: str, kind: str, **more: Any) -> Dict:
  """A plan of a ritual, of its name and kind."""
  return dict(ritualName=name, kind=kind, function=name, **more)


def _field(name: str, cppType: str) -> Dict:
  """A record of a data member, of its name and type."""
  return dict(kind='FieldDecl', name=name, type=dict(qualType=cppType))


EXTRA = 'QTextEdit::ExtraSelection'
PIECES = '9QTextEdit14ExtraSelection'


class TestRitualTester(unittest.TestCase):
  """Finding 42."""

  def setUp(self) -> None:
    """A ritual file and its sigil file the test writes, then removes."""
    folder = tempfile.mkdtemp()
    self.ritualFile = os.path.join(folder, 'ritual.cpp')
    with open(self.ritualFile, 'w') as file:
      file.write('ritual text')
    with open(self.ritualFile + '.json', 'w') as file:
      file.write(json.dumps(dict(sigils=dict())))

    def clean() -> None:
      """Removes the two files and their folder."""
      os.remove(self.ritualFile)
      os.remove(self.ritualFile + '.json')
      os.rmdir(folder)

    self.addCleanup(clean)

  def _faults(
      self,
      className: str,
      record: Dict,
      written: List[Dict],
      unwritten: List[Tuple[str, str]],
      copyable: bool = True,
      listed: Tuple[str, ...] = (),
  ) -> Tuple[str, ...]:
    """Gives the faults RitualTester finds before compiling. 'listed'
    holds the reasons of the entries of 'unwritten' that are a function
    once more with a list."""
    tree = _Tree()
    tree.__the_record__ = record
    if copyable:
      tree.__copyable__ = frozenset({('QtWidgets', className)})
    generator = _Generator()
    generator.__the_tree__ = tree
    generator.__the_class__ = className
    generator.__the_written__ = (*written,)
    generator.__the_unwritten__ = (*unwritten,)
    generator.__listed_reasons__ = listed
    generator.__the_file__ = self.ritualFile
    tester = _Tester()
    tester.setRitualGenerator(generator)
    faults = tester.getFaults()
    self.assertTrue(faults and STOP in faults[-1], faults)
    return faults[:-1]

  def _extraSelection(self) -> Dict:
    """The record of QTextEdit::ExtraSelection."""
    return dict(
        kind='CXXRecordDecl', name='ExtraSelection',
        definitionData=dict(
            defaultCtor=dict(exists=True),
            copyCtor=dict(implicitHasConstParam=True)),
        inner=[_field('cursor', 'QTextCursor'),
               _field('format', 'QTextCharFormat')])

  def _extraWritten(self) -> List[Dict]:
    """The plans of the rituals of ExtraSelection written."""
    return [
        _plan('ritual_ZN%sC1Ev' % PIECES, 'constructor'),
        _plan('ritual_ZN%sC1ERKS0_' % PIECES, 'constructor'),
        _plan('ritual_ZN%sD1Ev' % PIECES, 'destructor'),
        _plan('ritual_get_%s6cursor' % PIECES, 'field'),
        _plan('ritual_set_%s6cursor' % PIECES, 'field'),
        _plan('ritual_get_%s6format' % PIECES, 'field'),
        _plan('ritual_meta_type_x', 'meta type'),
    ]

  def test_fields_and_made_constructors(self) -> None:
    """A class with data members and the constructors the compiler
    writes, all accounted for, has no fault."""
    faults = self._faults(
        EXTRA, self._extraSelection(), self._extraWritten(),
        [('writes the data member QTextCharFormat %s::format' % EXTRA,
          'the compiler refuses it')])
    self.assertEqual(faults, ())

  def test_field_reason(self) -> None:
    """A data member that gets no ritual, with its reason, is no
    function of the header."""
    written = [p for p in self._extraWritten() if 'format' not in (
        p['ritualName'])]
    faults = self._faults(
        EXTRA, self._extraSelection(), written,
        [('the data member QTextCharFormat %s::format' % EXTRA,
          'a data member of a type that cannot be passed yet')])
    self.assertEqual(faults, ())

  def test_field_of_no_member_fails(self) -> None:
    """A ritual of a data member the class does not have is a fault."""
    written = [*self._extraWritten(),
               _plan('ritual_get_%s5ghost' % PIECES, 'field')]
    faults = self._faults(EXTRA, self._extraSelection(), written, [])
    self.assertEqual(len(faults), 1, faults)
    self.assertIn('ritual_get_%s5ghost' % PIECES, faults[0])

  def test_data_member_reason_of_no_member_fails(self) -> None:
    """A reason given for a data member the class lacks is a fault."""
    faults = self._faults(
        EXTRA, self._extraSelection(), self._extraWritten(),
        [('the data member int %s::ghost' % EXTRA, 'some reason')])
    self.assertEqual(len(faults), 1, faults)
    self.assertIn('ghost', faults[0])

  def test_missing_made_constructor_fails(self) -> None:
    """A constructor the compiler writes that the generator does not
    account for is a fault of the count."""
    written = [p for p in self._extraWritten()
               if not p['ritualName'].endswith('C1ERKS0_')]
    faults = self._faults(EXTRA, self._extraSelection(), written, [])
    self.assertEqual(len(faults), 1, faults)
    self.assertIn('declares', faults[0])

  def _painter(self) -> Dict:
    """The record of QPainter, of four functions."""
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

  def test_listed_written(self) -> None:
    """The ritual of a function once more with a list is named after
    that function and counts no more."""
    written = [
        _plan('ritual_ZN8QPainterC1Ev', 'constructor'),
        _plan('ritual_ZN8QPainterD1Ev', 'destructor'),
        _plan('ritual_ZN8QPainter10drawPointsEPK7QPointFi', 'method'),
        _plan('ritual_listed_ZN8QPainter10drawPointsEPK7QPointFi', 'method',
              listedFrom='ritual_ZN8QPainter10drawPointsEPK7QPointFi'),
        _plan('ritual_ZN8QPainter3endEv', 'method'),
    ]
    faults = self._faults('QPainter', self._painter(), written, [],
                          copyable=False)
    self.assertEqual(faults, ())

  def test_listed_not_written(self) -> None:
    """The function once more with a list, not written, with a reason,
    is no fault either."""
    written = [
        _plan('ritual_ZN8QPainterC1Ev', 'constructor'),
        _plan('ritual_ZN8QPainterD1Ev', 'destructor'),
        _plan('ritual_ZN8QPainter10drawPointsEPK7QPointFi', 'method'),
        _plan('ritual_ZN8QPainter3endEv', 'method'),
    ]
    faults = self._faults(
        'QPainter', self._painter(), written,
        [('void QPainter::drawPoints(const QList<QPointF> &points)',
          'no cute class yet')],
        copyable=False, listed=('no cute class yet',))
    self.assertEqual(faults, ())

  def test_listed_of_no_function_fails(self) -> None:
    """A ritual named as a listed one of no function is a fault."""
    written = [
        _plan('ritual_ZN8QPainterC1Ev', 'constructor'),
        _plan('ritual_ZN8QPainterD1Ev', 'destructor'),
        _plan('ritual_ZN8QPainter10drawPointsEPK7QPointFi', 'method'),
        _plan('ritual_listed_ZN8QPainter4nopeEv', 'method'),
        _plan('ritual_ZN8QPainter3endEv', 'method'),
    ]
    faults = self._faults('QPainter', self._painter(), written, [],
                          copyable=False)
    self.assertEqual(len(faults), 1, faults)
    self.assertIn('ritual_listed_ZN8QPainter4nopeEv', faults[0])

  def test_function_left_out_fails(self) -> None:
    """A function of the header the generator does not account for is
    a fault of the count, a twin or not."""
    written = [
        _plan('ritual_ZN8QPainterC1Ev', 'constructor'),
        _plan('ritual_ZN8QPainterD1Ev', 'destructor'),
        _plan('ritual_ZN8QPainter10drawPointsEPK7QPointFi', 'method'),
    ]
    faults = self._faults('QPainter', self._painter(), written, [],
                          copyable=False)
    self.assertEqual(len(faults), 1, faults)
    self.assertIn('declares 4 functions', faults[0])

  def test_too_many_fails(self) -> None:
    """More answers than the functions and their possible twins is a
    fault of the count."""
    written = [
        _plan('ritual_ZN8QPainterC1Ev', 'constructor'),
        _plan('ritual_ZN8QPainterD1Ev', 'destructor'),
        _plan('ritual_ZN8QPainter10drawPointsEPK7QPointFi', 'method'),
        _plan('ritual_ZN8QPainter3endEv', 'method'),
    ]
    faults = self._faults(
        'QPainter', self._painter(), written,
        [('void QPainter::drawPoints(const QList<QPointF> &points)',
          'no cute class yet'), ('void QPainter::other()', 'why')],
        copyable=False, listed=('no cute class yet',))
    self.assertEqual(len(faults), 1, faults)
    self.assertIn('declares 4 functions', faults[0])

  def test_anonymous_namespace(self) -> None:
    """The destructor and copying constructor the compiler writes for
    a class in an anonymous namespace carry that namespace in their
    names, as the generator names their rituals."""
    record = dict(
        kind='CXXRecordDecl', name='Decoded',
        definitionData=dict(copyCtor=dict(implicitHasConstParam=True)),
        inner=[dict(kind='CXXConstructorDecl', name='Decoded',
                    mangledName='_ZN12_GLOBAL__N_17DecodedC1Ei',
                    type=dict(qualType='void (int)'))])
    tree = _Tree()
    tree.__the_record__ = record
    tree.__copyable__ = frozenset({('QtWidgets', 'Decoded')})
    tree.__anonymous__ = 0
    generator = _Generator()
    generator.__the_tree__ = tree
    generator.__the_class__ = 'Decoded'
    generator.__the_written__ = (
        _plan('ritual_ZN12_GLOBAL__N_17DecodedC1Ei', 'constructor'),
        _plan('ritual_ZN12_GLOBAL__N_17DecodedC1ERKS0_', 'constructor'),
        _plan('ritual_ZN12_GLOBAL__N_17DecodedD1Ev', 'destructor'))
    generator.__the_file__ = self.ritualFile
    tester = _Tester()
    tester.setRitualGenerator(generator)
    self.assertEqual(tester.getFaults()[:-1], ())


if __name__ == '__main__':
  unittest.main()
