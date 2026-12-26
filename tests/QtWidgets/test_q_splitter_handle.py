"""
TestQSplitterHandle asks each function of QSplitterHandle what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QPointF, QRect, QSize, Qt
from cutienator.QtGui import QMouseEvent, QPaintEvent, QResizeEvent
from cutienator.QtWidgets import QApplication, QSplitter, QSplitterHandle

from tests.charon_test import CharonTest


class TestQSplitterHandle(CharonTest):
  """The functions of QSplitterHandle."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSplitterHandle(Qt.Orientation.Horizontal, QSplitter())
    self.other = QSplitterHandle(Qt.Orientation.Vertical, QSplitter())

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QSplitterHandle::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QSplitterHandle.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QSplitterHandle.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSplitterHandle.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSplitterHandle.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QSplitterHandle::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_orientation(self) -> None:
    """What 'orientation' answers."""
    one, other = self.one, self.other
    #  Qt::Orientation QSplitterHandle::orientation() const
    self.assertAnswer(one.orientation(), Qt.Orientation.Horizontal)
    self.assertAnswer(other.orientation(), Qt.Orientation.Vertical)

  def test_opaque_resize(self) -> None:
    """What 'opaqueResize' answers."""
    one, other = self.one, self.other
    #  bool QSplitterHandle::opaqueResize() const
    self.assertAnswer(one.opaqueResize(), True)
    self.assertAnswer(other.opaqueResize(), True)

  def test_splitter(self) -> None:
    """What 'splitter' answers."""
    one, other = self.one, self.other
    #  QSplitter *QSplitterHandle::splitter() const
    self.assertIs(type(one.splitter()), QSplitter)
    self.assertIs(type(other.splitter()), QSplitter)

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QSplitterHandle::sizeHint() const
    self.assertAnswer(one.sizeHint(), QSize(4, 4))
    self.assertAnswer(other.sizeHint(), QSize(4, 4))

  def test_set_orientation(self) -> None:
    """What 'setOrientation' answers."""
    one, other = self.one, self.other
    #  void QSplitterHandle::setOrientation(Qt::Orientation o)
    one.setOrientation(Qt.Orientation.Horizontal)
    other.setOrientation(Qt.Orientation.Vertical)

  def test_made(self) -> None:
    """What a new QSplitterHandle answers."""
    #  QSplitterHandle::QSplitterHandle(Qt::Orientation o, QSplitter *parent)
    parent3 = QSplitter()
    made = QSplitterHandle(Qt.Orientation.Horizontal, parent3)
    parent4 = QSplitter()
    made = QSplitterHandle(Qt.Orientation.Vertical, parent4)
    self.assertAnswer(made.orientation(), Qt.Orientation.Vertical)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QSplitterHandle::paintEvent(QPaintEvent *a0)
    a0 = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(a0)
    a0 = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(a0)

  def test_mouse_move_event(self) -> None:
    """What 'mouseMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QSplitterHandle::mouseMoveEvent(QMouseEvent *a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseMoveEvent(a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseMoveEvent(a0)

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QSplitterHandle::mousePressEvent(QMouseEvent *a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mousePressEvent(a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mousePressEvent(a0)

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QSplitterHandle::mouseReleaseEvent(QMouseEvent *a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseReleaseEvent(a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseReleaseEvent(a0)

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QSplitterHandle::resizeEvent(QResizeEvent *a0)
    a0 = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(a0)
    a0 = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(a0)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QSplitterHandle::event(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), True)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), True)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), True)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), True)

  def test_move_splitter(self) -> None:
    """What 'moveSplitter' answers."""
    one, other = self.one, self.other
    #  void QSplitterHandle::moveSplitter(int p)
    one.moveSplitter(2)
    self.assertAnswer(one.frameGeometry(), QRect(0, 0, 0, 480))
    self.assertAnswer(one.geometry(), QRect(0, 0, 0, 480))
    self.assertAnswer(one.frameSize(), QSize(0, 480))
    self.assertAnswer(one.size(), QSize(0, 480))
    self.assertAnswer(one.width(), 0)
    self.assertAnswer(one.height(), 480)
    self.assertAnswer(one.rect(), QRect(0, 0, 0, 480))
    self.assertAnswer(one.contentsRect(), QRect(0, 0, 0, 480))
    self.assertAnswer(one.widthMM(), 0)
    other.moveSplitter(3)
    self.assertAnswer(other.frameGeometry(), QRect(0, 0, 0, 480))
    self.assertAnswer(other.geometry(), QRect(0, 0, 0, 480))
    self.assertAnswer(other.frameSize(), QSize(0, 480))
    self.assertAnswer(other.size(), QSize(0, 480))
    self.assertAnswer(other.width(), 0)
    self.assertAnswer(other.height(), 480)
    self.assertAnswer(other.rect(), QRect(0, 0, 0, 480))
    self.assertAnswer(other.contentsRect(), QRect(0, 0, 0, 480))
    self.assertAnswer(other.widthMM(), 0)

  def test_closest_legal_position(self) -> None:
    """What 'closestLegalPosition' answers."""
    one, other = self.one, self.other
    #  int QSplitterHandle::closestLegalPosition(int p)
    self.assertAnswer(one.closestLegalPosition(2), 0)
    self.assertAnswer(other.closestLegalPosition(3), 0)

class TestQSplitterHandleOfQt(TestQSplitterHandle):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
