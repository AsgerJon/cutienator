"""
TestQRubberBand asks each function of QRubberBand what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QPoint, QRect, QSize, Qt
from cutienator.QtGui import QMoveEvent, QPaintEvent, QResizeEvent
from cutienator.QtGui import QShowEvent
from cutienator.QtWidgets import QApplication, QRubberBand
from cutienator.QtWidgets import QStyleOptionRubberBand, QWidget

from tests.charon_test import CharonTest


class TestQRubberBand(CharonTest):
  """The functions of QRubberBand."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRubberBand(QRubberBand.Shape.Rectangle)
    self.other = QRubberBand(QRubberBand.Shape.Rectangle)

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QRubberBand::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QRubberBand.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QRubberBand.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QRubberBand.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QRubberBand.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QRubberBand::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_shape(self) -> None:
    """What 'shape' answers."""
    one, other = self.one, self.other
    #  Shape QRubberBand::shape() const
    self.assertAnswer(one.shape(), QRubberBand.Shape.Rectangle)
    self.assertAnswer(other.shape(), QRubberBand.Shape.Rectangle)

  def test_set_geometry(self) -> None:
    """What 'setGeometry' answers."""
    one, other = self.one, self.other
    #  void QRubberBand::setGeometry(const QRect &r)
    one.setGeometry(QRect(2, 3, 40, 30))
    self.assertAnswer(one.frameGeometry(), QRect(2, 3, 40, 30))
    self.assertAnswer(one.geometry(), QRect(2, 3, 40, 30))
    self.assertAnswer(one.normalGeometry(), QRect(2, 3, 40, 30))
    self.assertAnswer(one.x(), 2)
    self.assertAnswer(one.y(), 3)
    self.assertAnswer(one.pos(), QPoint(2, 3))
    self.assertAnswer(one.frameSize(), QSize(40, 30))
    self.assertAnswer(one.size(), QSize(40, 30))
    self.assertAnswer(one.width(), 40)
    self.assertAnswer(one.height(), 30)
    self.assertAnswer(one.rect(), QRect(0, 0, 40, 30))
    self.assertAnswer(one.contentsRect(), QRect(0, 0, 40, 30))
    other.setGeometry(QRect(-5, 10, 25, 15))
    self.assertAnswer(other.frameGeometry(), QRect(-5, 10, 25, 15))
    self.assertAnswer(other.geometry(), QRect(-5, 10, 25, 15))
    self.assertAnswer(other.normalGeometry(), QRect(-5, 10, 25, 15))
    self.assertAnswer(other.x(), -5)
    self.assertAnswer(other.y(), 10)
    self.assertAnswer(other.pos(), QPoint(-5, 10))
    self.assertAnswer(other.frameSize(), QSize(25, 15))
    self.assertAnswer(other.size(), QSize(25, 15))
    self.assertAnswer(other.width(), 25)
    self.assertAnswer(other.height(), 15)
    self.assertAnswer(other.rect(), QRect(0, 0, 25, 15))
    self.assertAnswer(other.contentsRect(), QRect(0, 0, 25, 15))
    #  void QRubberBand::setGeometry(int x, int y, int w, int h)
    one.setGeometry(2, 3, 5, 7)
    self.assertAnswer(one.frameGeometry(), QRect(2, 3, 5, 7))
    self.assertAnswer(one.geometry(), QRect(2, 3, 5, 7))
    self.assertAnswer(one.normalGeometry(), QRect(2, 3, 5, 7))
    self.assertAnswer(one.frameSize(), QSize(5, 7))
    self.assertAnswer(one.size(), QSize(5, 7))
    self.assertAnswer(one.width(), 5)
    self.assertAnswer(one.height(), 7)
    self.assertAnswer(one.rect(), QRect(0, 0, 5, 7))
    self.assertAnswer(one.contentsRect(), QRect(0, 0, 5, 7))
    self.assertAnswer(one.widthMM(), 1)
    other.setGeometry(3, 5, 7, 2)
    self.assertAnswer(other.frameGeometry(), QRect(3, 5, 7, 2))
    self.assertAnswer(other.geometry(), QRect(3, 5, 7, 2))
    self.assertAnswer(other.normalGeometry(), QRect(3, 5, 7, 2))
    self.assertAnswer(other.x(), 3)
    self.assertAnswer(other.y(), 5)
    self.assertAnswer(other.pos(), QPoint(3, 5))
    self.assertAnswer(other.frameSize(), QSize(7, 2))
    self.assertAnswer(other.size(), QSize(7, 2))
    self.assertAnswer(other.width(), 7)
    self.assertAnswer(other.height(), 2)
    self.assertAnswer(other.rect(), QRect(0, 0, 7, 2))
    self.assertAnswer(other.contentsRect(), QRect(0, 0, 7, 2))
    self.assertAnswer(other.heightMM(), 0)

  def test_made(self) -> None:
    """What a new QRubberBand answers."""
    #  QRubberBand::QRubberBand(Shape a0, QWidget *a1)
    a1 = QWidget()
    made = QRubberBand(QRubberBand.Shape.Rectangle, a1)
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
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    a12 = QWidget()
    made = QRubberBand(QRubberBand.Shape.Rectangle, a12)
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
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QRubberBand(QRubberBand.Shape.Rectangle)

  def test_move(self) -> None:
    """What 'move' answers."""
    one, other = self.one, self.other
    #  void QRubberBand::move(int x, int y)
    one.move(2, 3)
    self.assertAnswer(one.frameGeometry(), QRect(2, 3, 640, 480))
    self.assertAnswer(one.geometry(), QRect(2, 3, 640, 480))
    self.assertAnswer(one.normalGeometry(), QRect(2, 3, 640, 480))
    self.assertAnswer(one.x(), 2)
    self.assertAnswer(one.y(), 3)
    self.assertAnswer(one.pos(), QPoint(2, 3))
    other.move(3, 5)
    self.assertAnswer(other.frameGeometry(), QRect(3, 5, 640, 480))
    self.assertAnswer(other.geometry(), QRect(3, 5, 640, 480))
    self.assertAnswer(other.normalGeometry(), QRect(3, 5, 640, 480))
    self.assertAnswer(other.x(), 3)
    self.assertAnswer(other.y(), 5)
    self.assertAnswer(other.pos(), QPoint(3, 5))
    #  void QRubberBand::move(const QPoint &p)
    one.move(QPoint(3, -4))
    self.assertAnswer(one.frameGeometry(), QRect(3, -4, 640, 480))
    self.assertAnswer(one.geometry(), QRect(3, -4, 640, 480))
    self.assertAnswer(one.normalGeometry(), QRect(3, -4, 640, 480))
    self.assertAnswer(one.x(), 3)
    self.assertAnswer(one.y(), -4)
    self.assertAnswer(one.pos(), QPoint(3, -4))
    other.move(QPoint(-7, 5))
    self.assertAnswer(other.frameGeometry(), QRect(-7, 5, 640, 480))
    self.assertAnswer(other.geometry(), QRect(-7, 5, 640, 480))
    self.assertAnswer(other.normalGeometry(), QRect(-7, 5, 640, 480))
    self.assertAnswer(other.x(), -7)
    self.assertAnswer(other.pos(), QPoint(-7, 5))

  def test_resize(self) -> None:
    """What 'resize' answers."""
    one, other = self.one, self.other
    #  void QRubberBand::resize(int w, int h)
    one.resize(2, 3)
    self.assertAnswer(one.frameGeometry(), QRect(0, 0, 2, 3))
    self.assertAnswer(one.geometry(), QRect(0, 0, 2, 3))
    self.assertAnswer(one.normalGeometry(), QRect(0, 0, 2, 3))
    self.assertAnswer(one.frameSize(), QSize(2, 3))
    self.assertAnswer(one.size(), QSize(2, 3))
    self.assertAnswer(one.width(), 2)
    self.assertAnswer(one.height(), 3)
    self.assertAnswer(one.rect(), QRect(0, 0, 2, 3))
    self.assertAnswer(one.contentsRect(), QRect(0, 0, 2, 3))
    self.assertAnswer(one.widthMM(), 0)
    self.assertAnswer(one.heightMM(), 0)
    other.resize(3, 5)
    self.assertAnswer(other.frameGeometry(), QRect(0, 0, 3, 5))
    self.assertAnswer(other.geometry(), QRect(0, 0, 3, 5))
    self.assertAnswer(other.normalGeometry(), QRect(0, 0, 3, 5))
    self.assertAnswer(other.frameSize(), QSize(3, 5))
    self.assertAnswer(other.size(), QSize(3, 5))
    self.assertAnswer(other.width(), 3)
    self.assertAnswer(other.height(), 5)
    self.assertAnswer(other.rect(), QRect(0, 0, 3, 5))
    self.assertAnswer(other.contentsRect(), QRect(0, 0, 3, 5))
    self.assertAnswer(other.widthMM(), 0)
    self.assertAnswer(other.heightMM(), 1)
    #  void QRubberBand::resize(const QSize &s)
    one.resize(QSize(30, 20))
    self.assertAnswer(one.frameGeometry(), QRect(0, 0, 30, 20))
    self.assertAnswer(one.geometry(), QRect(0, 0, 30, 20))
    self.assertAnswer(one.normalGeometry(), QRect(0, 0, 30, 20))
    self.assertAnswer(one.frameSize(), QSize(30, 20))
    self.assertAnswer(one.size(), QSize(30, 20))
    self.assertAnswer(one.width(), 30)
    self.assertAnswer(one.height(), 20)
    self.assertAnswer(one.rect(), QRect(0, 0, 30, 20))
    self.assertAnswer(one.contentsRect(), QRect(0, 0, 30, 20))
    other.resize(QSize(7, 45))
    self.assertAnswer(other.frameGeometry(), QRect(0, 0, 7, 45))
    self.assertAnswer(other.geometry(), QRect(0, 0, 7, 45))
    self.assertAnswer(other.normalGeometry(), QRect(0, 0, 7, 45))
    self.assertAnswer(other.frameSize(), QSize(7, 45))
    self.assertAnswer(other.size(), QSize(7, 45))
    self.assertAnswer(other.width(), 7)
    self.assertAnswer(other.height(), 45)
    self.assertAnswer(other.rect(), QRect(0, 0, 7, 45))
    self.assertAnswer(other.contentsRect(), QRect(0, 0, 7, 45))

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QRubberBand::event(QEvent *e)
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
    #  void QRubberBand::paintEvent(QPaintEvent *a0)
    a0 = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(a0)
    a0 = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(a0)

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QRubberBand::changeEvent(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(a0)
    a0 = QEvent(QEvent.Type.Leave)
    other.changeEvent(a0)

  def test_show_event(self) -> None:
    """What 'showEvent' answers."""
    one, other = self.one, self.other
    #  void QRubberBand::showEvent(QShowEvent *a0)
    a0 = QShowEvent()
    one.showEvent(a0)
    a0 = QShowEvent()
    other.showEvent(a0)

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QRubberBand::resizeEvent(QResizeEvent *a0)
    a0 = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(a0)
    a0 = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(a0)

  def test_move_event(self) -> None:
    """What 'moveEvent' answers."""
    one, other = self.one, self.other
    #  void QRubberBand::moveEvent(QMoveEvent *a0)
    a0 = QMoveEvent(QPoint(4, 3), QPoint(2, 1))
    one.moveEvent(a0)
    a0 = QMoveEvent(QPoint(25, 15), QPoint(4, 3))
    other.moveEvent(a0)

  def test_init_style_option(self) -> None:
    """What 'initStyleOption' answers."""
    one, other = self.one, self.other
    #  void QRubberBand::initStyleOption(QStyleOptionRubberBand *option)
    #      const
    option = QStyleOptionRubberBand()
    one.initStyleOption(option)
    option = QStyleOptionRubberBand()
    other.initStyleOption(option)

class TestQRubberBandOfQt(TestQRubberBand):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
