"""
The ledger's P225: what two readers found on 2026-12-23 as they tried to
break P222 (a class built on two classes of Qt) and P223 (what Qt has removed
says so), the faults there before among it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import threading
import time
import unittest
from typing import Any, Callable, List

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.cute import Property, Signal, Slot, quint8  # NOQA
from cutienator.QtCore import QAbstractAnimation  # NOQA
from cutienator.QtCore import QAbstractNativeEventFilter  # NOQA
from cutienator.QtCore import QByteArray, QCborArray  # NOQA
from cutienator.QtCore import QCoreApplication, QDataStream, QDebug  # NOQA
from cutienator.QtCore import QEvent, QIODeviceBase, QItemSelection  # NOQA
from cutienator.QtCore import QItemSelectionRange, QList, QObject  # NOQA
from cutienator.QtCore import QPersistentModelIndex, QPoint, QPointF  # NOQA
from cutienator.QtCore import QPropertyAnimation, QRunnable  # NOQA
from cutienator.QtCore import QStringList, QStringListModel, Qt  # NOQA
from cutienator.QtCore import QThread, QThreadPool, QVariant  # NOQA
from cutienator.QtGui import QAction, QImage, QPainter, QPen  # NOQA
from cutienator.QtGui import QPolygonF, QStandardItem  # NOQA
from cutienator.QtGui import QStandardItemModel, QTextLayout  # NOQA
from cutienator.QtGui import QUndoCommand, QUndoStack  # NOQA
from cutienator.QtWidgets import QApplication, QFormLayout  # NOQA
from cutienator.QtWidgets import QGraphicsItem, QGraphicsRectItem  # NOQA
from cutienator.QtWidgets import QGraphicsScene, QHBoxLayout  # NOQA
from cutienator.QtWidgets import QLabel, QLineEdit, QListWidget  # NOQA
from cutienator.QtWidgets import QListWidgetItem, QMainWindow, QMenu  # NOQA
from cutienator.QtWidgets import QPushButton, QTableWidget  # NOQA
from cutienator.QtWidgets import QTableWidgetItem, QToolBar  # NOQA
from cutienator.QtWidgets import QTreeWidget, QTreeWidgetItem  # NOQA
from cutienator.QtWidgets import QVBoxLayout, QWidget  # NOQA


def remove(held: QObject) -> None:
  """Has Qt remove a QObject now."""
  held.deleteLater()
  QCoreApplication.sendPostedEvents(held, QEvent.Type.DeferredDelete.value)


def fillMemory() -> List[Any]:
  """Writes over what was let go of a moment ago."""
  return [bytearray(b'\xff' * n) for n in range(16, 400, 8)
          for _ in range(50)]


class _Tests(unittest.TestCase):
  """What the tests below share."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application."""
    cls.app = QApplication.instance() or QApplication(['p225'])

  def _gone(self, *calls: Callable) -> None:
    """Each call says that its object is no more there."""
    for call in calls:
      with self.assertRaises(RuntimeError) as caught:
        call()
      self.assertRegex(str(caught.exception), 'has removed|is gone')


