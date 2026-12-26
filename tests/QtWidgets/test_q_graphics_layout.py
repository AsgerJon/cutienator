"""
TestQGraphicsLayout asks each function of QGraphicsLayout what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QRectF, QSizeF
from cutienator.QtWidgets import QApplication, QGraphicsLayout
from cutienator.QtWidgets import QGraphicsLinearLayout, QGraphicsWidget

from tests.charon_test import CharonTest


class TestQGraphicsLayout(CharonTest):
  """The functions of QGraphicsLayout."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsLinearLayout()
    self.other = QGraphicsLinearLayout()

  def test_instant_invalidate_propagation(self) -> None:
    """What 'instantInvalidatePropagation' answers."""
    #  bool QGraphicsLayout::instantInvalidatePropagation()
    self.assertAnswer(QGraphicsLayout.instantInvalidatePropagation(), False)

  def test_is_activated(self) -> None:
    """What 'isActivated' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsLayout::isActivated() const
    self.assertAnswer(one.isActivated(), True)
    self.assertAnswer(other.isActivated(), True)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QGraphicsLayout::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_item_at(self) -> None:
    """What 'itemAt' answers."""
    one, other = self.one, self.other
    #  QGraphicsLayoutItem *QGraphicsLayout::itemAt(int i) const
    self.assertIsNone(one.itemAt(2))
    self.assertIsNone(other.itemAt(3))

  def test_set_contents_margins(self) -> None:
    """What 'setContentsMargins' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLayout::setContentsMargins(qreal left, qreal top, qreal
    #      right, qreal bottom)
    one.setContentsMargins(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one.minimumSize(), QSizeF(4.5, 0.25))
    self.assertAnswer(one.minimumWidth(), 4.5)
    self.assertAnswer(one.minimumHeight(), 0.25)
    self.assertAnswer(one.preferredSize(), QSizeF(4.5, 0.25))
    self.assertAnswer(one.preferredWidth(), 4.5)
    self.assertAnswer(one.preferredHeight(), 0.25)
    self.assertAnswer(one.contentsRect(), QRectF(1.5, 0.25, -4.5, -0.25))
    other.setContentsMargins(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other.minimumSize(), QSizeF(0.25, 4.5))
    self.assertAnswer(other.minimumWidth(), 0.25)
    self.assertAnswer(other.minimumHeight(), 4.5)
    self.assertAnswer(other.preferredSize(), QSizeF(0.25, 4.5))
    self.assertAnswer(other.preferredWidth(), 0.25)
    self.assertAnswer(other.preferredHeight(), 4.5)
    self.assertAnswer(other.contentsRect(), QRectF(0.25, 3.0, -0.25, -4.5))

  def test_get_contents_margins(self) -> None:
    """What 'getContentsMargins' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLayout::getContentsMargins(qreal *left, qreal *top,
    #      qreal *right, qreal *bottom) const
    self.assertAnswer(one.getContentsMargins(), (0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.getContentsMargins(), (0.0, 0.0, 0.0, 0.0))

  def test_activate(self) -> None:
    """What 'activate' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLayout::activate()
    one.activate()
    other.activate()

  def test_invalidate(self) -> None:
    """What 'invalidate' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLayout::invalidate()
    one.invalidate()
    other.invalidate()

  def test_update_geometry(self) -> None:
    """What 'updateGeometry' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLayout::updateGeometry()
    one.updateGeometry()
    other.updateGeometry()

  def test_widget_event(self) -> None:
    """What 'widgetEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLayout::widgetEvent(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    one.widgetEvent(e)
    e = QEvent(QEvent.Type.Leave)
    other.widgetEvent(e)

  def test_remove_at(self) -> None:
    """What 'removeAt' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLayout::removeAt(int index)
    one.removeAt(2)
    other.removeAt(3)

  def test_add_child_layout_item(self) -> None:
    """What 'addChildLayoutItem' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLayout::addChildLayoutItem(QGraphicsLayoutItem
    #      *layoutItem)
    layoutItem = QGraphicsWidget()
    one.addChildLayoutItem(layoutItem)
    layoutItem2 = QGraphicsWidget()
    other.addChildLayoutItem(layoutItem2)

class TestQGraphicsLayoutOfQt(TestQGraphicsLayout):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
