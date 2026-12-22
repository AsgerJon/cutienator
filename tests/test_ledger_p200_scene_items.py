"""
The ledger's P200: an item of a scene the program holds no more comes back
from Qt as the class it is of, and not as a bare QGraphicsItem.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import unittest

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QLineF, QPointF, QRectF  # NOQA
from cutienator.QtGui import QPainterPath, QPixmap, QPolygonF  # NOQA
from cutienator.QtGui import QTransform  # NOQA
from cutienator.QtWidgets import QApplication, QGraphicsItem  # NOQA
from cutienator.QtWidgets import QGraphicsRectItem, QGraphicsScene  # NOQA
from cutienator.QtWidgets import QPushButton  # NOQA


class TestSceneItems(unittest.TestCase):
  """
  What 'scene.items()' and its like give.
  """

  @classmethod
  def setUpClass(cls) -> None:
    """A scene with a text needs an application."""
    cls.app = QApplication.instance() or QApplication(['p200'])

  def test_each_kind_comes_back(self) -> None:
    """Of each class of Qt's own, with a function of that class."""
    corners = [QPointF(0, 0), QPointF(4, 0), QPointF(4, 4)]
    cases = (
        (lambda s: s.addRect(1., 2., 3., 4.), 'QGraphicsRectItem',
         lambda i: i.rect() == QRectF(1, 2, 3, 4)),
        (lambda s: s.addEllipse(1., 2., 3., 4.), 'QGraphicsEllipseItem',
         lambda i: i.rect() == QRectF(1, 2, 3, 4)),
        (lambda s: s.addLine(1., 1., 2., 2.), 'QGraphicsLineItem',
         lambda i: i.line() == QLineF(1, 1, 2, 2)),
        (lambda s: s.addPolygon(QPolygonF(corners)), 'QGraphicsPolygonItem',
         lambda i: len(i.polygon()) == 3),
        (lambda s: s.addPath(QPainterPath()), 'QGraphicsPathItem',
         lambda i: i.path().isEmpty()),
        (lambda s: s.addPixmap(QPixmap(2, 3)), 'QGraphicsPixmapItem',
         lambda i: i.pixmap().height() == 3),
        (lambda s: s.addSimpleText('a'), 'QGraphicsSimpleTextItem',
         lambda i: i.text() == 'a'),
        (lambda s: s.addText('b'), 'QGraphicsTextItem',
         lambda i: i.toPlainText() == 'b'),
        (lambda s: s.addWidget(QPushButton('c')), 'QGraphicsProxyWidget',
         lambda i: i.widget().text() == 'c'),
    )
    for add, name, holds in cases:
      with self.subTest(name=name):
        scene = QGraphicsScene()
        add(scene)
        gc.collect()
        item, = scene.items()
        self.assertEqual(type(item).__name__, name)
        self.assertTrue(holds(item))
        self.assertIs(scene.items()[0], item)

  def test_a_group_and_what_it_holds(self) -> None:
    """A group is a QGraphicsItemGroup, and its children are what they
    are."""
    scene = QGraphicsScene()
    group = scene.createItemGroup([scene.addRect(0., 0., 5., 5.)])
    del group
    gc.collect()
    group, = [i for i in scene.items() if i.parentItem() is None]
    self.assertEqual(type(group).__name__, 'QGraphicsItemGroup')
    child, = group.childItems()
    self.assertIsInstance(child, QGraphicsRectItem)
    self.assertIs(type(child.parentItem()), type(group))

  def test_an_item_of_a_program_stays_itself(self) -> None:
    """An item whose Python object the program holds is that object, also
    where its class says a number of its own, and 'itemAt' gives it."""

    class Mark(QGraphicsRectItem):
      """An item with a type of its own."""

      def type(self) -> int:
        """Qt's numbers for items of programs begin here."""
        return QGraphicsItem.UserType.value + 1

    scene, mark = QGraphicsScene(), Mark(0., 0., 9., 9.)
    scene.addItem(mark)
    self.assertIs(scene.items()[0], mark)
    self.assertIs(scene.itemAt(QPointF(4, 4), QTransform()), mark)
    self.assertEqual(mark.type(), 65537)


if __name__ == '__main__':
  unittest.main()
