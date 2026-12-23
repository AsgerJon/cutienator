"""
The ledger's P227: layout items, commands and sorted items that ended the
program. An item, a command or a runnable that is used, or handed over once
more, after Qt took it away; a bit read off an array that is gone; a drag of
a row with an empty cell; and an '__lt__' that answers anew each time.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import gc
import os
import random
import unittest
from typing import Any, List

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QBitArray, QBitRef  # NOQA
from cutienator.QtCore import QCoreApplication, QEvent  # NOQA
from cutienator.QtCore import QModelIndex, QObject, QPointF, QRect  # NOQA
from cutienator.QtCore import QRunnable, QSize, Qt, QThreadPool  # NOQA
from cutienator.QtGui import QMouseEvent, QStandardItem  # NOQA
from cutienator.QtGui import QStandardItemModel, QUndoCommand  # NOQA
from cutienator.QtGui import QUndoStack  # NOQA
from cutienator.QtWidgets import QApplication, QComboBox  # NOQA
from cutienator.QtWidgets import QFormLayout, QGridLayout  # NOQA
from cutienator.QtWidgets import QHBoxLayout, QLabel, QLayout  # NOQA
from cutienator.QtWidgets import QLayoutItem, QListWidget  # NOQA
from cutienator.QtWidgets import QListWidgetItem, QSpacerItem  # NOQA
from cutienator.QtWidgets import QStackedLayout, QTableWidget  # NOQA
from cutienator.QtWidgets import QTableWidgetItem, QTreeWidget  # NOQA
from cutienator.QtWidgets import QTreeWidgetItem, QVBoxLayout  # NOQA
from cutienator.QtWidgets import QWidget, QWidgetItem  # NOQA
from cutienator.QtWidgets import QWidgetItemV2  # NOQA

UP = Qt.SortOrder.AscendingOrder
DOWN = Qt.SortOrder.DescendingOrder


def remove(held: QObject) -> None:
  """Has Qt remove a QObject now."""
  held.deleteLater()
  QCoreApplication.sendPostedEvents(held, QEvent.Type.DeferredDelete.value)


def fillMemory() -> List[Any]:
  """Writes over what was let go of a moment ago."""
  gc.collect()
  return [bytearray(b'\xff' * n) for n in range(16, 700, 8)
          for _ in range(60)]


class _Tests(unittest.TestCase):
  """What the tests below share."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application."""
    cls.app = QApplication.instance() or QApplication(['p227'])


class TestReferences(_Tests):
  """What reads another object holds it."""

  def test_a_bit_holds_its_array(self) -> None:
    """A bit reads its array, which lives as long, and is looked for."""
    bit = QBitArray(40, True)[3]
    again, other = copy.copy(bit), QBitRef(bit)
    del bit
    filled = fillMemory()
    self.assertEqual((bool(again), bool(other)), (True, True))
    bits = QBitArray(40, False)
    last = bits[-1]
    bits.setBit(39)
    self.assertTrue(last)
    bits.truncate(8)
    with self.assertRaises(IndexError):
      bool(last)
    self.assertGreater(len(filled), 0)

  def test_a_runnable_that_has_run(self) -> None:
    """'tryTake' gives False for one that has run and is gone, also one of
    two halves, and True for one that waits."""
    class Job(QRunnable):
      """Does nothing."""

      def run(self) -> None:
        """Nothing."""

    class Both(QObject, QRunnable):
      """Two halves."""

      def run(self) -> None:
        """Nothing."""

    pool = QThreadPool()
    jobs = [Job(), Both(), Job()]
    for job in jobs:
      pool.start(job)
    pool.waitForDone()
    self.assertEqual([pool.tryTake(job) for job in jobs], [False] * 3)
    self.assertFalse(pool.tryTake(Job()))
    for _ in range(50):
      jobs = [Job() for _ in range(20)]
      for job in jobs:
        pool.start(job)
      for job in reversed(jobs):
        self.assertIsInstance(pool.tryTake(job), bool)
      pool.waitForDone()


