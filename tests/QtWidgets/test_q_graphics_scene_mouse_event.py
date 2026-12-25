"""
TestQGraphicsSceneMouseEvent asks each function of QGraphicsSceneMouseEvent
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QPoint, QPointF, Qt
from cutienator.QtWidgets import QApplication, QGraphicsSceneMouseEvent

from tests.charon_test import CharonTest


class TestQGraphicsSceneMouseEvent(CharonTest):
  """The functions of QGraphicsSceneMouseEvent."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMousePress)
    self.other = QGraphicsSceneMouseEvent(
        QEvent.Type.GraphicsSceneMouseRelease)

  def test_pos(self) -> None:
    """What 'pos' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsSceneMouseEvent::pos() const
    self.assertAnswer(one.pos(), QPointF(0.0, 0.0))
    self.assertAnswer(other.pos(), QPointF(0.0, 0.0))

  def test_scene_pos(self) -> None:
    """What 'scenePos' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsSceneMouseEvent::scenePos() const
    self.assertAnswer(one.scenePos(), QPointF(0.0, 0.0))
    self.assertAnswer(other.scenePos(), QPointF(0.0, 0.0))

  def test_screen_pos(self) -> None:
    """What 'screenPos' answers."""
    one, other = self.one, self.other
    #  QPoint QGraphicsSceneMouseEvent::screenPos() const
    self.assertAnswer(one.screenPos(), QPoint(0, 0))
    self.assertAnswer(other.screenPos(), QPoint(0, 0))

  def test_button_down_pos(self) -> None:
    """What 'buttonDownPos' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsSceneMouseEvent::buttonDownPos(Qt::MouseButton
    #      button) const
    self.assertAnswer(
        one.buttonDownPos(Qt.MouseButton.LeftButton), QPointF(0.0, 0.0))
    self.assertAnswer(
        other.buttonDownPos(Qt.MouseButton.MouseButtonMask),
        QPointF(0.0, 0.0))

  def test_button_down_scene_pos(self) -> None:
    """What 'buttonDownScenePos' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsSceneMouseEvent::buttonDownScenePos(Qt::MouseButton
    #      button) const
    self.assertAnswer(
        one.buttonDownScenePos(Qt.MouseButton.LeftButton), QPointF(0.0, 0.0))
    self.assertAnswer(
        other.buttonDownScenePos(Qt.MouseButton.MouseButtonMask),
        QPointF(0.0, 0.0))

  def test_button_down_screen_pos(self) -> None:
    """What 'buttonDownScreenPos' answers."""
    one, other = self.one, self.other
    #  QPoint QGraphicsSceneMouseEvent::buttonDownScreenPos(Qt::MouseButton
    #      button) const
    self.assertAnswer(
        one.buttonDownScreenPos(Qt.MouseButton.LeftButton), QPoint(0, 0))
    self.assertAnswer(
        other.buttonDownScreenPos(Qt.MouseButton.MouseButtonMask),
        QPoint(0, 0))

  def test_last_pos(self) -> None:
    """What 'lastPos' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsSceneMouseEvent::lastPos() const
    self.assertAnswer(one.lastPos(), QPointF(0.0, 0.0))
    self.assertAnswer(other.lastPos(), QPointF(0.0, 0.0))

  def test_last_scene_pos(self) -> None:
    """What 'lastScenePos' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsSceneMouseEvent::lastScenePos() const
    self.assertAnswer(one.lastScenePos(), QPointF(0.0, 0.0))
    self.assertAnswer(other.lastScenePos(), QPointF(0.0, 0.0))

  def test_last_screen_pos(self) -> None:
    """What 'lastScreenPos' answers."""
    one, other = self.one, self.other
    #  QPoint QGraphicsSceneMouseEvent::lastScreenPos() const
    self.assertAnswer(one.lastScreenPos(), QPoint(0, 0))
    self.assertAnswer(other.lastScreenPos(), QPoint(0, 0))

  def test_buttons(self) -> None:
    """What 'buttons' answers."""
    one, other = self.one, self.other
    #  Qt::MouseButtons QGraphicsSceneMouseEvent::buttons() const
    self.assertAnswer(one.buttons(), Qt.MouseButtons.NoButton)
    self.assertAnswer(other.buttons(), Qt.MouseButtons.NoButton)

  def test_button(self) -> None:
    """What 'button' answers."""
    one, other = self.one, self.other
    #  Qt::MouseButton QGraphicsSceneMouseEvent::button() const
    self.assertAnswer(one.button(), Qt.MouseButton.NoButton)
    self.assertAnswer(other.button(), Qt.MouseButton.NoButton)

  def test_modifiers(self) -> None:
    """What 'modifiers' answers."""
    one, other = self.one, self.other
    #  Qt::KeyboardModifiers QGraphicsSceneMouseEvent::modifiers() const
    self.assertAnswer(one.modifiers(), Qt.KeyboardModifiers.NoModifier)
    self.assertAnswer(other.modifiers(), Qt.KeyboardModifiers.NoModifier)

  def test_source(self) -> None:
    """What 'source' answers."""
    one, other = self.one, self.other
    #  Qt::MouseEventSource QGraphicsSceneMouseEvent::source() const
    self.assertAnswer(
        one.source(), Qt.MouseEventSource.MouseEventNotSynthesized)
    self.assertAnswer(
        other.source(), Qt.MouseEventSource.MouseEventNotSynthesized)

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  Qt::MouseEventFlags QGraphicsSceneMouseEvent::flags() const
    self.assertAnswer(one.flags(), Qt.MouseEventFlags.NoMouseEventFlag)
    self.assertAnswer(other.flags(), Qt.MouseEventFlags.NoMouseEventFlag)

  def test_set_pos(self) -> None:
    """What 'setPos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneMouseEvent::setPos(const QPointF &pos)
    one.setPos(QPointF(1.5, -2.0))
    self.assertAnswer(one.pos(), QPointF(1.5, -2.0))
    other.setPos(QPointF(-0.75, 3.25))
    self.assertAnswer(other.pos(), QPointF(-0.75, 3.25))

  def test_set_scene_pos(self) -> None:
    """What 'setScenePos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneMouseEvent::setScenePos(const QPointF &pos)
    one.setScenePos(QPointF(1.5, -2.0))
    self.assertAnswer(one.scenePos(), QPointF(1.5, -2.0))
    other.setScenePos(QPointF(-0.75, 3.25))
    self.assertAnswer(other.scenePos(), QPointF(-0.75, 3.25))

  def test_set_screen_pos(self) -> None:
    """What 'setScreenPos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneMouseEvent::setScreenPos(const QPoint &pos)
    one.setScreenPos(QPoint(3, -4))
    self.assertAnswer(one.screenPos(), QPoint(3, -4))
    other.setScreenPos(QPoint(-7, 5))
    self.assertAnswer(other.screenPos(), QPoint(-7, 5))

  def test_set_button_down_pos(self) -> None:
    """What 'setButtonDownPos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneMouseEvent::setButtonDownPos(Qt::MouseButton
    #      button, const QPointF &pos)
    one.setButtonDownPos(Qt.MouseButton.LeftButton, QPointF(1.5, -2.0))
    other.setButtonDownPos(
        Qt.MouseButton.MouseButtonMask, QPointF(-0.75, 3.25))

  def test_set_button_down_scene_pos(self) -> None:
    """What 'setButtonDownScenePos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneMouseEvent::setButtonDownScenePos(Qt::MouseButton
    #      button, const QPointF &pos)
    one.setButtonDownScenePos(Qt.MouseButton.LeftButton, QPointF(1.5, -2.0))
    other.setButtonDownScenePos(
        Qt.MouseButton.MouseButtonMask, QPointF(-0.75, 3.25))

  def test_set_button_down_screen_pos(self) -> None:
    """What 'setButtonDownScreenPos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneMouseEvent::setButtonDownScreenPos(Qt::MouseButton
    #      button, const QPoint &pos)
    one.setButtonDownScreenPos(Qt.MouseButton.LeftButton, QPoint(3, -4))
    other.setButtonDownScreenPos(
        Qt.MouseButton.MouseButtonMask, QPoint(-7, 5))

  def test_set_last_pos(self) -> None:
    """What 'setLastPos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneMouseEvent::setLastPos(const QPointF &pos)
    one.setLastPos(QPointF(1.5, -2.0))
    self.assertAnswer(one.lastPos(), QPointF(1.5, -2.0))
    other.setLastPos(QPointF(-0.75, 3.25))
    self.assertAnswer(other.lastPos(), QPointF(-0.75, 3.25))

  def test_set_last_scene_pos(self) -> None:
    """What 'setLastScenePos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneMouseEvent::setLastScenePos(const QPointF &pos)
    one.setLastScenePos(QPointF(1.5, -2.0))
    self.assertAnswer(one.lastScenePos(), QPointF(1.5, -2.0))
    other.setLastScenePos(QPointF(-0.75, 3.25))
    self.assertAnswer(other.lastScenePos(), QPointF(-0.75, 3.25))

  def test_set_last_screen_pos(self) -> None:
    """What 'setLastScreenPos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneMouseEvent::setLastScreenPos(const QPoint &pos)
    one.setLastScreenPos(QPoint(3, -4))
    self.assertAnswer(one.lastScreenPos(), QPoint(3, -4))
    other.setLastScreenPos(QPoint(-7, 5))
    self.assertAnswer(other.lastScreenPos(), QPoint(-7, 5))

  def test_set_buttons(self) -> None:
    """What 'setButtons' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneMouseEvent::setButtons(Qt::MouseButtons buttons)
    one.setButtons(Qt.MouseButtons.LeftButton)
    self.assertAnswer(one.buttons(), Qt.MouseButtons.LeftButton)
    other.setButtons(Qt.MouseButtons.MouseButtonMask)
    self.assertAnswer(other.buttons(), Qt.MouseButtons.MouseButtonMask)

  def test_set_button(self) -> None:
    """What 'setButton' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneMouseEvent::setButton(Qt::MouseButton button)
    one.setButton(Qt.MouseButton.LeftButton)
    self.assertAnswer(one.button(), Qt.MouseButton.LeftButton)
    other.setButton(Qt.MouseButton.MouseButtonMask)
    self.assertAnswer(other.button(), Qt.MouseButton.MouseButtonMask)

  def test_set_modifiers(self) -> None:
    """What 'setModifiers' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneMouseEvent::setModifiers(Qt::KeyboardModifiers
    #      modifiers)
    one.setModifiers(Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(one.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    other.setModifiers(Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertAnswer(
        other.modifiers(), Qt.KeyboardModifiers.KeyboardModifierMask)

  def test_set_source(self) -> None:
    """What 'setSource' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneMouseEvent::setSource(Qt::MouseEventSource source)
    one.setSource(Qt.MouseEventSource.MouseEventSynthesizedBySystem)
    self.assertAnswer(
        one.source(), Qt.MouseEventSource.MouseEventSynthesizedBySystem)
    other.setSource(Qt.MouseEventSource.MouseEventSynthesizedByApplication)
    self.assertAnswer(
        other.source(),
        Qt.MouseEventSource.MouseEventSynthesizedByApplication)

  def test_set_flags(self) -> None:
    """What 'setFlags' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneMouseEvent::setFlags(Qt::MouseEventFlags a0)
    one.setFlags(Qt.MouseEventFlags.MouseEventCreatedDoubleClick)
    self.assertAnswer(
        one.flags(), Qt.MouseEventFlags.MouseEventCreatedDoubleClick)
    other.setFlags(Qt.MouseEventFlags.MouseEventFlagMask)
    self.assertAnswer(other.flags(), Qt.MouseEventFlags.MouseEventFlagMask)

  def test_made(self) -> None:
    """What a new QGraphicsSceneMouseEvent answers."""
    #  QGraphicsSceneMouseEvent::QGraphicsSceneMouseEvent(Type type)
    made = QGraphicsSceneMouseEvent(QEvent.Type.Timer)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    made = QGraphicsSceneMouseEvent(QEvent.Type.MaxUser)
    self.assertAnswer(made.type(), QEvent.Type.MaxUser)
    made = QGraphicsSceneMouseEvent()
    self.assertAnswer(made.type(), QEvent.Type.NULL)
