"""
TestQLCDNumber asks each function of QLCDNumber what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QRect, QSize, Qt
from cutienator.QtGui import QPaintEvent
from cutienator.QtWidgets import QApplication, QLCDNumber, QWidget

from tests.charon_test import CharonTest


class TestQLCDNumber(CharonTest):
  """The functions of QLCDNumber."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLCDNumber()
    self.other = QLCDNumber()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QLCDNumber::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QLCDNumber.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QLCDNumber.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QLCDNumber.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QLCDNumber.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QLCDNumber::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_small_decimal_point(self) -> None:
    """What 'smallDecimalPoint' answers."""
    one, other = self.one, self.other
    #  bool QLCDNumber::smallDecimalPoint() const
    self.assertAnswer(one.smallDecimalPoint(), False)
    self.assertAnswer(other.smallDecimalPoint(), False)

  def test_digit_count(self) -> None:
    """What 'digitCount' answers."""
    one, other = self.one, self.other
    #  int QLCDNumber::digitCount() const
    self.assertAnswer(one.digitCount(), 5)
    self.assertAnswer(other.digitCount(), 5)

  def test_check_overflow(self) -> None:
    """What 'checkOverflow' answers."""
    one, other = self.one, self.other
    #  bool QLCDNumber::checkOverflow(double num) const
    self.assertAnswer(one.checkOverflow(1.5), False)
    self.assertAnswer(other.checkOverflow(0.25), False)
    self.assertAnswer(one.checkOverflow(3.0), False)
    self.assertAnswer(other.checkOverflow(-2.5), False)
    #  bool QLCDNumber::checkOverflow(int num) const
    self.assertAnswer(one.checkOverflow(2), False)
    self.assertAnswer(other.checkOverflow(3), False)
    self.assertAnswer(one.checkOverflow(5), False)
    self.assertAnswer(other.checkOverflow(7), False)

  def test_mode(self) -> None:
    """What 'mode' answers."""
    one, other = self.one, self.other
    #  Mode QLCDNumber::mode() const
    self.assertAnswer(one.mode(), QLCDNumber.Mode.Dec)
    self.assertAnswer(other.mode(), QLCDNumber.Mode.Dec)

  def test_segment_style(self) -> None:
    """What 'segmentStyle' answers."""
    one, other = self.one, self.other
    #  SegmentStyle QLCDNumber::segmentStyle() const
    self.assertAnswer(one.segmentStyle(), QLCDNumber.SegmentStyle.Filled)
    self.assertAnswer(other.segmentStyle(), QLCDNumber.SegmentStyle.Filled)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  double QLCDNumber::value() const
    self.assertAnswer(one.value(), 0.0)
    self.assertAnswer(other.value(), 0.0)

  def test_int_value(self) -> None:
    """What 'intValue' answers."""
    one, other = self.one, self.other
    #  int QLCDNumber::intValue() const
    self.assertAnswer(one.intValue(), 0)
    self.assertAnswer(other.intValue(), 0)

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QLCDNumber::sizeHint() const
    self.assertAnswer(one.sizeHint(), QSize(64, 23))
    self.assertAnswer(other.sizeHint(), QSize(64, 23))

  def test_set_digit_count(self) -> None:
    """What 'setDigitCount' answers."""
    one, other = self.one, self.other
    #  void QLCDNumber::setDigitCount(int nDigits)
    one.setDigitCount(2)
    self.assertAnswer(one.digitCount(), 2)
    self.assertAnswer(one.sizeHint(), QSize(37, 23))
    other.setDigitCount(3)
    self.assertAnswer(other.digitCount(), 3)
    self.assertAnswer(other.sizeHint(), QSize(46, 23))

  def test_set_mode(self) -> None:
    """What 'setMode' answers."""
    one, other = self.one, self.other
    #  void QLCDNumber::setMode(Mode a0)
    one.setMode(QLCDNumber.Mode.Dec)
    other.setMode(QLCDNumber.Mode.Bin)
    self.assertAnswer(other.mode(), QLCDNumber.Mode.Bin)

  def test_set_segment_style(self) -> None:
    """What 'setSegmentStyle' answers."""
    one, other = self.one, self.other
    #  void QLCDNumber::setSegmentStyle(SegmentStyle a0)
    one.setSegmentStyle(QLCDNumber.SegmentStyle.Filled)
    other.setSegmentStyle(QLCDNumber.SegmentStyle.Flat)
    self.assertAnswer(other.segmentStyle(), QLCDNumber.SegmentStyle.Flat)

  def test_set_hex_mode(self) -> None:
    """What 'setHexMode' answers."""
    one, other = self.one, self.other
    #  void QLCDNumber::setHexMode()
    one.setHexMode()
    self.assertAnswer(one.mode(), QLCDNumber.Mode.Hex)
    other.setHexMode()
    self.assertAnswer(other.mode(), QLCDNumber.Mode.Hex)

  def test_set_dec_mode(self) -> None:
    """What 'setDecMode' answers."""
    one, other = self.one, self.other
    #  void QLCDNumber::setDecMode()
    one.setDecMode()
    other.setDecMode()

  def test_set_oct_mode(self) -> None:
    """What 'setOctMode' answers."""
    one, other = self.one, self.other
    #  void QLCDNumber::setOctMode()
    one.setOctMode()
    self.assertAnswer(one.mode(), QLCDNumber.Mode.Oct)
    other.setOctMode()
    self.assertAnswer(other.mode(), QLCDNumber.Mode.Oct)

  def test_set_bin_mode(self) -> None:
    """What 'setBinMode' answers."""
    one, other = self.one, self.other
    #  void QLCDNumber::setBinMode()
    one.setBinMode()
    self.assertAnswer(one.mode(), QLCDNumber.Mode.Bin)
    other.setBinMode()
    self.assertAnswer(other.mode(), QLCDNumber.Mode.Bin)

  def test_set_small_decimal_point(self) -> None:
    """What 'setSmallDecimalPoint' answers."""
    one, other = self.one, self.other
    #  void QLCDNumber::setSmallDecimalPoint(bool a0)
    one.setSmallDecimalPoint(True)
    self.assertAnswer(one.smallDecimalPoint(), True)
    self.assertAnswer(one.sizeHint(), QSize(55, 23))
    other.setSmallDecimalPoint(False)

  def test_made(self) -> None:
    """What a new QLCDNumber answers."""
    #  QLCDNumber::QLCDNumber(QWidget *parent)
    parent = QWidget()
    made = QLCDNumber(parent)
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(2, 2, 96, 26))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent2 = QWidget()
    made = QLCDNumber(parent2)
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(2, 2, 96, 26))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QLCDNumber()
    #  QLCDNumber::QLCDNumber(uint numDigits, QWidget *parent)
    parent3 = QWidget()
    made = QLCDNumber(2, parent3)
    self.assertAnswer(made.digitCount(), 2)
    self.assertAnswer(made.sizeHint(), QSize(37, 23))
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(2, 2, 96, 26))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent4 = QWidget()
    made = QLCDNumber(3, parent4)
    self.assertAnswer(made.digitCount(), 3)
    self.assertAnswer(made.sizeHint(), QSize(46, 23))
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(2, 2, 96, 26))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QLCDNumber(2)
    self.assertAnswer(made.digitCount(), 2)
    self.assertAnswer(made.sizeHint(), QSize(37, 23))

  def test_display(self) -> None:
    """What 'display' answers."""
    one, other = self.one, self.other
    #  void QLCDNumber::display(const QString &str)
    one.display('Hello World')
    other.display('abcdefgh')
    #  void QLCDNumber::display(int num)
    one.display(2)
    self.assertAnswer(one.value(), 2.0)
    self.assertAnswer(one.intValue(), 2)
    other.display(3)
    self.assertAnswer(other.value(), 3.0)
    self.assertAnswer(other.intValue(), 3)
    #  void QLCDNumber::display(double num)
    one.display(1.5)
    self.assertAnswer(one.value(), 1.5)
    other.display(0.25)
    self.assertAnswer(other.value(), 0.25)
    self.assertAnswer(other.intValue(), 0)

  def test_overflow(self) -> None:
    """What 'overflow' answers."""
    one, other = self.one, self.other
    #  void QLCDNumber::overflow()
    self.assertEmits(one.overflow, (), ())
    self.assertEmits(other.overflow, (), ())

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QLCDNumber::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QLCDNumber::paintEvent(QPaintEvent *a0)
    a0 = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(a0)
    a0 = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(a0)

class TestQLCDNumberOfQt(TestQLCDNumber):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