class TestLayoutItems(_Tests):
  """An item knows its widget and its layout."""

  def _widgetless(self, item: Any) -> None:
    """An item says that its widget is gone, wherever Qt reads it."""
    self.assertIsNone(item.widget())
    box = QVBoxLayout()
    for call in (
        item.isEmpty, item.sizeHint, item.minimumSize, item.maximumSize,
        item.geometry, item.expandingDirections, item.hasHeightForWidth,
        item.controlTypes, lambda: item.heightForWidth(5),
        lambda: item.minimumHeightForWidth(5),
        lambda: item.setGeometry(QRect(0, 0, 1, 1)),
        lambda: box.addItem(item)):
      with self.assertRaisesRegex(RuntimeError, 'is gone'):
        call()
    self.assertEqual(int(item.alignment().value), 0)
    self.assertEqual(box.count(), 0)

  def test_an_item_outlives_its_widget(self) -> None:
    """Taken, removed or replaced, and of all three classes."""
    window = QWidget()
    box = QVBoxLayout(window)
    labels = [QLabel(str(n)) for n in range(4)]
    for label in labels[:2]:
      box.addWidget(label)
    taken, removed = box.takeAt(0), box.itemAt(1 - 1)
    box.removeItem(removed)
    box.addWidget(labels[2])
    first = box.replaceWidget(labels[2], labels[3])
    last = QLabel('last')
    second = box.replaceWidget(labels[3], last)
    made = [QWidgetItem(QLabel('a')), QWidgetItemV2(QLabel('b'))]
    self.assertIs(taken.widget(), labels[0])
    self.assertFalse(taken.sizeHint().isEmpty())
    for label in (*labels, *(item.widget() for item in made)):
      remove(label)
    filled = fillMemory()
    for item in (taken, removed, first, second, *made):
      self._widgetless(item)
    del taken, removed, first, second, made, item
    filled = fillMemory()
    self.assertEqual((box.count(), len(filled) > 0), (1, True))

  def test_an_item_moved_to_another_window(self) -> None:
    """Its widget moves with it, and so do those of a layout."""
    first, second = QWidget(), QWidget()
    one, two = QVBoxLayout(first), QVBoxLayout(second)
    label, inner = QLabel('a'), QHBoxLayout()
    one.addWidget(label)
    one.addLayout(inner)
    inner.addWidget(QLabel('b'))
    two.addItem(one.takeAt(0))
    two.insertItem(0, one.takeAt(0))
    self.assertIs(label.parentWidget(), second)
    self.assertIs(inner.parent(), two)
    remove(first)
    filled = fillMemory()
    second.show()
    self.app.processEvents()
    self.assertEqual((two.count(), label.text()), (2, 'a'))
    remove(label)
    self.assertEqual((two.count(), len(filled) > 0), (1, True))

  def test_an_item_is_in_one_layout(self) -> None:
    """A second place is refused, and one taken out goes in again."""
    windows = [QWidget() for _ in range(4)]
    box, grid = QVBoxLayout(windows[0]), QGridLayout(windows[1])
    form, stack = QFormLayout(windows[2]), QStackedLayout(windows[3])
    gap, label = QSpacerItem(5, 5), QLabel('a')
    box.addItem(gap)
    box.addWidget(label)
    held = box.itemAt(1)
    ways = (
        box.addItem, lambda x: box.insertItem(0, x), grid.addItem,
        lambda x: grid.addItem(x, 1, 1), form.addItem, stack.addItem,
        lambda x: form.setItem(0, form.ItemRole.FieldRole, x))
    for way in ways:
      for item in (gap, held):
        with self.assertRaises(ValueError):
          way(item)
    for way in (box.addSpacerItem, lambda x: box.insertSpacerItem(0, x)):
      with self.assertRaises(ValueError):
        way(gap)
    self.assertEqual([one.count() for one in (box, grid, form, stack)],
                     [2, 0, 0, 0])
    box.removeItem(gap)
    self.assertTrue(gap.uglySide.isOwned())
    grid.removeItem(held)
    self.assertFalse(held.uglySide.isOwned())
    grid.addItem(gap, 1, 1)
    grid.addItem(box.takeAt(0), 2, 2)
    self.assertEqual((grid.count(), box.count()), (2, 0))
    grid.removeItem(held)
    form.setItem(0, form.ItemRole.FieldRole, held)
    row = form.takeRow(0)
    del held
    filled = fillMemory()
    self.assertIsNone(row.labelItem)
    self.assertIs(row.fieldItem.widget(), label)
    box.addItem(row.fieldItem)
    self.assertIs(label.parentWidget(), windows[0])
    inner = QHBoxLayout()
    box.addLayout(inner)
    for item in (inner, box, grid):
      with self.assertRaises(ValueError):
        box.addItem(item)
    with self.assertRaises(ValueError):
      box.addItem(QWidgetItem(windows[0]))
    self.assertGreater(len(filled), 0)

  def test_a_layout_of_a_program(self) -> None:
    """Its 'addItem' is called with items Qt made, which it hands on."""
    class Handing(QLayout):
      """Holds its items in a box of Qt."""

      def __init__(self, parent: QWidget) -> None:
        super().__init__(parent)
        self.box = QHBoxLayout()
        self.addChildLayout(self.box)

      def addItem(self, item: QLayoutItem) -> None:
        """Hands it on."""
        self.box.addItem(item)

      def count(self) -> int:
        """Those of the box."""
        return self.box.count()

      def itemAt(self, index: int) -> Any:
        """One of the box."""
        return self.box.itemAt(index)

      def takeAt(self, index: int) -> Any:
        """One of the box."""
        return self.box.takeAt(index)

      def sizeHint(self) -> QSize:
        """That of the box."""
        return self.box.sizeHint()

      def minimumSize(self) -> QSize:
        """That of the box."""
        return self.box.minimumSize()

      def setGeometry(self, rect: QRect) -> None:
        """As the box."""
        super().setGeometry(rect)
        self.box.setGeometry(rect)

    window = QWidget()
    layout, labels = Handing(window), [QLabel(str(n)) for n in range(4)]
    for label in labels:
      layout.addWidget(label)
    window.show()
    self.app.processEvents()
    self.assertEqual(layout.count(), 4)
    layout.removeWidget(labels[0])
    remove(labels[1])
    item = layout.itemAt(0)
    layout.removeItem(item)
    self.assertEqual((layout.count(), item.widget()), (1, labels[2]))
    layout.addItem(item)
    del item
    filled = fillMemory()
    self.app.processEvents()
    self.assertEqual((layout.count(), len(filled) > 0), (2, True))

  def test_an_item_that_writes_widget(self) -> None:
    """Its widget takes it out of the layout as it goes, as any."""
    class Own(QWidgetItem):
      """Writes what Qt asks as a widget goes."""

      def widget(self) -> Any:
        """Qt's own."""
        return super().widget()

    window, label = QWidget(), QLabel('a')
    box, item = QVBoxLayout(window), Own(label)
    box.addItem(item)
    self.assertIs(label.parentWidget(), window)
    remove(label)
    self.assertEqual(box.count(), 0)
    window.show()
    self.app.processEvents()