class TestHalves(_Tests):
  """A class built on two classes of Qt."""

  def test_a_list_beside(self) -> None:
    """A list of Qt as the second class: its own functions reach it."""
    class Shape(QObject, QPolygonF):
      """A polygon with a name."""

      def __init__(self, points: Any) -> None:
        QObject.__init__(self)
        QPolygonF.__init__(self, points)

    class Names(QObject, QStringList):
      """A list of text with a name."""

      def __init__(self, names: Any) -> None:
        QObject.__init__(self)
        QStringList.__init__(self, names)

    one = Shape([QPointF(1, 2), QPointF(3, 4)])
    one.setObjectName('one')
    self.assertEqual((len(one), one.isEmpty()), (2, False))
    self.assertEqual([*one], [QPointF(1, 2), QPointF(3, 4)])
    self.assertFalse(one == Shape([QPointF(9, 9)]))
    self.assertTrue(one == Shape([QPointF(1, 2), QPointF(3, 4)]))
    one.append(QPointF(5, 6))
    one[0] = QPointF(7, 7)
    self.assertEqual(one.boundingRect().right(), 7)
    self.assertEqual((len(QPolygonF(one)), one.objectName()), (3, 'one'))
    image = QImage(20, 20, QImage.Format.Format_ARGB32)
    painter = QPainter(image)
    painter.drawPolygon(one)
    painter.end()
    names = Names(['b', 'a'])
    names.sort()
    model = QStringListModel()
    model.setStringList(names)
    self.assertEqual([*model.stringList()], ['a', 'b'])
    self.assertEqual((names.join('-'), 'a' in names), ('a-b', True))

  def test_a_function_of_its_own_working(self) -> None:
    """QTextLayout writes '_getUglySide' anew: the first half has its own."""
    class Lines(QObject, QTextLayout):
      """A text to lay out, with a name."""

      def __init__(self, text: str) -> None:
        QObject.__init__(self)
        QTextLayout.__init__(self, text)

    lines = Lines('abc')
    lines.setObjectName('lines')
    self.assertEqual((lines.text(), lines.objectName()), ('abc', 'lines'))

  def test_posted_and_written(self) -> None:
    """Events, streams and menus take the half they need."""
    seen = []

    class Told(QEvent, QObject):
      """An event that is a QObject."""

      def __init__(self, number: int) -> None:
        QEvent.__init__(self, QEvent.Type.User)
        QObject.__init__(self)
        self.number = number

    class Taker(QObject):
      """Takes them."""

      def event(self, event: QEvent) -> bool:
        seen.append((type(event).__name__, event.number))
        return True

    class Dot(QObject, QPoint):
      """A point with a name."""

      def __init__(self, x: int, y: int) -> None:
        QObject.__init__(self)
        QPoint.__init__(self, x, y)

    class Menu(QMenu, QRunnable):
      """A menu that runs."""

      def run(self) -> None:
        pass

    taker = Taker()
    QCoreApplication.sendEvent(taker, Told(1))
    QCoreApplication.postEvent(taker, Told(2))
    gc.collect()
    QCoreApplication.sendPostedEvents(taker)
    self.assertEqual(seen, [('Told', 1), ('Told', 2)])
    data = QByteArray()
    flag = QIODeviceBase.OpenModeFlag
    stream = QDataStream(data, flag.WriteOnly)
    stream << Dot(1, 2)
    other = Dot(0, 0)
    stream = QDataStream(data, flag.ReadOnly)
    stream >> other
    self.assertEqual((other.x(), other.y()), (1, 2))
    menu, action = Menu(), QAction('a')
    action.setMenu(menu)
    self.assertIs(action.menu(), menu)

  def test_the_first_half_is_gone(self) -> None:
    """What is left can still be handed to Qt; what is gone cannot."""
    ran = []

    class Worker(QObject, QRunnable):
      """Runs."""

      def run(self) -> None:
        ran.append(1)

    class Filter(QObject, QAbstractNativeEventFilter):
      """Filters nothing."""

      def nativeEventFilter(self, kind: Any, message: Any) -> Any:
        return False, 0

    parent = QObject()
    worker, watcher = Worker(parent), Filter(parent)
    worker.setAutoDelete(False)
    self.app.installNativeEventFilter(watcher)
    remove(parent)
    QThreadPool.globalInstance().start(worker)
    self.assertTrue(QThreadPool.globalInstance().waitForDone(5000))
    self.app.removeNativeEventFilter(watcher)
    self.assertEqual(ran, [1])
    self._gone(worker.objectName, lambda: QObject(worker))

  def test_let_go_of(self) -> None:
    """The object of the program is gone: Qt's call says what to do."""
    class Command(QObject, QUndoCommand):
      """Undone by nobody."""

      def undo(self) -> None:
        pass

    stack = QUndoStack()
    stack.push(Command())
    gc.collect()
    held = stack.command(0)
    with self.assertRaises(RuntimeError) as caught:
      stack.undo()
    self.assertNotIsInstance(caught.exception, RecursionError)
    self.assertIn('let go of', str(caught.exception))
    self.assertIsNotNone(held)


