"""
TestModelsTakenForQts asks and changes a QRangeModel and the models that lie
over another one as Python does with those Qt made itself: Python then asks
C++, and C++ asks the object. By hand: Charon has no two models that hold
something.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, List

from cutienator.QtCore import QAbstractItemModel, QByteArray
from cutienator.QtCore import QConcatenateTablesProxyModel, QCoreApplication
from cutienator.QtCore import QEvent, QIdentityProxyModel, QList, QMap
from cutienator.QtCore import QMimeData, QModelIndex, QModelRoleData
from cutienator.QtCore import QModelRoleDataSpan, QObject, QRangeModel, QSize
from cutienator.QtCore import QSortFilterProxyModel, QTimerEvent
from cutienator.QtCore import QTransposeProxyModel, QVariant, Qt

from tests.asked_through_cpp import AskedThroughCpp
from tests.charon_test import CharonTest

ROWS = [['b', 'x', 3], ['c', 'y', 1], ['a', 'z', 2]]
EDIT, SHOWN = Qt.ItemDataRole.EditRole, Qt.ItemDataRole.DisplayRole
COPY = Qt.DropAction.CopyAction
NOWHERE = QModelIndex()


class TestModelsTakenForQts(AskedThroughCpp, CharonTest):
  """QRangeModel, and four models over another one."""

  __needed_application__ = QCoreApplication

  @staticmethod
  def held(one: QAbstractItemModel) -> List[List[Any]]:
    """Gives what a model holds."""
    return [[one.data(one.index(row, column)).value()
             for column in range(one.columnCount())]
            for row in range(one.rowCount())]

  def model(self) -> QRangeModel:
    """Gives a table of three rows and three columns, taken for Qt's."""
    one = QRangeModel([[*row] for row in ROWS])
    self.takeForQts(one)
    return one

  def over(self, kind: type) -> Any:
    """Gives a model over a table, taken for Qt's, and the table."""
    below = QRangeModel([[*row] for row in ROWS])
    one = kind()
    one.setSourceModel(below)
    self.takeForQts(one)
    return one, below

  def test_range_asked(self) -> None:
    """What a view asks of a QRangeModel."""
    one = self.model()
    index = one.index(1, 2)
    self.assertEqual(one.data(index).value(), 1)
    self.assertEqual(one.data(one.index(2, 0), EDIT.value).value(), 'a')
    self.assertFalse(one.data(index, Qt.ItemDataRole.ToolTipRole).isValid())
    flags = Qt.ItemFlag
    self.assertEqual(
        one.flags(index), flags.ItemIsEditable | flags.ItemIsEnabled |
        flags.ItemIsSelectable | flags.ItemNeverHasChildren |
        flags.ItemIsDragEnabled | flags.ItemIsDropEnabled)
    self.assertEqual(one.buddy(index), index)
    self.assertEqual(one.span(index), QSize(1, 1))
    self.assertIs(one.canFetchMore(NOWHERE), False)
    one.fetchMore(NOWHERE)
    self.assertEqual(self.held(one), ROWS)
    across, down = Qt.Orientation.Horizontal, Qt.Orientation.Vertical
    self.assertEqual(one.headerData(1, across).value(), 2)
    self.assertEqual(one.headerData(2, down).value(), 3)
    #  A column that is not there is counted too: only the words shown are.
    self.assertFalse(one.headerData(1, across, EDIT.value).isValid())
    #  Qt keeps no words of a program over the columns of a list.
    self.assertIs(one.setHeaderData(1, across, QVariant('no')), False)
    self.assertEqual(one.headerData(1, across).value(), 2)
    names = one.roleNames()
    self.assertEqual(names[SHOWN.value], QByteArray(b'display'))
    self.assertEqual(names[EDIT.value], QByteArray(b'edit'))
    self.assertEqual(one.supportedDragActions(), COPY)
    self.assertEqual(one.supportedDropActions(), COPY)

  def test_range_changed(self) -> None:
    """One item of a QRangeModel: by a role, by all of them, cleared."""
    one, told = self.model(), []
    one.dataChanged.connect(
        lambda first, last, roles: told.append(
            (first.row(), first.column(), last.row(), last.column())))
    index = one.index(0, 1)
    self.assertTrue(one.setData(index, QVariant('new')))
    self.assertEqual(self.held(one)[0], ['b', 'new', 3])
    self.assertEqual(told, [(0, 1, 0, 1)])
    self.assertFalse(one.setData(NOWHERE, QVariant('new')))
    data = one.itemData(index)
    self.assertEqual(data[SHOWN.value].value(), 'new')
    self.assertEqual(data[EDIT.value].value(), 'new')
    self.assertTrue(one.setItemData(index, QMap[int, QVariant]({
        EDIT.value: QVariant('other')})))
    self.assertEqual(self.held(one)[0], ['b', 'other', 3])
    self.assertTrue(one.clearItemData(index))
    #  Each of them is a QVariant in C++, and stands empty.
    self.assertFalse(one.data(index).isValid())
    self.assertEqual(self.held(one)[1:], ROWS[1:])
    span = QModelRoleData(SHOWN)
    one.multiData(one.index(2, 1), QModelRoleDataSpan(span))
    self.assertEqual(span.data().value(), 'z')

  def test_range_sorted_and_found(self) -> None:
    """A QRangeModel by one of its columns, and a word in it."""
    one = self.model()
    one.sort(2)
    self.assertEqual(self.held(one), [ROWS[1], ROWS[2], ROWS[0]])
    one.sort(0, Qt.SortOrder.DescendingOrder)
    self.assertEqual(self.held(one), [ROWS[1], ROWS[0], ROWS[2]])
    found = one.match(one.index(0, 0), SHOWN.value, QVariant('a'), 1,
                      Qt.MatchFlag.MatchExactly)
    self.assertEqual([each.row() for each in found], [2])
    found = one.match(one.index(0, 1), SHOWN, QVariant('a'), 1,
                      Qt.MatchFlag.MatchExactly)
    self.assertEqual([*found], [])

  def test_range_dragged(self) -> None:
    """A row of one QRangeModel is dropped into another one."""
    one, other = self.model(), self.model()
    types = one.mimeTypes()
    self.assertEqual(
        [*types], ['application/x-qabstractitemmodeldatalist'])
    data = one.mimeData(QList[QModelIndex](
        [one.index(1, column) for column in range(3)]))
    self.assertEqual([*data.formats()], [*types])
    self.assertIsNone(one.mimeData(QList[QModelIndex]()))
    empty = QMimeData()
    self.assertIs(other.canDropMimeData(empty, COPY, 0, 0, NOWHERE), False)
    self.assertIs(other.dropMimeData(empty, COPY, 0, 0, NOWHERE), False)
    self.assertEqual(self.held(other), ROWS)
    self.assertIs(other.canDropMimeData(data, COPY, 0, 0, NOWHERE), True)
    self.assertIs(other.canDropMimeData(
        data, Qt.DropAction.LinkAction, 0, 0, NOWHERE), False)
    self.assertIs(other.dropMimeData(data, COPY, 0, 0, NOWHERE), True)
    self.assertEqual(self.held(other), [ROWS[1], *ROWS])
    self.assertEqual(self.held(one), ROWS)

  def test_range_and_events(self) -> None:
    """What a QRangeModel does with events, and as it is set anew."""
    one, other, told = self.model(), QObject(), []
    #  QObject knows the event of a timer, and none of a window.
    self.assertIs(one.event(QTimerEvent(5)), True)
    self.assertIs(one.event(QEvent(QEvent.Type.Show)), False)
    self.assertIs(
        one.eventFilter(other, QEvent(QEvent.Type.User)), False)
    one.modelReset.connect(lambda: told.append(1))
    #  Qt's own forgets nothing here: a view hears of it by others.
    one.resetInternalData()
    self.assertEqual((told, self.held(one)), ([], ROWS))

  def test_range_of_a_program(self) -> None:
    """What Qt's own says the same to, whoever asks, as a program wrote
    it."""
    base, other = QRangeModel, self.model()
    make, first = ([[*row] for row in ROWS],), other.index(1, 2)
    self.asked(base, 'canFetchMore', first, answer=True, make=make)
    self.asked(base, 'fetchMore', first, make=make)
    self.asked(base, 'buddy', first, answer=other.index(2, 0), make=make)
    self.asked(base, 'span', first, answer=QSize(2, 3), make=make)
    self.asked(base, 'resetInternalData', make=make)
    event = QEvent(QEvent.Type.Show)
    self.asked(base, 'event', event, answer=True, make=make)
    self.asked(base, 'eventFilter', other, event, answer=True, make=make)

  def test_same_as_below(self) -> None:
    """QIdentityProxyModel hands each change to the model below."""
    one, below = self.over(QIdentityProxyModel)
    gone = []
    one.rowsRemoved.connect(
        lambda parent, first, last: gone.append((first, last)))
    self.assertTrue(one.moveRows(NOWHERE, 0, 1, NOWHERE, 3))
    self.assertEqual(self.held(one), [ROWS[1], ROWS[2], ROWS[0]])
    self.assertEqual(self.held(below), self.held(one))
    self.assertTrue(one.moveColumns(NOWHERE, 0, 1, NOWHERE, 3))
    self.assertEqual(self.held(below)[2], ['x', 3, 'b'])
    self.assertTrue(one.removeRows(0, 2))
    self.assertEqual(self.held(below), [['x', 3, 'b']])
    self.assertEqual(gone, [(0, 1)])
    self.assertTrue(one.removeColumns(1, 1))
    self.assertEqual(self.held(below), [['x', 'b']])
    self.assertEqual(self.held(one), [['x', 'b']])
    self.assertFalse(one.removeRows(0, 5))
    self.assertFalse(one.moveRows(NOWHERE, 0, 1, NOWHERE, 0))

  def test_turned(self) -> None:
    """The rows of QTransposeProxyModel are the columns below."""
    one, below = self.over(QTransposeProxyModel)
    self.assertEqual(self.held(one)[0], ['b', 'c', 'a'])
    self.assertTrue(one.moveRows(NOWHERE, 0, 1, NOWHERE, 3))
    self.assertEqual(self.held(below)[0], ['x', 3, 'b'])
    self.assertTrue(one.moveColumns(NOWHERE, 0, 1, NOWHERE, 3))
    self.assertEqual(self.held(below)[2], ['x', 3, 'b'])
    self.assertTrue(one.removeRows(1, 1))
    self.assertEqual(self.held(below), [
        ['y', 'c'], ['z', 'a'], ['x', 'b']])
    self.assertTrue(one.removeColumns(0, 2))
    self.assertEqual(self.held(below), [['x', 'b']])
    self.assertEqual(self.held(one), [['x'], ['b']])
    self.assertFalse(one.removeRows(1, 5))

  def test_columns_handed_on(self) -> None:
    """A program notes that columns are to move, and hands it on."""
    for base, wanted in (
        (QIdentityProxyModel, [[*row[1:], row[0]] for row in ROWS]),
        (QTransposeProxyModel, [ROWS[1], ROWS[2], ROWS[0]])):
      asked = []  # type: List[Any]

      class Own(base):
        """Notes the call."""

        def moveColumns(self, *args: Any) -> bool:
          """Hands it on."""
          said = super().moveColumns(*args)
          asked.append((args[1], args[2], args[4], said))
          return said

      below = QRangeModel([[*row] for row in ROWS])
      one = Own()
      one.setSourceModel(below)
      with self.subTest(base=base.__name__):
        self.assertTrue(one.moveColumn(NOWHERE, 0, NOWHERE, 3))
        self.assertEqual(asked, [(0, 1, 3, True)])
        self.assertEqual(self.held(below), wanted)
        self.assertFalse(one.moveColumns(NOWHERE, 0, 1, NOWHERE, 0))

  def test_sorted(self) -> None:
    """QSortFilterProxyModel removes the row it shows, wherever it is."""
    one, below = self.over(QSortFilterProxyModel)
    one.sort(0)
    self.assertEqual([row[0] for row in self.held(one)], ['a', 'b', 'c'])
    self.assertTrue(one.removeRows(0, 1))
    self.assertEqual(self.held(below), ROWS[:2])
    self.assertTrue(one.removeColumns(0, 2))
    self.assertEqual(self.held(below), [[3], [1]])
    self.assertFalse(one.removeRows(1, 3))
    self.assertFalse(one.removeColumns(1, 1))
    self.assertEqual(self.held(below), [[3], [1]])

  def test_one_after_the_other(self) -> None:
    """QConcatenateTablesProxyModel finds the table a row lies in."""
    first = QRangeModel([[*row] for row in ROWS[:1]])
    second = QRangeModel([[*row] for row in ROWS[1:]])
    one = QConcatenateTablesProxyModel()
    one.addSourceModel(first)
    one.addSourceModel(second)
    self.takeForQts(one)
    self.assertEqual(self.held(one), ROWS)
    index = one.index(1, 1)
    self.assertTrue(one.setData(index, QVariant('new')))
    self.assertEqual(self.held(second)[0], ['c', 'new', 1])
    self.assertEqual(self.held(first), ROWS[:1])
    self.assertEqual(one.itemData(index)[EDIT.value].value(), 'new')
    self.assertEqual(
        one.itemData(one.index(0, 0))[SHOWN.value].value(), 'b')
    self.assertTrue(one.setItemData(index, QMap[int, QVariant]({
        EDIT.value: QVariant('other')})))
    self.assertEqual(self.held(second)[0], ['c', 'other', 1])
    data = one.mimeData(QList[QModelIndex]([one.index(2, 0)]))
    kind = 'application/x-qabstractitemmodeldatalist'
    self.assertEqual(
        data.data(kind),
        second.mimeData([second.index(1, 0)]).data(kind))
    self.assertIsNone(one.mimeData(QList[QModelIndex]()))
