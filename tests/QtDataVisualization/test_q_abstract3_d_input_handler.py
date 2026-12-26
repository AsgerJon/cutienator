"""
TestQAbstract3DInputHandler asks each function of QAbstract3DInputHandler
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QObject, QPoint, QPointF, Qt
from cutienator.QtDataVisualization import Q3DScene, QAbstract3DInputHandler
from cutienator.QtGui import QGuiApplication, QMouseEvent, QTouchEvent
from cutienator.QtGui import QWheelEvent

from tests.charon_test import CharonTest


class TestQAbstract3DInputHandler(CharonTest):
  """The functions of QAbstract3DInputHandler."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAbstract3DInputHandler()
    self.other = QAbstract3DInputHandler()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstract3DInputHandler::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QAbstract3DInputHandler.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QAbstract3DInputHandler.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QAbstract3DInputHandler.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstract3DInputHandler.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAbstract3DInputHandler::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_input_view(self) -> None:
    """What 'inputView' answers."""
    one, other = self.one, self.other
    #  InputView QAbstract3DInputHandler::inputView() const
    self.assertAnswer(
        one.inputView(), QAbstract3DInputHandler.InputView.InputViewNone)
    self.assertAnswer(
        other.inputView(), QAbstract3DInputHandler.InputView.InputViewNone)

  def test_input_position(self) -> None:
    """What 'inputPosition' answers."""
    one, other = self.one, self.other
    #  QPoint QAbstract3DInputHandler::inputPosition() const
    self.assertAnswer(one.inputPosition(), QPoint(0, 0))
    self.assertAnswer(other.inputPosition(), QPoint(0, 0))

  def test_scene(self) -> None:
    """What 'scene' answers."""
    one, other = self.one, self.other
    #  Q3DScene *QAbstract3DInputHandler::scene() const
    self.assertIsNone(one.scene())
    self.assertIsNone(other.scene())

  def test_prev_distance(self) -> None:
    """What 'prevDistance' answers."""
    one, other = self.one, self.other
    #  int QAbstract3DInputHandler::prevDistance() const
    self.assertAnswer(one.prevDistance(), 0)
    self.assertAnswer(other.prevDistance(), 0)

  def test_previous_input_pos(self) -> None:
    """What 'previousInputPos' answers."""
    one, other = self.one, self.other
    #  QPoint QAbstract3DInputHandler::previousInputPos() const
    self.assertAnswer(one.previousInputPos(), QPoint(0, 0))
    self.assertAnswer(other.previousInputPos(), QPoint(0, 0))

  def test_set_input_view(self) -> None:
    """What 'setInputView' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DInputHandler::setInputView(InputView inputView)
    one.setInputView(QAbstract3DInputHandler.InputView.InputViewOnPrimary)
    self.assertAnswer(
        one.inputView(),
        QAbstract3DInputHandler.InputView.InputViewOnPrimary)
    other.setInputView(
        QAbstract3DInputHandler.InputView.InputViewOnSecondary)
    self.assertAnswer(
        other.inputView(),
        QAbstract3DInputHandler.InputView.InputViewOnSecondary)

  def test_set_input_position(self) -> None:
    """What 'setInputPosition' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DInputHandler::setInputPosition(const QPoint &position)
    one.setInputPosition(QPoint(3, -4))
    self.assertAnswer(one.inputPosition(), QPoint(3, -4))
    other.setInputPosition(QPoint(-7, 5))
    self.assertAnswer(other.inputPosition(), QPoint(-7, 5))

  def test_set_scene(self) -> None:
    """What 'setScene' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DInputHandler::setScene(Q3DScene *scene)
    scene = Q3DScene()
    one.setScene(scene)
    scene2 = Q3DScene()
    other.setScene(scene2)

  def test_set_prev_distance(self) -> None:
    """What 'setPrevDistance' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DInputHandler::setPrevDistance(int distance)
    one.setPrevDistance(2)
    self.assertAnswer(one.prevDistance(), 2)
    other.setPrevDistance(3)
    self.assertAnswer(other.prevDistance(), 3)

  def test_set_previous_input_pos(self) -> None:
    """What 'setPreviousInputPos' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DInputHandler::setPreviousInputPos(const QPoint
    #      &position)
    one.setPreviousInputPos(QPoint(3, -4))
    self.assertAnswer(one.previousInputPos(), QPoint(3, -4))
    other.setPreviousInputPos(QPoint(-7, 5))
    self.assertAnswer(other.previousInputPos(), QPoint(-7, 5))

  def test_made(self) -> None:
    """What a new QAbstract3DInputHandler answers."""
    #  QAbstract3DInputHandler::QAbstract3DInputHandler(QObject *parent)
    parent = QObject()
    made = QAbstract3DInputHandler(parent)
    parent2 = QObject()
    made = QAbstract3DInputHandler(parent2)
    made = QAbstract3DInputHandler()

  def test_mouse_double_click_event(self) -> None:
    """What 'mouseDoubleClickEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DInputHandler::mouseDoubleClickEvent(QMouseEvent
    #      *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseDoubleClickEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseDoubleClickEvent(event)

  def test_touch_event(self) -> None:
    """What 'touchEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DInputHandler::touchEvent(QTouchEvent *event)
    event = QTouchEvent(QEvent.Type.TouchBegin)
    one.touchEvent(event)
    event = QTouchEvent(QEvent.Type.TouchEnd)
    other.touchEvent(event)

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DInputHandler::mousePressEvent(QMouseEvent *event,
    #      const QPoint &mousePos)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mousePressEvent(event, QPoint(3, -4))
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mousePressEvent(event, QPoint(-7, 5))

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DInputHandler::mouseReleaseEvent(QMouseEvent *event,
    #      const QPoint &mousePos)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseReleaseEvent(event, QPoint(3, -4))
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseReleaseEvent(event, QPoint(-7, 5))

  def test_wheel_event(self) -> None:
    """What 'wheelEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DInputHandler::wheelEvent(QWheelEvent *event)
    event = QWheelEvent(
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPoint(0, 0),
        QPoint(0, 120),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    one.wheelEvent(event)
    event = QWheelEvent(
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        QPoint(0, 0),
        QPoint(0, -240),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    other.wheelEvent(event)

  def test_position_changed(self) -> None:
    """What 'positionChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DInputHandler::positionChanged(const QPoint &position)
    self.assertEmits(one.positionChanged, (QPoint(3, -4),), (QPoint(3, -4),))
    self.assertEmits(
        other.positionChanged, (QPoint(-7, 5),), (QPoint(-7, 5),))

  def test_input_view_changed(self) -> None:
    """What 'inputViewChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DInputHandler::inputViewChanged(
    #      QAbstract3DInputHandler::InputView view)
    self.assertEmits(
        one.inputViewChanged,
        (QAbstract3DInputHandler.InputView.InputViewOnPrimary,),
        (QAbstract3DInputHandler.InputView.InputViewOnPrimary,))
    self.assertEmits(
        other.inputViewChanged,
        (QAbstract3DInputHandler.InputView.InputViewOnSecondary,),
        (QAbstract3DInputHandler.InputView.InputViewOnSecondary,))

  def test_scene_changed(self) -> None:
    """What 'sceneChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DInputHandler::sceneChanged(Q3DScene *scene)
    scene = Q3DScene()
    self.assertEmits(one.sceneChanged, (scene,), (scene,))
    scene2 = Q3DScene()
    self.assertEmits(other.sceneChanged, (scene2,), (scene2,))

class TestQAbstract3DInputHandlerOfQt(TestQAbstract3DInputHandler):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