class TestEnds(_Tests):
  """Items Qt made, or that it removes in the middle of something."""

  def test_let_go_of_in_a_thread(self) -> None:
    """Python's collector may run in any thread."""
    view, stop = QListWidget(), []
    view.addItems([str(k) for k in range(100)])

    class Row:
      """What a window keeps for each row: a circle."""

      def __init__(self, item: QListWidgetItem) -> None:
        self.item, self.name = item, self.text

      def text(self) -> str:
        """That of the item."""
        return self.item.text()

    def work() -> None:
      """Has the collector run."""
      while not stop:
        [[k] for k in range(3000)]

    worker = threading.Thread(target=work)
    worker.start()
    begun = time.monotonic()
    while time.monotonic() - begun < 2:
      rows = [Row(view.item(k)) for k in range(0, 100, 3)]
      for _ in range(20):
        view.insertItem(0, 'n')
        view.model().removeRow(100)
      self.assertEqual(rows[0].name(), rows[0].item.text())
    stop.append(1)
    worker.join()

  def test_a_slot_takes_the_row_off(self) -> None:
    """While Qt puts it in."""
    model, seen = QStandardItemModel(), set()

    def look(parent: Any, first: int, last: int) -> None:
      """A row that is there already is taken off again."""
      name = model.item(first, 0).text()
      if name in seen:
        model.removeRow(first)
      seen.add(name)

    model.rowsInserted.connect(look)
    held = [QStandardItem('a'), QStandardItem('x')]
    for name in ('a', 'b', 'c'):
      model.appendRow([QStandardItem(name), QStandardItem('x')])
    model.appendRow(held)
    self.assertEqual(model.rowCount(), 3)
    self._gone(held[0].text, held[1].text)
    other = QStandardItemModel(1, 1)
    other.setData(other.index(0, 0), 'q')
    item = other.takeRow(0)[0]
    other.rowsInserted.connect(lambda *each: other.clear())
    other.appendRow(item)
    self._gone(item.text)

  def test_looked_at_as_it_is_taken_out(self) -> None:
    """By a slot: the very item comes back."""
    table = QTableWidget(3, 1)
    model, sums = table.model(), []
    for row in range(2):
      model.setData(model.index(row, 0), str(row + 1))
    cells = [table.item(0, 0), table.item(1, 0)]
    table.cellChanged.connect(
        lambda *each: sums.append(sum(int(c.text()) for c in cells)))
    taken = table.takeItem(0, 0)
    self.assertIs(taken, cells[0])
    table.setItem(2, 0, taken)
    self.assertEqual(sums, [3, 3])
    self.assertEqual((cells[0].text(), cells[0].row()), ('1', 2))
    view = QListWidget()
    view.addItems(['a', 'b'])
    first, texts = view.item(0), []
    view.model().rowsRemoved.connect(
        lambda *each: texts.append(first.text()))
    self.assertIs(view.takeItem(0), first)
    self.assertEqual(texts, ['a'])

  def test_a_branch_moves(self) -> None:
    """With the children Qt made in it."""
    model = QStandardItemModel(2, 1)
    for row in range(2):
      model.setData(model.index(row, 0), 'top%d' % row)
      model.item(row, 0).setRowCount(1)
      model.item(row, 0).setColumnCount(1)
      model.setData(model.index(0, 0, model.index(row, 0)), 'kid%d' % row)
    kid = model.item(1, 0).child(0, 0)
    model.insertRow(0, model.takeRow(1))
    self.assertIs(model.item(0, 0).child(0, 0), kid)
    self.assertEqual(kid.text(), 'kid1')
    branch = model.takeRow(0)
    self.assertEqual(kid.text(), 'kid1')
    del branch
    gc.collect()
    tree = QTreeWidget()
    rows = tree.model()
    rows.insertRow(0)
    rows.insertRow(0, rows.index(0, 0))
    rows.setData(rows.index(0, 0, rows.index(0, 0)), 'leaf')
    leaf = tree.topLevelItem(0).child(0)
    tree.insertTopLevelItem(0, tree.takeTopLevelItem(0))
    self.assertEqual(leaf.text(0), 'leaf')
    tree.clear()
    self._gone(lambda: leaf.text(0))

  def test_layout_items_taken_out(self) -> None:
    """By 'removeItem' and by 'takeRow'."""
    window = QWidget()
    layout, row = QVBoxLayout(window), QHBoxLayout()
    layout.addLayout(row)
    button = QPushButton('b')
    layout.addWidget(button)
    layout.addSpacing(5)
    item, space = layout.itemAt(1), layout.itemAt(2)
    layout.removeItem(item)
    self.assertIs(item.widget(), button)
    row.addItem(item)
    self.assertIs(row.itemAt(0), item)
    form, field = QFormLayout(QWidget()), QLineEdit()
    form.addRow('name', field)
    held = form.itemAt(0, QFormLayout.ItemRole.FieldRole)
    taken = form.takeRow(0)
    self.assertIs(taken.fieldItem, held)
    self.assertIs(held.widget(), field)
    remove(window)
    self._gone(item.widget, space.sizeHint)

  def test_items_of_a_main_window(self) -> None:
    """Of a class Qt keeps to itself, which does not tell."""
    window = QMainWindow()
    bar = QToolBar(window)
    window.addToolBar(bar)
    bar.addAction('a')
    items = [bar.layout().itemAt(k) for k in range(bar.layout().count())]
    self.assertTrue(items)
    self.assertTrue(all(one.widget() is not None for one in items))
    bar.clear()
    for one in items:
      with self.assertRaises(RuntimeError):
        one.widget()

  def test_an_item_that_is_going(self) -> None:
    """The scene tells of it once more: it is the item of the program."""
    scene, seen = QGraphicsScene(), []
    QCoreApplication.sendEvent(scene, QEvent(QEvent.Type.WindowActivate))
    node = QGraphicsRectItem(0, 0, 9, 9)
    node.setFlag(QGraphicsItem.GraphicsItemFlag.ItemIsFocusable)
    scene.addItem(node)
    scene.focusItemChanged.connect(
        lambda new, old, reason: seen.append((new, old)))
    node.setFocus()
    scene.clear()
    self.assertEqual(len(seen), 2)
    self.assertIs(seen[1][1], node)
    self._gone(node.pos)
    #  One the program holds no more.
    scene.addItem(QGraphicsRectItem(0, 0, 9, 9))
    scene.items()[0].setFlag(QGraphicsItem.GraphicsItemFlag.ItemIsSelectable)
    kept = []
    scene.items()[0].setSelected(True)
    scene.selectionChanged.connect(
        lambda: kept.extend(scene.selectedItems()))
    gc.collect()
    scene.clear()
    fillMemory()
    self._gone(*(one.pos for one in kept))

  def test_many_are_held(self) -> None:
    """A row goes as fast as with none held."""
    view = QListWidget()
    view.addItems([str(k) for k in range(6000)])
    items = [view.item(k) for k in range(6000)]
    begun = time.perf_counter()
    for item in items[::2]:
      view.takeItem(view.row(item))
    self.assertLess(time.perf_counter() - begun, 3)
    self.assertEqual((view.count(), items[0].text()), (3000, '0'))
    self.assertEqual(view.row(items[1]), 0)

  def test_a_list_of_what_went(self) -> None:
    """Given by Qt before."""
    scene = QGraphicsScene()
    for size in range(3):
      scene.addRect(0, 0, size, size)
    found = scene.items()
    scene.clear()
    view = QListWidget()
    view.addItems(['a', 'b'])
    texts = view.findItems('*', Qt.MatchFlag.MatchWildcard)
    view.clear()
    window = QWidget()
    labels = [QLabel(str(k), window) for k in range(3)]
    children = window.children()
    remove(window)
    fillMemory()
    self.assertEqual((len(found), len(texts), len(children)), (3, 2, 3))
    for one in found:
      self._gone(one.pos)
    for one in texts:
      self._gone(one.text)
    for one, label in zip(children, labels):
      self.assertIs(one, label)
      self._gone(one.objectName)
    #  What is put in anew is what is there.
    items = QList[QGraphicsItem]()
    fresh = QGraphicsRectItem(0, 0, 1, 1)
    items.append(fresh)
    self.assertIs(items[0], fresh)
    items.clear()
    self.assertEqual([*items], [])

  def test_an_index_whose_model_is_gone(self) -> None:
    """Shown, in a selection and in a QVariant."""
    model = QStringListModel(['a', 'b'])
    first, last = model.index(0, 0), model.index(1, 0)
    self.assertIn('QStringListModel', repr(first))
    held = QVariant(first)
    remove(model)
    fillMemory()
    self.assertEqual(repr(last), '<QModelIndex(1,0) whose model is gone>')
    self.assertIsInstance(repr(held), str)
    self.assertIsInstance(str([first]), str)
    self._gone(
        lambda: QItemSelection(first, last),
        lambda: QItemSelectionRange(first, last),
        lambda: QItemSelectionRange(first),
        lambda: QItemSelection().select(first, last),
        lambda: QVariant(first).toPersistentModelIndex(),
        lambda: QPersistentModelIndex(first),
        lambda: QDebug.toString(first),
        lambda: QDebug.toString([first]),
        lambda: QDebug.toString(held))

  def test_a_cell_that_is_not_there(self) -> None:
    """The item stays the program's."""
    table = QTableWidget(1, 2)
    items = [QTableWidgetItem('a') for _ in range(4)]
    table.setItem(1, 0, items[0])
    table.setItem(0, 2, items[1])
    table.setHorizontalHeaderItem(7, items[2])
    table.setVerticalHeaderItem(-1, items[3])
    self.assertIsNone(table.item(0, 0))
    remove(table)
    fillMemory()
    for item in items:
      self.assertIsNone(item.tableWidget())
      item.setText('b')
      self.assertEqual(item.text(), 'b')

  def test_a_runnable_of_a_function(self) -> None:
    """After the pool has run and removed it."""
    got, pool = [], QThreadPool()
    job = QRunnable.create(lambda: got.append(1))
    self.assertTrue(job.autoDelete())
    job.run()
    pool.start(job)
    self.assertTrue(pool.waitForDone(5000))
    fillMemory()
    self.assertEqual(got, [1, 1])
    self._gone(job.autoDelete, job.run)


