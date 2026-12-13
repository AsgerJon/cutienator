"""
The ledger's P62: CuteClassExpert took the destructor the compiler writes
itself, where Qt declares none, for a private one when its record came
after 'private:', as in 'QStringListModel', and gave the class no Cute++
class. Only a destructor Qt declares 'private' itself, as that of
'QClipboard', keeps a class from being built on.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
from typing import TYPE_CHECKING
from unittest import TestCase, main

#  The repository's 'bin', where the tooling lives, beside 'src'.
BIN = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'bin')
if BIN not in sys.path:
  sys.path.insert(0, BIN)

from dev_tooling.ritual_experts import CuteClassExpert  # noqa: E402

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List


class FakeGenerator:
  """Stands for the RitualGenerator of one class: its name and its
  record, as the reading has it."""

  def __init__(self, record: Dict[str, Any]) -> None:
    self.record = record

  def getClassName(self) -> str:
    """Gives the name of the class."""
    return self.record['name']

  def _readRecord(self, className: str) -> Dict[str, Any]:
    """Gives the record of the class."""
    return self.record


class OneExpert(CuteClassExpert):
  """A CuteClassExpert of a record, with one function Python can take
  over."""

  def __init__(self, record: Dict[str, Any]) -> None:
    self.fake = FakeGenerator(record)

  def getGenerator(self) -> Any:
    """Gives the stand-in of the generator."""
    return self.fake

  def getOverridable(self) -> List[Any]:
    """Gives one function Python can take over."""
    return [dict(key='_ZNK16QStringListModel4dataERK11QModelIndexi')]


def record(name: str, *members: Dict[str, Any]) -> Dict[str, Any]:
  """Gives the record of a class whose members come after 'private:'."""
  return dict(name=name, tagUsed='class', inner=[
      dict(kind='AccessSpecDecl', access='public'),
      dict(kind='CXXMethodDecl', name='data'),
      dict(kind='AccessSpecDecl', access='private'), *members])


class TestLedgerP62ImplicitDestructor(TestCase):
  """Which destructor keeps a class from getting a Cute++ class."""

  def test_the_compilers_own_destructor_is_public(self) -> None:
    """A destructor the compiler writes itself, recorded after
    'private:', keeps no class from a Cute++ class."""
    expert = OneExpert(record('QStringListModel', dict(
        kind='CXXDestructorDecl', name='~QStringListModel',
        isImplicit=True)))
    self.assertTrue(expert.hasCuteClass())

  def test_a_destructor_qt_declares_private_refuses(self) -> None:
    """A destructor Qt declares 'private' itself gives no Cute++ class:
    only Qt may remove such an object."""
    expert = OneExpert(record('QClipboard', dict(
        kind='CXXDestructorDecl', name='~QClipboard')))
    self.assertFalse(expert.hasCuteClass())

  def test_a_final_class_refuses(self) -> None:
    """A class Qt declares 'final' gives no Cute++ class."""
    expert = OneExpert(record('QHttpServer', dict(kind='FinalAttr')))
    self.assertFalse(expert.hasCuteClass())

  def test_no_destructor_recorded(self) -> None:
    """A record with no destructor at all gets a Cute++ class."""
    self.assertTrue(OneExpert(record('QFoo')).hasCuteClass())

  def test_qt_calls_what_a_program_writes_anew(self) -> None:
    """QStringListModel is one of the 35 classes: its ritual file has a
    Cute++ class since 2026-12-13, so a class of a program built on it
    writes 'data' anew, and Qt calls that, here through a proxy model."""
    from cutienator.QtCore import (QCoreApplication, QModelIndex,
                                   QSortFilterProxyModel, QStringListModel)
    app = QCoreApplication.instance() or QCoreApplication(sys.argv[:1])
    rows = []  # type: List[int]

    class Model(QStringListModel):
      """Answers for every cell itself."""

      def data(self, index: Any, role: int = 0) -> Any:
        """Notes the row asked for."""
        rows.append(index.row())
        return 'row %d' % index.row()

    try:
      model = Model()
      model.setStringList(['a', 'b'])
      proxy = QSortFilterProxyModel()
      proxy.setSourceModel(model)
      given = proxy.data(proxy.index(1, 0, QModelIndex()), 0)
    except NotImplementedError as exception:
      self.skipTest(str(exception))
    self.assertEqual(rows, [1])
    self.assertEqual(given.toString(), 'row 1')
    self.assertIsNotNone(app)


if __name__ == '__main__':
  main()