class TestCommands(_Tests):
  """A command is pushed once."""

  def test_pushed_once(self) -> None:
    """Into the same stack, another one, and as a child of another."""
    one, two = QUndoStack(), QUndoStack()
    command, parent = QUndoCommand('paint'), QUndoCommand('both')
    child = QUndoCommand('child', parent)
    self.assertTrue(parent.uglySide.isOwned())
    one.push(command)
    one.push(parent)
    for stack in (one, two):
      for each in (command, parent, child, one.command(0)):
        with self.assertRaises(ValueError):
          stack.push(each)
    self.assertEqual((one.count(), two.count()), (2, 0))
    one.clear()
    for each in (command, child):
      with self.assertRaisesRegex(RuntimeError, 'has removed'):
        two.push(each)

  def test_a_child_holds_its_parent(self) -> None:
    """A command read by another is still the program's to push."""
    child = QUndoCommand('child', QUndoCommand('parent'))
    filled = fillMemory()
    self.assertEqual((child.text(), len(filled) > 0), ('child', True))
    one, other = QUndoCommand('one'), QUndoCommand('other')
    self.assertFalse(QUndoCommand.mergeWith(one, other))
    stack = QUndoStack()
    stack.push(other)
    self.assertEqual(stack.count(), 1)


class TestDrag(_Tests):
  """The data of a row with an empty cell among its children."""

  def _shape(self, item: Any) -> Any:
    """The text of an item and of all below."""
    if item is None:
      return ''
    below = [[self._shape(item.child(row, column))
              for column in range(item.columnCount())]
             for row in range(item.rowCount())]
    return [item.text(), below] if below else item.text()

  def test_empty_cells(self) -> None:
    """What is dropped has each child in its place, from a model of the
    program and from one Qt made."""
    box = QComboBox()
    for model in (QStandardItemModel(), box.model()):
      top, deep = QStandardItem('top'), QStandardItem('deep')
      model.appendRow([top, QStandardItem('side')])
      top.setChild(0, 1, QStandardItem('b'))
      top.setChild(2, 0, deep)
      deep.setChild(1, 1, QStandardItem('c'))
      self.assertIsNone(top.child(0, 0))
      data = model.mimeData([model.index(0, 0), model.index(0, 1),
                             deep.index()])
      other = QStandardItemModel()
      self.assertTrue(other.dropMimeData(
          data, Qt.DropAction.CopyAction, -1, -1, QModelIndex()))
      self.assertEqual(self._shape(other.invisibleRootItem()), ['', [[
          ['top', [['', 'b'], ['', ''],
                   [['deep', [['', ''], ['', 'c']]], '']]], 'side']]])


