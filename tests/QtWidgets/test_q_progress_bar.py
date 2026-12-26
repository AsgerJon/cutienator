"""
TestQProgressBar asks each function of QProgressBar what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QRect, QSize, Qt
from cutienator.QtGui import QPaintEvent
from cutienator.QtWidgets import QApplication, QProgressBar, QSizePolicy
from cutienator.QtWidgets import QStyleOptionProgressBar, QWidget

from tests.charon_test import CharonTest


class TestQProgressBar(CharonTest):
  """The functions of QProgressBar."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QProgressBar()
    self.other = QProgressBar()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QProgressBar::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QProgressBar.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QProgressBar.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QProgressBar.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QProgressBar.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QProgressBar::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_minimum(self) -> None:
    """What 'minimum' answers."""
    one, other = self.one, self.other
    #  int QProgressBar::minimum() const
    self.assertAnswer(one.minimum(), 0)
    self.assertAnswer(other.minimum(), 0)

  def test_maximum(self) -> None:
    """What 'maximum' answers."""
    one, other = self.one, self.other
    #  int QProgressBar::maximum() const
    self.assertAnswer(one.maximum(), 100)
    self.assertAnswer(other.maximum(), 100)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  int QProgressBar::value() const
    self.assertAnswer(one.value(), -1)
    self.assertAnswer(other.value(), -1)

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString QProgressBar::text() const
    self.assertAnswer(one.text(), '')
    self.assertAnswer(other.text(), '')

  def test_is_text_visible(self) -> None:
    """What 'isTextVisible' answers."""
    one, other = self.one, self.other
    #  bool QProgressBar::isTextVisible() const
    self.assertAnswer(one.isTextVisible(), True)
    self.assertAnswer(other.isTextVisible(), True)

  def test_alignment(self) -> None:
    """What 'alignment' answers."""
    one, other = self.one, self.other
    #  Qt::Alignment QProgressBar::alignment() const
    self.assertAnswer(one.alignment(), Qt.Alignment.AlignLeft)
    self.assertAnswer(other.alignment(), Qt.Alignment.AlignLeft)

  def test_orientation(self) -> None:
    """What 'orientation' answers."""
    one, other = self.one, self.other
    #  Qt::Orientation QProgressBar::orientation() const
    self.assertAnswer(one.orientation(), Qt.Orientation.Horizontal)
    self.assertAnswer(other.orientation(), Qt.Orientation.Horizontal)

  def test_inverted_appearance(self) -> None:
    """What 'invertedAppearance' answers."""
    one, other = self.one, self.other
    #  bool QProgressBar::invertedAppearance() const
    self.assertAnswer(one.invertedAppearance(), False)
    self.assertAnswer(other.invertedAppearance(), False)

  def test_text_direction(self) -> None:
    """What 'textDirection' answers."""
    one, other = self.one, self.other
    #  QProgressBar::Direction QProgressBar::textDirection() const
    self.assertAnswer(
        one.textDirection(), QProgressBar.Direction.TopToBottom)
    self.assertAnswer(
        other.textDirection(), QProgressBar.Direction.TopToBottom)

  def test_set_text_visible(self) -> None:
    """What 'setTextVisible' answers."""
    one, other = self.one, self.other
    #  void QProgressBar::setTextVisible(bool visible)
    one.setTextVisible(True)
    other.setTextVisible(False)
    self.assertAnswer(other.isTextVisible(), False)

  def test_set_alignment(self) -> None:
    """What 'setAlignment' answers."""
    one, other = self.one, self.other
    #  void QProgressBar::setAlignment(Qt::Alignment alignment)
    one.setAlignment(Qt.Alignment.AlignLeft)
    other.setAlignment(Qt.Alignment.AlignCenter)
    self.assertAnswer(other.alignment(), Qt.Alignment.AlignCenter)

  def test_set_inverted_appearance(self) -> None:
    """What 'setInvertedAppearance' answers."""
    one, other = self.one, self.other
    #  void QProgressBar::setInvertedAppearance(bool invert)
    one.setInvertedAppearance(True)
    self.assertAnswer(one.invertedAppearance(), True)
    other.setInvertedAppearance(False)

  def test_set_text_direction(self) -> None:
    """What 'setTextDirection' answers."""
    one, other = self.one, self.other
    #  void QProgressBar::setTextDirection(QProgressBar::Direction
    #      textDirection)
    one.setTextDirection(QProgressBar.Direction.BottomToTop)
    self.assertAnswer(
        one.textDirection(), QProgressBar.Direction.BottomToTop)
    other.setTextDirection(QProgressBar.Direction.BottomToTop)
    self.assertAnswer(
        other.textDirection(), QProgressBar.Direction.BottomToTop)

  def test_set_format(self) -> None:
    """What 'setFormat' answers."""
    one, other = self.one, self.other
    #  void QProgressBar::setFormat(const QString &format)
    one.setFormat('Hello World')
    self.assertAnswer(one.format(), 'Hello World')
    other.setFormat('abcdefgh')
    self.assertAnswer(other.format(), 'abcdefgh')

  def test_set_range(self) -> None:
    """What 'setRange' answers."""
    one, other = self.one, self.other
    #  void QProgressBar::setRange(int minimum, int maximum)
    one.setRange(2, 3)
    self.assertAnswer(one.minimum(), 2)
    self.assertAnswer(one.maximum(), 3)
    self.assertAnswer(one.value(), 1)
    other.setRange(3, 5)
    self.assertAnswer(other.minimum(), 3)
    self.assertAnswer(other.maximum(), 5)
    self.assertAnswer(other.value(), 2)

  def test_set_minimum(self) -> None:
    """What 'setMinimum' answers."""
    one, other = self.one, self.other
    #  void QProgressBar::setMinimum(int minimum)
    one.setMinimum(2)
    self.assertAnswer(one.minimum(), 2)
    self.assertAnswer(one.value(), 1)
    other.setMinimum(3)
    self.assertAnswer(other.minimum(), 3)
    self.assertAnswer(other.value(), 2)

  def test_set_maximum(self) -> None:
    """What 'setMaximum' answers."""
    one, other = self.one, self.other
    #  void QProgressBar::setMaximum(int maximum)
    one.setMaximum(2)
    self.assertAnswer(one.maximum(), 2)
    other.setMaximum(3)
    self.assertAnswer(other.maximum(), 3)

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QProgressBar::setValue(int value)
    one.setValue(2)
    self.assertAnswer(one.value(), 2)
    other.setValue(3)
    self.assertAnswer(other.value(), 3)

  def test_set_orientation(self) -> None:
    """What 'setOrientation' answers."""
    one, other = self.one, self.other
    #  void QProgressBar::setOrientation(Qt::Orientation a0)
    one.setOrientation(Qt.Orientation.Horizontal)
    other.setOrientation(Qt.Orientation.Vertical)
    self.assertAnswer(other.orientation(), Qt.Orientation.Vertical)
    self.assertAnswer(
        other.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(0),
            QSizePolicy.Policy(7),
            QSizePolicy.ControlType(1)))

  def test_made(self) -> None:
    """What a new QProgressBar answers."""
    #  QProgressBar::QProgressBar(QWidget *parent)
    parent = QWidget()
    made = QProgressBar(parent)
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
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent2 = QWidget()
    made = QProgressBar(parent2)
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
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QProgressBar()

  def test_reset_format(self) -> None:
    """What 'resetFormat' answers."""
    one, other = self.one, self.other
    #  void QProgressBar::resetFormat()
    one.resetFormat()
    other.resetFormat()

  def test_reset(self) -> None:
    """What 'reset' answers."""
    one, other = self.one, self.other
    #  void QProgressBar::reset()
    one.reset()
    other.reset()

  def test_value_changed(self) -> None:
    """What 'valueChanged' answers."""
    one, other = self.one, self.other
    #  void QProgressBar::valueChanged(int value)
    self.assertEmits(one.valueChanged, (2,), (2,))
    self.assertEmits(other.valueChanged, (3,), (3,))

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QProgressBar::event(QEvent *e)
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
    #  void QProgressBar::paintEvent(QPaintEvent *a0)
    a0 = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(a0)
    a0 = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(a0)

  def test_init_style_option(self) -> None:
    """What 'initStyleOption' answers."""
    one, other = self.one, self.other
    #  void QProgressBar::initStyleOption(QStyleOptionProgressBar *option)
    #      const
    option = QStyleOptionProgressBar()
    one.initStyleOption(option)
    option = QStyleOptionProgressBar()
    other.initStyleOption(option)

class TestQProgressBarOfQt(TestQProgressBar):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
