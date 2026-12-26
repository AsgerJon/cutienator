"""
TestModelsFromWithin uses what a model has for itself alone: what it tells
of before and after a change, the places it keeps, what is dragged as data,
and how a QRangeModel finds the properties of an object. By hand: Charon has
no two objects of these classes.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, List

from cutienator.QtCore import QAbstractItemModel, QAbstractTableModel
from cutienator.QtCore import QByteArray, QCollator, QCoreApplication
from cutienator.QtCore import QDataStream, QHash, QIODevice, QItemSelection
from cutienator.QtCore import QItemSelectionModel, QItemSelectionRange
from cutienator.QtCore import QLocale, QMetaObject, QMetaProperty
from cutienator.QtCore import QModelIndex, QModelRoleData
from cutienator.QtCore import QModelRoleDataSpan, QObject
from cutienator.QtCore import QList, QPersistentModelIndex, QRangeModel
from cutienator.QtCore import QRangeModelDetails, QRangeModelImplBase
from cutienator.QtCore import QStringListModel, QTimer, QVariant, Qt

from tests.kept_test import KeptTest

ROWS = [['b', 'x', 3], ['c', 'y', 1], ['a', 'z', 2]]
NOWHERE = QModelIndex()
SHOWN, EDIT = Qt.ItemDataRole.DisplayRole, Qt.ItemDataRole.EditRole
TOLD = (
    'modelAboutToBeReset', 'modelReset', 'layoutAboutToBeChanged',
    'layoutChanged', 'rowsAboutToBeInserted', 'rowsInserted',
    'rowsAboutToBeRemoved', 'rowsRemoved', 'rowsAboutToBeMoved',
    'rowsMoved', 'columnsAboutToBeInserted', 'columnsInserted',
    'columnsAboutToBeRemoved', 'columnsRemoved', 'columnsAboutToBeMoved',
    'columnsMoved', 'dataChanged')


class Table(QAbstractTableModel):
  """A table of a program, over rows of Python."""

  def __init__(self, rows: List[List[Any]]) -> None:
    """Keeps the rows."""
    super().__init__()
    self.rows = rows

  def rowCount(self, parent: QModelIndex = QModelIndex()) -> int:
    """As many as there are."""
    return 0 if parent.isValid() else len(self.rows)

  def columnCount(self, parent: QModelIndex = QModelIndex()) -> int:
    """As many as the first row has."""
    return 0 if parent.isValid() else len(self.rows[0])

  def data(self, index: QModelIndex, role: int = 0) -> QVariant:
    """What is shown."""
    if role != SHOWN.value:
      return QVariant()
    return QVariant(self.rows[index.row()][index.column()])

  def setData(self, index: QModelIndex, value: QVariant,
              role: int = 2) -> bool:
    """Takes it, whatever the role."""
    self.rows[index.row()][index.column()] = value.value()
    self.dataChanged.emit(index, index)
    return True


class TestModelsFromWithin(KeptTest):
  """QRangeModelImplBase, and the protected part of QAbstractItemModel."""

  @classmethod
  def setUpClass(cls) -> None:
    """Models want an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def follow(self, model: QAbstractItemModel) -> List[Any]:
    """Gives a list that takes each signal of a model with its numbers."""
    out = []

    def note(name: str) -> None:
      """Connects one."""

      def hear(*args: Any) -> None:
        """Notes the name and the numbers."""
        out.append((name, *(x for x in args if isinstance(x, int))))

      getattr(model, name).connect(hear)

    for each in TOLD:
      note(each)
    return out

  def changes(self, one: Any, told: List[Any]) -> None:
    """Every change of a model of three rows and columns, told of twice."""

    def pair(name: str, word: str, *args: Any) -> None:
      """Begins one and ends it."""
      del told[:]
      answer = getattr(one, 'begin%s' % name)(*args)
      self.assertEqual(len(told), 1, name)
      getattr(one, 'end%s' % name)()
      numbers = (*(x for x in args if isinstance(x, int)),)
      first = '%sAboutToBe%s' % (word, name.replace('Columns', '').replace(
          'Rows', '').replace('Insert', 'Inserted').replace(
          'Remove', 'Removed').replace('Move', 'Moved').replace(
          'Movedd', 'Moved'))
      self.assertEqual(
          told, [(first, *numbers),
                 (first.replace('AboutToBe', ''), *numbers)])
      self.assertIn(answer, (None, True))

    for word in ('Rows', 'Columns'):
      pair('Insert%s' % word, word.lower(), NOWHERE, 1, 2)
      pair('Remove%s' % word, word.lower(), NOWHERE, 0, 1)
      pair('Move%s' % word, word.lower(), NOWHERE, 0, 0, NOWHERE, 2)
      #  To where it is: Qt refuses it, and tells nobody.
      del told[:]
      self.assertFalse(getattr(one, 'beginMove%s' % word)(
          NOWHERE, 1, 1, NOWHERE, 2))
      self.assertEqual(told, [])
    one.beginResetModel()
    self.assertEqual(told, [('modelAboutToBeReset',)])
    one.endResetModel()
    self.assertEqual(told[1:], [('modelReset',)])

  def test_told_by_a_range(self) -> None:
    """What lies in a QRangeModel tells for it."""
    model = QRangeModel([[*row] for row in ROWS])
    one = QRangeModelImplBase.getImplementation(model)
    self.assertIs(one.itemModel(), model)
    told = self.follow(model)
    self.changes(one, told)
    del told[:]
    one.beginLayoutChange()
    self.assertEqual(told, [('layoutAboutToBeChanged',)])
    one.endLayoutChange()
    self.assertEqual(told[1:], [('layoutChanged',)])
    del told[:]
    heard = []
    model.dataChanged.connect(
        lambda a, b, roles: heard.append(
            (a.row(), a.column(), b.row(), b.column(), [*roles])))
    one.dataChanged(model.index(0, 1), model.index(2, 2),
                    QList[int]([0, 2]))
    self.assertEqual(heard, [(0, 1, 2, 2, [0, 2])])

  def test_told_by_a_table(self) -> None:
    """A model of a program tells by the same functions."""
    model = Table([[*row] for row in ROWS])
    self.changes(model, self.follow(model))

  def test_places_kept(self) -> None:
    """A place somebody keeps is known, and can be put elsewhere."""
    model = QRangeModel([[*row] for row in ROWS])
    one = QRangeModelImplBase.getImplementation(model)
    self.assertEqual(len(one.persistentIndexList()), 0)
    kept = QPersistentModelIndex(model.index(0, 0))
    self.assertEqual([*one.persistentIndexList()], [model.index(0, 0)])
    one.changePersistentIndex(model.index(0, 0), model.index(2, 1))
    self.assertEqual((kept.row(), kept.column()), (2, 1))
    self.assertEqual([*one.persistentIndexList()], [model.index(2, 1)])
    made = one.createIndex(1, 2)
    self.assertEqual((made.row(), made.column()), (1, 2))
    self.assertIs(made.model(), model)
    self.assertEqual(made, model.index(1, 2))

  def test_settings_seen_from_within(self) -> None:
    """What was set on the model is what its inner part has."""
    model = QRangeModel([[*row] for row in ROWS])
    one = QRangeModelImplBase.getImplementation(model)
    self.assertEqual(dict(one.roleNames().items()),
                     dict(model.roleNames().items()))
    policy = QRangeModel.AutoConnectPolicy
    for each in (policy.Full, policy.OnRead):
      model.setAutoConnectPolicy(each)
      self.assertEqual(one.autoConnectPolicy().name, each.name)
    model.setSortRole(EDIT)
    self.assertEqual(one.sortRole(), EDIT.value)
    self.assertIsNone(one.sortCollator())
    by = QCollator(QLocale(QLocale.Language.Danish))
    by.setNumericMode(True)
    model.setSortCollator(by)
    self.assertTrue(one.sortCollator().numericMode())
    self.assertEqual(one.sortCollator().locale(), by.locale())

  def test_compared(self) -> None:
    """Two values, with and without the order of a language."""
    less, more = Qt.weak_ordering.less, Qt.weak_ordering.greater
    same = Qt.weak_ordering.equivalent
    by = QCollator(QLocale(QLocale.Language.English))
    by.setNumericMode(True)

    class Open(Table):
      """Compares as a model may."""

    for compare in (
        QRangeModelImplBase.compareData, QAbstractItemModel.compareData,
        Open.compareData):
      with self.subTest(compare=compare):
        self.assertEqual(compare(QVariant('a10'), QVariant('a9'), by), more)
        self.assertEqual(compare(QVariant('a9'), QVariant('a10'), by), less)
        self.assertEqual(compare(QVariant('b'), QVariant('b'), by), same)
        self.assertEqual(compare(QVariant(3), QVariant(20), by), less)
    self.assertEqual(QRangeModelImplBase.compareData(
        QVariant('a10'), QVariant('a9'), None), less)
    self.assertEqual(
        QAbstractItemModel.compareData(QVariant('a10'), QVariant('a9')),
        less)
    self.assertEqual(
        QAbstractItemModel.compareData(QVariant(2.5), QVariant(2)), more)

  def test_properties_of_an_object(self) -> None:
    """The names of the roles, and the columns, that a class would have."""
    model = QRangeModel([['a']])
    seen = QMetaObject.staticMetaObject(QTimer)
    names = [seen.property(i).name() for i in range(
        seen.propertyOffset(), seen.propertyCount())]
    self.assertIn('interval', names)
    columns = QRangeModelImplBase.columnProperties(seen)
    self.assertEqual(
        {key: value.name() for key, value in columns.items()},
        dict(enumerate(names)))
    roles = QRangeModelImplBase.roleNamesForMetaObject(model, seen)
    self.assertEqual(
        {bytes(value).decode() for value in roles.values()},
        {*names, 'modelData'})
    model.setRoleNames(roles)
    found = QRangeModelImplBase.roleProperties(model, seen)
    self.assertEqual(
        {key: value.name() for key, value in found.items()},
        {key: bytes(value).decode() for key, value in roles.items()
         if value != QByteArray(b'modelData')})

  def test_watched_property(self) -> None:
    """A model hears of a property that changes, once it is connected."""
    model = QRangeModel([['a', 'b'], ['c', 'd']])
    base, seen = QRangeModelImplBase, QMetaObject.staticMetaObject(QObject)
    name = seen.property(seen.indexOfProperty('objectName'))
    for connect in (base.connectProperty, base.connectPropertyConst):
      with self.subTest(connect=connect):
        item, holder = QObject(), QObject()
        context = QRangeModelDetails.AutoConnectContext(holder)
        heard = []
        slot = model.dataChanged.connect(
            lambda a, b, roles: heard.append((a.row(), a.column())))
        self.assertTrue(connect(
            model.index(1, 0), item, context, EDIT.value, name))
        item.setObjectName('new')
        self.assertEqual(heard, [(1, 0)])
        self.assertTrue(connect(
            model.index(1, 0), None, context, EDIT.value, name))
        model.dataChanged.disconnect()
        del slot
    every = QHash[int, QMetaProperty]({EDIT.value: name})
    for connect in (base.connectProperties, base.connectPropertiesConst):
      with self.subTest(connect=connect):
        item, holder = QObject(), QObject()
        context = QRangeModelDetails.AutoConnectContext(holder)
        heard = []
        model.dataChanged.connect(
            lambda a, b, roles: heard.append((a.row(), a.column())))
        self.assertTrue(connect(model.index(0, 1), item, context, every))
        item.setObjectName('new')
        self.assertEqual(len(heard), 1)
        self.assertTrue(connect(model.index(0, 1), None, context, every))
        model.dataChanged.disconnect()

  def test_dragged_as_data(self) -> None:
    """Items written into a stream, and read into another place."""
    one = Table([[*row] for row in ROWS])
    data = QByteArray()
    stream = QDataStream(data, QIODevice.OpenModeFlag.WriteOnly)
    one.encodeData(QList[QModelIndex]([one.index(0, 0), one.index(0, 1)]),
                   stream)
    self.assertGreater(data.size(), 0)

    class Taker(QStringListModel):
      """Takes what was dragged."""

    other = Taker(['p', 'q'])
    stream = QDataStream(data, QIODevice.OpenModeFlag.ReadOnly)
    self.assertTrue(other.decodeData(1, 0, NOWHERE, stream))
    #  One column takes one item of the row, so Qt makes a row for each.
    self.assertEqual([*other.stringList()], ['p', 'b', 'x', 'q'])

  def test_dropped_on_an_item(self) -> None:
    """What was dragged from one item lands on another."""
    model = QRangeModel([[*row] for row in ROWS])
    one = QRangeModelImplBase.getImplementation(model)
    data = model.mimeData(QList[QModelIndex]([model.index(0, 0)]))
    self.assertTrue(one.dropDataOnItem(data, model.index(1, 0)))
    self.assertEqual(model.data(model.index(1, 0)).value(), 'b')
    self.assertEqual(model.data(model.index(2, 0)).value(), 'a')

  def test_one_column_away(self) -> None:
    """A column alone goes by the function for many."""

    class Narrow(Table):
      """Notes which columns are to go."""

      def removeColumns(self, column: int, count: int,
                        parent: QModelIndex = QModelIndex()) -> bool:
        """Takes them away."""
        gone.append((column, count))
        self.beginRemoveColumns(parent, column, column + count - 1)
        for row in self.rows:
          del row[column:column + count]
        self.endRemoveColumns()
        return True

    gone, one = [], Narrow([[*row] for row in ROWS])
    self.assertTrue(one.removeColumn(1))
    self.assertEqual((gone, one.rows[0]), ([(1, 1)], ['b', 3]))

  def test_span_of_roles(self) -> None:
    """Several roles asked for at once."""
    model = QRangeModel([[*row] for row in ROWS])
    asked = [QModelRoleData(SHOWN), QModelRoleData(EDIT)]
    span = QModelRoleDataSpan(asked[0], 1)
    self.assertEqual(span.size(), 1)
    model.multiData(model.index(1, 0), span)
    self.assertEqual(asked[0].data().value(), 'c')
    self.assertFalse(asked[1].data().isValid())

  def test_selection_split(self) -> None:
    """A selection without the middle of it is four ranges."""
    model = QRangeModel([[0] * 5 for _ in range(5)])
    whole = QItemSelectionRange(model.index(0, 0), model.index(4, 4))
    hole = QItemSelectionRange(model.index(1, 1), model.index(3, 3))
    out = QItemSelection()
    QItemSelection.split(whole, hole, out)
    self.assertEqual(len(out), 4)
    self.assertEqual(sum(each.width() * each.height() for each in out), 16)
    self.assertFalse(out.contains(model.index(2, 2)))
    self.assertTrue(out.contains(model.index(0, 4)))

  def test_selection_told(self) -> None:
    """What was chosen and what no longer is."""
    model, heard = QRangeModel([[1, 2], [3, 4]]), []
    chosen = QItemSelectionModel(model)
    chosen.selectionChanged.connect(lambda new, old: heard.append(
        ([(x.row(), x.column()) for x in new.indexes()],
         [(x.row(), x.column()) for x in old.indexes()])))
    flag = QItemSelectionModel.SelectionFlag
    chosen.select(model.index(0, 1), flag.ClearAndSelect)
    chosen.select(model.index(1, 0), flag.ClearAndSelect)
    self.assertEqual(heard, [([(0, 1)], []), ([(1, 0)], [(0, 1)])])