class _Sorting(_Tests):
  """One view or model of each kind, with items of the program."""

  def _fill(self, mixin: type, texts: List[str]) -> None:
    """Makes the four, of items built on 'mixin'."""
    self.items = []
    self.list, self.tree = QListWidget(), QTreeWidget()
    self.table = QTableWidget(len(texts), 1)
    self.model = QStandardItemModel()
    for base in (QListWidgetItem, QTableWidgetItem, QTreeWidgetItem,
                 QStandardItem):
      made = type('Item', (mixin, base), {})
      asked = base is QTreeWidgetItem
      self.items.append([made([one] if asked else one) for one in texts])
    for item in self.items[0]:
      self.list.addItem(item)
    for row, item in enumerate(self.items[1]):
      self.table.setItem(row, 0, item)
    self.tree.addTopLevelItems(self.items[2])
    for item in self.items[3]:
      self.model.appendRow(item)

  def _sort(self, order: Qt.SortOrder) -> None:
    """Sorts all four."""
    self.list.sortItems(order)
    self.table.sortItems(0, order)
    self.tree.sortItems(0, order)
    self.model.sort(0, order)

  def _numbers(self) -> List[List[int]]:
    """The numbers of the four, from the top."""
    return [
        [int(self.list.item(row).text())
         for row in range(self.list.count())],
        [int(self.table.item(row, 0).text())
         for row in range(self.table.rowCount())],
        [int(self.tree.topLevelItem(row).text(0))
         for row in range(self.tree.topLevelItemCount())],
        [int(self.model.item(row).text())
         for row in range(self.model.rowCount())]]


class TestAnyAnswer(_Sorting):
  """An '__lt__' that answers anew each time."""

  def test_random(self) -> None:
    """Twenty sorts of 300 items, up and down, lose no item."""
    draw = random.Random(1)

    class Any_:
      """Answers at random."""

      def __lt__(self, other: Any) -> bool:
        """Yes or no."""
        return draw.random() < .5

    self._fill(Any_, [str(n) for n in range(300)])
    for _ in range(10):
      self._sort(UP)
      self._sort(DOWN)
    for numbers in self._numbers():
      self.assertEqual(sorted(numbers), [*range(300)])

  def test_data_and_more_inside(self) -> None:
    """One that raises, one that sorts another list and changes a text, and
    a 'data' that answers at random."""
    draw = random.Random(2)
    other = QListWidget()

    class Busy(QListWidgetItem):
      """Does more than it should."""

      def __lt__(self, one: Any) -> bool:
        """Yes or no, or an error."""
        chance = draw.random()
        if chance < .002:
          raise ValueError('not now')
        if chance < .02:
          self.setText(str(chance))
        if chance < .03 and self.listWidget() is not other:
          other.sortItems(DOWN)
        return draw.random() < .5

    class Loaded(QTableWidgetItem):
      """Has other data each time."""

      def data(self, role: int) -> Any:
        """A number."""
        return draw.random()

    view, table = QListWidget(), QTableWidget(200, 1)
    kept = [Busy(str(n)) for n in range(230)]
    for number, item in enumerate(kept):
      (other if number < 30 else view).addItem(item)
    cells = [Loaded() for _ in range(200)]
    for row, cell in enumerate(cells):
      table.setItem(row, 0, cell)
    for _ in range(10):
      for order in (UP, DOWN):
        table.sortItems(0, order)
        try:
          view.sortItems(order)
        except ValueError:
          continue
    self.assertEqual((view.count(), table.rowCount()), (200, 200))
    self.assertEqual({id(view.item(row)) for row in range(200)},
                     {id(item) for item in kept[30:]})


