"""
TestQTextBlockFormat asks each function of QTextBlockFormat what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QMap, QVariant, Qt
from cutienator.QtGui import QGuiApplication, QTextBlockFormat, QTextFormat

from tests.charon_test import CharonTest


class TestQTextBlockFormat(CharonTest):
  """The functions of QTextBlockFormat."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextBlockFormat(QTextFormat(2))
    self.other = QTextBlockFormat()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QTextBlockFormat::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), True)

  def test_alignment(self) -> None:
    """What 'alignment' answers."""
    one, other = self.one, self.other
    #  Qt::Alignment QTextBlockFormat::alignment() const
    self.assertAnswer(one.alignment(), Qt.Alignment.AlignLeft)
    self.assertAnswer(other.alignment(), Qt.Alignment.AlignLeft)

  def test_top_margin(self) -> None:
    """What 'topMargin' answers."""
    one, other = self.one, self.other
    #  qreal QTextBlockFormat::topMargin() const
    self.assertAnswer(one.topMargin(), 0.0)
    self.assertAnswer(other.topMargin(), 0.0)

  def test_bottom_margin(self) -> None:
    """What 'bottomMargin' answers."""
    one, other = self.one, self.other
    #  qreal QTextBlockFormat::bottomMargin() const
    self.assertAnswer(one.bottomMargin(), 0.0)
    self.assertAnswer(other.bottomMargin(), 0.0)

  def test_left_margin(self) -> None:
    """What 'leftMargin' answers."""
    one, other = self.one, self.other
    #  qreal QTextBlockFormat::leftMargin() const
    self.assertAnswer(one.leftMargin(), 0.0)
    self.assertAnswer(other.leftMargin(), 0.0)

  def test_right_margin(self) -> None:
    """What 'rightMargin' answers."""
    one, other = self.one, self.other
    #  qreal QTextBlockFormat::rightMargin() const
    self.assertAnswer(one.rightMargin(), 0.0)
    self.assertAnswer(other.rightMargin(), 0.0)

  def test_text_indent(self) -> None:
    """What 'textIndent' answers."""
    one, other = self.one, self.other
    #  qreal QTextBlockFormat::textIndent() const
    self.assertAnswer(one.textIndent(), 0.0)
    self.assertAnswer(other.textIndent(), 0.0)

  def test_indent(self) -> None:
    """What 'indent' answers."""
    one, other = self.one, self.other
    #  int QTextBlockFormat::indent() const
    self.assertAnswer(one.indent(), 0)
    self.assertAnswer(other.indent(), 0)

  def test_heading_level(self) -> None:
    """What 'headingLevel' answers."""
    one, other = self.one, self.other
    #  int QTextBlockFormat::headingLevel() const
    self.assertAnswer(one.headingLevel(), 0)
    self.assertAnswer(other.headingLevel(), 0)

  def test_line_height(self) -> None:
    """What 'lineHeight' answers."""
    one, other = self.one, self.other
    #  qreal QTextBlockFormat::lineHeight(qreal scriptLineHeight, qreal
    #      scaling) const
    self.assertAnswer(one.lineHeight(1.5, 0.25), 1.5)
    self.assertAnswer(other.lineHeight(0.25, 3.0), 0.25)
    #  qreal QTextBlockFormat::lineHeight() const
    self.assertAnswer(one.lineHeight(), 0.0)
    self.assertAnswer(other.lineHeight(), 0.0)

  def test_line_height_type(self) -> None:
    """What 'lineHeightType' answers."""
    one, other = self.one, self.other
    #  int QTextBlockFormat::lineHeightType() const
    self.assertAnswer(one.lineHeightType(), 0)
    self.assertAnswer(other.lineHeightType(), 0)

  def test_non_breakable_lines(self) -> None:
    """What 'nonBreakableLines' answers."""
    one, other = self.one, self.other
    #  bool QTextBlockFormat::nonBreakableLines() const
    self.assertAnswer(one.nonBreakableLines(), False)
    self.assertAnswer(other.nonBreakableLines(), False)

  def test_page_break_policy(self) -> None:
    """What 'pageBreakPolicy' answers."""
    one, other = self.one, self.other
    #  PageBreakFlags QTextBlockFormat::pageBreakPolicy() const
    self.assertAnswer(
        one.pageBreakPolicy(), QTextFormat.PageBreakFlags.PageBreak_Auto)
    self.assertAnswer(
        other.pageBreakPolicy(), QTextFormat.PageBreakFlags.PageBreak_Auto)

  def test_tab_positions(self) -> None:
    """What 'tabPositions' answers."""
    one, other = self.one, self.other
    #  QList<QTextOption::Tab> QTextBlockFormat::tabPositions() const
    self.assertEqual(len(one.tabPositions()), 0)
    self.assertEqual(len(other.tabPositions()), 0)

  def test_marker(self) -> None:
    """What 'marker' answers."""
    one, other = self.one, self.other
    #  MarkerType QTextBlockFormat::marker() const
    self.assertAnswer(one.marker(), QTextBlockFormat.MarkerType.NoMarker)
    self.assertAnswer(other.marker(), QTextBlockFormat.MarkerType.NoMarker)

  def test_set_alignment(self) -> None:
    """What 'setAlignment' answers."""
    one, other = self.one, self.other
    #  void QTextBlockFormat::setAlignment(Qt::Alignment alignment)
    one.setAlignment(Qt.Alignment.AlignLeft)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({4112: QVariant(1)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setAlignment(Qt.Alignment.AlignCenter)
    self.assertAnswer(other.alignment(), Qt.Alignment.AlignCenter)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({4112: QVariant(132)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_top_margin(self) -> None:
    """What 'setTopMargin' answers."""
    one, other = self.one, self.other
    #  void QTextBlockFormat::setTopMargin(qreal margin)
    one.setTopMargin(1.5)
    self.assertAnswer(one.topMargin(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({4144: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setTopMargin(0.25)
    self.assertAnswer(other.topMargin(), 0.25)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({4144: QVariant(0.25)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_bottom_margin(self) -> None:
    """What 'setBottomMargin' answers."""
    one, other = self.one, self.other
    #  void QTextBlockFormat::setBottomMargin(qreal margin)
    one.setBottomMargin(1.5)
    self.assertAnswer(one.bottomMargin(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({4145: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setBottomMargin(0.25)
    self.assertAnswer(other.bottomMargin(), 0.25)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({4145: QVariant(0.25)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_left_margin(self) -> None:
    """What 'setLeftMargin' answers."""
    one, other = self.one, self.other
    #  void QTextBlockFormat::setLeftMargin(qreal margin)
    one.setLeftMargin(1.5)
    self.assertAnswer(one.leftMargin(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({4146: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setLeftMargin(0.25)
    self.assertAnswer(other.leftMargin(), 0.25)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({4146: QVariant(0.25)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_right_margin(self) -> None:
    """What 'setRightMargin' answers."""
    one, other = self.one, self.other
    #  void QTextBlockFormat::setRightMargin(qreal margin)
    one.setRightMargin(1.5)
    self.assertAnswer(one.rightMargin(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({4147: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setRightMargin(0.25)
    self.assertAnswer(other.rightMargin(), 0.25)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({4147: QVariant(0.25)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_text_indent(self) -> None:
    """What 'setTextIndent' answers."""
    one, other = self.one, self.other
    #  void QTextBlockFormat::setTextIndent(qreal aindent)
    one.setTextIndent(1.5)
    self.assertAnswer(one.textIndent(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({4148: QVariant(1.5)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setTextIndent(0.25)
    self.assertAnswer(other.textIndent(), 0.25)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({4148: QVariant(0.25)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_indent(self) -> None:
    """What 'setIndent' answers."""
    one, other = self.one, self.other
    #  void QTextBlockFormat::setIndent(int indent)
    one.setIndent(2)
    self.assertAnswer(one.indent(), 2)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({4160: QVariant(2)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setIndent(3)
    self.assertAnswer(other.indent(), 3)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({4160: QVariant(3)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_heading_level(self) -> None:
    """What 'setHeadingLevel' answers."""
    one, other = self.one, self.other
    #  void QTextBlockFormat::setHeadingLevel(int alevel)
    one.setHeadingLevel(2)
    self.assertAnswer(one.headingLevel(), 2)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({4208: QVariant(2)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setHeadingLevel(3)
    self.assertAnswer(other.headingLevel(), 3)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({4208: QVariant(3)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_line_height(self) -> None:
    """What 'setLineHeight' answers."""
    one, other = self.one, self.other
    #  void QTextBlockFormat::setLineHeight(qreal height, int heightType)
    one.setLineHeight(1.5, 2)
    self.assertAnswer(one.lineHeightType(), 2)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(),
        QMap[int, QVariant]({4168: QVariant(1.5), 4169: QVariant(2)}))
    self.assertAnswer(one.propertyCount(), 2)
    other.setLineHeight(0.25, 3)
    self.assertAnswer(other.lineHeightType(), 3)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant]({4168: QVariant(0.25), 4169: QVariant(3)}))
    self.assertAnswer(other.propertyCount(), 2)

  def test_set_non_breakable_lines(self) -> None:
    """What 'setNonBreakableLines' answers."""
    one, other = self.one, self.other
    #  void QTextBlockFormat::setNonBreakableLines(bool b)
    one.setNonBreakableLines(True)
    self.assertAnswer(one.nonBreakableLines(), True)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({4176: QVariant(True)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setNonBreakableLines(False)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({4176: QVariant(False)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_page_break_policy(self) -> None:
    """What 'setPageBreakPolicy' answers."""
    one, other = self.one, self.other
    #  void QTextBlockFormat::setPageBreakPolicy(PageBreakFlags flags)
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
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({28672: QVariant(16)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_marker(self) -> None:
    """What 'setMarker' answers."""
    one, other = self.one, self.other
    #  void QTextBlockFormat::setMarker(MarkerType marker)
    one.setMarker(QTextBlockFormat.MarkerType.Unchecked)
    self.assertAnswer(one.marker(), QTextBlockFormat.MarkerType.Unchecked)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({4256: QVariant(1)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setMarker(QTextBlockFormat.MarkerType.Checked)
    self.assertAnswer(other.marker(), QTextBlockFormat.MarkerType.Checked)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({4256: QVariant(2)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &a0, const QTextBlockFormat &a1)
    self.assertAnswer(
        self.written(one), QByteArray(b'\x00\x00\x00\x02\x00\x00\x00\x00'))
    self.assertAnswer(
        self.written(other), QByteArray(b'\x00\x00\x00\x01\x00\x00\x00\x00'))

  def test_made(self) -> None:
    """What a new QTextBlockFormat answers."""
    one, other = self.one, self.other
    #  QTextBlockFormat::QTextBlockFormat()
    made = QTextBlockFormat()
    self.assertAnswer(made.isValid(), True)
    self.assertAnswer(made.type(), 1)
    self.assertAnswer(made.isCharFormat(), False)
    self.assertAnswer(made.isBlockFormat(), True)
    #  QTextBlockFormat::QTextBlockFormat(const QTextBlockFormat &other)
    made = QTextBlockFormat(other)
    self.assertAnswer(made.isValid(), True)
    self.assertAnswer(made.type(), 1)
    self.assertAnswer(made.isCharFormat(), False)
    self.assertAnswer(made.isBlockFormat(), True)
    made = QTextBlockFormat(one)
    #  QTextBlockFormat::QTextBlockFormat(const QTextFormat &fmt)
    made = QTextBlockFormat(QTextFormat(2))
    made = QTextBlockFormat(QTextFormat(1))
    self.assertAnswer(made.isValid(), True)
    self.assertAnswer(made.type(), 1)
    self.assertAnswer(made.isCharFormat(), False)
    self.assertAnswer(made.isBlockFormat(), True)
