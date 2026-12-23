"""
The ledger's P227, seen once more: what a list Qt gave holds, iterators over
a tree that goes, what queued calls carry inside a list, indexes in lists,
and classes of a program written inside a function. What a reader found on
2026-12-23 in the mends of P227.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import subprocess
import sys
import unittest
import weakref
from typing import Any, Callable, List

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.cute import Signal, Slot  # NOQA
from cutienator.QtCore import QCoreApplication, QEvent, QList  # NOQA
from cutienator.QtCore import QMetaObject, QModelIndex, QObject  # NOQA
from cutienator.QtCore import QRunnable, QStringListModel, Qt  # NOQA
from cutienator.QtCore import QVariant  # NOQA
from cutienator.QtWidgets import QAbstractItemView, QApplication  # NOQA
from cutienator.QtWidgets import QGraphicsItem, QGraphicsRectItem  # NOQA
from cutienator.QtWidgets import QGraphicsScene, QLabel  # NOQA
from cutienator.QtWidgets import QListView, QListWidget  # NOQA
from cutienator.QtWidgets import QTreeWidget, QTreeWidgetItem  # NOQA
from cutienator.QtWidgets import QTreeWidgetItemIterator  # NOQA
from cutienator.QtWidgets import QVBoxLayout, QWidget  # NOQA

QUEUED = Qt.ConnectionType.QueuedConnection
CONTAINS = Qt.MatchFlag.MatchContains


def remove(held: QObject) -> None:
  """Has Qt remove a QObject now."""
  held.deleteLater()
  QCoreApplication.sendPostedEvents(held, QEvent.Type.DeferredDelete.value)


def fillMemory() -> List[Any]:
  """Writes over what was let go of a moment ago."""
  gc.collect()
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
      self.assertRegex(str(caught.exception), 'removed|is gone|let go')


class TestLists(_Tests):
  """A list Qt gave holds what is in it, as a list of Python."""

  def test_rows_are_moved(self) -> None:
    """The chosen rows are taken out one by one and put in again."""
    many = QAbstractItemView.SelectionMode.ExtendedSelection
    tree, rows = QTreeWidget(), QListWidget()
    tree.setSelectionMode(many)
    rows.setSelectionMode(many)
    for name in 'abcde':
      QTreeWidgetItem(tree, [name])
      rows.addItem(name)
    for place in (1, 3, 4):
      tree.topLevelItem(place).setSelected(True)
      rows.item(place).setSelected(True)
    chosen = tree.selectedItems()
    for row in chosen:
      tree.takeTopLevelItem(tree.indexOfTopLevelItem(row))
    tree.insertTopLevelItems(0, chosen)
    self.assertEqual(
        [tree.topLevelItem(k).text(0) for k in range(5)], [*'bdeac'])
    chosen = rows.selectedItems()
    for row in chosen:
      rows.takeItem(rows.row(row))
    for place, row in enumerate(chosen):
      rows.insertItem(place, row)
    self.assertEqual([rows.item(k).text() for k in range(5)], [*'bdeac'])

  def test_what_a_program_writes_on_them(self) -> None:
    """Stays for as long as the list is held, and they are the objects of
    the program where it has some."""
    class Card(QGraphicsRectItem):
      """Has a number."""

      def __init__(self, number: int) -> None:
        super().__init__(0, 0, 5, 5)
        self.number = number

    scene, tree, window = QGraphicsScene(), QTreeWidget(), QWidget()
    cards = [Card(k) for k in range(3)]
    for card in cards:
      scene.addItem(card)
    scene.addRect(0, 0, 1, 1)
    items = scene.items()
    del card, cards
    gc.collect()
    self.assertEqual(sorted(
        each.number for each in items if isinstance(each, Card)), [0, 1, 2])
    QTreeWidgetItem(tree, ['a'])
    QVBoxLayout(window)
    for given in (items, tree.findItems('a', CONTAINS), window.children()):
      for place, each in enumerate(given):
        each.mark = place
      gc.collect()
      self.assertEqual([each.mark for each in given], [*range(len(given))])
      self.assertIs(given[0], given[0])

  def test_it_lets_go_of_what_is_taken_out(self) -> None:
    """Of what the program took out of the list, and of all with it."""
    tree = QTreeWidget()
    for name in 'ab':
      QTreeWidgetItem(tree, [name])
    rows = tree.findItems('', CONTAINS)
    first = weakref.ref(rows[0])
    second = weakref.ref(rows[1])
    rows.removeFirst()
    gc.collect()
    self.assertEqual((first() is None, second() is None), (True, False))
    del rows
    gc.collect()
    self.assertIsNone(second())

  def test_rows_come_and_go(self) -> None:
    """Lists kept over many rounds: each row that is gone says so, also
    where another stands at its place in memory."""
    tree, kept, rows = QTreeWidget(), [], []
    for name in 'abc':
      QTreeWidgetItem(QTreeWidgetItem(tree, [name]), ['c'])
    for turn in range(30):
      kept.append(tree.findItems(
          '', CONTAINS | Qt.MatchFlag.MatchRecursive))
      tree.takeTopLevelItem(0)
      row = QTreeWidgetItem(tree, ['x%d' % turn])
      QTreeWidgetItem(row, ['c'])
      if turn % 3 == 0:
        rows.append(row)
      del row
      self.assertGreater(self._countThere(kept), 0)
    tree.clear()
    #  Those taken out are the program's, by the lists that hold them; the
    #  last three went with the tree.
    names = {*'abc', *('x%d' % turn for turn in range(27))}
    self.assertEqual(rows[0].text(0), 'x0')
    self.assertGreater(self._countThere(kept, names), 0)
    self._gone(lambda: rows[-1].text(0))

  def _countThere(self, kept: List[Any], names: Any = None) -> int:
    """Gives how many rows of some lists are there, each of which has a
    text, one of 'names' where they are given; the others say that they are
    gone."""
    there = 0
    for given in kept:
      for each in given:
        try:
          text = each.text(0)
        except RuntimeError as error:
          self.assertIn('removed', str(error))
          continue
        there += 1
        if names is not None:
          self.assertIn(text, names)
    return there

  def test_objects_where_others_were(self) -> None:
    """The children of a new object, some at the place in memory of children
    that are gone, and that the program still holds."""
    kept, places, met = [], set(), 0
    for _ in range(60):
      parent = QObject()
      for name in 'abcd':
        QObject(parent).setObjectName(name)
      children = parent.children()
      self.assertEqual([each.objectName() for each in children], [*'abcd'])
      here = {each.uglySide.getAddress() for each in children}
      met += len(here & places)
      places |= here
      kept.append([*children])
      remove(parent)
      self._gone(kept[-1][0].objectName)
    self.assertGreater(met, 0)

  def test_a_list_lent_and_kept(self) -> None:
    """The items 'mimeData' of a program is handed, read after the tree was
    cleared."""
    kept = []

    class Tree(QTreeWidget):
      """Keeps them."""

      def mimeData(self, items: Any) -> Any:
        """Holds the list."""
        kept.append(items)
        return super().mimeData(items)

    tree = Tree()
    QTreeWidgetItem(tree, ['a'])
    model = tree.model()
    self.assertIsNotNone(model.mimeData([model.index(0, 0)]))
    self.assertEqual(kept[0][0].text(0), 'a')
    tree.clear()
    filled = fillMemory()
    self._gone(lambda: kept[0][0].text(0))
    self.assertGreater(len(filled), 0)


class TestIterators(_Tests):
  """A QTreeWidgetItemIterator the program keeps."""

  def _tree(self) -> QTreeWidget:
    """A tree of two rows."""
    tree = QTreeWidget()
    for name in 'ab':
      QTreeWidgetItem(tree, [name])
    return tree

  def test_its_tree_is_removed_first(self) -> None:
    """As with a window that goes as it is closed."""
    for used in (True, False):
      window = QWidget()
      tree = self._tree()
      tree.setParent(window)
      steps = QTreeWidgetItemIterator(tree)
      other = QTreeWidgetItemIterator(tree.topLevelItem(1))
      if used:
        self.assertEqual(next(steps).text(0), 'a')
        self.assertEqual(next(other).text(0), 'b')
      remove(window)
      filled = fillMemory()
      if used:
        self._gone(lambda: next(steps), lambda: QTreeWidgetItemIterator(
            steps))
      del steps, other, tree, window
      filled = fillMemory()
      self.assertGreater(len(filled), 0)

  def test_its_tree_is_cleared(self) -> None:
    """And a row is taken out of it after, of which Qt asks each."""
    tree = self._tree()
    steps, ended = (QTreeWidgetItemIterator(tree) for _ in range(2))
    next(steps)
    self.assertEqual([each.text(0) for each in ended], ['a', 'b'])
    copied = QTreeWidgetItemIterator(steps)
    tree.clear()
    filled = fillMemory()
    QTreeWidgetItem(tree, ['c'])
    tree.takeTopLevelItem(0)
    self._gone(lambda: next(steps), lambda: next(copied))
    with self.assertRaises(StopIteration):
      next(ended)
    QTreeWidgetItem(tree, ['d'])
    self.assertEqual(
        [each.text(0) for each in QTreeWidgetItemIterator(tree)], ['d'])
    self.assertGreater(len(filled), 0)


class TestQueued(_Tests):
  """What a queued call carries is gone before the call comes."""

  class Sender(QObject):
    """Hands over values with something inside."""
    many = Signal(list)
    named = Signal(dict)
    any = Signal(object)

  def test_objects_inside(self) -> None:
    """Of a list, a dict and a QVariant, each a QObject of a scene."""
    got, sender, scene = [], self.Sender(), QGraphicsScene()
    sender.many.connect(lambda given: got.append(given[0]), QUEUED)
    sender.named.connect(lambda given: got.append(given['a']), QUEUED)
    sender.any.connect(got.append, QUEUED)
    text, label = scene.addText('a'), scene.addWidget(QLabel('a'))
    sender.many.emit([text])
    sender.named.emit({'a': label})
    sender.any.emit(text)
    sender.many.emit([5])
    del text, label
    scene.clear()
    filled = fillMemory()
    self.app.processEvents()
    self.assertEqual((len(got), got[3]), (4, 5))
    self._gone(*(each.isVisible for each in got[:3]))
    self.assertGreater(len(filled), 0)

  def test_each_call_gets_its_own(self) -> None:
    """Several on the way at once, alike and not, in their order."""
    got, sender = [], self.Sender()
    sender.many.connect(got.append, QUEUED)
    sender.any.connect(got.append, QUEUED)
    held = QObject()
    given = [[1], [1], [held], ['a', 2.5], []]
    for each in given:
      sender.many.emit(each)
    for each in (1, 1, 'a', None, held, {'a': 1}):
      sender.any.emit(each)
    self.app.processEvents()
    self.assertEqual(got, [*given, 1, 1, 'a', None, held, {'a': 1}])
    self.assertIs(got[2][0], held)

  def test_an_index(self) -> None:
    """Whose model was removed and let go of."""
    got = []
    view, model = QListView(), QStringListModel(['a', 'b'])
    view.clicked.connect(got.append, QUEUED)
    view.setModel(model)
    view.clicked.emit(model.index(1, 0))
    self.app.processEvents()
    self.assertEqual(got.pop().data().value(), 'b')
    view.clicked.emit(model.index(1, 0))
    view.setModel(None)
    remove(model)
    del model
    filled = fillMemory()
    self.app.processEvents()
    self.assertEqual(got[0].row(), 1)
    self._gone(got[0].data)
    self.assertGreater(len(filled), 0)


class TestIndexes(_Tests):
  """A list of indexes whose model is gone."""

  def test_compared_and_copied(self) -> None:
    """C++ reads nothing of the model for these."""
    model = QStringListModel(['a', 'b', 'c'])
    first, other, last = (model.index(k, 0) for k in (1, 1, 2))
    held = QList[QModelIndex]([first, other])
    remove(model)
    del model
    self.assertTrue(held.contains(first))
    self.assertEqual((held.indexOf(last), held.count(other)), (-1, 2))
    held.append(last)
    held[0] = last
    self.assertEqual([*QList[QModelIndex](held)], [last, first, last])
    self.assertEqual((held + [first]).size(), 4)
    held.removeAll(last)
    self.assertEqual(held.size(), 1)
    self.assertEqual(QVariant(first), QVariant(other))
    self._gone(held[0].data)

  def test_handed_to_a_model(self) -> None:
    """Which reads each: that is refused, and not where the index of a gone
    model was taken out."""
    model, other = QStringListModel(['a']), QStringListModel(['b'])
    held = QList[QModelIndex]([model.index(0, 0), other.index(0, 0)])
    self.assertIsNotNone(other.mimeData([other.index(0, 0)]))
    remove(model)
    self._gone(lambda: other.mimeData(held))
    held.removeFirst()
    self.assertIsNotNone(other.mimeData(held))


class TestClassesInFunctions(_Tests):
  """A class written inside a function, for a while."""

  def test_it_goes_with_what_it_closes_over(self) -> None:
    """The class, and all its functions name."""
    class Data:
      """What a function closes over."""

    def later(data: Any, base: type, name: str) -> Any:
      """Makes a class and an object of it."""
      cls = type(base)('Later', (base,), {name: lambda self, *a: data})
      cls().uglySide.getAddress()
      return weakref.ref(cls)

    for base, name in ((QRunnable, 'run'), (QTreeWidgetItem, 'data'),
                       (QGraphicsRectItem, 'boundingRect')):
      data = Data()
      held = weakref.ref(data)
      cls = later(data, base, name)
      del data
      #  The last class made of each name is held.
      type(QObject)('Later', (QObject,), {})
      gc.collect()
      self.assertEqual((cls(), held()), (None, None), base.__name__)

  def test_an_item_outlives_it(self) -> None:
    """Qt calls the function still, and hears that nobody has it."""
    script = '''
import gc
from cutienator.QtWidgets import QApplication, QGraphicsRectItem
from cutienator.QtWidgets import QGraphicsScene
app, scene = QApplication(['x']), QGraphicsScene()
def add():
  class Mine(QGraphicsRectItem):
    def boundingRect(self):
      return super().boundingRect()
  item = Mine(0, 0, 5, 5)
  scene.addItem(item)
add()
gc.collect()
try:
  scene.itemsBoundingRect()
except RuntimeError as error:
  print(str(error).split('.')[0], flush=True)
'''
    out = subprocess.run(
        [sys.executable, '-B', '-c', script], stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, timeout=120,
        env={**os.environ, 'QT_QPA_PLATFORM': 'offscreen'})
    self.assertEqual(out.returncode, 0, out.stderr.decode()[-1500:])
    self.assertEqual(
        out.stdout.decode().strip(),
        "Qt called 'boundingRect' of a 'Mine' that Python has let go of")

  def test_two_of_one_name(self) -> None:
    """Each calls the function its own class wrote."""
    def make(number: int) -> Any:
      """Makes one of a class called as the other."""
      class Mine(QGraphicsRectItem):
        """Counts."""
        seen = []  # type: List[int]

        def itemChange(self, change: Any, value: Any) -> Any:
          """Notes the number of the class."""
          self.seen.append(number)
          return super().itemChange(change, value)

      made = Mine(0, 0, 5, 5)
      made.setFlag(QGraphicsItem.GraphicsItemFlag.ItemSendsGeometryChanges)
      return made

    first, second = make(1), make(2)
    first.setPos(1, 1)
    second.setPos(1, 1)
    self.assertEqual(({*first.seen}, {*second.seen}), ({1}, {2}))

  def test_an_item_with_signals_is_told(self) -> None:
    """'itemChange' of a class with two halves runs on the object."""
    class Node(QObject, QGraphicsRectItem):
      """Tells of a move."""
      moved = Signal(object)

      def itemChange(self, change: Any, value: Any) -> Any:
        """Tells."""
        if change == (
            QGraphicsItem.GraphicsItemChange.ItemPositionHasChanged):
          self.moved.emit(self)
        return super().itemChange(change, value)

    got, node, scene = [], Node(), QGraphicsScene()
    node.moved.connect(got.append)
    node.setFlag(QGraphicsItem.GraphicsItemFlag.ItemSendsGeometryChanges)
    scene.addItem(node)
    node.setPos(3, 4)
    self.assertEqual([each is node for each in got], [True])


class TestSlotsByName(_Tests):
  """'on_tree_itemClicked' of an item and a column."""

  def test_an_item_and_a_number(self) -> None:
    """Both types are those of Python."""
    got = []

    class Form(QWidget):
      """Has a tree."""

      @Slot(QTreeWidgetItem, int)
      def on_tree_itemClicked(self, item: Any, column: int) -> None:
        """Notes them."""
        got.append((item.text(0), column))

    form = Form()
    tree = QTreeWidget(form)
    tree.setObjectName('tree')
    QMetaObject.connectSlotsByName(form)
    tree.itemClicked.emit(QTreeWidgetItem(tree, ['a']), 0)
    self.assertEqual(got, [('a', 0)])


if __name__ == '__main__':
  unittest.main()
