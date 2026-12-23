"""
The ledger's P223: an object that is no QObject and that Qt has removed, as a
scene removes its items and a list its rows. Using one ended the program; it
raises 'RuntimeError' now. Items tell of their end, those Qt made itself too.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import time
import unittest
from typing import Any, Callable, List

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.cute import Signal  # NOQA
from cutienator.QtCore import QCoreApplication, QEvent, QObject  # NOQA
from cutienator.QtCore import QPersistentModelIndex, QPointF  # NOQA
from cutienator.QtCore import QRectF, QRunnable, QStringListModel  # NOQA
from cutienator.QtCore import Qt, QThreadPool  # NOQA
from cutienator.QtGui import QBrush, QColor, QFont, QPainterPath  # NOQA
from cutienator.QtGui import QPen, QPixmap, QPolygonF  # NOQA
from cutienator.QtGui import QStandardItem, QStandardItemModel  # NOQA
from cutienator.QtGui import QUndoCommand, QUndoStack  # NOQA
from cutienator.QtWidgets import QApplication, QFormLayout  # NOQA
from cutienator.QtWidgets import QGraphicsEllipseItem  # NOQA
from cutienator.QtWidgets import QGraphicsItemGroup  # NOQA
from cutienator.QtWidgets import QGraphicsLineItem  # NOQA
from cutienator.QtWidgets import QGraphicsPathItem  # NOQA
from cutienator.QtWidgets import QGraphicsPixmapItem  # NOQA
from cutienator.QtWidgets import QGraphicsPolygonItem  # NOQA
from cutienator.QtWidgets import QGraphicsRectItem, QGraphicsScene  # NOQA
from cutienator.QtWidgets import QGraphicsSimpleTextItem  # NOQA
from cutienator.QtWidgets import QHBoxLayout, QLineEdit, QListView  # NOQA
from cutienator.QtWidgets import QListWidget, QListWidgetItem  # NOQA
from cutienator.QtWidgets import QPushButton, QSpacerItem  # NOQA
from cutienator.QtWidgets import QTableWidget, QTableWidgetItem  # NOQA
from cutienator.QtWidgets import QTreeWidget, QTreeWidgetItem  # NOQA
from cutienator.QtWidgets import QVBoxLayout, QWidget  # NOQA


def remove(held: QObject) -> None:
  """Has Qt remove a QObject now."""
  held.deleteLater()
  QCoreApplication.sendPostedEvents(held, QEvent.Type.DeferredDelete.value)


class _Tests(unittest.TestCase):
  """What the tests below share."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application."""
    cls.app = QApplication.instance() or QApplication(['p223'])

  def _gone(self, *calls: Callable) -> None:
    """Each call says that its object is no more there."""
    for call in calls:
      with self.assertRaises(RuntimeError) as caught:
        call()
      self.assertRegex(str(caught.exception),
                       'Qt has removed|no more where|is gone')


class TestScene(_Tests):
  """Items of a QGraphicsScene."""

  def test_items_of_the_program(self) -> None:
    """Of every class, and one inside another."""
    line = QPolygonF([QPointF(0, 0), QPointF(3, 3)])
    for make in (lambda: QGraphicsRectItem(0, 0, 3, 3),
                 lambda: QGraphicsEllipseItem(0, 0, 3, 3),
                 lambda: QGraphicsLineItem(0, 0, 3, 3),
                 lambda: QGraphicsPathItem(QPainterPath()),
                 lambda: QGraphicsPolygonItem(line),
                 lambda: QGraphicsPixmapItem(QPixmap(3, 3)),
                 lambda: QGraphicsSimpleTextItem('a'), QGraphicsItemGroup):
      item, scene = make(), QGraphicsScene()
      with self.subTest(cls=type(item).__name__):
        inside = QGraphicsRectItem(item)
        scene.addItem(item)
        self.assertEqual(item.pos(), QPointF(0, 0))
        scene.clear()
        self._gone(item.pos, inside.pos, lambda: scene.addItem(item))
    item, scene = QGraphicsRectItem(), QGraphicsScene()
    scene.addItem(item)
    remove(scene)
    self._gone(item.rect)

  def test_items_the_scene_makes(self) -> None:
    """'addRect' and its like, and a group."""
    scene = QGraphicsScene()
    rect = scene.addRect(0, 0, 4, 4, QPen(Qt.GlobalColor.red),
                         QBrush(Qt.GlobalColor.blue))
    self.assertEqual(rect.brush().color(), QColor('blue'))
    self.assertEqual(rect.pen().color(), QColor('red'))
    text = scene.addSimpleText('x', QFont('Sans', 20))
    self.assertEqual(text.font().pointSize(), 20)
    items = [
        rect, text, scene.addEllipse(QRectF(0, 0, 2, 2)),
        scene.addLine(0, 0, 1, 1), scene.addPath(QPainterPath()),
        scene.addPolygon(QPolygonF([QPointF(0, 0), QPointF(1, 1)])),
        scene.addPixmap(QPixmap(2, 2))]
    self.assertEqual(len(scene.items()), 7)
    self.assertIs(items[0].scene(), scene)
    group = scene.createItemGroup(items[:3])
    self.assertIs(rect.group(), group)
    self.assertEqual(len(group.childItems()), 3)
    inner = scene.createItemGroup(items[:2])
    self.assertIs(inner.parentItem(), group)
    scene.destroyItemGroup(inner)
    self._gone(inner.childItems)
    self.assertEqual(rect.rect().width(), 4.0)
    scene.clear()
    self._gone(group.pos, *(each.pos for each in items))
    #  One the program names nowhere stays in the scene.
    scene.addRect(QRectF(0, 0, 1, 1))
    gc.collect()
    self.assertIsInstance(scene.items()[0], QGraphicsRectItem)

  def test_the_other_half_goes_on(self) -> None:
    """Of an item that is a QObject as well."""

    class Ball(QObject, QGraphicsRectItem):
      """Has a signal."""
      said = Signal(int)

    scene, ball, got = QGraphicsScene(), Ball(), []  # type: Any, Any, list
    ball.said.connect(got.append)
    scene.addItem(ball)
    scene.clear()
    self._gone(ball.rect)
    ball.said.emit(3)
    self.assertEqual(got, [3])


