"""
TestRangeModel walks through a QRangeModel over lists of Python, and changes
it, as a view does. By hand: a model of nothing answers little.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, List

from cutienator.QtCore import QAbstractItemModel, QByteArray, QCollator
from cutienator.QtCore import QCoreApplication, QEvent, QHash, QLocale
from cutienator.QtCore import QMap, QModelIndex, QModelRoleData
from cutienator.QtCore import QModelRoleDataSpan, QObject, QRangeModel, QSize
from cutienator.QtCore import QVariant, Qt

from tests.kept_test import KeptTest

ROWS = [['b', 'x', 3], ['c', 'y', 1], ['a', 'z', 2]]
EDIT, SHOWN = Qt.ItemDataRole.EditRole, Qt.ItemDataRole.DisplayRole
NOWHERE = QModelIndex()


class TestRangeModel(KeptTest):
  """QRangeModel."""

  @classmethod
  def setUpClass(cls) -> None:
    """Events need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def setUp(self) -> None:
    """A table of three rows and three columns."""
    self.one = QRangeModel([[*row] for row in ROWS])

  def held(self) -> List[List[Any]]:
    """Gives what the model holds."""
    one = self.one
    return [[one.data(one.index(row, column)).value()
             for column in range(one.columnCount())]
            for row in range(one.rowCount())]

  def test_shape(self) -> None:
    """Rows, columns, and nothing below them."""
    one = self.one
    self.assertEqual(self.held(), ROWS)
    index = one.index(1, 2)
    self.assertEqual((index.row(), index.column()), (1, 2))
    self.assertFalse(one.parent(index).isValid())
    self.assertEqual(one.sibling(2, 0, index), one.index(2, 0))
    self.assertFalse(one.index(3, 0).isValid())
    self.assertTrue(one.hasChildren())
    self.assertFalse(one.hasChildren(index))
    self.assertEqual(one.rowCount(index), 0)
    self.assertEqual(one.buddy(index), index)
    self.assertEqual(one.span(index), QSize(1, 1))
    self.assertFalse(one.canFetchMore(NOWHERE))
    one.fetchMore(NOWHERE)
    self.assertEqual(self.held(), ROWS)
    flags = one.flags(index)
    for each in (Qt.ItemFlag.ItemIsEditable, Qt.ItemFlag.ItemIsEnabled,
                 Qt.ItemFlag.ItemIsSelectable):
      self.assertTrue(flags & each, each.name)

  def test_changed(self) -> None:
    """One item, by a role, by all of them, and cleared."""
    one, told = self.one, []
    one.dataChanged.connect(
        lambda first, last, roles: told.append((first.row(), last.row())))
    index = one.index(0, 1)
    self.assertTrue(one.setData(index, QVariant('new')))
    self.assertEqual(one.data(index, EDIT).value(), 'new')
    self.assertEqual(one.data(index, EDIT.value).value(), 'new')
    self.assertEqual(told, [(0, 0)])
    data = one.itemData(index)
    self.assertEqual(data[SHOWN.value].value(), 'new')
    self.assertTrue(one.setItemData(index, QMap[int, QVariant]({
        EDIT.value: QVariant('other')})))
    self.assertEqual(one.data(index).value(), 'other')
    self.assertTrue(one.clearItemData(index))
    self.assertIn(one.data(index).value(), ('', None))
    self.assertFalse(one.setData(NOWHERE, QVariant('new')))
    span = QModelRoleData(SHOWN)
    index = one.index(2, 0)
    one.multiData(index, QModelRoleDataSpan(span))
    self.assertEqual(span.data().value(), 'a')

  def test_headers_and_roles(self) -> None:
    """What stands beside the rows, and the names of the roles."""
    one = self.one
    across, down = Qt.Orientation.Horizontal, Qt.Orientation.Vertical
    self.assertEqual(one.headerData(1, across).value(), 2)
    self.assertEqual(one.headerData(2, down).value(), 3)
    self.assertFalse(one.setHeaderData(1, across, QVariant('no')))
    before, told = one.roleNames(), []
    self.assertEqual(before[SHOWN.value], QByteArray(b'display'))
    one.roleNamesChanged.connect(lambda: told.append(1))
    names = QHash[int, QByteArray]({300: QByteArray(b'hay')})
    one.setRoleNames(names)
    self.assertEqual(one.roleNames()[300], QByteArray(b'hay'))
    one.resetRoleNames()
    self.assertEqual(one.roleNames(), before)
    self.assertEqual(told, [1, 1])

  def test_more_and_fewer(self) -> None:
    """Rows and columns come, go and move."""
    one = self.one
    self.assertTrue(one.insertRows(1, 2))
    self.assertEqual(one.rowCount(), 5)
    self.assertTrue(one.removeRows(1, 2))
    self.assertEqual(self.held(), ROWS)
    self.assertTrue(one.insertRow(0))
    self.assertTrue(one.removeRow(0))
    self.assertTrue(one.insertColumns(1, 1))
    self.assertEqual(one.columnCount(), 4)
    self.assertTrue(one.removeColumns(1, 1))
    self.assertEqual(self.held(), ROWS)
    self.assertTrue(one.moveRows(NOWHERE, 0, 1, NOWHERE, 3))
    self.assertEqual(self.held(), [ROWS[1], ROWS[2], ROWS[0]])
    self.assertTrue(one.moveRow(NOWHERE, 2, NOWHERE, 0))
    self.assertEqual(self.held(), ROWS)
    self.assertTrue(one.moveColumns(NOWHERE, 0, 1, NOWHERE, 3))
    self.assertEqual(self.held()[0], ['x', 3, 'b'])
    self.assertFalse(one.moveRows(NOWHERE, 0, 1, NOWHERE, 0))
    self.assertFalse(one.removeRows(2, 5))

  def test_sorted_and_found(self) -> None:
    """By the letters of a language, and by a role."""
    one = self.one
    one.sort(0)
    self.assertEqual([row[0] for row in self.held()], ['a', 'b', 'c'])
    one.sort(2, Qt.SortOrder.DescendingOrder)
    self.assertEqual([row[2] for row in self.held()], [3, 2, 1])
    self.assertEqual(
        [each.row() for each in one.match(
            one.index(0, 0), SHOWN, QVariant('a'), 1,
            Qt.MatchFlag.MatchExactly)], [1])
    self.assertEqual(
        len(one.match(one.index(0, 0), SHOWN.value, QVariant('nothing'), 1,
                      Qt.MatchFlag.MatchExactly)), 0)
    self.assertEqual(one.sortRole(), SHOWN.value)
    told = []
    one.sortRoleChanged[int].connect(told.append)
    one.setSortRole(EDIT)
    self.assertEqual(one.sortRole(), EDIT.value)
    one.setSortRole(400)
    self.assertEqual(one.sortRole(), 400)
    one.resetSortRole()
    self.assertEqual(one.sortRole(), SHOWN.value)
    self.assertEqual(told, [EDIT.value, 400, SHOWN.value])
    words, plain = QCollator(QLocale(
        QLocale.Language.English)), one.sortCollator()
    words.setNumericMode(True)
    one.setSortCollator(words)
    self.assertTrue(one.sortCollator().numericMode())
    self.one = one = QRangeModel(['a10', 'a9', 'a1'])
    one.setSortCollator(words)
    one.sort(0)
    self.assertEqual([row[0] for row in self.held()], ['a1', 'a9', 'a10'])
    one.resetSortCollator()
    self.assertEqual(one.sortCollator().numericMode(), plain.numericMode())

  def test_dragged(self) -> None:
    """What is dragged out of it, and dropped into another one."""
    one = self.one
    types = [*one.mimeTypes()]
    self.assertGreater(len(types), 0)
    data = one.mimeData([one.index(0, 0)])
    self.assertIn(types[0], [*data.formats()])
    copy = Qt.DropAction.CopyAction
    self.assertIs(type(one.canDropMimeData(data, copy, 1, 0, NOWHERE)), bool)
    self.assertIs(type(one.dropMimeData(data, copy, 1, 0, NOWHERE)), bool)
    for name in ('supportedDragActions', 'supportedDropActions'):
      before = getattr(one, name)()
      self.assertKept(one, name, Qt.DropActions.LinkAction)
      getattr(one, 'reset%s%s' % (name[0].upper(), name[1:]))()
      self.assertEqual(getattr(one, name)(), before)
    policy = QRangeModel.AutoConnectPolicy
    self.assertKept(one, 'autoConnectPolicy', policy.Full, policy.OnRead)

  def test_handed_on(self) -> None:
    """A class of a program hands all of it on, and it is the same."""

    class Own(QRangeModel):
      """Notes what is asked, and has Qt answer."""

      asked = set()

    def write(name: str) -> Any:
      """Gives the function for a name."""

      def own(self, *args: Any) -> Any:
        """Notes the name, and hands it on."""
        Own.asked.add(name)
        return getattr(super(Own, self), name)(*args)

      own.__name__ = name
      return own

    #  Those of the shape, as 'rowCount', Qt lets no class write anew.
    names = ('flags', 'headerData', 'data', 'setData', 'itemData',
             'setItemData', 'clearItemData', 'roleNames', 'canFetchMore',
             'fetchMore', 'buddy', 'mimeData', 'mimeTypes',
             'canDropMimeData', 'dropMimeData', 'match', 'multiData',
             'sort', 'span', 'supportedDragActions', 'event',
             'supportedDropActions', 'eventFilter', 'setHeaderData',
             'resetInternalData')
    space = {name: write(name) for name in names}
    Taken = type(Own)('Taken', (Own,), dict(
        space, __module__=__name__, __qualname__='Taken'))
    for name in ('test_shape', 'test_changed', 'test_more_and_fewer',
                 'test_headers_and_roles', 'test_dragged'):
      with self.subTest(name=name):
        self.one = Taken([[*row] for row in ROWS])
        getattr(self, name)()
    one, other = self.one, QObject()
    other.installEventFilter(one)
    self.app.sendEvent(other, QEvent(QEvent.Type.User))
    self.app.sendEvent(one, QEvent(QEvent.Type.User))
    self.assertLessEqual(
        {'event', 'eventFilter', 'data', 'setData', 'flags'}, Own.asked)
    self.assertIsInstance(one, QAbstractItemModel)
