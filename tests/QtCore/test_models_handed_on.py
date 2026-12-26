"""
TestModelsHandedOn has a program's class take everything Qt asks of a model
and hand it on to Qt: a proxy and a view on top of it have to see what they
see on Qt's own class. By hand.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, Callable, List, Set

from worktoy.work_test import BaseTest

from cutienator.QtCore import QAbstractItemModel
from cutienator.QtCore import QConcatenateTablesProxyModel
from cutienator.QtCore import QCoreApplication, QIdentityProxyModel
from cutienator.QtCore import QModelIndex, QSortFilterProxyModel, QStringList
from cutienator.QtCore import QStringListModel, Qt, QTransposeProxyModel
from cutienator.QtGui import QStandardItem, QStandardItemModel

TAKEN = (
    'index', 'parent', 'sibling', 'rowCount', 'columnCount', 'hasChildren',
    'data', 'setData', 'headerData', 'setHeaderData', 'itemData',
    'setItemData', 'clearItemData', 'mimeTypes', 'mimeData',
    'canDropMimeData', 'dropMimeData', 'supportedDropActions',
    'supportedDragActions', 'insertRows', 'insertColumns', 'removeRows',
    'removeColumns', 'moveRows', 'moveColumns', 'fetchMore', 'canFetchMore',
    'flags', 'sort', 'buddy', 'match', 'span', 'roleNames', 'multiData',
    'submit', 'revert', 'resetInternalData', 'setSourceModel',
    'mapToSource', 'mapFromSource', 'mapSelectionToSource',
    'mapSelectionFromSource', 'filterAcceptsRow', 'filterAcceptsColumn',
    'lessThan')
#  What is private in C++ no program writes.
PRIVATE = {'QStringListModel': ('parent', 'columnCount', 'hasChildren')}
WORDS = ['pear', 'apple', 'plum', 'fig', 'cherry']
SHOWN = Qt.ItemDataRole.DisplayRole
EDITED = Qt.ItemDataRole.EditRole


def handingOn(base: type) -> type:
  """Gives a class built on one of Qt's that takes all it can, notes the name
  and hands it on."""

  def write(name: str) -> Callable:
    """Gives the function for a name."""

    def own(self, *args: Any) -> Any:
      """Notes the call, and hands it on."""
      made.taken.add(name)
      return getattr(super(made, self), name)(*args)

    own.__name__ = name
    return own

  taken = set()  # type: Set[str]
  space = {name: write(name) for name in TAKEN if hasattr(base, name)
           and name not in PRIVATE.get(base.__name__, ())}
  space.update({'__module__': __name__, 'taken': taken,
                '__qualname__': 'Own%s' % base.__name__})
  made = type(base)('Own%s' % base.__name__, (base,), space)
  return made


def table() -> QStandardItemModel:
  """Gives a table of words, and one row with a row of its own."""
  model = QStandardItemModel()
  for at, word in enumerate(WORDS):
    model.appendRow([QStandardItem(word), QStandardItem(str(at))])
  model.item(1, 0).appendRow([QStandardItem('inner'), QStandardItem('9')])
  model.setHorizontalHeaderLabels(QStringList(['word', 'place']))
  return model


def told(model: QAbstractItemModel, above: QModelIndex) -> List[Any]:
  """Gives all a model says, below an index."""
  out = []
  for row in range(model.rowCount(above)):
    for column in range(model.columnCount(above)):
      index = model.index(row, column, above)
      out.append((
          row, column, model.data(index, SHOWN).toString(),
          model.flags(index).value if hasattr(
              model.flags(index), 'value') else str(model.flags(index)),
          model.hasChildren(index), told(model, index) if column == 0
          else None))
  return out


class TestModelsHandedOn(BaseTest):
  """A model of Python, asked by Qt."""

  @classmethod
  def setUpClass(cls) -> None:
    """Models tell of changes in an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication(sys.argv[:1])

  def follow(self, model: QAbstractItemModel) -> List[Any]:
    """Asks a model by way of Qt's own proxy, and changes it so."""
    above, out = QIdentityProxyModel(), []
    above.setSourceModel(model)
    nothing = QModelIndex()

    def note(word: str, *said: Any) -> None:
      """Notes what a step gave, and what is there now."""
      out.append((word, said, told(above, nothing)))

    note('start', [above.headerData(at, Qt.Orientation.Horizontal, SHOWN)
                   .toString() for at in range(3)])
    first = above.index(0, 0)
    note('edited', above.setData(first, 'grape', EDITED))
    note('found', [each.row() for each in above.match(
        first, SHOWN, 'fig', 1, Qt.MatchFlag.MatchExactly)])
    data = above.mimeData([first])
    note('carried', [*above.mimeTypes()], None if data is None else [
        *data.formats()])
    note('may drop', data is not None and above.canDropMimeData(
        data, Qt.DropAction.CopyAction, 1, 0, nothing))
    note('dropped', data is not None and above.dropMimeData(
        data, Qt.DropAction.CopyAction, 1, 0, nothing))
    note('more', above.insertRows(1, 2, nothing))
    note('fewer', above.removeRows(1, 1, nothing))
    note('wider', above.insertColumns(0, 1, nothing))
    note('narrower', above.removeColumns(0, 1, nothing))
    note('moved', above.moveRows(nothing, 0, 1, nothing, 3))
    above.sort(0, Qt.SortOrder.DescendingOrder)
    note('sorted')
    note('all of one', sorted(
        key for key in above.itemData(above.index(0, 0)).keys()))
    note('the rest', above.submit(), above.canFetchMore(nothing),
         above.buddy(first).row(), above.span(first).width(), sorted(
             bytes(each) for each in above.roleNames().values()))
    above.revert()
    return out

  def compare(self, base: type, ready: Callable) -> type:
    """Follows Qt's class and the one that hands on, and compares."""
    made = handingOn(base)
    wanted, given = (self.follow(self.kept(one, ready))
                     for one in (base, made))
    self.assertEqual([each[0] for each in wanted], [
        each[0] for each in given])
    for one, other in zip(wanted, given):
      self.assertEqual(one, other, one[0])
    return made

  def kept(self, make: type, ready: Callable) -> QAbstractItemModel:
    """Makes a model, and holds it and what is below it."""
    model = make()
    self.addCleanup(lambda held: None, (model, ready(model)))
    return model

  @staticmethod
  def below(proxy: Any) -> QStandardItemModel:
    """Puts a table under a proxy."""
    model = table()
    proxy.setSourceModel(model)
    return model

  def test_lists_and_tables(self) -> None:
    """Models that hold what they show."""
    made = self.compare(QStringListModel, lambda one: one.setStringList(
        QStringList(WORDS)))
    self.assertLessEqual({'data', 'rowCount', 'flags', 'setData',
                          'insertRows', 'removeRows', 'sort'}, made.taken)

    def fill(one: QStandardItemModel) -> None:
      """Fills it."""
      for word in WORDS:
        one.appendRow([QStandardItem(word), QStandardItem('b')])

    made = self.compare(QStandardItemModel, fill)
    self.assertLessEqual({'data', 'index', 'parent', 'headerData',
                          'mimeData', 'dropMimeData'}, made.taken)

  def test_proxies(self) -> None:
    """Models that show another one."""
    for base in (QIdentityProxyModel, QSortFilterProxyModel,
                 QTransposeProxyModel):
      with self.subTest(base=base.__name__):
        made = self.compare(base, self.below)
        self.assertLessEqual({'data', 'rowCount', 'index'}, made.taken)

    def several(one: QConcatenateTablesProxyModel) -> List[Any]:
      """Puts two tables under it."""
      held = [QStringListModel(QStringList(WORDS)) for _ in range(2)]
      for each in held:
        one.addSourceModel(each)
      return held

    with self.subTest(base='QConcatenateTablesProxyModel'):
      self.compare(QConcatenateTablesProxyModel, several)

  def test_what_is_shown(self) -> None:
    """A filter and an order that hand on to Qt's."""
    made = handingOn(QSortFilterProxyModel)
    for make in (QSortFilterProxyModel, made):
      one, model = make(), table()
      one.setSourceModel(model)
      one.setFilterRegularExpression('p')
      one.sort(0, Qt.SortOrder.AscendingOrder)
      self.assertEqual([
          one.index(row, 0).data().toString()
          for row in range(one.rowCount())], ['apple', 'pear', 'plum'])
      place = one.mapFromSource(model.index(0, 0))
      self.assertEqual(place.row(), 1)
      self.assertEqual(one.mapToSource(place).row(), 0)
      self.assertFalse(one.mapFromSource(model.index(3, 0)).isValid())
    self.assertLessEqual({'filterAcceptsRow', 'lessThan'}, made.taken)