class TestAsksAnew(_Sorting):
  """The answers of one sort are not those of the next."""

  def setUp(self) -> None:
    """Items that sort by their number, up or down."""
    case = self

    class Number:
      """Sorts by its number."""

      def __lt__(self, other: Any) -> bool:
        """By the mode of the test."""
        mine, others = (
            int(one.text(0) if isinstance(one, QTreeWidgetItem)
                else one.text()) for one in (self, other))
        return mine > others if case.turned else mine < others

    self.turned = False
    self.up = [*range(30)]
    texts = [str(n) for n in random.Random(3).sample(self.up, 30)]
    self._fill(Number, texts)

  def test_a_mode_and_a_text(self) -> None:
    """The order follows what the program changed since."""
    self._sort(UP)
    self.assertEqual(self._numbers(), [self.up] * 4)
    self._sort(DOWN)
    self.assertEqual(self._numbers(), [self.up[::-1]] * 4)
    self.turned = True
    self._sort(UP)
    self.assertEqual(self._numbers(), [self.up[::-1]] * 4)
    self.turned = False
    self._sort(UP)
    for made in self.items:
      for item in made:
        if isinstance(item, QTreeWidgetItem):
          item.setText(0, str(29 - int(item.text(0))))
        else:
          item.setText(str(29 - int(item.text())))
    self._sort(UP)
    self.assertEqual(self._numbers(), [self.up] * 4)

  def test_a_click_on_the_header(self) -> None:
    """Qt sorts by itself: by what a slot, or another thread, changed."""
    self.table.setSortingEnabled(True)
    self.table.resize(300, 200)
    self.table.show()
    self.app.processEvents()
    header = self.table.horizontalHeader()

    def turn(*_: Any) -> None:
      """Turns the mode, and calls nothing of Qt."""
      self.turned = not self.turned

    def click() -> None:
      """Posts a click, for Qt's loop to find."""
      for kind in (QEvent.Type.MouseButtonPress,
                   QEvent.Type.MouseButtonRelease):
        QCoreApplication.postEvent(header.viewport(), QMouseEvent(
            kind, QPointF(12, 8), QPointF(12, 8), Qt.MouseButton.LeftButton,
            Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier))

    for clicks in (1, 1, 2, 2):
      for _ in range(clicks):
        click()
      self.app.processEvents()
      rising = (header.sortIndicatorOrder() == UP) != self.turned
      self.assertEqual(self._numbers()[1],
                       self.up if rising else self.up[::-1])
      if clicks == 1:
        header.sectionPressed.connect(turn)

  def test_put_in_where_it_belongs(self) -> None:
    """A list that keeps its order takes items in and out."""
    class Load(QListWidgetItem):
      """Sorts by a number Qt knows nothing of."""

      def __init__(self, load: int) -> None:
        super().__init__(str(load))
        self.load = load

      def __lt__(self, other: Any) -> bool:
        """The smaller load first."""
        return self.load < other.load

    draw, view = random.Random(4), QListWidget()
    view.setSortingEnabled(True)
    held = [Load(draw.randrange(99)) for _ in range(20)]
    for item in held:
      view.addItem(item)
    for step in range(40):
      held.remove(view.takeItem(draw.randrange(20)))
      held.append(Load(draw.randrange(99)))
      view.addItem(held[-1])
      held[3].load = draw.randrange(99)
      held[3].setText('changed %d' % step)
      loads = [view.item(row).load for row in range(20)]
      self.assertEqual(loads, sorted(loads))


if __name__ == '__main__':
  unittest.main()