class TestRows(_Tests):
  """Items of views and models, made by the program or by Qt."""

  def test_a_list(self) -> None:
    """Put in, moved, taken out, put back, and removed."""
    view = QListWidget()
    view.addItems(['b', 'c', 'a'])
    first, last = view.item(2), view.item(1)
    self.assertTrue(first.uglySide.__tells_end__)
    view.insertItem(0, 'z')
    view.sortItems()
    self.assertEqual((first.text(), view.row(first)), ('a', 0))
    self.assertIs(view.takeItem(0), first)
    self.assertEqual(first.text(), 'a')
    view.addItem(first)
    own = QListWidgetItem('own', view)
    copy = own.clone()
    view.addItem(copy)
    self.assertEqual(copy.text(), 'own')
    view.clear()
    self._gone(first.text, last.text, own.text, copy.text)
    view.addItem('x')
    held = view.item(0)
    remove(view)
    self._gone(held.text)

  def test_a_table(self) -> None:
    """A cell Qt fills, one put in its place, and a header."""
    table = QTableWidget(2, 2)
    model = table.model()
    model.setData(model.index(0, 0), 'q')
    item = table.item(0, 0)
    table.insertRow(0)
    self.assertEqual((item.text(), item.row()), ('q', 1))
    table.setItem(1, 0, QTableWidgetItem('n'))
    self._gone(item.text)
    model.setData(model.index(0, 1), 'r')
    taken = table.item(0, 1)
    self.assertIs(table.takeItem(0, 1), taken)
    self.assertEqual(taken.text(), 'r')
    table.setItem(2, 1, taken)
    table.removeRow(2)
    self._gone(taken.text)
    table.setHorizontalHeaderLabels(['a', 'b'])
    header = table.horizontalHeaderItem(1)
    self.assertIs(table.takeHorizontalHeaderItem(1), header)
    table.setHorizontalHeaderItem(0, header)
    self.assertEqual(header.text(), 'b')
    table.setColumnCount(0)
    self._gone(header.text)

  def test_a_tree(self) -> None:
    """Items at every depth, a copy with its children, and the two Qt makes
    for itself."""
    tree = QTreeWidget()
    tree.setHeaderLabels(['h'])
    header, root = tree.headerItem(), tree.invisibleRootItem()
    top = QTreeWidgetItem(tree, ['t'])
    below = QTreeWidgetItem(top, ['b'])
    QTreeWidgetItem(below, ['bb'])
    copy = top.clone()
    inside = copy.child(0)
    self.assertEqual(inside.child(0).text(0), 'bb')
    del copy
    gc.collect()
    self.assertEqual(inside.text(0), 'b')
    root.removeChild(top)
    self.assertEqual(top.text(0), 't')
    tree.addTopLevelItem(top)
    tree.clear()
    self._gone(lambda: top.text(0), lambda: below.text(0),
               lambda: tree.addTopLevelItem(top))
    self.assertEqual(header.text(0), 'h')
    remove(tree)
    self._gone(lambda: header.text(0), root.childCount)

  def test_a_model(self) -> None:
    """Items at two depths, a row taken out and put back."""
    model = QStandardItemModel(2, 2)
    model.setData(model.index(0, 0), 'q')
    item = model.item(0, 0)
    model.insertRow(0)
    self.assertEqual(item.row(), 1)
    row = model.takeRow(1)
    self.assertEqual([each and each.text() for each in row], ['q', None])
    model.appendRow(row)
    self.assertIs(item.model(), model)
    above = QStandardItem('p')
    model.setItem(0, 0, above)
    above.setRowCount(1)
    above.setColumnCount(1)
    index = model.index(0, 0)
    model.setData(model.index(0, 0, index), 'deep')
    deep = above.child(0, 0)
    self.assertIs(above.takeChild(0, 0), deep)
    self.assertEqual(deep.text(), 'deep')
    above.setChild(0, 0, deep)
    model.setHorizontalHeaderLabels(['h'])
    header = model.horizontalHeaderItem(0)
    model.clear()
    self._gone(item.text, above.text, deep.text, header.text)
    model.appendRow([QStandardItem('1'), QStandardItem('2')])
    self.assertEqual(model.item(0, 1).text(), '2')

  def test_what_is_taken_out_is_removed(self) -> None:
    """An item taken out is the program's, and goes with its cute object: it
    stayed in memory for good."""
    table = QTableWidget(1, 1)
    table.setItem(0, 0, QTableWidgetItem('a'))
    taken = table.takeItem(0, 0)
    self.assertTrue(taken.uglySide.isOwned())
    model = QStandardItemModel()
    model.appendRow(QStandardItem('a'))
    self.assertTrue(all(
        each.uglySide.isOwned() for each in model.takeRow(0)))
    model.setHorizontalHeaderLabels(['h'])
    self.assertTrue(
        model.takeHorizontalHeaderItem(0).uglySide.isOwned())

  def test_many_at_once(self) -> None:
    """Handing over many items took a time that grew with the square of how
    many: 6 seconds for 4,000."""
    took = []
    for count in (1000, 4000):
      items = [QTreeWidgetItem([str(each)]) for each in range(count)]
      tree, begun = QTreeWidget(), time.perf_counter()
      tree.addTopLevelItems(items)
      took.append(time.perf_counter() - begun)
      self.assertEqual(tree.topLevelItemCount(), count)
    self.assertLess(took[1], 12 * took[0] + 0.5)


