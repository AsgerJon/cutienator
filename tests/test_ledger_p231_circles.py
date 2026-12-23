"""
The ledger's P231: an object is given to one that is inside of it, or to
itself, as a child. Qt goes around for ever; here it is refused.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import unittest
from typing import Any, Callable, List

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QObject, QPointF, Qt  # NOQA
from cutienator.QtGui import QWindow  # NOQA
from cutienator.QtWidgets import QApplication, QDialog  # NOQA
from cutienator.QtWidgets import QGraphicsItem, QGraphicsRectItem  # NOQA
from cutienator.QtWidgets import QGraphicsScene, QHBoxLayout  # NOQA
from cutienator.QtWidgets import QLabel, QLineEdit, QScrollArea  # NOQA
from cutienator.QtWidgets import QSplitter, QStackedWidget  # NOQA
from cutienator.QtWidgets import QTabWidget, QTreeWidget  # NOQA
from cutienator.QtWidgets import QTreeWidgetItem, QVBoxLayout  # NOQA
from cutienator.QtWidgets import QWidget  # NOQA


class TestCircles(unittest.TestCase):
  """Refused with ValueError, and nothing is changed."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application."""
    cls.app = QApplication.instance() or QApplication(['p231'])

  def _refused(self, *calls: Callable) -> None:
    """Each call is refused, as Qt would go around."""
    for place, call in enumerate(calls):
      with self.subTest(place=place):
        with self.assertRaisesRegex(ValueError, 'for ever'):
          call()

  def test_objects_and_windows(self) -> None:
    """'setParent' of the three."""
    for made in (QObject, QWidget, QWindow):
      with self.subTest(made=made.__name__):
        first = made()
        second = made(first)
        third = made(second)
        self._refused(lambda: first.setParent(first),
                      lambda: first.setParent(third),
                      lambda: second.setParent(third))
        self.assertIs(second.parent(), first)
        self.assertIsNone(first.parent())
        third.setParent(first)
        second.setParent(third)
        self.assertIs(second.parent(), third)
        second.setParent(None)
        self.assertIsNone(second.parent())
    window = QWidget()
    dialog = QDialog(window)
    self._refused(lambda: window.setParent(dialog, Qt.WindowType.Dialog))

  def test_a_widget_put_in_another(self) -> None:
    """A window, or what is around, put into something in it."""
    window = QWidget()
    outer = QVBoxLayout(window)
    middle = QWidget()
    outer.addWidget(middle)
    inner = QHBoxLayout(middle)
    area, tabs, parts, stack = (
        QScrollArea(), QTabWidget(), QSplitter(), QStackedWidget())
    for each in (area, tabs, parts, stack):
      inner.addWidget(each)
    self._refused(
        lambda: area.setWidget(window), lambda: area.setWidget(area),
        lambda: area.setCornerWidget(middle),
        lambda: tabs.addTab(middle, 'a'),
        lambda: tabs.insertTab(0, window, 'a'),
        lambda: parts.addWidget(window),
        lambda: parts.insertWidget(0, middle),
        lambda: stack.addWidget(stack), lambda: inner.addWidget(window),
        lambda: inner.insertWidget(0, window))
    self.assertIs(middle.parentWidget(), window)
    self.assertEqual((tabs.count(), parts.count(), inner.count()), (0, 0, 4))
    for place, holder in enumerate((tabs, parts, stack)):
      label = QLabel(str(place))
      if holder is tabs:
        holder.addTab(label, 'a')
      else:
        holder.addWidget(label)
      self.assertEqual(holder.count(), 1)
    window.show()
    self.app.processEvents()

  def test_layouts(self) -> None:
    """One in the other and that in the first; and what Qt refuses itself,
    or only looks at, goes on as it was."""
    first, second = QVBoxLayout(), QHBoxLayout()
    first.addLayout(second)
    self._refused(lambda: second.addLayout(first))
    window = QWidget()
    box, field = QVBoxLayout(window), QLineEdit()
    box.addWidget(field)
    box.addWidget(window)
    self.assertEqual(box.count(), 1)
    field.setFocusProxy(window)
    field.installEventFilter(window)
    self.assertIs(field.focusProxy(), window)

  def test_items(self) -> None:
    """'setParentItem', 'addToGroup', 'setGroup' and what 'itemChange'
    gives."""
    scene = QGraphicsScene()
    first = scene.addRect(0, 0, 5, 5)
    second = QGraphicsRectItem(0, 0, 5, 5, first)
    third = QGraphicsRectItem(0, 0, 5, 5, second)
    group = scene.createItemGroup([])
    group.setParentItem(third)
    self._refused(
        lambda: first.setParentItem(third),
        lambda: first.setParentItem(first),
        lambda: group.addToGroup(first), lambda: second.setGroup(group))
    self.assertIs(second.parentItem(), first)
    third.setParentItem(first)
    self.assertIs(third.parentItem(), first)

    class Asking(QGraphicsRectItem):
      """Wants its child for its parent."""

      def itemChange(self, change: Any, value: Any) -> Any:
        """Gives the child."""
        if change == QGraphicsItem.GraphicsItemChange.ItemParentChange:
          return self.childItems()[0]
        return super().itemChange(change, value)

    asking = Asking()
    child = QGraphicsRectItem(asking)
    self._refused(lambda: asking.setParentItem(first))
    self.assertIs(child.parentItem(), asking)

  def test_a_group_of_a_child_and_its_parent(self) -> None:
    """In any order: Qt froze with the child first."""
    for order in ((0, 1), (1, 0), (2, 1, 0), (2, 0), (1, 2, 0)):
      with self.subTest(order=order):
        scene, items = QGraphicsScene(), []  # type: Any, List[Any]
        for place in range(3):
          item = QGraphicsRectItem(0, 0, 5, 5, items[-1] if items else None)
          item.setPos(1, 1)
          items.append(item)
        scene.addItem(items[0])
        group = scene.createItemGroup([items[place] for place in order])
        self.assertIsNone(group.parentItem())
        for place, item in enumerate(items):
          if place in order:
            self.assertIs(item.parentItem(), group)
          self.assertEqual(item.scenePos(), QPointF(place + 1, place + 1))
        self.assertEqual(len(scene.items()), 4)

  def test_rows(self) -> None:
    """A row put under itself, or under one that is under it."""
    tree = QTreeWidget()
    first = QTreeWidgetItem(tree, ['a'])
    second = QTreeWidgetItem(first, ['b'])
    third = QTreeWidgetItem(second, ['c'])
    tree.takeTopLevelItem(0)
    other = QTreeWidgetItem(['d'])
    self._refused(
        lambda: first.addChild(first), lambda: third.addChild(first),
        lambda: second.insertChild(0, first),
        lambda: third.addChildren([other, first]),
        lambda: third.insertChildren(0, [first]))
    self.assertEqual(third.childCount(), 0)
    third.addChildren([other])
    tree.addTopLevelItem(first)
    self.assertEqual(third.child(0).text(0), 'd')
    self.assertIs(second.parent(), first)


if __name__ == '__main__':
  unittest.main()
