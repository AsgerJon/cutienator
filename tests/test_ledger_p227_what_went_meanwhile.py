"""
The ledger's P227: an object that is no QObject and that Qt removes while its
address is on the way: in a list, a signal, a QVariant or an iterator. What
three readers found on 2026-12-23 in what P222, P223 and P225 left.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import time
import unittest
import weakref
from typing import Any, Callable, List

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.cute import Property, Signal  # NOQA
from cutienator.occult import EndMark  # NOQA
from cutienator.QtCore import QCoreApplication, QEvent  # NOQA
from cutienator.QtCore import QFileInfo, QItemSelection  # NOQA
from cutienator.QtCore import QItemSelectionModel, QList, QMap  # NOQA
from cutienator.QtCore import QMargins, QModelIndex, QObject  # NOQA
from cutienator.QtCore import QPersistentModelIndex, QPointF  # NOQA
from cutienator.QtCore import QRunnable, Qt, QThread, QVariant  # NOQA
from cutienator.QtGui import QPainterPath, QStandardItem  # NOQA
from cutienator.QtGui import QStandardItemModel  # NOQA
from cutienator.QtWidgets import QApplication, QGraphicsItem  # NOQA
from cutienator.QtWidgets import QGraphicsEllipseItem  # NOQA
from cutienator.QtWidgets import QGraphicsRectItem  # NOQA
from cutienator.QtWidgets import QGraphicsScene, QGraphicsTextItem  # NOQA
from cutienator.QtWidgets import QListWidget, QListWidgetItem  # NOQA
from cutienator.QtWidgets import QMenu, QTableView, QToolBar  # NOQA
from cutienator.QtWidgets import QTreeWidget, QTreeWidgetItem  # NOQA
from cutienator.QtWidgets import QTreeWidgetItemIterator, QWidget  # NOQA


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
    cls.app = QApplication.instance() or QApplication(['p227'])

  def _gone(self, *calls: Callable) -> None:
    """Each call says that its object is no more there."""
    for call in calls:
      with self.assertRaises(RuntimeError) as caught:
        call()
      self.assertRegex(str(caught.exception), 'removed|is gone')


class TestSignals(_Tests):
  """Several functions connected to one signal, and queued calls."""

  def test_a_slot_removes_what_the_next_is_told_of(self) -> None:
    """Of a signal of Qt and of one of the program, held or not."""
    class Sender(QObject):
      """Tells of a row."""
      picked = Signal(QListWidgetItem)

    view, seen, counted = QListWidget(), [], []
    view.addItems(['a', 'b'])
    view.itemChanged.connect(lambda item: view.clear())
    view.itemChanged.connect(lambda: counted.append(1))
    view.itemChanged.connect(seen.append)
    view.model().setData(view.model().index(0, 0), 'c')
    self.assertEqual((len(counted), len(seen)), (1, 1))
    self._gone(seen[0].text)
    sender, got = Sender(), []
    sender.picked.connect(lambda item: view.clear())
    sender.picked.connect(got.append)
    for text in ('a', 'b'):
      own = QListWidgetItem(text, view)
      sender.picked.emit(own)
      self.assertIs(got[-1], own)
      self._gone(own.text)

  def test_the_same_address_again(self) -> None:
    """A new item where one was is there: many rounds of one signal."""
    view, seen, held = QListWidget(), [], []
    view.itemChanged.connect(lambda item: seen.append(item.text()))
    view.itemChanged.connect(held.append)
    for k in range(40):
      view.clear()
      view.addItem('x')
      view.model().setData(view.model().index(0, 0), str(k))
      self.assertEqual(held[-1].text(), str(k))
      if k:
        self._gone(held[-2].text)
    self.assertEqual(seen, [str(k) for k in range(40)])

  def test_queued(self) -> None:
    """The items of a thread arrive, and one removed since says so."""
    class Worker(QThread):
      """Makes rows."""
      made = Signal(QStandardItem)
      many = Signal(QList[QStandardItem])

      def run(self) -> None:
        """Runs in the thread."""
        for k in range(100):
          self.made.emit(QStandardItem(str(k)))
        self.many.emit(QList[QStandardItem](
            [QStandardItem('p'), QStandardItem('q')]))

    model, worker = QStandardItemModel(), Worker()
    worker.made.connect(model.appendRow)
    worker.many.connect(lambda items: model.appendRow([*items]))
    worker.start()
    self.assertTrue(worker.wait(8000))
    QCoreApplication.processEvents()
    self.assertEqual(model.rowCount(), 101)
    self.assertEqual(model.item(100, 1).text(), 'q')
    scene, got = QGraphicsScene(), []

    class Sender(QObject):
      """Tells of an item, and of some."""
      item = Signal(QGraphicsItem)
      some = Signal(QList[QGraphicsItem])

    sender = Sender()
    sender.item.connect(got.append, Qt.ConnectionType.QueuedConnection)
    sender.some.connect(got.append, Qt.ConnectionType.QueuedConnection)
    sender.item.emit(scene.addRect(0, 0, 1, 1))
    sender.some.emit(scene.items())
    scene.clear()
    fillMemory()
    QCoreApplication.processEvents()
    self.assertEqual(len(got), 2)
    self._gone(got[0].pos, got[1][0].pos)

  def test_values_arrive(self) -> None:
    """Of a class whose type C++ has not registered."""
    given = (
        QPainterPath(QPointF(1, 2)), QFileInfo('/a'), QItemSelection(),
        QMargins(1, 2, 3, 4), QList[QGraphicsItem]([QGraphicsRectItem()]))
    for value in given:
      kind = type(value)

      class Sender(QObject):
        """Hands one over."""
        one = Signal(kind)

        @Property(kind)
        def held(self) -> Any:
          """One of them."""
          return value

      sender, got = Sender(), []
      sender.one.connect(got.append)
      sender.one.connect(got.append, Qt.ConnectionType.QueuedConnection)
      sender.one.emit(value)
      QCoreApplication.processEvents()
      self.assertEqual([type(each) for each in got], [kind, kind], kind)

  def test_objects_in_a_list(self) -> None:
    """'Signal(list)' and 'Signal(object)' hand over the very objects."""
    class Row(QTreeWidgetItem):
      """One of the program."""

    class Sender(QObject):
      """Hands them over."""
      some = Signal(list)
      named = Signal(dict)
      any = Signal(object)

    row, thing, got = Row(['a']), object(), []
    sender = Sender()
    for signal in (sender.some, sender.named, sender.any):
      signal.connect(got.append)
      signal.connect(got.append, Qt.ConnectionType.QueuedConnection)
    sender.some.emit([row, thing, 5, 'x', None])
    sender.named.emit({'row': row, 'n': 1})
    sender.any.emit(row)
    self.assertIs(got[0][0], row)
    self.assertIs(got[0][1], thing)
    self.assertEqual(got[0][2:], [5, 'x', None])
    self.assertIs(got[1]['row'], row)
    self.assertIs(got[2], row)
    QCoreApplication.processEvents()
    self.assertIs(got[3][0], row)
    self.assertIs(got[5], row)
    self.assertIs(QVariant(row).value(), row)


class TestScenes(_Tests):
  """What a scene and its items tell of each other."""

  def test_a_child_made_with_its_parent(self) -> None:
    """The parent is told of the very item, which goes on."""
    seen = []

    class Box(QGraphicsRectItem):
      """Notes its children."""

      def itemChange(self, change: Any, value: Any) -> Any:
        """Told by Qt."""
        if change == QGraphicsItem.GraphicsItemChange.ItemChildAddedChange:
          seen.append(value.value())
        return super().itemChange(change, value)

    box = Box()
    made = [
        QGraphicsRectItem(0, 0, 1, 1, box),
        QGraphicsEllipseItem(0, 0, 1, 1, box),
        QGraphicsTextItem('a', box)]
    self.assertEqual(len(seen), 3)
    for one, other in zip(seen, made):
      self.assertIs(one, other)
      one.setPos(3, 4)
      self.assertEqual(other.pos(), QPointF(3, 4))
    self.assertEqual(box.childItems().size(), 3)

  def test_the_value_of_a_change(self) -> None:
    """Kept, it says that its item is gone; an item given back is read."""
    kept = []

    class Box(QGraphicsRectItem):
      """Keeps what it is told."""

      def itemChange(self, change: Any, value: Any) -> Any:
        """Told by Qt."""
        change_ = QGraphicsItem.GraphicsItemChange
        if change == change_.ItemChildAddedChange:
          kept.append(value)
        if change == change_.ItemParentChange:
          return value.value()
        return super().itemChange(change, value)

    scene, box, other = QGraphicsScene(), Box(), Box()
    scene.addItem(box)
    other.setParentItem(box)
    self.assertIs(other.parentItem(), box)
    self.assertIs(kept[0].value(), other)
    other.setParentItem(None)
    self.assertIsNone(other.parentItem())
    child = QGraphicsRectItem(box)
    value = kept[-1]
    self.assertIs(value.value(), child)
    del child, other
    scene.clear()
    fillMemory()
    self._gone(value.value, kept[0].value)

  def test_a_text_that_goes(self) -> None:
    """A slot told of it as it goes does not read its text."""
    for made in (False, True):
      scene, seen = QGraphicsScene(), []
      QCoreApplication.sendEvent(
          scene, QEvent(QEvent.Type.WindowActivate))
      text = scene.addText('a')
      if made:
        text = QGraphicsTextItem('b')
        scene.addItem(text)
      text.setTextInteractionFlags(
          Qt.TextInteractionFlag.TextEditorInteraction)

      def look(new: Any, old: Any, reason: Any) -> None:
        """Reads the one that lost the focus."""
        if old is None:
          return
        seen.append(old)
        try:
          old.toPlainText()
        except RuntimeError as error:
          seen.append(error)

      text.setFocus()
      scene.focusItemChanged.connect(look)
      scene.clear()
      self.assertEqual(len(seen), 2)
      self.assertIs(seen[0], text)
      self._gone(text.toPlainText)

  def test_items_of_a_chart(self) -> None:
    """Qt makes them, some of classes it keeps to itself."""
    try:
      from cutienator.QtCharts import QChart, QChartView, QLineSeries
    except ImportError:
      self.skipTest('QtCharts is not there')
    chart, series = QChart(), QLineSeries()
    for k in range(5):
      series.append(k, k)
    chart.addSeries(series)
    chart.createDefaultAxes()
    view = QChartView(chart)
    view.resize(300, 200)
    view.show()
    QCoreApplication.processEvents()
    held = [*view.scene().items()]
    for axis in chart.axes():
      chart.removeAxis(axis)
    QCoreApplication.sendPostedEvents(
        None, QEvent.Type.DeferredDelete.value)
    left, gone = len(view.scene().items()), 0
    fillMemory()
    for one in held:
      try:
        one.pos()
      except RuntimeError:
        gone += 1
    self.assertGreater(len(held), left)
    self.assertEqual(gone, len(held) - left)


class TestLists(_Tests):
  """Lists of Qt and of the program."""

  def test_an_item_told_of_while_it_is_made(self) -> None:
    """Both cute objects of it end with it."""
    for make, first in (
        (lambda: QListWidget(), lambda view: view.item(0)),
        (lambda: QTreeWidget(), lambda view: view.topLevelItem(0))):
      view, seen = make(), []
      view.model().rowsInserted.connect(
          lambda *each: seen.append(first(view)))
      if isinstance(view, QListWidget):
        own, text = QListWidgetItem('a', view), 'a'
        self.assertEqual((own.text(), seen[0].text()), (text, text))
        read = (own.text, seen[0].text)
      else:
        own = QTreeWidgetItem(view, ['a'])
        read = (lambda: own.text(0), lambda: seen[0].text(0))
        self.assertEqual((read[0](), read[1]()), ('a', 'a'))
      view.clear()
      fillMemory()
      self._gone(*read)

  def test_a_walk_through_a_tree(self) -> None:
    """Ends with 'RuntimeError' where the tree was cleared meanwhile."""
    tree = QTreeWidget()
    tree.addTopLevelItems([QTreeWidgetItem([str(k)]) for k in range(4)])
    walk = QTreeWidgetItemIterator(tree)
    self.assertEqual(next(walk).text(0), '0')
    copy = QTreeWidgetItemIterator(walk)
    tree.takeTopLevelItem(1)
    self.assertEqual(next(walk).text(0), '2')
    self.assertEqual(
        [one.text(0) for one in reversed(walk)], ['3', '2', '0'])
    tree.clear()
    fillMemory()
    self._gone(lambda: next(walk), lambda: next(copy))
    with self.assertRaises(RuntimeError):
      walk += 1
    tree.addTopLevelItem(QTreeWidgetItem(['x']))
    self.assertEqual(
        [one.text(0) for one in QTreeWidgetItemIterator(tree)], ['x'])

  def test_a_list_goes_on(self) -> None:
    """What is taken out is let go of, and what is in keeps its class."""
    class Card(QGraphicsRectItem):
      """One of the program."""

    cards = QList[QGraphicsItem]([Card() for _ in range(6)])
    weak = [weakref.ref(one) for one in cards]
    cards.takeFirst()
    del cards[0]
    cards.removeLast()
    cards[0] = Card()
    cards[1:2] = [Card(), Card()]
    gc.collect()
    self.assertEqual([one() is None for one in weak],
                     [True, True, True, True, False, True])
    cards.move(0, cards.size() - 1)
    cards.swapItemsAt(0, 1)
    self.assertEqual({type(one) for one in cards}, {Card})
    cards[:] = [Card(), Card()]
    cards.move(0, 0)
    twice = cards[0]
    cards.append(twice)
    del cards[0]
    self.assertIs(cards.last(), twice)
    held = weakref.ref(twice)
    cards.clear()
    del twice
    gc.collect()
    self.assertIsNone(held())
    self.assertEqual(len(cards), 0)

  def test_handed_on_as_a_whole(self) -> None:
    """A list whose objects went is not read by Qt."""
    scene = QGraphicsScene()
    scene.addRect(0, 0, 1, 1)
    items = scene.items()
    scene.clear()
    fillMemory()
    self._gone(lambda: scene.createItemGroup(items))
    menu, bar = QMenu(), QToolBar()
    menu.addAction('a')
    actions = menu.actions()
    menu.clear()
    QCoreApplication.sendPostedEvents(
        None, QEvent.Type.DeferredDelete.value)
    remove(menu)
    self._gone(lambda: bar.addActions(actions))
    #  Nothing of it went: Qt is handed it as before.
    other = QMenu()
    held = [other.addAction('b'), other.addAction('c')]
    bar.addActions(other.actions())
    self.assertEqual([*bar.actions()], held)

  def test_the_count_alone(self) -> None:
    """Costs no more than a look."""
    scene = QGraphicsScene()
    held = [scene.addRect(0, 0, 1, 1) for _ in range(3000)]
    begun = time.perf_counter()
    for _ in range(20):
      self.assertEqual(len(scene.items()), 3000)
    self.assertLess(time.perf_counter() - begun, 1)
    self.assertIn(scene.items()[0], held)
    window = QWidget()
    children = [QWidget(window) for _ in range(50)]
    found = window.children()
    remove(children[3])
    self._gone(found[3].objectName)
    self.assertIs(found[4], children[4])


class TestIndexes(_Tests):
  """An index whose model is gone is handed to nothing."""

  def test_in_a_list(self) -> None:
    """The indexes a view gave, read after the model."""
    view, model = QTableView(), QStandardItemModel(3, 3)
    view.setModel(model)
    view.selectAll()
    found = view.selectionModel().selectedIndexes()
    self.assertEqual(found[4].row(), 1)
    remove(model)
    fillMemory()
    self.assertEqual((found.size(), found[4].column()), (9, 1))
    self._gone(found[4].data, lambda: QPersistentModelIndex(found[4]))
    self.assertIsInstance(str(found), str)

  def test_handed_on(self) -> None:
    """To a view, a selection, another model; what reads it alone goes on."""
    view, model = QTableView(), QStandardItemModel(2, 2)
    other = QStandardItemModel(2, 2)
    view.setModel(other)
    index, twin = model.index(1, 1), model.index(1, 1)
    choose = QItemSelectionModel.SelectionFlag.Select
    remove(model)
    fillMemory()
    self._gone(
        lambda: view.selectionModel().select(index, choose),
        lambda: view.scrollTo(index),
        lambda: view.openPersistentEditor(index),
        lambda: other.itemFromIndex(index),
        lambda: view.setCurrentIndex(index))
    self.assertTrue(index == twin)
    self.assertFalse(index != twin)
    self.assertFalse(index < twin)
    self.assertEqual(QModelIndex(index).row(), 1)
    self.assertIn(index, [twin])

  def test_with_two_halves(self) -> None:
    """The index is looked at on its own half."""
    class Place(QObject, QModelIndex):
      """An index with a name."""

      def __init__(self, index: QModelIndex) -> None:
        QObject.__init__(self)
        QModelIndex.__init__(self, index)

    model = QStandardItemModel(2, 2)
    place = Place(model.index(1, 1))
    self.assertEqual(QPersistentModelIndex(place).row(), 1)
    self.assertEqual(len(QItemSelection(place, place).indexes()), 1)
    remove(model)
    fillMemory()
    self._gone(lambda: QPersistentModelIndex(place),
               lambda: QItemSelection(place, place))

  def test_containers_with_two_halves(self) -> None:
    """Where the list or the map is the first half or the second."""
    class Dot(QObject, QPointF):
      """A point with a name."""

      def __init__(self, x: float, y: float) -> None:
        QObject.__init__(self)
        QPointF.__init__(self, x, y)

    points = QList[QPointF]([QPointF(1, 1)])
    points[0] = Dot(3, 4)
    points.insert(0, Dot(1, 2))
    points += [Dot(5, 6)]
    self.assertEqual(
        [*points], [QPointF(1, 2), QPointF(3, 4), QPointF(5, 6)])
    self.assertIn(Dot(3, 4), points)

    class Store(QMap[str, QVariant], QRunnable):
      """A map that runs."""

      def __init__(self, held: Any) -> None:
        QMap[str, QVariant].__init__(self, held)
        QRunnable.__init__(self)

      def run(self) -> None:
        """Nothing."""

    store = Store({'a': 1, 'b': 2})
    self.assertEqual([*store], ['a', 'b'])
    del store['a']
    self.assertEqual(store['b'].value(), 2)
    store.clear()
    self.assertEqual(len(store), 0)


class TestMarks(unittest.TestCase):
  """What remembers the ends."""

  def test_marks(self) -> None:
    """An end before a mark is none for it, and all goes with the last."""
    first = EndMark()
    EndMark.noteEnd(16)
    second = EndMark()
    self.assertEqual((first.isGone(16), second.isGone(16)), (True, False))
    self.assertEqual((first.isGone(32), first.isGone(None)), (False, False))
    self.assertEqual((first.isAnyGone(), second.isAnyGone()), (True, False))
    EndMark.noteEnd(16)
    self.assertTrue(second.isGone(16))


if __name__ == '__main__':  # pragma: no cover, no mutate
  unittest.main()
