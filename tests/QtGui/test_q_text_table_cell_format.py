"""
TestQTextTableCellFormat asks each function of QTextTableCellFormat what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QMap, QVariant, Qt
from cutienator.QtGui import QBrush, QColor, QGuiApplication, QTextFormat
from cutienator.QtGui import QTextFrameFormat, QTextTableCellFormat

from tests.charon_test import CharonTest


class TestQTextTableCellFormat(CharonTest):
  """The functions of QTextTableCellFormat."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextTableCellFormat(QTextFormat(2))
    self.other = QTextTableCellFormat()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QTextTableCellFormat::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), True)

  def test_top_padding(self) -> None:
    """What 'topPadding' answers."""
    one, other = self.one, self.other
    #  qreal QTextTableCellFormat::topPadding() const
    self.assertAnswer(one.topPadding(), 0.0)
    self.assertAnswer(other.topPadding(), 0.0)

  def test_bottom_padding(self) -> None:
    """What 'bottomPadding' answers."""
    one, other = self.one, self.other
    #  qreal QTextTableCellFormat::bottomPadding() const
    self.assertAnswer(one.bottomPadding(), 0.0)
    self.assertAnswer(other.bottomPadding(), 0.0)

  def test_left_padding(self) -> None:
    """What 'leftPadding' answers."""
    one, other = self.one, self.other
    #  qreal QTextTableCellFormat::leftPadding() const
    self.assertAnswer(one.leftPadding(), 0.0)
    self.assertAnswer(other.leftPadding(), 0.0)

  def test_right_padding(self) -> None:
    """What 'rightPadding' answers."""
    one, other = self.one, self.other
    #  qreal QTextTableCellFormat::rightPadding() const
    self.assertAnswer(one.rightPadding(), 0.0)
    self.assertAnswer(other.rightPadding(), 0.0)

  def test_top_border(self) -> None:
    """What 'topBorder' answers."""
    one, other = self.one, self.other
    #  qreal QTextTableCellFormat::topBorder() const
    self.assertAnswer(one.topBorder(), 0.0)
    self.assertAnswer(other.topBorder(), 0.0)

  def test_bottom_border(self) -> None:
    """What 'bottomBorder' answers."""
    one, other = self.one, self.other
    #  qreal QTextTableCellFormat::bottomBorder() const
    self.assertAnswer(one.bottomBorder(), 0.0)
    self.assertAnswer(other.bottomBorder(), 0.0)

  def test_left_border(self) -> None:
    """What 'leftBorder' answers."""
    one, other = self.one, self.other
    #  qreal QTextTableCellFormat::leftBorder() const
    self.assertAnswer(one.leftBorder(), 0.0)
    self.assertAnswer(other.leftBorder(), 0.0)

  def test_right_border(self) -> None:
    """What 'rightBorder' answers."""
    one, other = self.one, self.other
    #  qreal QTextTableCellFormat::rightBorder() const
    self.assertAnswer(one.rightBorder(), 0.0)
    self.assertAnswer(other.rightBorder(), 0.0)

  def test_top_border_style(self) -> None:
    """What 'topBorderStyle' answers."""
    one, other = self.one, self.other
    #  QTextFrameFormat::BorderStyle QTextTableCellFormat::topBorderStyle()
    #      const
    self.assertAnswer(
        one.topBorderStyle(), QTextFrameFormat.BorderStyle.BorderStyle_None)
    self.assertAnswer(
        other.topBorderStyle(),
        QTextFrameFormat.BorderStyle.BorderStyle_None)

  def test_bottom_border_style(self) -> None:
    """What 'bottomBorderStyle' answers."""
    one, other = self.one, self.other
    #  QTextFrameFormat::BorderStyle
    #      QTextTableCellFormat::bottomBorderStyle() const
    self.assertAnswer(
        one.bottomBorderStyle(),
        QTextFrameFormat.BorderStyle.BorderStyle_None)
    self.assertAnswer(
        other.bottomBorderStyle(),
        QTextFrameFormat.BorderStyle.BorderStyle_None)

  def test_left_border_style(self) -> None:
    """What 'leftBorderStyle' answers."""
    one, other = self.one, self.other
    #  QTextFrameFormat::BorderStyle QTextTableCellFormat::leftBorderStyle()
    #      const
    self.assertAnswer(
        one.leftBorderStyle(), QTextFrameFormat.BorderStyle.BorderStyle_None)
    self.assertAnswer(
        other.leftBorderStyle(),
        QTextFrameFormat.BorderStyle.BorderStyle_None)

  def test_right_border_style(self) -> None:
    """What 'rightBorderStyle' answers."""
    one, other = self.one, self.other
    #  QTextFrameFormat::BorderStyle QTextTableCellFormat::rightBorderStyle()
    #      const
    self.assertAnswer(
        one.rightBorderStyle(),
        QTextFrameFormat.BorderStyle.BorderStyle_None)
    self.assertAnswer(
        other.rightBorderStyle(),
        QTextFrameFormat.BorderStyle.BorderStyle_None)

  def test_top_border_brush(self) -> None:
    """What 'topBorderBrush' answers."""
    one, other = self.one, self.other
    #  QBrush QTextTableCellFormat::topBorderBrush() const
    self.assertAnswer(
        one.topBorderBrush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.topBorderBrush(),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_bottom_border_brush(self) -> None:
    """What 'bottomBorderBrush' answers."""
    one, other = self.one, self.other
    #  QBrush QTextTableCellFormat::bottomBorderBrush() const
    self.assertAnswer(
        one.bottomBorderBrush(),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.bottomBorderBrush(),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_left_border_brush(self) -> None:
    """What 'leftBorderBrush' answers."""
    one, other = self.one, self.other
    #  QBrush QTextTableCellFormat::leftBorderBrush() const
    self.assertAnswer(
        one.leftBorderBrush(),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.leftBorderBrush(),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_right_border_brush(self) -> None:
    """What 'rightBorderBrush' answers."""
    one, other = self.one, self.other
    #  QBrush QTextTableCellFormat::rightBorderBrush() const
    self.assertAnswer(
        one.rightBorderBrush(),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.rightBorderBrush(),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_set_top_padding(self) -> None:
    """What 'setTopPadding' answers."""
    one, other = self.one, self.other
    #  void QTextTableCellFormat::setTopPadding(qreal padding)
    one.setTopPadding(1.5)
    self.assertAnswer(one.topPadding(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({18450: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setTopPadding(0.25)
    self.assertAnswer(other.topPadding(), 0.25)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant]({12032: QVariant(3), 18450: QVariant(0.25)}))
    self.assertAnswer(other.propertyCount(), 2)

  def test_set_bottom_padding(self) -> None:
    """What 'setBottomPadding' answers."""
    one, other = self.one, self.other
    #  void QTextTableCellFormat::setBottomPadding(qreal padding)
    one.setBottomPadding(1.5)
    self.assertAnswer(one.bottomPadding(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({18451: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setBottomPadding(0.25)
    self.assertAnswer(other.bottomPadding(), 0.25)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant]({12032: QVariant(3), 18451: QVariant(0.25)}))
    self.assertAnswer(other.propertyCount(), 2)

  def test_set_left_padding(self) -> None:
    """What 'setLeftPadding' answers."""
    one, other = self.one, self.other
    #  void QTextTableCellFormat::setLeftPadding(qreal padding)
    one.setLeftPadding(1.5)
    self.assertAnswer(one.leftPadding(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({18452: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setLeftPadding(0.25)
    self.assertAnswer(other.leftPadding(), 0.25)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant]({12032: QVariant(3), 18452: QVariant(0.25)}))
    self.assertAnswer(other.propertyCount(), 2)

  def test_set_right_padding(self) -> None:
    """What 'setRightPadding' answers."""
    one, other = self.one, self.other
    #  void QTextTableCellFormat::setRightPadding(qreal padding)
    one.setRightPadding(1.5)
    self.assertAnswer(one.rightPadding(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({18453: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setRightPadding(0.25)
    self.assertAnswer(other.rightPadding(), 0.25)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant]({12032: QVariant(3), 18453: QVariant(0.25)}))
    self.assertAnswer(other.propertyCount(), 2)

  def test_set_padding(self) -> None:
    """What 'setPadding' answers."""
    one, other = self.one, self.other
    #  void QTextTableCellFormat::setPadding(qreal padding)
    one.setPadding(1.5)
    self.assertAnswer(one.topPadding(), 1.5)
    self.assertAnswer(one.bottomPadding(), 1.5)
    self.assertAnswer(one.leftPadding(), 1.5)
    self.assertAnswer(one.rightPadding(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(),
        QMap[int, QVariant](
            {
                18450: QVariant(1.5),
                18451: QVariant(1.5),
                18452: QVariant(1.5),
                18453: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 4)
    other.setPadding(0.25)
    self.assertAnswer(other.topPadding(), 0.25)
    self.assertAnswer(other.bottomPadding(), 0.25)
    self.assertAnswer(other.leftPadding(), 0.25)
    self.assertAnswer(other.rightPadding(), 0.25)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant](
            {
                12032: QVariant(3),
                18450: QVariant(0.25),
                18451: QVariant(0.25),
                18452: QVariant(0.25),
                18453: QVariant(0.25)}))
    self.assertAnswer(other.propertyCount(), 5)

  def test_set_top_border(self) -> None:
    """What 'setTopBorder' answers."""
    one, other = self.one, self.other
    #  void QTextTableCellFormat::setTopBorder(qreal width)
    one.setTopBorder(1.5)
    self.assertAnswer(one.topBorder(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({18454: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setTopBorder(0.25)
    self.assertAnswer(other.topBorder(), 0.25)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant]({12032: QVariant(3), 18454: QVariant(0.25)}))
    self.assertAnswer(other.propertyCount(), 2)

  def test_set_bottom_border(self) -> None:
    """What 'setBottomBorder' answers."""
    one, other = self.one, self.other
    #  void QTextTableCellFormat::setBottomBorder(qreal width)
    one.setBottomBorder(1.5)
    self.assertAnswer(one.bottomBorder(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({18455: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setBottomBorder(0.25)
    self.assertAnswer(other.bottomBorder(), 0.25)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant]({12032: QVariant(3), 18455: QVariant(0.25)}))
    self.assertAnswer(other.propertyCount(), 2)

  def test_set_left_border(self) -> None:
    """What 'setLeftBorder' answers."""
    one, other = self.one, self.other
    #  void QTextTableCellFormat::setLeftBorder(qreal width)
    one.setLeftBorder(1.5)
    self.assertAnswer(one.leftBorder(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({18456: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setLeftBorder(0.25)
    self.assertAnswer(other.leftBorder(), 0.25)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant]({12032: QVariant(3), 18456: QVariant(0.25)}))
    self.assertAnswer(other.propertyCount(), 2)

  def test_set_right_border(self) -> None:
    """What 'setRightBorder' answers."""
    one, other = self.one, self.other
    #  void QTextTableCellFormat::setRightBorder(qreal width)
    one.setRightBorder(1.5)
    self.assertAnswer(one.rightBorder(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({18457: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setRightBorder(0.25)
    self.assertAnswer(other.rightBorder(), 0.25)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant]({12032: QVariant(3), 18457: QVariant(0.25)}))
    self.assertAnswer(other.propertyCount(), 2)

  def test_set_border(self) -> None:
    """What 'setBorder' answers."""
    one, other = self.one, self.other
    #  void QTextTableCellFormat::setBorder(qreal width)
    one.setBorder(1.5)
    self.assertAnswer(one.topBorder(), 1.5)
    self.assertAnswer(one.bottomBorder(), 1.5)
    self.assertAnswer(one.leftBorder(), 1.5)
    self.assertAnswer(one.rightBorder(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(),
        QMap[int, QVariant](
            {
                18454: QVariant(1.5),
                18455: QVariant(1.5),
                18456: QVariant(1.5),
                18457: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 4)
    other.setBorder(0.25)
    self.assertAnswer(other.topBorder(), 0.25)
    self.assertAnswer(other.bottomBorder(), 0.25)
    self.assertAnswer(other.leftBorder(), 0.25)
    self.assertAnswer(other.rightBorder(), 0.25)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant](
            {
                12032: QVariant(3),
                18454: QVariant(0.25),
                18455: QVariant(0.25),
                18456: QVariant(0.25),
                18457: QVariant(0.25)}))
    self.assertAnswer(other.propertyCount(), 5)

  def test_set_top_border_style(self) -> None:
    """What 'setTopBorderStyle' answers."""
    one, other = self.one, self.other
    #  void
    #      QTextTableCellFormat::setTopBorderStyle(QTextFrameFormat::BorderSt
    #      yle style)
    one.setTopBorderStyle(QTextFrameFormat.BorderStyle.BorderStyle_Dotted)
    self.assertAnswer(
        one.topBorderStyle(),
        QTextFrameFormat.BorderStyle.BorderStyle_Dotted)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({18458: QVariant(1)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setTopBorderStyle(QTextFrameFormat.BorderStyle.BorderStyle_Outset)
    self.assertAnswer(
        other.topBorderStyle(),
        QTextFrameFormat.BorderStyle.BorderStyle_Outset)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant]({12032: QVariant(3), 18458: QVariant(10)}))
    self.assertAnswer(other.propertyCount(), 2)

  def test_set_bottom_border_style(self) -> None:
    """What 'setBottomBorderStyle' answers."""
    one, other = self.one, self.other
    #  void QTextTableCellFormat::setBottomBorderStyle(QTextFrameFormat::Bord
    #      erStyle style)
    one.setBottomBorderStyle(QTextFrameFormat.BorderStyle.BorderStyle_Dotted)
    self.assertAnswer(
        one.bottomBorderStyle(),
        QTextFrameFormat.BorderStyle.BorderStyle_Dotted)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({18459: QVariant(1)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setBottomBorderStyle(
        QTextFrameFormat.BorderStyle.BorderStyle_Outset)
    self.assertAnswer(
        other.bottomBorderStyle(),
        QTextFrameFormat.BorderStyle.BorderStyle_Outset)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant]({12032: QVariant(3), 18459: QVariant(10)}))
    self.assertAnswer(other.propertyCount(), 2)

  def test_set_left_border_style(self) -> None:
    """What 'setLeftBorderStyle' answers."""
    one, other = self.one, self.other
    #  void
    #      QTextTableCellFormat::setLeftBorderStyle(QTextFrameFormat::BorderS
    #      tyle style)
    one.setLeftBorderStyle(QTextFrameFormat.BorderStyle.BorderStyle_Dotted)
    self.assertAnswer(
        one.leftBorderStyle(),
        QTextFrameFormat.BorderStyle.BorderStyle_Dotted)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({18460: QVariant(1)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setLeftBorderStyle(QTextFrameFormat.BorderStyle.BorderStyle_Outset)
    self.assertAnswer(
        other.leftBorderStyle(),
        QTextFrameFormat.BorderStyle.BorderStyle_Outset)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant]({12032: QVariant(3), 18460: QVariant(10)}))
    self.assertAnswer(other.propertyCount(), 2)

  def test_set_right_border_style(self) -> None:
    """What 'setRightBorderStyle' answers."""
    one, other = self.one, self.other
    #  void QTextTableCellFormat::setRightBorderStyle(QTextFrameFormat::Borde
    #      rStyle style)
    one.setRightBorderStyle(QTextFrameFormat.BorderStyle.BorderStyle_Dotted)
    self.assertAnswer(
        one.rightBorderStyle(),
        QTextFrameFormat.BorderStyle.BorderStyle_Dotted)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({18461: QVariant(1)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setRightBorderStyle(
        QTextFrameFormat.BorderStyle.BorderStyle_Outset)
    self.assertAnswer(
        other.rightBorderStyle(),
        QTextFrameFormat.BorderStyle.BorderStyle_Outset)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant]({12032: QVariant(3), 18461: QVariant(10)}))
    self.assertAnswer(other.propertyCount(), 2)

  def test_set_border_style(self) -> None:
    """What 'setBorderStyle' answers."""
    one, other = self.one, self.other
    #  void
    #      QTextTableCellFormat::setBorderStyle(QTextFrameFormat::BorderStyle
    #      style)
    one.setBorderStyle(QTextFrameFormat.BorderStyle.BorderStyle_Dotted)
    self.assertAnswer(
        one.topBorderStyle(),
        QTextFrameFormat.BorderStyle.BorderStyle_Dotted)
    self.assertAnswer(
        one.bottomBorderStyle(),
        QTextFrameFormat.BorderStyle.BorderStyle_Dotted)
    self.assertAnswer(
        one.leftBorderStyle(),
        QTextFrameFormat.BorderStyle.BorderStyle_Dotted)
    self.assertAnswer(
        one.rightBorderStyle(),
        QTextFrameFormat.BorderStyle.BorderStyle_Dotted)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(),
        QMap[int, QVariant](
            {
                18458: QVariant(1),
                18459: QVariant(1),
                18460: QVariant(1),
                18461: QVariant(1)}))
    self.assertAnswer(one.propertyCount(), 4)
    other.setBorderStyle(QTextFrameFormat.BorderStyle.BorderStyle_Outset)
    self.assertAnswer(
        other.topBorderStyle(),
        QTextFrameFormat.BorderStyle.BorderStyle_Outset)
    self.assertAnswer(
        other.bottomBorderStyle(),
        QTextFrameFormat.BorderStyle.BorderStyle_Outset)
    self.assertAnswer(
        other.leftBorderStyle(),
        QTextFrameFormat.BorderStyle.BorderStyle_Outset)
    self.assertAnswer(
        other.rightBorderStyle(),
        QTextFrameFormat.BorderStyle.BorderStyle_Outset)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant](
            {
                12032: QVariant(3),
                18458: QVariant(10),
                18459: QVariant(10),
                18460: QVariant(10),
                18461: QVariant(10)}))
    self.assertAnswer(other.propertyCount(), 5)

  def test_set_top_border_brush(self) -> None:
    """What 'setTopBorderBrush' answers."""
    one, other = self.one, self.other
    #  void QTextTableCellFormat::setTopBorderBrush(const QBrush &brush)
    one.setTopBorderBrush(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.topBorderBrush(),
        QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.propertyCount(), 1)
    other.setTopBorderBrush(
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.topBorderBrush(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(other.propertyCount(), 2)

  def test_set_bottom_border_brush(self) -> None:
    """What 'setBottomBorderBrush' answers."""
    one, other = self.one, self.other
    #  void QTextTableCellFormat::setBottomBorderBrush(const QBrush &brush)
    one.setBottomBorderBrush(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.bottomBorderBrush(),
        QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.propertyCount(), 1)
    other.setBottomBorderBrush(
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.bottomBorderBrush(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(other.propertyCount(), 2)

  def test_set_left_border_brush(self) -> None:
    """What 'setLeftBorderBrush' answers."""
    one, other = self.one, self.other
    #  void QTextTableCellFormat::setLeftBorderBrush(const QBrush &brush)
    one.setLeftBorderBrush(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.leftBorderBrush(),
        QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.propertyCount(), 1)
    other.setLeftBorderBrush(
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.leftBorderBrush(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(other.propertyCount(), 2)

  def test_set_right_border_brush(self) -> None:
    """What 'setRightBorderBrush' answers."""
    one, other = self.one, self.other
    #  void QTextTableCellFormat::setRightBorderBrush(const QBrush &brush)
    one.setRightBorderBrush(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.rightBorderBrush(),
        QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.propertyCount(), 1)
    other.setRightBorderBrush(
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.rightBorderBrush(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(other.propertyCount(), 2)

  def test_set_border_brush(self) -> None:
    """What 'setBorderBrush' answers."""
    one, other = self.one, self.other
    #  void QTextTableCellFormat::setBorderBrush(const QBrush &brush)
    one.setBorderBrush(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.topBorderBrush(),
        QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        one.bottomBorderBrush(),
        QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        one.leftBorderBrush(),
        QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        one.rightBorderBrush(),
        QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.propertyCount(), 4)
    other.setBorderBrush(
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.topBorderBrush(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(
        other.bottomBorderBrush(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(
        other.leftBorderBrush(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(
        other.rightBorderBrush(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(other.propertyCount(), 5)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &a0, const QTextTableCellFormat
    #      &a1)
    self.assertAnswer(
        self.written(one), QByteArray(b'\x00\x00\x00\x02\x00\x00\x00\x00'))
    self.assertAnswer(
        self.written(other),
        QByteArray(
            b'\x00\x00\x00\x02\x00\x00\x00\x01\x00\x00/\x00\x00\x00\x00'
            b'\x02\x00\x00\x00\x00\x03'))

  def test_made(self) -> None:
    """What a new QTextTableCellFormat answers."""
    one, other = self.one, self.other
    #  QTextTableCellFormat::QTextTableCellFormat()
    made = QTextTableCellFormat()
    self.assertAnswer(made.isValid(), True)
    self.assertAnswer(made.isEmpty(), False)
    self.assertAnswer(
        made.properties(), QMap[int, QVariant]({12032: QVariant(3)}))
    self.assertAnswer(made.propertyCount(), 1)
    self.assertAnswer(made.objectType(), 3)
    self.assertAnswer(made.isTableCellFormat(), True)
    #  QTextTableCellFormat::QTextTableCellFormat(const QTextTableCellFormat
    #      &other)
    made = QTextTableCellFormat(other)
    self.assertAnswer(made.isValid(), True)
    self.assertAnswer(made.isEmpty(), False)
    self.assertAnswer(
        made.properties(), QMap[int, QVariant]({12032: QVariant(3)}))
    self.assertAnswer(made.propertyCount(), 1)
    self.assertAnswer(made.objectType(), 3)
    self.assertAnswer(made.isTableCellFormat(), True)
    made = QTextTableCellFormat(one)
    #  QTextTableCellFormat::QTextTableCellFormat(const QTextFormat &fmt)
    made = QTextTableCellFormat(QTextFormat(2))
    made = QTextTableCellFormat(QTextFormat(1))
    self.assertAnswer(made.type(), 1)
    self.assertAnswer(made.isCharFormat(), False)
    self.assertAnswer(made.isBlockFormat(), True)