class TestOthers(_Tests):
  """Commands, runnables, layout items and indexes."""

  def test_commands(self) -> None:
    """Of the program, those inside it, and the macro Qt makes."""
    stack, command = QUndoStack(), QUndoCommand('a')
    inside = QUndoCommand('b', command)
    stack.push(command)
    stack.beginMacro('m')
    stack.push(QUndoCommand('c'))
    stack.endMacro()
    macro = stack.command(1)
    inner = macro.child(0)
    self.assertEqual((macro.text(), inner.text()), ('m', 'c'))
    self.assertIs(stack.command(0), command)
    stack.clear()
    self._gone(command.text, inside.text, macro.text, inner.text)

  def test_runnables(self) -> None:
    """The pool removes each once it has run, in its own thread."""

    class Job(QRunnable):
      """Does nothing."""

      def run(self) -> None:
        """No work."""

    jobs, pool = [Job() for _ in range(200)], QThreadPool()
    for job in jobs:
      pool.start(job)
    self.assertTrue(pool.waitForDone(20000))
    self._gone(*(job.autoDelete for job in jobs))

  def test_layout_items(self) -> None:
    """Those Qt makes for 'addWidget' and 'addStretch', and a spacer of the
    program."""
    window = QWidget()
    layout, button = QVBoxLayout(window), QPushButton('b')
    layout.addWidget(button)
    layout.addStretch()
    space = QSpacerItem(3, 3)
    layout.addItem(space)
    item, stretch = layout.itemAt(0), layout.itemAt(1)
    self.assertIs(item.widget(), button)
    self.assertIs(layout.itemAt(2), space)
    remove(button)
    self._gone(item.widget)
    self.assertIsNotNone(stretch.spacerItem())
    taken = layout.takeAt(0)
    self.assertIsNotNone(taken.spacerItem())
    row = QHBoxLayout()
    layout.addLayout(row)
    row.addItem(taken)
    self.assertIsNotNone(taken.spacerItem())
    remove(row)
    self._gone(taken.spacerItem)
    self.assertIs(layout.takeAt(0), space)
    layout.addItem(space)
    remove(window)
    self._gone(space.sizeHint)
    form, field = QFormLayout(QWidget()), QLineEdit()
    form.addRow('a', field)
    item = form.itemAt(0, QFormLayout.ItemRole.FieldRole)
    self.assertIs(item.widget(), field)
    form.removeRow(0)
    self._gone(item.widget)

  def test_indexes(self) -> None:
    """What reads the model is refused once it is gone, and nothing else."""
    kept = []  # type: List[Any]

    class Model(QStringListModel):
      """Keeps the first index it is asked for."""

      def data(self, index: Any, role: int) -> Any:
        """As Qt has it."""
        if not kept:
          kept.append(index)
        return super().data(index, role)

    model, view = Model(['a']), QListView()
    index, copy = model.index(0, 0), None
    view.setModel(model)
    view.resize(50, 50)
    view.show()
    view.grab()
    copy = type(index)(index)
    self.assertEqual(index.data().value(), 'a')
    self.assertIs(kept[0].model(), model)
    self.assertFalse(index.parent().isValid())
    remove(model)
    for each in (index, copy, kept[0]):
      self._gone(each.data, each.model, each.flags, each.parent,
                 lambda: each.sibling(0, 0),
                 lambda: QPersistentModelIndex(each))
      self.assertEqual((each.row(), each.isValid()), (0, True))
    self.assertEqual(index, copy)


if __name__ == '__main__':
  unittest.main()
