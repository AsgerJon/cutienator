"""
TestQTextFrameFormat asks each function of QTextFrameFormat what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QMap, QVariant, Qt
from cutienator.QtGui import QBrush, QColor, QGuiApplication, QTextFormat
from cutienator.QtGui import QTextFrameFormat, QTextLength

from tests.charon_test import CharonTest


class TestQTextFrameFormat(CharonTest):
  """The functions of QTextFrameFormat."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextFrameFormat(QTextFormat(2))
    self.other = QTextFrameFormat()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QTextFrameFormat::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), True)

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  Position QTextFrameFormat::position() const
    self.assertAnswer(one.position(), QTextFrameFormat.Position.InFlow)
    self.assertAnswer(other.position(), QTextFrameFormat.Position.InFlow)

  def test_border(self) -> None:
    """What 'border' answers."""
    one, other = self.one, self.other
    #  qreal QTextFrameFormat::border() const
    self.assertAnswer(one.border(), 0.0)
    self.assertAnswer(other.border(), 0.0)

  def test_border_brush(self) -> None:
    """What 'borderBrush' answers."""
    one, other = self.one, self.other
    #  QBrush QTextFrameFormat::borderBrush() const
    self.assertAnswer(
        one.borderBrush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.borderBrush(),
        QBrush(QColor(128, 128, 128, 255), Qt.BrushStyle(1)))

  def test_border_style(self) -> None:
    """What 'borderStyle' answers."""
    one, other = self.one, self.other
    #  BorderStyle QTextFrameFormat::borderStyle() const
    self.assertAnswer(
        one.borderStyle(), QTextFrameFormat.BorderStyle.BorderStyle_None)
    self.assertAnswer(
        other.borderStyle(), QTextFrameFormat.BorderStyle.BorderStyle_Outset)

  def test_margin(self) -> None:
    """What 'margin' answers."""
    one, other = self.one, self.other
    #  qreal QTextFrameFormat::margin() const
    self.assertAnswer(one.margin(), 0.0)
    self.assertAnswer(other.margin(), 0.0)

  def test_top_margin(self) -> None:
    """What 'topMargin' answers."""
    one, other = self.one, self.other
    #  qreal QTextFrameFormat::topMargin() const
    self.assertAnswer(one.topMargin(), 0.0)
    self.assertAnswer(other.topMargin(), 0.0)

  def test_bottom_margin(self) -> None:
    """What 'bottomMargin' answers."""
    one, other = self.one, self.other
    #  qreal QTextFrameFormat::bottomMargin() const
    self.assertAnswer(one.bottomMargin(), 0.0)
    self.assertAnswer(other.bottomMargin(), 0.0)

  def test_left_margin(self) -> None:
    """What 'leftMargin' answers."""
    one, other = self.one, self.other
    #  qreal QTextFrameFormat::leftMargin() const
    self.assertAnswer(one.leftMargin(), 0.0)
    self.assertAnswer(other.leftMargin(), 0.0)

  def test_right_margin(self) -> None:
    """What 'rightMargin' answers."""
    one, other = self.one, self.other
    #  qreal QTextFrameFormat::rightMargin() const
    self.assertAnswer(one.rightMargin(), 0.0)
    self.assertAnswer(other.rightMargin(), 0.0)

  def test_padding(self) -> None:
    """What 'padding' answers."""
    one, other = self.one, self.other
    #  qreal QTextFrameFormat::padding() const
    self.assertAnswer(one.padding(), 0.0)
    self.assertAnswer(other.padding(), 0.0)

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other = self.one, self.other
    #  QTextLength QTextFrameFormat::width() const
    self.assertAnswer(one.width(), QTextLength(QTextLength.Type(0), 0.0))
    self.assertAnswer(other.width(), QTextLength(QTextLength.Type(0), 0.0))

  def test_height(self) -> None:
    """What 'height' answers."""
    one, other = self.one, self.other
    #  QTextLength QTextFrameFormat::height() const
    self.assertAnswer(one.height(), QTextLength(QTextLength.Type(0), 0.0))
    self.assertAnswer(other.height(), QTextLength(QTextLength.Type(0), 0.0))

  def test_page_break_policy(self) -> None:
    """What 'pageBreakPolicy' answers."""
    one, other = self.one, self.other
    #  PageBreakFlags QTextFrameFormat::pageBreakPolicy() const
    self.assertAnswer(
        one.pageBreakPolicy(), QTextFormat.PageBreakFlags.PageBreak_Auto)
    self.assertAnswer(
        other.pageBreakPolicy(), QTextFormat.PageBreakFlags.PageBreak_Auto)

  def test_set_position(self) -> None:
    """What 'setPosition' answers."""
    one, other = self.one, self.other
    #  void QTextFrameFormat::setPosition(Position f)
    one.setPosition(QTextFrameFormat.Position.FloatLeft)
    self.assertAnswer(one.position(), QTextFrameFormat.Position.FloatLeft)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({2048: QVariant(1)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setPosition(QTextFrameFormat.Position.FloatRight)
    self.assertAnswer(other.position(), QTextFrameFormat.Position.FloatRight)
    self.assertAnswer(other.propertyCount(), 3)

  def test_set_border(self) -> None:
    """What 'setBorder' answers."""
    one, other = self.one, self.other
    #  void QTextFrameFormat::setBorder(qreal border)
    one.setBorder(1.5)
    self.assertAnswer(one.border(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({16384: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setBorder(0.25)
    self.assertAnswer(other.border(), 0.25)
    self.assertAnswer(other.propertyCount(), 3)

  def test_set_border_brush(self) -> None:
    """What 'setBorderBrush' answers."""
    one, other = self.one, self.other
    #  void QTextFrameFormat::setBorderBrush(const QBrush &brush)
    one.setBorderBrush(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.borderBrush(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.propertyCount(), 1)
    other.setBorderBrush(
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.borderBrush(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))

  def test_set_border_style(self) -> None:
    """What 'setBorderStyle' answers."""
    one, other = self.one, self.other
    #  void QTextFrameFormat::setBorderStyle(BorderStyle style)
    one.setBorderStyle(QTextFrameFormat.BorderStyle.BorderStyle_Dotted)
    self.assertAnswer(
        one.borderStyle(), QTextFrameFormat.BorderStyle.BorderStyle_Dotted)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({16400: QVariant(1)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setBorderStyle(QTextFrameFormat.BorderStyle.BorderStyle_Outset)

  def test_set_margin(self) -> None:
    """What 'setMargin' answers."""
    one, other = self.one, self.other
    #  void QTextFrameFormat::setMargin(qreal margin)
    one.setMargin(1.5)
    self.assertAnswer(one.margin(), 1.5)
    self.assertAnswer(one.topMargin(), 1.5)
    self.assertAnswer(one.bottomMargin(), 1.5)
    self.assertAnswer(one.leftMargin(), 1.5)
    self.assertAnswer(one.rightMargin(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(),
        QMap[int, QVariant](
            {
                16385: QVariant(1.5),
                16389: QVariant(1.5),
                16390: QVariant(1.5),
                16391: QVariant(1.5),
                16392: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 5)
    other.setMargin(0.25)
    self.assertAnswer(other.margin(), 0.25)
    self.assertAnswer(other.topMargin(), 0.25)
    self.assertAnswer(other.bottomMargin(), 0.25)
    self.assertAnswer(other.leftMargin(), 0.25)
    self.assertAnswer(other.rightMargin(), 0.25)
    self.assertAnswer(other.propertyCount(), 7)

  def test_set_top_margin(self) -> None:
    """What 'setTopMargin' answers."""
    one, other = self.one, self.other
    #  void QTextFrameFormat::setTopMargin(qreal margin)
    one.setTopMargin(1.5)
    self.assertAnswer(one.topMargin(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({16389: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setTopMargin(0.25)
    self.assertAnswer(other.topMargin(), 0.25)
    self.assertAnswer(other.propertyCount(), 3)

  def test_set_bottom_margin(self) -> None:
    """What 'setBottomMargin' answers."""
    one, other = self.one, self.other
    #  void QTextFrameFormat::setBottomMargin(qreal margin)
    one.setBottomMargin(1.5)
    self.assertAnswer(one.bottomMargin(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({16390: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setBottomMargin(0.25)
    self.assertAnswer(other.bottomMargin(), 0.25)
    self.assertAnswer(other.propertyCount(), 3)

  def test_set_left_margin(self) -> None:
    """What 'setLeftMargin' answers."""
    one, other = self.one, self.other
    #  void QTextFrameFormat::setLeftMargin(qreal margin)
    one.setLeftMargin(1.5)
    self.assertAnswer(one.leftMargin(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({16391: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setLeftMargin(0.25)
    self.assertAnswer(other.leftMargin(), 0.25)
    self.assertAnswer(other.propertyCount(), 3)

  def test_set_right_margin(self) -> None:
    """What 'setRightMargin' answers."""
    one, other = self.one, self.other
    #  void QTextFrameFormat::setRightMargin(qreal margin)
    one.setRightMargin(1.5)
    self.assertAnswer(one.rightMargin(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({16392: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setRightMargin(0.25)
    self.assertAnswer(other.rightMargin(), 0.25)
    self.assertAnswer(other.propertyCount(), 3)

  def test_set_padding(self) -> None:
    """What 'setPadding' answers."""
    one, other = self.one, self.other
    #  void QTextFrameFormat::setPadding(qreal padding)
    one.setPadding(1.5)
    self.assertAnswer(one.padding(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({16386: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setPadding(0.25)
    self.assertAnswer(other.padding(), 0.25)
    self.assertAnswer(other.propertyCount(), 3)

  def test_set_width(self) -> None:
    """What 'setWidth' answers."""
    one, other = self.one, self.other
    #  void QTextFrameFormat::setWidth(qreal width)
    one.setWidth(1.5)
    self.assertAnswer(one.width(), QTextLength(QTextLength.Type(1), 1.5))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.propertyCount(), 1)
    other.setWidth(0.25)
    self.assertAnswer(other.width(), QTextLength(QTextLength.Type(1), 0.25))
    self.assertAnswer(other.propertyCount(), 3)
    #  void QTextFrameFormat::setWidth(const QTextLength &length)
    one.setWidth(QTextLength(QTextLength.Type.FixedLength, 2.5))
    self.assertAnswer(one.width(), QTextLength(QTextLength.Type(1), 2.5))
    other.setWidth(QTextLength(QTextLength.Type.PercentageLength, 40.0))
    self.assertAnswer(other.width(), QTextLength(QTextLength.Type(2), 40.0))

  def test_set_height(self) -> None:
    """What 'setHeight' answers."""
    one, other = self.one, self.other
    #  void QTextFrameFormat::setHeight(qreal height)
    one.setHeight(1.5)
    self.assertAnswer(one.height(), QTextLength(QTextLength.Type(1), 1.5))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.propertyCount(), 1)
    other.setHeight(0.25)
    self.assertAnswer(other.height(), QTextLength(QTextLength.Type(1), 0.25))
    self.assertAnswer(other.propertyCount(), 3)
    #  void QTextFrameFormat::setHeight(const QTextLength &height)
    one.setHeight(QTextLength(QTextLength.Type.FixedLength, 2.5))
    self.assertAnswer(one.height(), QTextLength(QTextLength.Type(1), 2.5))
    other.setHeight(QTextLength(QTextLength.Type.PercentageLength, 40.0))
    self.assertAnswer(other.height(), QTextLength(QTextLength.Type(2), 40.0))

  def test_set_page_break_policy(self) -> None:
    """What 'setPageBreakPolicy' answers."""
    one, other = self.one, self.other
    #  void QTextFrameFormat::setPageBreakPolicy(PageBreakFlags flags)
    one.setPageBreakPolicy(QTextFormat.PageBreakFlags.PageBreak_AlwaysBefore)
    self.assertAnswer(
        one.pageBreakPolicy(),
        QTextFormat.PageBreakFlags.PageBreak_AlwaysBefore)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({28672: QVariant(1)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setPageBreakPolicy(
        QTextFormat.PageBreakFlags.PageBreak_AlwaysAfter)
    self.assertAnswer(
        other.pageBreakPolicy(),
        QTextFormat.PageBreakFlags.PageBreak_AlwaysAfter)
    self.assertAnswer(other.propertyCount(), 3)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &a0, const QTextFrameFormat &a1)
    self.assertAnswer(
        self.written(one), QByteArray(b'\x00\x00\x00\x02\x00\x00\x00\x00'))
    self.assertAnswer(
        self.written(other),
        QByteArray(
            b'\x00\x00\x00\x05\x00\x00\x00\x02\x00\x00@\t\x00\x00\x10\x02'
            b'\x00\x01\x01\xff\xff\x80\x80\x80\x80\x80\x80\x00\x00?\xf0'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'?\xf0\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00?\xf0\x00\x00\x00\x00\x00\x00\x00\x00@\x10\x00\x00'
            b'\x00\x02\x00\x00\x00\x00\n'))

  def test_made(self) -> None:
    """What a new QTextFrameFormat answers."""
    one, other = self.one, self.other
    #  QTextFrameFormat::QTextFrameFormat()
    made = QTextFrameFormat()
    self.assertAnswer(made.isValid(), True)
    self.assertAnswer(
        made.borderBrush(),
        QBrush(QColor(128, 128, 128, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.borderStyle(), QTextFrameFormat.BorderStyle.BorderStyle_Outset)
    self.assertAnswer(made.isEmpty(), False)
    self.assertAnswer(made.type(), 5)
    self.assertAnswer(made.propertyCount(), 2)
    self.assertAnswer(made.isCharFormat(), False)
    self.assertAnswer(made.isFrameFormat(), True)
    #  QTextFrameFormat::QTextFrameFormat(const QTextFrameFormat &other)
    made = QTextFrameFormat(other)
    self.assertAnswer(made.isValid(), True)
    self.assertAnswer(
        made.borderBrush(),
        QBrush(QColor(128, 128, 128, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.borderStyle(), QTextFrameFormat.BorderStyle.BorderStyle_Outset)
    self.assertAnswer(made.isEmpty(), False)
    self.assertAnswer(made.type(), 5)
    self.assertAnswer(made.propertyCount(), 2)
    self.assertAnswer(made.isCharFormat(), False)
    self.assertAnswer(made.isFrameFormat(), True)
    made = QTextFrameFormat(one)
    #  QTextFrameFormat::QTextFrameFormat(const QTextFormat &fmt)
    made = QTextFrameFormat(QTextFormat(2))
    made = QTextFrameFormat(QTextFormat(1))
    self.assertAnswer(made.type(), 1)
    self.assertAnswer(made.isCharFormat(), False)
    self.assertAnswer(made.isBlockFormat(), True)
