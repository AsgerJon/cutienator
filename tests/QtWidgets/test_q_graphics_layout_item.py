"""
TestQGraphicsLayoutItem asks each function of QGraphicsLayoutItem what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRectF, QSizeF, Qt
from cutienator.QtWidgets import QApplication, QGraphicsLayoutItem
from cutienator.QtWidgets import QGraphicsWidget, QSizePolicy

from tests.charon_test import CharonTest


class TestQGraphicsLayoutItem(CharonTest):
  """The functions of QGraphicsLayoutItem."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsWidget()
    self.other = QGraphicsWidget()

  def test_size_policy(self) -> None:
    """What 'sizePolicy' answers."""
    one, other = self.one, self.other
    #  QSizePolicy QGraphicsLayoutItem::sizePolicy() const
    self.assertAnswer(
        one.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(5),
            QSizePolicy.Policy(5),
            QSizePolicy.ControlType(1)))
    self.assertAnswer(
        other.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(5),
            QSizePolicy.Policy(5),
            QSizePolicy.ControlType(1)))

  def test_minimum_size(self) -> None:
    """What 'minimumSize' answers."""
    one, other = self.one, self.other
    #  QSizeF QGraphicsLayoutItem::minimumSize() const
    self.assertAnswer(one.minimumSize(), QSizeF(0.0, 0.0))
    self.assertAnswer(other.minimumSize(), QSizeF(0.0, 0.0))

  def test_minimum_width(self) -> None:
    """What 'minimumWidth' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsLayoutItem::minimumWidth() const
    self.assertAnswer(one.minimumWidth(), 0.0)
    self.assertAnswer(other.minimumWidth(), 0.0)

  def test_minimum_height(self) -> None:
    """What 'minimumHeight' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsLayoutItem::minimumHeight() const
    self.assertAnswer(one.minimumHeight(), 0.0)
    self.assertAnswer(other.minimumHeight(), 0.0)

  def test_preferred_size(self) -> None:
    """What 'preferredSize' answers."""
    one, other = self.one, self.other
    #  QSizeF QGraphicsLayoutItem::preferredSize() const
    self.assertAnswer(one.preferredSize(), QSizeF(50.0, 50.0))
    self.assertAnswer(other.preferredSize(), QSizeF(50.0, 50.0))

  def test_preferred_width(self) -> None:
    """What 'preferredWidth' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsLayoutItem::preferredWidth() const
    self.assertAnswer(one.preferredWidth(), 50.0)
    self.assertAnswer(other.preferredWidth(), 50.0)

  def test_preferred_height(self) -> None:
    """What 'preferredHeight' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsLayoutItem::preferredHeight() const
    self.assertAnswer(one.preferredHeight(), 50.0)
    self.assertAnswer(other.preferredHeight(), 50.0)

  def test_maximum_size(self) -> None:
    """What 'maximumSize' answers."""
    one, other = self.one, self.other
    #  QSizeF QGraphicsLayoutItem::maximumSize() const
    self.assertAnswer(one.maximumSize(), QSizeF(16777215.0, 16777215.0))
    self.assertAnswer(other.maximumSize(), QSizeF(16777215.0, 16777215.0))

  def test_maximum_width(self) -> None:
    """What 'maximumWidth' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsLayoutItem::maximumWidth() const
    self.assertAnswer(one.maximumWidth(), 16777215.0)
    self.assertAnswer(other.maximumWidth(), 16777215.0)

  def test_maximum_height(self) -> None:
    """What 'maximumHeight' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsLayoutItem::maximumHeight() const
    self.assertAnswer(one.maximumHeight(), 16777215.0)
    self.assertAnswer(other.maximumHeight(), 16777215.0)

  def test_geometry(self) -> None:
    """What 'geometry' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsLayoutItem::geometry() const
    self.assertAnswer(one.geometry(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.geometry(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_contents_rect(self) -> None:
    """What 'contentsRect' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsLayoutItem::contentsRect() const
    self.assertAnswer(one.contentsRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.contentsRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_effective_size_hint(self) -> None:
    """What 'effectiveSizeHint' answers."""
    one, other = self.one, self.other
    #  QSizeF QGraphicsLayoutItem::effectiveSizeHint(Qt::SizeHint which,
    #      const QSizeF &constraint) const
    self.assertAnswer(
        one.effectiveSizeHint(Qt.SizeHint.PreferredSize, QSizeF(2.5, 4.0)),
        QSizeF(2.5, 4.0))
    self.assertAnswer(
        other.effectiveSizeHint(
            Qt.SizeHint.MinimumDescent, QSizeF(6.25, 1.5)),
        QSizeF(6.25, 1.5))
    self.assertAnswer(
        one.effectiveSizeHint(Qt.SizeHint.PreferredSize), QSizeF(50.0, 50.0))

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsLayoutItem::isEmpty() const
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(other.isEmpty(), False)

  def test_parent_layout_item(self) -> None:
    """What 'parentLayoutItem' answers."""
    one, other = self.one, self.other
    #  QGraphicsLayoutItem *QGraphicsLayoutItem::parentLayoutItem() const
    self.assertIsNone(one.parentLayoutItem())
    self.assertIsNone(other.parentLayoutItem())

  def test_is_layout(self) -> None:
    """What 'isLayout' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsLayoutItem::isLayout() const
    self.assertAnswer(one.isLayout(), False)
    self.assertAnswer(other.isLayout(), False)

  def test_graphics_item(self) -> None:
    """What 'graphicsItem' answers."""
    one, other = self.one, self.other
    #  QGraphicsItem *QGraphicsLayoutItem::graphicsItem() const
    self.assertIsNotNone(one.graphicsItem())
    self.assertIsNotNone(other.graphicsItem())

  def test_owned_by_layout(self) -> None:
    """What 'ownedByLayout' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsLayoutItem::ownedByLayout() const
    self.assertAnswer(one.ownedByLayout(), False)
    self.assertAnswer(other.ownedByLayout(), False)

  def test_set_size_policy(self) -> None:
    """What 'setSizePolicy' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLayoutItem::setSizePolicy(const QSizePolicy &policy)
    one.setSizePolicy(
        QSizePolicy(
            QSizePolicy.Policy.Minimum,
            QSizePolicy.Policy.Ignored,
            QSizePolicy.ControlType.DefaultType))
    self.assertAnswer(
        one.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(1),
            QSizePolicy.Policy(13),
            QSizePolicy.ControlType(1)))
    other.setSizePolicy(QSizePolicy())
    self.assertAnswer(
        other.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(0),
            QSizePolicy.Policy(0),
            QSizePolicy.ControlType(1)))
    #  void QGraphicsLayoutItem::setSizePolicy(QSizePolicy::Policy hPolicy,
    #      QSizePolicy::Policy vPolicy, QSizePolicy::ControlType controlType)
    one.setSizePolicy(
        QSizePolicy.Policy.Minimum,
        QSizePolicy.Policy.Ignored,
        QSizePolicy.ControlType.DefaultType)
    other.setSizePolicy(
        QSizePolicy.Policy.Ignored,
        QSizePolicy.Policy.MinimumExpanding,
        QSizePolicy.ControlType.ToolButton)
    self.assertAnswer(
        other.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(13),
            QSizePolicy.Policy(3),
            QSizePolicy.ControlType(16384)))
    one.setSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Ignored)

  def test_set_minimum_size(self) -> None:
    """What 'setMinimumSize' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLayoutItem::setMinimumSize(const QSizeF &size)
    one.setMinimumSize(QSizeF(2.5, 4.0))
    self.assertAnswer(one.minimumSize(), QSizeF(2.5, 4.0))
    self.assertAnswer(one.minimumWidth(), 2.5)
    self.assertAnswer(one.minimumHeight(), 4.0)
    self.assertAnswer(one.geometry(), QRectF(0.0, 0.0, 2.5, 4.0))
    self.assertAnswer(one.contentsRect(), QRectF(0.0, 0.0, 2.5, 4.0))
    other.setMinimumSize(QSizeF(6.25, 1.5))
    self.assertAnswer(other.minimumSize(), QSizeF(6.25, 1.5))
    self.assertAnswer(other.minimumWidth(), 6.25)
    self.assertAnswer(other.minimumHeight(), 1.5)
    self.assertAnswer(other.geometry(), QRectF(0.0, 0.0, 6.25, 1.5))
    self.assertAnswer(other.contentsRect(), QRectF(0.0, 0.0, 6.25, 1.5))
    #  void QGraphicsLayoutItem::setMinimumSize(qreal w, qreal h)
    one.setMinimumSize(1.5, 0.25)
    self.assertAnswer(one.minimumSize(), QSizeF(1.5, 0.25))
    self.assertAnswer(one.minimumWidth(), 1.5)
    self.assertAnswer(one.minimumHeight(), 0.25)
    other.setMinimumSize(0.25, 3.0)
    self.assertAnswer(other.minimumSize(), QSizeF(0.25, 3.0))
    self.assertAnswer(other.minimumWidth(), 0.25)
    self.assertAnswer(other.minimumHeight(), 3.0)
    self.assertAnswer(other.geometry(), QRectF(0.0, 0.0, 6.25, 3.0))
    self.assertAnswer(other.contentsRect(), QRectF(0.0, 0.0, 6.25, 3.0))

  def test_set_minimum_width(self) -> None:
    """What 'setMinimumWidth' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLayoutItem::setMinimumWidth(qreal width)
    one.setMinimumWidth(1.5)
    self.assertAnswer(one.minimumSize(), QSizeF(1.5, 0.0))
    self.assertAnswer(one.minimumWidth(), 1.5)
    self.assertAnswer(one.geometry(), QRectF(0.0, 0.0, 1.5, 0.0))
    self.assertAnswer(one.contentsRect(), QRectF(0.0, 0.0, 1.5, 0.0))
    other.setMinimumWidth(0.25)
    self.assertAnswer(other.minimumSize(), QSizeF(0.25, 0.0))
    self.assertAnswer(other.minimumWidth(), 0.25)
    self.assertAnswer(other.geometry(), QRectF(0.0, 0.0, 0.25, 0.0))
    self.assertAnswer(other.contentsRect(), QRectF(0.0, 0.0, 0.25, 0.0))

  def test_set_minimum_height(self) -> None:
    """What 'setMinimumHeight' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLayoutItem::setMinimumHeight(qreal height)
    one.setMinimumHeight(1.5)
    self.assertAnswer(one.minimumSize(), QSizeF(0.0, 1.5))
    self.assertAnswer(one.minimumHeight(), 1.5)
    self.assertAnswer(one.geometry(), QRectF(0.0, 0.0, 0.0, 1.5))
    self.assertAnswer(one.contentsRect(), QRectF(0.0, 0.0, 0.0, 1.5))
    other.setMinimumHeight(0.25)
    self.assertAnswer(other.minimumSize(), QSizeF(0.0, 0.25))
    self.assertAnswer(other.minimumHeight(), 0.25)
    self.assertAnswer(other.geometry(), QRectF(0.0, 0.0, 0.0, 0.25))
    self.assertAnswer(other.contentsRect(), QRectF(0.0, 0.0, 0.0, 0.25))

  def test_set_preferred_size(self) -> None:
    """What 'setPreferredSize' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLayoutItem::setPreferredSize(const QSizeF &size)
    one.setPreferredSize(QSizeF(2.5, 4.0))
    self.assertAnswer(one.preferredSize(), QSizeF(2.5, 4.0))
    self.assertAnswer(one.preferredWidth(), 2.5)
    self.assertAnswer(one.preferredHeight(), 4.0)
    other.setPreferredSize(QSizeF(6.25, 1.5))
    self.assertAnswer(other.preferredSize(), QSizeF(6.25, 1.5))
    self.assertAnswer(other.preferredWidth(), 6.25)
    self.assertAnswer(other.preferredHeight(), 1.5)
    #  void QGraphicsLayoutItem::setPreferredSize(qreal w, qreal h)
    one.setPreferredSize(1.5, 0.25)
    self.assertAnswer(one.preferredSize(), QSizeF(1.5, 0.25))
    self.assertAnswer(one.preferredWidth(), 1.5)
    self.assertAnswer(one.preferredHeight(), 0.25)
    other.setPreferredSize(0.25, 3.0)
    self.assertAnswer(other.preferredSize(), QSizeF(0.25, 3.0))
    self.assertAnswer(other.preferredWidth(), 0.25)
    self.assertAnswer(other.preferredHeight(), 3.0)

  def test_set_preferred_width(self) -> None:
    """What 'setPreferredWidth' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLayoutItem::setPreferredWidth(qreal width)
    one.setPreferredWidth(1.5)
    self.assertAnswer(one.preferredSize(), QSizeF(1.5, 50.0))
    self.assertAnswer(one.preferredWidth(), 1.5)
    other.setPreferredWidth(0.25)
    self.assertAnswer(other.preferredSize(), QSizeF(0.25, 50.0))
    self.assertAnswer(other.preferredWidth(), 0.25)

  def test_set_preferred_height(self) -> None:
    """What 'setPreferredHeight' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLayoutItem::setPreferredHeight(qreal height)
    one.setPreferredHeight(1.5)
    self.assertAnswer(one.preferredSize(), QSizeF(50.0, 1.5))
    self.assertAnswer(one.preferredHeight(), 1.5)
    other.setPreferredHeight(0.25)
    self.assertAnswer(other.preferredSize(), QSizeF(50.0, 0.25))
    self.assertAnswer(other.preferredHeight(), 0.25)

  def test_set_maximum_size(self) -> None:
    """What 'setMaximumSize' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLayoutItem::setMaximumSize(const QSizeF &size)
    one.setMaximumSize(QSizeF(2.5, 4.0))
    self.assertAnswer(one.preferredSize(), QSizeF(2.5, 4.0))
    self.assertAnswer(one.preferredWidth(), 2.5)
    self.assertAnswer(one.preferredHeight(), 4.0)
    self.assertAnswer(one.maximumSize(), QSizeF(2.5, 4.0))
    self.assertAnswer(one.maximumWidth(), 2.5)
    self.assertAnswer(one.maximumHeight(), 4.0)
    other.setMaximumSize(QSizeF(6.25, 1.5))
    self.assertAnswer(other.preferredSize(), QSizeF(6.25, 1.5))
    self.assertAnswer(other.preferredWidth(), 6.25)
    self.assertAnswer(other.preferredHeight(), 1.5)
    self.assertAnswer(other.maximumSize(), QSizeF(6.25, 1.5))
    self.assertAnswer(other.maximumWidth(), 6.25)
    self.assertAnswer(other.maximumHeight(), 1.5)
    #  void QGraphicsLayoutItem::setMaximumSize(qreal w, qreal h)
    one.setMaximumSize(1.5, 0.25)
    self.assertAnswer(one.preferredSize(), QSizeF(1.5, 0.25))
    self.assertAnswer(one.preferredWidth(), 1.5)
    self.assertAnswer(one.preferredHeight(), 0.25)
    self.assertAnswer(one.maximumSize(), QSizeF(1.5, 0.25))
    self.assertAnswer(one.maximumWidth(), 1.5)
    self.assertAnswer(one.maximumHeight(), 0.25)
    other.setMaximumSize(0.25, 3.0)
    self.assertAnswer(other.preferredSize(), QSizeF(0.25, 3.0))
    self.assertAnswer(other.preferredWidth(), 0.25)
    self.assertAnswer(other.preferredHeight(), 3.0)
    self.assertAnswer(other.maximumSize(), QSizeF(0.25, 3.0))
    self.assertAnswer(other.maximumWidth(), 0.25)
    self.assertAnswer(other.maximumHeight(), 3.0)

  def test_set_maximum_width(self) -> None:
    """What 'setMaximumWidth' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLayoutItem::setMaximumWidth(qreal width)
    one.setMaximumWidth(1.5)
    self.assertAnswer(one.preferredSize(), QSizeF(1.5, 50.0))
    self.assertAnswer(one.preferredWidth(), 1.5)
    self.assertAnswer(one.maximumSize(), QSizeF(1.5, 16777215.0))
    self.assertAnswer(one.maximumWidth(), 1.5)
    other.setMaximumWidth(0.25)
    self.assertAnswer(other.preferredSize(), QSizeF(0.25, 50.0))
    self.assertAnswer(other.preferredWidth(), 0.25)
    self.assertAnswer(other.maximumSize(), QSizeF(0.25, 16777215.0))
    self.assertAnswer(other.maximumWidth(), 0.25)

  def test_set_maximum_height(self) -> None:
    """What 'setMaximumHeight' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLayoutItem::setMaximumHeight(qreal height)
    one.setMaximumHeight(1.5)
    self.assertAnswer(one.preferredSize(), QSizeF(50.0, 1.5))
    self.assertAnswer(one.preferredHeight(), 1.5)
    self.assertAnswer(one.maximumSize(), QSizeF(16777215.0, 1.5))
    self.assertAnswer(one.maximumHeight(), 1.5)
    other.setMaximumHeight(0.25)
    self.assertAnswer(other.preferredSize(), QSizeF(50.0, 0.25))
    self.assertAnswer(other.preferredHeight(), 0.25)
    self.assertAnswer(other.maximumSize(), QSizeF(16777215.0, 0.25))
    self.assertAnswer(other.maximumHeight(), 0.25)

  def test_set_geometry(self) -> None:
    """What 'setGeometry' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLayoutItem::setGeometry(const QRectF &rect)
    one.setGeometry(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.geometry(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.contentsRect(), QRectF(0.0, 0.0, 40.0, 30.5))
    other.setGeometry(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.geometry(), QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.contentsRect(), QRectF(0.0, 0.0, 25.0, 15.0))

  def test_set_owned_by_layout(self) -> None:
    """What 'setOwnedByLayout' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLayoutItem::setOwnedByLayout(bool ownedByLayout)
    one.setOwnedByLayout(True)
    self.assertAnswer(one.ownedByLayout(), True)
    other.setOwnedByLayout(False)

  def test_get_contents_margins(self) -> None:
    """What 'getContentsMargins' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLayoutItem::getContentsMargins(qreal *left, qreal *top,
    #      qreal *right, qreal *bottom) const
    self.assertAnswer(one.getContentsMargins(), (0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.getContentsMargins(), (0.0, 0.0, 0.0, 0.0))

  def test_update_geometry(self) -> None:
    """What 'updateGeometry' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLayoutItem::updateGeometry()
    one.updateGeometry()
    other.updateGeometry()

class TestQGraphicsLayoutItemOfQt(TestQGraphicsLayoutItem):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
