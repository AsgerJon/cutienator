"""
TestQGraphicsLinearLayout asks each function of QGraphicsLinearLayout what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRectF, QSizeF, Qt
from cutienator.QtWidgets import QApplication, QGraphicsLinearLayout
from cutienator.QtWidgets import QGraphicsWidget

from tests.charon_test import CharonTest


class TestQGraphicsLinearLayout(CharonTest):
  """The functions of QGraphicsLinearLayout."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsLinearLayout()
    self.other = QGraphicsLinearLayout()

  def test_orientation(self) -> None:
    """What 'orientation' answers."""
    one, other = self.one, self.other
    #  Qt::Orientation QGraphicsLinearLayout::orientation() const
    self.assertAnswer(one.orientation(), Qt.Orientation.Horizontal)
    self.assertAnswer(other.orientation(), Qt.Orientation.Horizontal)

  def test_spacing(self) -> None:
    """What 'spacing' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsLinearLayout::spacing() const
    self.assertAnswer(one.spacing(), 6.0)
    self.assertAnswer(other.spacing(), 6.0)

  def test_item_spacing(self) -> None:
    """What 'itemSpacing' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsLinearLayout::itemSpacing(int index) const
    self.assertAnswer(one.itemSpacing(2), 0.0)
    self.assertAnswer(other.itemSpacing(3), 0.0)

  def test_stretch_factor(self) -> None:
    """What 'stretchFactor' answers."""
    one, other = self.one, self.other
    #  int QGraphicsLinearLayout::stretchFactor(QGraphicsLayoutItem *item)
    #      const
    item = QGraphicsWidget()
    self.assertAnswer(one.stretchFactor(item), 0)
    item2 = QGraphicsWidget()
    self.assertAnswer(other.stretchFactor(item2), 0)

  def test_alignment(self) -> None:
    """What 'alignment' answers."""
    one, other = self.one, self.other
    #  Qt::Alignment QGraphicsLinearLayout::alignment(QGraphicsLayoutItem
    #      *item) const
    item = QGraphicsWidget()
    self.assertAnswer(one.alignment(item), Qt.Alignment(0))
    item2 = QGraphicsWidget()
    self.assertAnswer(other.alignment(item2), Qt.Alignment(0))

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QGraphicsLinearLayout::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_item_at(self) -> None:
    """What 'itemAt' answers."""
    one, other = self.one, self.other
    #  QGraphicsLayoutItem *QGraphicsLinearLayout::itemAt(int index) const
    self.assertIsNone(one.itemAt(2))
    self.assertIsNone(other.itemAt(3))

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSizeF QGraphicsLinearLayout::sizeHint(Qt::SizeHint which, const
    #      QSizeF &constraint) const
    self.assertAnswer(
        one.sizeHint(Qt.SizeHint.PreferredSize, QSizeF(2.5, 4.0)),
        QSizeF(0.0, 0.0))
    self.assertAnswer(
        other.sizeHint(Qt.SizeHint.MinimumDescent, QSizeF(6.25, 1.5)),
        QSizeF(-1.0, -1.0))
    self.assertAnswer(
        one.sizeHint(Qt.SizeHint.PreferredSize), QSizeF(0.0, 0.0))

  def test_set_orientation(self) -> None:
    """What 'setOrientation' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLinearLayout::setOrientation(Qt::Orientation
    #      orientation)
    one.setOrientation(Qt.Orientation.Horizontal)
    other.setOrientation(Qt.Orientation.Vertical)
    self.assertAnswer(other.orientation(), Qt.Orientation.Vertical)

  def test_set_spacing(self) -> None:
    """What 'setSpacing' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLinearLayout::setSpacing(qreal spacing)
    one.setSpacing(1.5)
    self.assertAnswer(one.spacing(), 1.5)
    other.setSpacing(0.25)
    self.assertAnswer(other.spacing(), 0.25)

  def test_set_item_spacing(self) -> None:
    """What 'setItemSpacing' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLinearLayout::setItemSpacing(int index, qreal spacing)
    one.setItemSpacing(2, 1.5)
    other.setItemSpacing(3, 0.25)

  def test_set_stretch_factor(self) -> None:
    """What 'setStretchFactor' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLinearLayout::setStretchFactor(QGraphicsLayoutItem
    #      *item, int stretch)
    item = QGraphicsWidget()
    one.setStretchFactor(item, 2)
    item2 = QGraphicsWidget()
    other.setStretchFactor(item2, 3)

  def test_set_alignment(self) -> None:
    """What 'setAlignment' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLinearLayout::setAlignment(QGraphicsLayoutItem *item,
    #      Qt::Alignment alignment)
    item = QGraphicsWidget()
    one.setAlignment(item, Qt.Alignment.AlignLeft)
    item2 = QGraphicsWidget()
    other.setAlignment(item2, Qt.Alignment.AlignCenter)

  def test_set_geometry(self) -> None:
    """What 'setGeometry' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLinearLayout::setGeometry(const QRectF &rect)
    one.setGeometry(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.geometry(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.contentsRect(), QRectF(0.0, 0.0, 40.0, 30.5))
    other.setGeometry(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.geometry(), QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.contentsRect(), QRectF(0.0, 0.0, 25.0, 15.0))

  def test_made(self) -> None:
    """What a new QGraphicsLinearLayout answers."""
    #  QGraphicsLinearLayout::QGraphicsLinearLayout(QGraphicsLayoutItem
    #      *parent)
    parent = QGraphicsWidget()
    made = QGraphicsLinearLayout(parent)
    self.assertAnswer(made.minimumSize(), QSizeF(18.0, 18.0))
    self.assertAnswer(made.minimumWidth(), 18.0)
    self.assertAnswer(made.minimumHeight(), 18.0)
    self.assertAnswer(made.preferredSize(), QSizeF(18.0, 18.0))
    self.assertAnswer(made.preferredWidth(), 18.0)
    self.assertAnswer(made.preferredHeight(), 18.0)
    self.assertAnswer(made.contentsRect(), QRectF(9.0, 9.0, -18.0, -18.0))
    parent2 = QGraphicsWidget()
    made = QGraphicsLinearLayout(parent2)
    self.assertAnswer(made.minimumSize(), QSizeF(18.0, 18.0))
    self.assertAnswer(made.minimumWidth(), 18.0)
    self.assertAnswer(made.minimumHeight(), 18.0)
    self.assertAnswer(made.preferredSize(), QSizeF(18.0, 18.0))
    self.assertAnswer(made.preferredWidth(), 18.0)
    self.assertAnswer(made.preferredHeight(), 18.0)
    self.assertAnswer(made.contentsRect(), QRectF(9.0, 9.0, -18.0, -18.0))
    made = QGraphicsLinearLayout()
    #  QGraphicsLinearLayout::QGraphicsLinearLayout(Qt::Orientation
    #      orientation, QGraphicsLayoutItem *parent)
    parent3 = QGraphicsWidget()
    made = QGraphicsLinearLayout(Qt.Orientation.Horizontal, parent3)
    self.assertAnswer(made.minimumSize(), QSizeF(18.0, 18.0))
    self.assertAnswer(made.minimumWidth(), 18.0)
    self.assertAnswer(made.minimumHeight(), 18.0)
    self.assertAnswer(made.preferredSize(), QSizeF(18.0, 18.0))
    self.assertAnswer(made.preferredWidth(), 18.0)
    self.assertAnswer(made.preferredHeight(), 18.0)
    self.assertAnswer(made.contentsRect(), QRectF(9.0, 9.0, -18.0, -18.0))
    parent4 = QGraphicsWidget()
    made = QGraphicsLinearLayout(Qt.Orientation.Vertical, parent4)
    self.assertAnswer(made.orientation(), Qt.Orientation.Vertical)
    self.assertAnswer(made.minimumSize(), QSizeF(18.0, 18.0))
    self.assertAnswer(made.minimumWidth(), 18.0)
    self.assertAnswer(made.minimumHeight(), 18.0)
    self.assertAnswer(made.preferredSize(), QSizeF(18.0, 18.0))
    self.assertAnswer(made.preferredWidth(), 18.0)
    self.assertAnswer(made.preferredHeight(), 18.0)
    self.assertAnswer(made.contentsRect(), QRectF(9.0, 9.0, -18.0, -18.0))
    made = QGraphicsLinearLayout(Qt.Orientation.Horizontal)

  def test_add_item(self) -> None:
    """What 'addItem' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLinearLayout::addItem(QGraphicsLayoutItem *item)
    item = QGraphicsWidget()
    one.addItem(item)
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.preferredSize(), QSizeF(50.0, 50.0))
    self.assertAnswer(one.preferredWidth(), 50.0)
    self.assertAnswer(one.preferredHeight(), 50.0)
    item2 = QGraphicsWidget()
    other.addItem(item2)
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.preferredSize(), QSizeF(50.0, 50.0))
    self.assertAnswer(other.preferredWidth(), 50.0)
    self.assertAnswer(other.preferredHeight(), 50.0)

  def test_add_stretch(self) -> None:
    """What 'addStretch' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLinearLayout::addStretch(int stretch)
    one.addStretch(2)
    other.addStretch(3)
    one.addStretch()
    self.assertAnswer(one.minimumSize(), QSizeF(6.0, 0.0))
    self.assertAnswer(one.minimumWidth(), 6.0)
    self.assertAnswer(one.preferredSize(), QSizeF(6.0, 0.0))
    self.assertAnswer(one.preferredWidth(), 6.0)

  def test_insert_item(self) -> None:
    """What 'insertItem' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLinearLayout::insertItem(int index, QGraphicsLayoutItem
    #      *item)
    item = QGraphicsWidget()
    one.insertItem(2, item)
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.preferredSize(), QSizeF(50.0, 50.0))
    self.assertAnswer(one.preferredWidth(), 50.0)
    self.assertAnswer(one.preferredHeight(), 50.0)
    item2 = QGraphicsWidget()
    other.insertItem(3, item2)
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.preferredSize(), QSizeF(50.0, 50.0))
    self.assertAnswer(other.preferredWidth(), 50.0)
    self.assertAnswer(other.preferredHeight(), 50.0)

  def test_insert_stretch(self) -> None:
    """What 'insertStretch' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLinearLayout::insertStretch(int index, int stretch)
    one.insertStretch(2, 3)
    other.insertStretch(3, 5)
    one.insertStretch(2)
    self.assertAnswer(one.minimumSize(), QSizeF(6.0, 0.0))
    self.assertAnswer(one.minimumWidth(), 6.0)
    self.assertAnswer(one.preferredSize(), QSizeF(6.0, 0.0))
    self.assertAnswer(one.preferredWidth(), 6.0)

  def test_remove_item(self) -> None:
    """What 'removeItem' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLinearLayout::removeItem(QGraphicsLayoutItem *item)
    item = QGraphicsWidget()
    one.removeItem(item)
    item2 = QGraphicsWidget()
    other.removeItem(item2)

  def test_remove_at(self) -> None:
    """What 'removeAt' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLinearLayout::removeAt(int index)
    one.removeAt(2)
    other.removeAt(3)

  def test_invalidate(self) -> None:
    """What 'invalidate' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLinearLayout::invalidate()
    one.invalidate()
    other.invalidate()

  def test_dump(self) -> None:
    """What 'dump' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLinearLayout::dump(int indent) const
    one.dump(2)
    other.dump(3)
    one.dump()

class TestQGraphicsLinearLayoutOfQt(TestQGraphicsLinearLayout):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
