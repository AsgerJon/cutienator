"""
TestQPageLayout asks each function of QPageLayout what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMargins, QMarginsF, QRect, QRectF
from cutienator.QtGui import QGuiApplication, QPageLayout, QPageSize

from tests.charon_test import CharonTest


class TestQPageLayout(CharonTest):
  """The functions of QPageLayout."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPageLayout()
    self.other = QPageLayout()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QPageLayout::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_mode(self) -> None:
    """What 'mode' answers."""
    one, other = self.one, self.other
    #  Mode QPageLayout::mode() const
    self.assertAnswer(one.mode(), QPageLayout.Mode.StandardMode)
    self.assertAnswer(other.mode(), QPageLayout.Mode.StandardMode)

  def test_page_size(self) -> None:
    """What 'pageSize' answers."""
    one, other = self.one, self.other
    #  QPageSize QPageLayout::pageSize() const
    given = one.pageSize()
    self.assertIs(type(given), QPageSize)
    given = other.pageSize()
    self.assertIs(type(given), QPageSize)

  def test_orientation(self) -> None:
    """What 'orientation' answers."""
    one, other = self.one, self.other
    #  Orientation QPageLayout::orientation() const
    self.assertAnswer(one.orientation(), QPageLayout.Orientation.Landscape)
    self.assertAnswer(other.orientation(), QPageLayout.Orientation.Landscape)

  def test_units(self) -> None:
    """What 'units' answers."""
    one, other = self.one, self.other
    #  Unit QPageLayout::units() const
    self.assertAnswer(one.units(), QPageLayout.Unit.Point)
    self.assertAnswer(other.units(), QPageLayout.Unit.Point)

  def test_margins(self) -> None:
    """What 'margins' answers."""
    one, other = self.one, self.other
    #  QMarginsF QPageLayout::margins() const
    self.assertAnswer(one.margins(), QMarginsF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.margins(), QMarginsF(0.0, 0.0, 0.0, 0.0))
    #  QMarginsF QPageLayout::margins(Unit units) const
    self.assertAnswer(
        one.margins(QPageLayout.Unit.Point), QMarginsF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(
        other.margins(QPageLayout.Unit.Cicero),
        QMarginsF(0.0, 0.0, 0.0, 0.0))

  def test_margins_points(self) -> None:
    """What 'marginsPoints' answers."""
    one, other = self.one, self.other
    #  QMargins QPageLayout::marginsPoints() const
    self.assertAnswer(one.marginsPoints(), QMargins(0, 0, 0, 0))
    self.assertAnswer(other.marginsPoints(), QMargins(0, 0, 0, 0))

  def test_margins_pixels(self) -> None:
    """What 'marginsPixels' answers."""
    one, other = self.one, self.other
    #  QMargins QPageLayout::marginsPixels(int resolution) const
    self.assertAnswer(one.marginsPixels(2), QMargins(0, 0, 0, 0))
    self.assertAnswer(other.marginsPixels(3), QMargins(0, 0, 0, 0))

  def test_minimum_margins(self) -> None:
    """What 'minimumMargins' answers."""
    one, other = self.one, self.other
    #  QMarginsF QPageLayout::minimumMargins() const
    self.assertAnswer(one.minimumMargins(), QMarginsF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.minimumMargins(), QMarginsF(0.0, 0.0, 0.0, 0.0))

  def test_maximum_margins(self) -> None:
    """What 'maximumMargins' answers."""
    one, other = self.one, self.other
    #  QMarginsF QPageLayout::maximumMargins() const
    self.assertAnswer(one.maximumMargins(), QMarginsF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.maximumMargins(), QMarginsF(0.0, 0.0, 0.0, 0.0))

  def test_full_rect(self) -> None:
    """What 'fullRect' answers."""
    one, other = self.one, self.other
    #  QRectF QPageLayout::fullRect() const
    self.assertAnswer(one.fullRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.fullRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    #  QRectF QPageLayout::fullRect(Unit units) const
    self.assertAnswer(
        one.fullRect(QPageLayout.Unit.Point), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(
        other.fullRect(QPageLayout.Unit.Cicero), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_full_rect_points(self) -> None:
    """What 'fullRectPoints' answers."""
    one, other = self.one, self.other
    #  QRect QPageLayout::fullRectPoints() const
    self.assertAnswer(one.fullRectPoints(), QRect(0, 0, 0, 0))
    self.assertAnswer(other.fullRectPoints(), QRect(0, 0, 0, 0))

  def test_full_rect_pixels(self) -> None:
    """What 'fullRectPixels' answers."""
    one, other = self.one, self.other
    #  QRect QPageLayout::fullRectPixels(int resolution) const
    self.assertAnswer(one.fullRectPixels(2), QRect(0, 0, 0, 0))
    self.assertAnswer(other.fullRectPixels(3), QRect(0, 0, 0, 0))

  def test_paint_rect(self) -> None:
    """What 'paintRect' answers."""
    one, other = self.one, self.other
    #  QRectF QPageLayout::paintRect() const
    self.assertAnswer(one.paintRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.paintRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    #  QRectF QPageLayout::paintRect(Unit units) const
    self.assertAnswer(
        one.paintRect(QPageLayout.Unit.Point), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(
        other.paintRect(QPageLayout.Unit.Cicero), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_paint_rect_points(self) -> None:
    """What 'paintRectPoints' answers."""
    one, other = self.one, self.other
    #  QRect QPageLayout::paintRectPoints() const
    self.assertAnswer(one.paintRectPoints(), QRect(0, 0, 0, 0))
    self.assertAnswer(other.paintRectPoints(), QRect(0, 0, 0, 0))

  def test_paint_rect_pixels(self) -> None:
    """What 'paintRectPixels' answers."""
    one, other = self.one, self.other
    #  QRect QPageLayout::paintRectPixels(int resolution) const
    self.assertAnswer(one.paintRectPixels(2), QRect(0, 0, 0, 0))
    self.assertAnswer(other.paintRectPixels(3), QRect(0, 0, 0, 0))

  def test_set_mode(self) -> None:
    """What 'setMode' answers."""
    one, other = self.one, self.other
    #  void QPageLayout::setMode(Mode mode)
    one.setMode(QPageLayout.Mode.FullPageMode)
    self.assertAnswer(one.mode(), QPageLayout.Mode.FullPageMode)
    other.setMode(QPageLayout.Mode.FullPageMode)
    self.assertAnswer(other.mode(), QPageLayout.Mode.FullPageMode)

  def test_set_orientation(self) -> None:
    """What 'setOrientation' answers."""
    one, other = self.one, self.other
    #  void QPageLayout::setOrientation(Orientation orientation)
    one.setOrientation(QPageLayout.Orientation.Landscape)
    other.setOrientation(QPageLayout.Orientation.Landscape)

  def test_set_units(self) -> None:
    """What 'setUnits' answers."""
    one, other = self.one, self.other
    #  void QPageLayout::setUnits(Unit units)
    one.setUnits(QPageLayout.Unit.Point)
    other.setUnits(QPageLayout.Unit.Cicero)
    self.assertAnswer(other.units(), QPageLayout.Unit.Cicero)

  def test_set_margins(self) -> None:
    """What 'setMargins' answers."""
    one, other = self.one, self.other
    #  bool QPageLayout::setMargins(const QMarginsF &margins,
    #      OutOfBoundsPolicy outOfBoundsPolicy)
    self.assertAnswer(
        one.setMargins(
            QMarginsF(1.5, 2.0, 3.25, 4.0),
            QPageLayout.OutOfBoundsPolicy.Clamp),
        True)
    self.assertAnswer(
        other.setMargins(
            QMarginsF(9.0, 7.5, 5.0, 6.25),
            QPageLayout.OutOfBoundsPolicy.Clamp),
        True)
    self.assertAnswer(
        one.setMargins(
            QMarginsF(0.5, 8.0, 2.5, 10.0),
            QPageLayout.OutOfBoundsPolicy.Clamp),
        True)
    self.assertAnswer(
        other.setMargins(
            QMarginsF(1.5, 2.0, 3.25, 4.0),
            QPageLayout.OutOfBoundsPolicy.Clamp),
        True)
    self.assertAnswer(one.setMargins(QMarginsF(1.5, 2.0, 3.25, 4.0)), False)

  def test_set_left_margin(self) -> None:
    """What 'setLeftMargin' answers."""
    one, other = self.one, self.other
    #  bool QPageLayout::setLeftMargin(qreal leftMargin, OutOfBoundsPolicy
    #      outOfBoundsPolicy)
    self.assertAnswer(
        one.setLeftMargin(1.5, QPageLayout.OutOfBoundsPolicy.Clamp), True)
    self.assertAnswer(
        other.setLeftMargin(0.25, QPageLayout.OutOfBoundsPolicy.Clamp), True)
    self.assertAnswer(
        one.setLeftMargin(3.0, QPageLayout.OutOfBoundsPolicy.Clamp), True)
    self.assertAnswer(
        other.setLeftMargin(-2.5, QPageLayout.OutOfBoundsPolicy.Clamp), True)
    self.assertAnswer(one.setLeftMargin(1.5), False)

  def test_set_right_margin(self) -> None:
    """What 'setRightMargin' answers."""
    one, other = self.one, self.other
    #  bool QPageLayout::setRightMargin(qreal rightMargin, OutOfBoundsPolicy
    #      outOfBoundsPolicy)
    self.assertAnswer(
        one.setRightMargin(1.5, QPageLayout.OutOfBoundsPolicy.Clamp), True)
    self.assertAnswer(
        other.setRightMargin(0.25, QPageLayout.OutOfBoundsPolicy.Clamp),
        True)
    self.assertAnswer(
        one.setRightMargin(3.0, QPageLayout.OutOfBoundsPolicy.Clamp), True)
    self.assertAnswer(
        other.setRightMargin(-2.5, QPageLayout.OutOfBoundsPolicy.Clamp),
        True)
    self.assertAnswer(one.setRightMargin(1.5), False)

  def test_set_top_margin(self) -> None:
    """What 'setTopMargin' answers."""
    one, other = self.one, self.other
    #  bool QPageLayout::setTopMargin(qreal topMargin, OutOfBoundsPolicy
    #      outOfBoundsPolicy)
    self.assertAnswer(
        one.setTopMargin(1.5, QPageLayout.OutOfBoundsPolicy.Clamp), True)
    self.assertAnswer(
        other.setTopMargin(0.25, QPageLayout.OutOfBoundsPolicy.Clamp), True)
    self.assertAnswer(
        one.setTopMargin(3.0, QPageLayout.OutOfBoundsPolicy.Clamp), True)
    self.assertAnswer(
        other.setTopMargin(-2.5, QPageLayout.OutOfBoundsPolicy.Clamp), True)
    self.assertAnswer(one.setTopMargin(1.5), False)

  def test_set_bottom_margin(self) -> None:
    """What 'setBottomMargin' answers."""
    one, other = self.one, self.other
    #  bool QPageLayout::setBottomMargin(qreal bottomMargin,
    #      OutOfBoundsPolicy outOfBoundsPolicy)
    self.assertAnswer(
        one.setBottomMargin(1.5, QPageLayout.OutOfBoundsPolicy.Clamp), True)
    self.assertAnswer(
        other.setBottomMargin(0.25, QPageLayout.OutOfBoundsPolicy.Clamp),
        True)
    self.assertAnswer(
        one.setBottomMargin(3.0, QPageLayout.OutOfBoundsPolicy.Clamp), True)
    self.assertAnswer(
        other.setBottomMargin(-2.5, QPageLayout.OutOfBoundsPolicy.Clamp),
        True)
    self.assertAnswer(one.setBottomMargin(1.5), False)

  def test_set_minimum_margins(self) -> None:
    """What 'setMinimumMargins' answers."""
    one, other = self.one, self.other
    #  void QPageLayout::setMinimumMargins(const QMarginsF &minMargins)
    one.setMinimumMargins(QMarginsF(1.5, 2.0, 3.25, 4.0))
    self.assertAnswer(one.margins(), QMarginsF(1.5, 2.0, 3.25, 4.0))
    self.assertAnswer(one.marginsPoints(), QMargins(2, 2, 3, 4))
    self.assertAnswer(one.minimumMargins(), QMarginsF(1.5, 2.0, 3.25, 4.0))
    other.setMinimumMargins(QMarginsF(9.0, 7.5, 5.0, 6.25))
    self.assertAnswer(other.margins(), QMarginsF(9.0, 7.5, 5.0, 6.25))
    self.assertAnswer(other.marginsPoints(), QMargins(9, 8, 5, 6))
    self.assertAnswer(other.minimumMargins(), QMarginsF(9.0, 7.5, 5.0, 6.25))

  def test_made(self) -> None:
    """What a new QPageLayout answers."""
    one, other = self.one, self.other
    #  QPageLayout::QPageLayout()
    made = QPageLayout()
    #  QPageLayout::QPageLayout(const QPageLayout &other)
    made = QPageLayout(other)
    made = QPageLayout(one)
