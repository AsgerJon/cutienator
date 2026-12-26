"""
TestQGraphicsGridLayout asks each function of QGraphicsGridLayout what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRectF, QSizeF, Qt
from cutienator.QtWidgets import QApplication, QGraphicsGridLayout
from cutienator.QtWidgets import QGraphicsWidget

from tests.charon_test import CharonTest


class TestQGraphicsGridLayout(CharonTest):
  """The functions of QGraphicsGridLayout."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsGridLayout()
    self.other = QGraphicsGridLayout()

  def test_horizontal_spacing(self) -> None:
    """What 'horizontalSpacing' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsGridLayout::horizontalSpacing() const
    self.assertAnswer(one.horizontalSpacing(), 6.0)
    self.assertAnswer(other.horizontalSpacing(), 6.0)

  def test_vertical_spacing(self) -> None:
    """What 'verticalSpacing' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsGridLayout::verticalSpacing() const
    self.assertAnswer(one.verticalSpacing(), 6.0)
    self.assertAnswer(other.verticalSpacing(), 6.0)

  def test_row_spacing(self) -> None:
    """What 'rowSpacing' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsGridLayout::rowSpacing(int row) const
    self.assertAnswer(one.rowSpacing(2), 0.0)
    self.assertAnswer(other.rowSpacing(3), 0.0)

  def test_column_spacing(self) -> None:
    """What 'columnSpacing' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsGridLayout::columnSpacing(int column) const
    self.assertAnswer(one.columnSpacing(2), 0.0)
    self.assertAnswer(other.columnSpacing(3), 0.0)

  def test_row_stretch_factor(self) -> None:
    """What 'rowStretchFactor' answers."""
    one, other = self.one, self.other
    #  int QGraphicsGridLayout::rowStretchFactor(int row) const
    self.assertAnswer(one.rowStretchFactor(2), 0)
    self.assertAnswer(other.rowStretchFactor(3), 0)

  def test_column_stretch_factor(self) -> None:
    """What 'columnStretchFactor' answers."""
    one, other = self.one, self.other
    #  int QGraphicsGridLayout::columnStretchFactor(int column) const
    self.assertAnswer(one.columnStretchFactor(2), 0)
    self.assertAnswer(other.columnStretchFactor(3), 0)

  def test_row_minimum_height(self) -> None:
    """What 'rowMinimumHeight' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsGridLayout::rowMinimumHeight(int row) const
    self.assertAnswer(one.rowMinimumHeight(2), 0.0)
    self.assertAnswer(other.rowMinimumHeight(3), 0.0)

  def test_row_preferred_height(self) -> None:
    """What 'rowPreferredHeight' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsGridLayout::rowPreferredHeight(int row) const
    self.assertAnswer(one.rowPreferredHeight(2), 0.0)
    self.assertAnswer(other.rowPreferredHeight(3), 0.0)

  def test_row_maximum_height(self) -> None:
    """What 'rowMaximumHeight' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsGridLayout::rowMaximumHeight(int row) const
    self.assertAnswer(one.rowMaximumHeight(2), 3.4028234663852886e+38)
    self.assertAnswer(other.rowMaximumHeight(3), 3.4028234663852886e+38)

  def test_column_minimum_width(self) -> None:
    """What 'columnMinimumWidth' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsGridLayout::columnMinimumWidth(int column) const
    self.assertAnswer(one.columnMinimumWidth(2), 0.0)
    self.assertAnswer(other.columnMinimumWidth(3), 0.0)

  def test_column_preferred_width(self) -> None:
    """What 'columnPreferredWidth' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsGridLayout::columnPreferredWidth(int column) const
    self.assertAnswer(one.columnPreferredWidth(2), 0.0)
    self.assertAnswer(other.columnPreferredWidth(3), 0.0)

  def test_column_maximum_width(self) -> None:
    """What 'columnMaximumWidth' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsGridLayout::columnMaximumWidth(int column) const
    self.assertAnswer(one.columnMaximumWidth(2), 3.4028234663852886e+38)
    self.assertAnswer(other.columnMaximumWidth(3), 3.4028234663852886e+38)

  def test_row_alignment(self) -> None:
    """What 'rowAlignment' answers."""
    one, other = self.one, self.other
    #  Qt::Alignment QGraphicsGridLayout::rowAlignment(int row) const
    self.assertAnswer(one.rowAlignment(2), Qt.Alignment(0))
    self.assertAnswer(other.rowAlignment(3), Qt.Alignment(0))

  def test_column_alignment(self) -> None:
    """What 'columnAlignment' answers."""
    one, other = self.one, self.other
    #  Qt::Alignment QGraphicsGridLayout::columnAlignment(int column) const
    self.assertAnswer(one.columnAlignment(2), Qt.Alignment(0))
    self.assertAnswer(other.columnAlignment(3), Qt.Alignment(0))

  def test_alignment(self) -> None:
    """What 'alignment' answers."""
    one, other = self.one, self.other
    #  Qt::Alignment QGraphicsGridLayout::alignment(QGraphicsLayoutItem
    #      *item) const
    item = QGraphicsWidget()
    self.assertAnswer(one.alignment(item), Qt.Alignment(0))
    item2 = QGraphicsWidget()
    self.assertAnswer(other.alignment(item2), Qt.Alignment(0))

  def test_row_count(self) -> None:
    """What 'rowCount' answers."""
    one, other = self.one, self.other
    #  int QGraphicsGridLayout::rowCount() const
    self.assertAnswer(one.rowCount(), 0)
    self.assertAnswer(other.rowCount(), 0)

  def test_column_count(self) -> None:
    """What 'columnCount' answers."""
    one, other = self.one, self.other
    #  int QGraphicsGridLayout::columnCount() const
    self.assertAnswer(one.columnCount(), 0)
    self.assertAnswer(other.columnCount(), 0)

  def test_item_at(self) -> None:
    """What 'itemAt' answers."""
    one, other = self.one, self.other
    #  QGraphicsLayoutItem *QGraphicsGridLayout::itemAt(int row, int column)
    #      const
    self.assertIsNone(one.itemAt(2, 3))
    self.assertIsNone(other.itemAt(3, 5))
    #  QGraphicsLayoutItem *QGraphicsGridLayout::itemAt(int index) const
    self.assertIsNone(one.itemAt(2))
    self.assertIsNone(other.itemAt(3))

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QGraphicsGridLayout::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSizeF QGraphicsGridLayout::sizeHint(Qt::SizeHint which, const QSizeF
    #      &constraint) const
    self.assertAnswer(
        one.sizeHint(Qt.SizeHint.PreferredSize, QSizeF(2.5, 4.0)),
        QSizeF(0.0, 0.0))
    self.assertAnswer(
        other.sizeHint(Qt.SizeHint.MinimumDescent, QSizeF(6.25, 1.5)),
        QSizeF(-1.0, -1.0))
    self.assertAnswer(
        one.sizeHint(Qt.SizeHint.PreferredSize), QSizeF(0.0, 0.0))

  def test_set_horizontal_spacing(self) -> None:
    """What 'setHorizontalSpacing' answers."""
    one, other = self.one, self.other
    #  void QGraphicsGridLayout::setHorizontalSpacing(qreal spacing)
    one.setHorizontalSpacing(1.5)
    self.assertAnswer(one.horizontalSpacing(), 1.5)
    other.setHorizontalSpacing(0.25)
    self.assertAnswer(other.horizontalSpacing(), 0.25)

  def test_set_vertical_spacing(self) -> None:
    """What 'setVerticalSpacing' answers."""
    one, other = self.one, self.other
    #  void QGraphicsGridLayout::setVerticalSpacing(qreal spacing)
    one.setVerticalSpacing(1.5)
    self.assertAnswer(one.verticalSpacing(), 1.5)
    other.setVerticalSpacing(0.25)
    self.assertAnswer(other.verticalSpacing(), 0.25)

  def test_set_spacing(self) -> None:
    """What 'setSpacing' answers."""
    one, other = self.one, self.other
    #  void QGraphicsGridLayout::setSpacing(qreal spacing)
    one.setSpacing(1.5)
    self.assertAnswer(one.horizontalSpacing(), 1.5)
    self.assertAnswer(one.verticalSpacing(), 1.5)
    other.setSpacing(0.25)
    self.assertAnswer(other.horizontalSpacing(), 0.25)
    self.assertAnswer(other.verticalSpacing(), 0.25)

  def test_set_row_spacing(self) -> None:
    """What 'setRowSpacing' answers."""
    one, other = self.one, self.other
    #  void QGraphicsGridLayout::setRowSpacing(int row, qreal spacing)
    one.setRowSpacing(2, 1.5)
    other.setRowSpacing(3, 0.25)

  def test_set_column_spacing(self) -> None:
    """What 'setColumnSpacing' answers."""
    one, other = self.one, self.other
    #  void QGraphicsGridLayout::setColumnSpacing(int column, qreal spacing)
    one.setColumnSpacing(2, 1.5)
    other.setColumnSpacing(3, 0.25)

  def test_set_row_stretch_factor(self) -> None:
    """What 'setRowStretchFactor' answers."""
    one, other = self.one, self.other
    #  void QGraphicsGridLayout::setRowStretchFactor(int row, int stretch)
    one.setRowStretchFactor(2, 3)
    other.setRowStretchFactor(3, 5)

  def test_set_column_stretch_factor(self) -> None:
    """What 'setColumnStretchFactor' answers."""
    one, other = self.one, self.other
    #  void QGraphicsGridLayout::setColumnStretchFactor(int column, int
    #      stretch)
    one.setColumnStretchFactor(2, 3)
    other.setColumnStretchFactor(3, 5)

  def test_set_row_minimum_height(self) -> None:
    """What 'setRowMinimumHeight' answers."""
    one, other = self.one, self.other
    #  void QGraphicsGridLayout::setRowMinimumHeight(int row, qreal height)
    one.setRowMinimumHeight(2, 1.5)
    self.assertAnswer(one.minimumSize(), QSizeF(0.0, 1.5))
    self.assertAnswer(one.minimumHeight(), 1.5)
    self.assertAnswer(one.preferredSize(), QSizeF(0.0, 1.5))
    self.assertAnswer(one.preferredHeight(), 1.5)
    other.setRowMinimumHeight(3, 0.25)
    self.assertAnswer(other.minimumSize(), QSizeF(0.0, 0.25))
    self.assertAnswer(other.minimumHeight(), 0.25)
    self.assertAnswer(other.preferredSize(), QSizeF(0.0, 0.25))
    self.assertAnswer(other.preferredHeight(), 0.25)

  def test_set_row_preferred_height(self) -> None:
    """What 'setRowPreferredHeight' answers."""
    one, other = self.one, self.other
    #  void QGraphicsGridLayout::setRowPreferredHeight(int row, qreal height)
    one.setRowPreferredHeight(2, 1.5)
    self.assertAnswer(one.preferredSize(), QSizeF(0.0, 1.5))
    self.assertAnswer(one.preferredHeight(), 1.5)
    other.setRowPreferredHeight(3, 0.25)
    self.assertAnswer(other.preferredSize(), QSizeF(0.0, 0.25))
    self.assertAnswer(other.preferredHeight(), 0.25)

  def test_set_row_maximum_height(self) -> None:
    """What 'setRowMaximumHeight' answers."""
    one, other = self.one, self.other
    #  void QGraphicsGridLayout::setRowMaximumHeight(int row, qreal height)
    one.setRowMaximumHeight(2, 1.5)
    self.assertAnswer(one.maximumSize(), QSizeF(16777215.0, 1.5))
    self.assertAnswer(one.maximumHeight(), 1.5)
    other.setRowMaximumHeight(3, 0.25)
    self.assertAnswer(other.maximumSize(), QSizeF(16777215.0, 0.25))
    self.assertAnswer(other.maximumHeight(), 0.25)

  def test_set_row_fixed_height(self) -> None:
    """What 'setRowFixedHeight' answers."""
    one, other = self.one, self.other
    #  void QGraphicsGridLayout::setRowFixedHeight(int row, qreal height)
    one.setRowFixedHeight(2, 1.5)
    self.assertAnswer(one.minimumSize(), QSizeF(0.0, 1.5))
    self.assertAnswer(one.minimumHeight(), 1.5)
    self.assertAnswer(one.preferredSize(), QSizeF(0.0, 1.5))
    self.assertAnswer(one.preferredHeight(), 1.5)
    self.assertAnswer(one.maximumSize(), QSizeF(16777215.0, 1.5))
    self.assertAnswer(one.maximumHeight(), 1.5)
    other.setRowFixedHeight(3, 0.25)
    self.assertAnswer(other.minimumSize(), QSizeF(0.0, 0.25))
    self.assertAnswer(other.minimumHeight(), 0.25)
    self.assertAnswer(other.preferredSize(), QSizeF(0.0, 0.25))
    self.assertAnswer(other.preferredHeight(), 0.25)
    self.assertAnswer(other.maximumSize(), QSizeF(16777215.0, 0.25))
    self.assertAnswer(other.maximumHeight(), 0.25)

  def test_set_column_minimum_width(self) -> None:
    """What 'setColumnMinimumWidth' answers."""
    one, other = self.one, self.other
    #  void QGraphicsGridLayout::setColumnMinimumWidth(int column, qreal
    #      width)
    one.setColumnMinimumWidth(2, 1.5)
    self.assertAnswer(one.minimumSize(), QSizeF(1.5, 0.0))
    self.assertAnswer(one.minimumWidth(), 1.5)
    self.assertAnswer(one.preferredSize(), QSizeF(1.5, 0.0))
    self.assertAnswer(one.preferredWidth(), 1.5)
    other.setColumnMinimumWidth(3, 0.25)
    self.assertAnswer(other.minimumSize(), QSizeF(0.25, 0.0))
    self.assertAnswer(other.minimumWidth(), 0.25)
    self.assertAnswer(other.preferredSize(), QSizeF(0.25, 0.0))
    self.assertAnswer(other.preferredWidth(), 0.25)

  def test_set_column_preferred_width(self) -> None:
    """What 'setColumnPreferredWidth' answers."""
    one, other = self.one, self.other
    #  void QGraphicsGridLayout::setColumnPreferredWidth(int column, qreal
    #      width)
    one.setColumnPreferredWidth(2, 1.5)
    self.assertAnswer(one.preferredSize(), QSizeF(1.5, 0.0))
    self.assertAnswer(one.preferredWidth(), 1.5)
    other.setColumnPreferredWidth(3, 0.25)
    self.assertAnswer(other.preferredSize(), QSizeF(0.25, 0.0))
    self.assertAnswer(other.preferredWidth(), 0.25)

  def test_set_column_maximum_width(self) -> None:
    """What 'setColumnMaximumWidth' answers."""
    one, other = self.one, self.other
    #  void QGraphicsGridLayout::setColumnMaximumWidth(int column, qreal
    #      width)
    one.setColumnMaximumWidth(2, 1.5)
    self.assertAnswer(one.maximumSize(), QSizeF(1.5, 16777215.0))
    self.assertAnswer(one.maximumWidth(), 1.5)
    other.setColumnMaximumWidth(3, 0.25)
    self.assertAnswer(other.maximumSize(), QSizeF(0.25, 16777215.0))
    self.assertAnswer(other.maximumWidth(), 0.25)

  def test_set_column_fixed_width(self) -> None:
    """What 'setColumnFixedWidth' answers."""
    one, other = self.one, self.other
    #  void QGraphicsGridLayout::setColumnFixedWidth(int column, qreal width)
    one.setColumnFixedWidth(2, 1.5)
    self.assertAnswer(one.minimumSize(), QSizeF(1.5, 0.0))
    self.assertAnswer(one.minimumWidth(), 1.5)
    self.assertAnswer(one.preferredSize(), QSizeF(1.5, 0.0))
    self.assertAnswer(one.preferredWidth(), 1.5)
    self.assertAnswer(one.maximumSize(), QSizeF(1.5, 16777215.0))
    self.assertAnswer(one.maximumWidth(), 1.5)
    other.setColumnFixedWidth(3, 0.25)
    self.assertAnswer(other.minimumSize(), QSizeF(0.25, 0.0))
    self.assertAnswer(other.minimumWidth(), 0.25)
    self.assertAnswer(other.preferredSize(), QSizeF(0.25, 0.0))
    self.assertAnswer(other.preferredWidth(), 0.25)
    self.assertAnswer(other.maximumSize(), QSizeF(0.25, 16777215.0))
    self.assertAnswer(other.maximumWidth(), 0.25)

  def test_set_row_alignment(self) -> None:
    """What 'setRowAlignment' answers."""
    one, other = self.one, self.other
    #  void QGraphicsGridLayout::setRowAlignment(int row, Qt::Alignment
    #      alignment)
    one.setRowAlignment(2, Qt.Alignment.AlignLeft)
    self.assertAnswer(one.maximumSize(), QSizeF(16777215.0, 0.0))
    self.assertAnswer(one.maximumHeight(), 0.0)
    other.setRowAlignment(3, Qt.Alignment.AlignCenter)
    self.assertAnswer(other.maximumSize(), QSizeF(16777215.0, 0.0))
    self.assertAnswer(other.maximumHeight(), 0.0)

  def test_set_column_alignment(self) -> None:
    """What 'setColumnAlignment' answers."""
    one, other = self.one, self.other
    #  void QGraphicsGridLayout::setColumnAlignment(int column, Qt::Alignment
    #      alignment)
    one.setColumnAlignment(2, Qt.Alignment.AlignLeft)
    self.assertAnswer(one.maximumSize(), QSizeF(0.0, 16777215.0))
    self.assertAnswer(one.maximumWidth(), 0.0)
    other.setColumnAlignment(3, Qt.Alignment.AlignCenter)
    self.assertAnswer(other.maximumSize(), QSizeF(0.0, 16777215.0))
    self.assertAnswer(other.maximumWidth(), 0.0)

  def test_set_alignment(self) -> None:
    """What 'setAlignment' answers."""
    one, other = self.one, self.other
    #  void QGraphicsGridLayout::setAlignment(QGraphicsLayoutItem *item,
    #      Qt::Alignment alignment)
    item = QGraphicsWidget()
    one.setAlignment(item, Qt.Alignment.AlignLeft)
    item2 = QGraphicsWidget()
    other.setAlignment(item2, Qt.Alignment.AlignCenter)

  def test_set_geometry(self) -> None:
    """What 'setGeometry' answers."""
    one, other = self.one, self.other
    #  void QGraphicsGridLayout::setGeometry(const QRectF &rect)
    one.setGeometry(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.geometry(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.contentsRect(), QRectF(0.0, 0.0, 40.0, 30.5))
    other.setGeometry(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.geometry(), QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.contentsRect(), QRectF(0.0, 0.0, 25.0, 15.0))

  def test_made(self) -> None:
    """What a new QGraphicsGridLayout answers."""
    #  QGraphicsGridLayout::QGraphicsGridLayout(QGraphicsLayoutItem *parent)
    parent = QGraphicsWidget()
    made = QGraphicsGridLayout(parent)
    self.assertAnswer(made.minimumSize(), QSizeF(18.0, 18.0))
    self.assertAnswer(made.minimumWidth(), 18.0)
    self.assertAnswer(made.minimumHeight(), 18.0)
    self.assertAnswer(made.preferredSize(), QSizeF(18.0, 18.0))
    self.assertAnswer(made.preferredWidth(), 18.0)
    self.assertAnswer(made.preferredHeight(), 18.0)
    self.assertAnswer(made.contentsRect(), QRectF(9.0, 9.0, -18.0, -18.0))
    parent2 = QGraphicsWidget()
    made = QGraphicsGridLayout(parent2)
    self.assertAnswer(made.minimumSize(), QSizeF(18.0, 18.0))
    self.assertAnswer(made.minimumWidth(), 18.0)
    self.assertAnswer(made.minimumHeight(), 18.0)
    self.assertAnswer(made.preferredSize(), QSizeF(18.0, 18.0))
    self.assertAnswer(made.preferredWidth(), 18.0)
    self.assertAnswer(made.preferredHeight(), 18.0)
    self.assertAnswer(made.contentsRect(), QRectF(9.0, 9.0, -18.0, -18.0))
    made = QGraphicsGridLayout()

  def test_add_item(self) -> None:
    """What 'addItem' answers."""
    one, other = self.one, self.other
    #  void QGraphicsGridLayout::addItem(QGraphicsLayoutItem *item, int row,
    #      int column, int rowSpan, int columnSpan, Qt::Alignment alignment)
    item = QGraphicsWidget()
    one.addItem(item, 2, 3, 5, 7, Qt.Alignment.AlignLeft)
    self.assertAnswer(one.rowCount(), 7)
    self.assertAnswer(one.columnCount(), 10)
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.preferredSize(), QSizeF(50.0, 50.0))
    self.assertAnswer(one.preferredWidth(), 50.0)
    self.assertAnswer(one.preferredHeight(), 50.0)
    item2 = QGraphicsWidget()
    other.addItem(item2, 3, 5, 7, 2, Qt.Alignment.AlignCenter)
    self.assertAnswer(other.rowCount(), 10)
    self.assertAnswer(other.columnCount(), 7)
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.preferredSize(), QSizeF(50.0, 50.0))
    self.assertAnswer(other.preferredWidth(), 50.0)
    self.assertAnswer(other.preferredHeight(), 50.0)
    item3 = QGraphicsWidget()
    one.addItem(item3, 2, 3, 5, 7)
    self.assertAnswer(one.count(), 2)
    #  void QGraphicsGridLayout::addItem(QGraphicsLayoutItem *item, int row,
    #      int column, Qt::Alignment alignment)
    item4 = QGraphicsWidget()
    one.addItem(item4, 2, 3, Qt.Alignment.AlignLeft)
    self.assertAnswer(one.count(), 3)
    self.assertAnswer(one.minimumSize(), QSizeF(6.0, 6.0))
    self.assertAnswer(one.minimumWidth(), 6.0)
    self.assertAnswer(one.minimumHeight(), 6.0)
    self.assertAnswer(one.preferredSize(), QSizeF(56.0, 56.0))
    self.assertAnswer(one.preferredWidth(), 56.0)
    self.assertAnswer(one.preferredHeight(), 56.0)
    item5 = QGraphicsWidget()
    other.addItem(item5, 3, 5, Qt.Alignment.AlignCenter)
    self.assertAnswer(other.count(), 2)
    self.assertAnswer(other.minimumSize(), QSizeF(6.0, 6.0))
    self.assertAnswer(other.minimumWidth(), 6.0)
    self.assertAnswer(other.minimumHeight(), 6.0)
    self.assertAnswer(other.preferredSize(), QSizeF(56.0, 56.0))
    self.assertAnswer(other.preferredWidth(), 56.0)
    self.assertAnswer(other.preferredHeight(), 56.0)
    item6 = QGraphicsWidget()
    one.addItem(item6, 2, 3)
    self.assertAnswer(one.count(), 4)

  def test_remove_at(self) -> None:
    """What 'removeAt' answers."""
    one, other = self.one, self.other
    #  void QGraphicsGridLayout::removeAt(int index)
    one.removeAt(2)
    other.removeAt(3)

  def test_remove_item(self) -> None:
    """What 'removeItem' answers."""
    one, other = self.one, self.other
    #  void QGraphicsGridLayout::removeItem(QGraphicsLayoutItem *item)
    item = QGraphicsWidget()
    one.removeItem(item)
    item2 = QGraphicsWidget()
    other.removeItem(item2)

  def test_invalidate(self) -> None:
    """What 'invalidate' answers."""
    one, other = self.one, self.other
    #  void QGraphicsGridLayout::invalidate()
    one.invalidate()
    other.invalidate()

class TestQGraphicsGridLayoutOfQt(TestQGraphicsGridLayout):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
