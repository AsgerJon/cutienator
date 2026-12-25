"""
TestIndexUgly tests indexes whose model nothing is known of yet, as one QML
hands back long after it got it. The everyday use is in the tests of the
ledger's P223 and P237.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

from cutienator.QtCore import QCoreApplication, QEvent, QList, QModelIndex
from cutienator.QtCore import QObject, QStringListModel
from cutienator.occult import IndexUgly, Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

MAKING = 'ritual_ZNK18QAbstractListModel5indexEiiRK11QModelIndex'


class TestIndexUgly(BaseTest):
  """Tests of 'IndexUgly'."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QCoreApplication.instance() or QCoreApplication(['test'])

  @staticmethod
  def _remove(target: Any) -> None:
    """Has Qt remove an object now."""
    target.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  @staticmethod
  def _made(model: Any, row: int) -> int:
    """Gives the address of a new index C++ made, of which nothing is
    noted."""
    parent = QModelIndex()
    return Rituals.callFrom(
        'QtCore', MAKING, model._addressAs('QAbstractListModel'), row, 0,
        parent._addressAs('QModelIndex'))

  def test_model_learned_late(self) -> None:
    """The model is asked about as the index is first read through."""
    model = QStringListModel(['a', 'b'])
    address = self._made(model, 1)
    IndexUgly.doubt(address)
    index = QModelIndex._cuteOwning(address)
    self.assertEqual(index.row(), 1)
    self.assertEqual(index.data().value(), 'b')
    self.assertIs(index.model(), model)

  def test_model_gone_before(self) -> None:
    """Where the model is gone by then, or another object is there, the index
    says so and is not read through."""
    model = QStringListModel(['a', 'b'])
    address = self._made(model, 1)
    IndexUgly.doubt(address)
    index = QModelIndex._cuteOwning(address)
    self._remove(model)
    self.assertEqual(index.row(), 1)
    with self.assertRaises(RuntimeError):
      index.data()
    with self.assertRaises(RuntimeError):
      index.model()
    other = QObject()
    self.assertIs(
        IndexUgly._learnModel(other._addressAs('QObject')), False)

  def test_list_of_many_models(self) -> None:
    """A list C++ filled with indexes of nine models is looked at one model
    after the other; once one is gone, the list is not read."""
    models = [QStringListModel(['a', 'b']) for _ in range(9)]
    held = QList[QModelIndex]()
    where = int(held.uglySide.getAddress())
    add = QList[QModelIndex]._getRituals()['add']
    for model in models:
      Rituals.callFrom('QtCore', add, where, self._made(model, 0))
    self.assertEqual(len(held), 9)
    self.assertEqual(IndexUgly.modelsOf(where), {
        model._addressAs('QAbstractItemModel') for model in models})
    self.assertIsNone(IndexUgly.needAll(where))
    late = QStringListModel(['c'])
    Rituals.callFrom('QtCore', add, where, self._made(late, 0))
    self._remove(late)
    with self.assertRaises(RuntimeError):
      IndexUgly.needAll(where)
