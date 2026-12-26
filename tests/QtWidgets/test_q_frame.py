"""
TestQFrame asks each function of QFrame what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QMargins, QRect, QSize, Qt
from cutienator.QtGui import QPaintEvent, QPainter, QPixmap
from cutienator.QtWidgets import QApplication, QFrame, QSizePolicy
from cutienator.QtWidgets import QStyleOptionFrame, QWidget

from tests.charon_test import CharonTest


class TestQFrame(CharonTest):
  """The functions of QFrame."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFrame()
    self.other = QFrame()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QFrame::tr(const char *s, const char *c, int n)
    self.assertAnswer(QFrame.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QFrame.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QFrame.tr('Hello World'), 'Hello World')
    self.assertAnswer(QFrame.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QFrame::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_frame_style(self) -> None:
    """What 'frameStyle' answers."""
    one, other = self.one, self.other
    #  int QFrame::frameStyle() const
    self.assertAnswer(one.frameStyle(), 16)
    self.assertAnswer(other.frameStyle(), 16)

  def test_frame_width(self) -> None:
    """What 'frameWidth' answers."""
    one, other = self.one, self.other
    #  int QFrame::frameWidth() const
    self.assertAnswer(one.frameWidth(), 0)
    self.assertAnswer(other.frameWidth(), 0)

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QFrame::sizeHint() const
    self.assertAnswer(one.sizeHint(), QSize(-1, -1))
    self.assertAnswer(other.sizeHint(), QSize(-1, -1))

  def test_frame_shape(self) -> None:
    """What 'frameShape' answers."""
    one, other = self.one, self.other
    #  Shape QFrame::frameShape() const
    self.assertAnswer(one.frameShape(), QFrame.Shape.NoFrame)
    self.assertAnswer(other.frameShape(), QFrame.Shape.NoFrame)

  def test_frame_shadow(self) -> None:
    """What 'frameShadow' answers."""
    one, other = self.one, self.other
    #  Shadow QFrame::frameShadow() const
    self.assertAnswer(one.frameShadow(), QFrame.Shadow.Plain)
    self.assertAnswer(other.frameShadow(), QFrame.Shadow.Plain)

  def test_line_width(self) -> None:
    """What 'lineWidth' answers."""
    one, other = self.one, self.other
    #  int QFrame::lineWidth() const
    self.assertAnswer(one.lineWidth(), 1)
    self.assertAnswer(other.lineWidth(), 1)

  def test_mid_line_width(self) -> None:
    """What 'midLineWidth' answers."""
    one, other = self.one, self.other
    #  int QFrame::midLineWidth() const
    self.assertAnswer(one.midLineWidth(), 0)
    self.assertAnswer(other.midLineWidth(), 0)

  def test_frame_rect(self) -> None:
    """What 'frameRect' answers."""
    one, other = self.one, self.other
    #  QRect QFrame::frameRect() const
    self.assertAnswer(one.frameRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.frameRect(), QRect(0, 0, 640, 480))

  def test_set_frame_style(self) -> None:
    """What 'setFrameStyle' answers."""
    one, other = self.one, self.other
    #  void QFrame::setFrameStyle(int a0)
    one.setFrameStyle(2)
    self.assertAnswer(one.frameStyle(), 2)
    self.assertAnswer(one.frameWidth(), 1)
    self.assertAnswer(one.frameShape(), QFrame.Shape.Panel)
    self.assertAnswer(one.frameShadow(), QFrame.Shadow(0))
    self.assertAnswer(
        one.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(5),
            QSizePolicy.Policy(5),
            QSizePolicy.ControlType(16)))
    self.assertAnswer(one.contentsMargins(), QMargins(1, 1, 1, 1))
    self.assertAnswer(one.contentsRect(), QRect(1, 1, 638, 478))
    other.setFrameStyle(3)
    self.assertAnswer(other.frameStyle(), 3)
    self.assertAnswer(other.frameWidth(), 2)
    self.assertAnswer(other.frameShape(), QFrame.Shape.WinPanel)
    self.assertAnswer(other.frameShadow(), QFrame.Shadow(0))
    self.assertAnswer(
        other.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(5),
            QSizePolicy.Policy(5),
            QSizePolicy.ControlType(16)))
    self.assertAnswer(other.contentsMargins(), QMargins(2, 2, 2, 2))
    self.assertAnswer(other.contentsRect(), QRect(2, 2, 636, 476))

  def test_set_frame_shape(self) -> None:
    """What 'setFrameShape' answers."""
    one, other = self.one, self.other
    #  void QFrame::setFrameShape(Shape a0)
    one.setFrameShape(QFrame.Shape.Box)
    self.assertAnswer(one.frameStyle(), 17)
    self.assertAnswer(one.frameWidth(), 1)
    self.assertAnswer(one.frameShape(), QFrame.Shape.Box)
    self.assertAnswer(
        one.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(5),
            QSizePolicy.Policy(5),
            QSizePolicy.ControlType(16)))
    self.assertAnswer(one.contentsMargins(), QMargins(1, 1, 1, 1))
    self.assertAnswer(one.contentsRect(), QRect(1, 1, 638, 478))
    other.setFrameShape(QFrame.Shape.StyledPanel)
    self.assertAnswer(other.frameStyle(), 22)
    self.assertAnswer(other.frameShape(), QFrame.Shape.StyledPanel)
    self.assertAnswer(
        other.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(5),
            QSizePolicy.Policy(5),
            QSizePolicy.ControlType(16)))

  def test_set_frame_shadow(self) -> None:
    """What 'setFrameShadow' answers."""
    one, other = self.one, self.other
    #  void QFrame::setFrameShadow(Shadow a0)
    one.setFrameShadow(QFrame.Shadow.Plain)
    self.assertAnswer(
        one.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(5),
            QSizePolicy.Policy(5),
            QSizePolicy.ControlType(16)))
    other.setFrameShadow(QFrame.Shadow.Sunken)
    self.assertAnswer(other.frameStyle(), 48)
    self.assertAnswer(other.frameShadow(), QFrame.Shadow.Sunken)
    self.assertAnswer(
        other.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(5),
            QSizePolicy.Policy(5),
            QSizePolicy.ControlType(16)))

  def test_set_line_width(self) -> None:
    """What 'setLineWidth' answers."""
    one, other = self.one, self.other
    #  void QFrame::setLineWidth(int a0)
    one.setLineWidth(2)
    self.assertAnswer(one.lineWidth(), 2)
    other.setLineWidth(3)
    self.assertAnswer(other.lineWidth(), 3)

  def test_set_mid_line_width(self) -> None:
    """What 'setMidLineWidth' answers."""
    one, other = self.one, self.other
    #  void QFrame::setMidLineWidth(int a0)
    one.setMidLineWidth(2)
    self.assertAnswer(one.midLineWidth(), 2)
    other.setMidLineWidth(3)
    self.assertAnswer(other.midLineWidth(), 3)

  def test_set_frame_rect(self) -> None:
    """What 'setFrameRect' answers."""
    one, other = self.one, self.other
    #  void QFrame::setFrameRect(const QRect &a0)
    one.setFrameRect(QRect(2, 3, 40, 30))
    self.assertAnswer(one.frameRect(), QRect(2, 3, 40, 30))
    self.assertAnswer(one.contentsMargins(), QMargins(2, 3, 598, 447))
    self.assertAnswer(one.contentsRect(), QRect(2, 3, 40, 30))
    other.setFrameRect(QRect(-5, 10, 25, 15))
    self.assertAnswer(other.frameRect(), QRect(-5, 10, 25, 15))
    self.assertAnswer(other.contentsMargins(), QMargins(-5, 10, 620, 455))
    self.assertAnswer(other.contentsRect(), QRect(-5, 10, 25, 15))

  def test_made(self) -> None:
    """What a new QFrame answers."""
    #  QFrame::QFrame(QWidget *parent, Qt::WindowFlags f)
    parent = QWidget()
    made = QFrame(parent, Qt.WindowFlags.Window)
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    parent2 = QWidget()
    made = QFrame(parent2, Qt.WindowFlags.WindowFullscreenButtonHint)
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
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QFrame()
    parent3 = QWidget()
    made = QFrame(parent3)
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
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QFrame::event(QEvent *e)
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
    #  void QFrame::paintEvent(QPaintEvent *a0)
    a0 = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(a0)
    a0 = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(a0)

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QFrame::changeEvent(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(a0)
    a0 = QEvent(QEvent.Type.Leave)
    other.changeEvent(a0)

  def test_draw_frame(self) -> None:
    """What 'drawFrame' answers."""
    one, other = self.one, self.other
    #  void QFrame::drawFrame(QPainter *a0)
    a0 = QPainter(QPixmap(40, 30))
    one.drawFrame(a0)
    a02 = QPainter(QPixmap(40, 30))
    other.drawFrame(a02)

  def test_init_style_option(self) -> None:
    """What 'initStyleOption' answers."""
    one, other = self.one, self.other
    #  void QFrame::initStyleOption(QStyleOptionFrame *option) const
    option = QStyleOptionFrame()
    one.initStyleOption(option)
    option = QStyleOptionFrame()
    other.initStyleOption(option)

class TestQFrameOfQt(TestQFrame):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