class TestBefore(_Tests):
  """What was so before P222 and P223."""

  def test_an_empty_array(self) -> None:
    """Nothing to take off."""
    for call in (QCborArray().pop_back, QCborArray().pop_front):
      with self.assertRaises(IndexError):
        call()
    array = QCborArray()
    for number in (1, 2, 3):
      array.append(number)
    array.pop_back()
    array.pop_front()
    self.assertEqual((array.size(), array.at(0).toInteger()), (1, 2))

  def test_whole_numbers_move(self) -> None:
    """A 'Property(int)' and one of a sized number are animated."""
    class Bar(QObject):
      """Two whole numbers."""

      def __init__(self) -> None:
        QObject.__init__(self)
        self._whole, self._small, self.seen = 1, quint8(0), []

      @Property(int)
      def whole(self) -> int:
        """Any."""
        return self._whole

      @whole.setter
      def whole(self, value: int) -> None:
        self.seen.append(value)
        self._whole = value

      @Property(quint8)
      def small(self) -> int:
        """Up to 255."""
        return self._small

      @small.setter
      def small(self, value: int) -> None:
        self._small = value

    bar = Bar()
    for name, end in ((b'whole', 90), (b'small', 200)):
      moving = QPropertyAnimation(bar, name)
      moving.setEndValue(end)
      moving.setDuration(60)
      moving.start()
      while moving.state() != QAbstractAnimation.State.Stopped:
        QCoreApplication.processEvents()
        QThread.msleep(5)
    self.assertEqual((bar.whole, int(bar.small)), (90, 200))
    self.assertEqual(bar.seen, sorted(bar.seen))
    self.assertGreater(len({*bar.seen}), 2)
    #  A number no 'double' holds is given back whole at the end.
    moving = QPropertyAnimation(bar, b'whole')
    moving.setStartValue(0)
    moving.setEndValue(2 ** 62 + 1)
    moving.setDuration(10000)
    moving.start()
    moving.setCurrentTime(10000)
    self.assertEqual(bar.whole, 2 ** 62 + 1)

  def test_sorted_by_the_program(self) -> None:
    """Its '__lt__' is asked, and Qt's own is there for 'super()'."""
    class Cell(QTableWidgetItem):
      """A number."""

      def __lt__(self, other: Any) -> bool:
        return int(self.text()) < int(other.text())

    class Row(QTreeWidgetItem):
      """A number, or text by Qt."""

      def __lt__(self, other: Any) -> bool:
        if self.text(0).isdigit() and other.text(0).isdigit():
          return int(self.text(0)) < int(other.text(0))
        return super().__lt__(other)

    class Line(QListWidgetItem):
      """One that leaves it to Qt."""

      def __lt__(self, other: Any) -> Any:
        return NotImplemented

    class Item(QStandardItem):
      """The last first."""

      def __lt__(self, other: Any) -> bool:
        return self.text() > other.text()

    wanted = ['1', '9', '10', '100']
    table = QTableWidget(4, 1)
    #  Each is held, as the program has to hold what Qt calls (P189).
    cells = [Cell(text) for text in ('10', '9', '100', '1')]
    for row, cell in enumerate(cells):
      table.setItem(row, 0, cell)
    table.sortItems(0)
    self.assertEqual([table.item(k, 0).text() for k in range(4)], wanted)
    tree = QTreeWidget()
    rows = [Row([text]) for text in ('10', 'b', '9', 'a')]
    tree.addTopLevelItems(rows)
    tree.sortItems(0, Qt.SortOrder.AscendingOrder)
    self.assertEqual(
        [tree.topLevelItem(k).text(0) for k in range(4)],
        ['9', '10', 'a', 'b'])
    view = QListWidget()
    lines = [Line(text, view) for text in ('10', '9', '1')]
    view.sortItems()
    self.assertEqual(
        [view.item(k).text() for k in range(3)], ['1', '10', '9'])
    self.assertEqual(len(lines), 3)
    model = QStandardItemModel()
    items = [Item(text) for text in ('b', 'c', 'a')]
    for item in items:
      model.appendRow(item)
    model.sort(0)
    self.assertEqual(
        [model.item(k).text() for k in range(3)], ['c', 'b', 'a'])

  def test_told_of_a_child(self) -> None:
    """'itemChange' reads the item it is told of."""
    seen = []

    class Node(QGraphicsRectItem):
      """Notes its children."""

      def itemChange(self, change: Any, value: Any) -> Any:
        """Told by Qt."""
        change_ = QGraphicsItem.GraphicsItemChange
        if change in (change_.ItemChildAddedChange,
                      change_.ItemChildRemovedChange,
                      change_.ItemParentHasChanged):
          held = value.value()
          seen.append((change.name, held))
          if held is not None:
            self.assertable = value.value(QGraphicsItem) is held
        return super().itemChange(change, value)

    above, below = Node(), Node()
    below.setParentItem(above)
    below.setParentItem(None)
    self.assertEqual(seen, [
        ('ItemChildAddedChange', below), ('ItemParentHasChanged', above),
        ('ItemChildRemovedChange', below), ('ItemParentHasChanged', None)])
    self.assertTrue(above.assertable)

  def test_a_signal_carries_an_item(self) -> None:
    """By its address: the very object arrives, in a thread's turn too."""
    class Node(QGraphicsRectItem):
      """One of the program."""

    class Sender(QObject):
      """Tells of items."""
      item = Signal(QGraphicsItem)
      node = Signal(Node)
      row = Signal(QTreeWidgetItem)
      cell = Signal(QStandardItem)
      job = Signal(QRunnable)
      done = Signal(QListWidgetItem, int)

    class Taker(QObject):
      """Takes them."""

      def __init__(self) -> None:
        QObject.__init__(self)
        self.got = []

      @Slot(QTreeWidgetItem)
      def take(self, row: QTreeWidgetItem) -> None:
        """One."""
        self.got.append(row)

    sender, taker, got = Sender(), Taker(), []
    pairs = (
        (sender.item, Node()), (sender.node, Node()),
        (sender.row, QTreeWidgetItem(['a'])),
        (sender.cell, QStandardItem('a')),
        (sender.job, QRunnable.create(lambda: None)))
    for signal, held in pairs:
      signal.connect(got.append)
      signal.emit(held)
    self.assertEqual(len(got), 5)
    for (_, held), one in zip(pairs, got):
      self.assertIs(one, held)
    line = QListWidgetItem('a')
    sender.done.connect(lambda *each: got.append(each))
    sender.done.emit(line, 3)
    self.assertEqual(got[-1], (line, 3))
    sender.row.emit(None)
    self.assertIsNone(got[-1])
    sender.row.connect(taker.take, Qt.ConnectionType.QueuedConnection)
    row = QTreeWidgetItem(['b'])
    sender.row.emit(row)
    self.assertEqual(taker.got, [])
    QCoreApplication.sendPostedEvents(taker)
    self.assertEqual(len(taker.got), 1)
    self.assertIs(taker.got[0], row)

  def test_compared(self) -> None:
    """Objects of a class of the program built on a list of Qt."""
    class Shape(QPolygonF):
      """A polygon."""

    class Names(QStringList):
      """Text."""

    one, two = Shape([QPointF(1, 2)]), Shape([QPointF(1, 2)])
    self.assertTrue(one == two)
    self.assertFalse(one != two)
    self.assertIn(one, [two])
    self.assertFalse(one == Shape([QPointF(3, 2)]))
    self.assertTrue(one == QPolygonF([QPointF(1, 2)]))
    self.assertTrue(Names(['a']) == Names(['a']))
    self.assertFalse(Names(['a']) == Names(['b']))


if __name__ == '__main__':  # pragma: no cover, no mutate
  unittest.main()
