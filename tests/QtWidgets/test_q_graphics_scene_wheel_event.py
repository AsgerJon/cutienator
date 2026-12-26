"""
TestQGraphicsSceneWheelEvent asks each function of QGraphicsSceneWheelEvent
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QPoint, QPointF, Qt
from cutienator.QtWidgets import QApplication, QGraphicsSceneWheelEvent

from tests.charon_test import CharonTest


class TestQGraphicsSceneWheelEvent(CharonTest):
  """The functions of QGraphicsSceneWheelEvent."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsSceneWheelEvent(QEvent.Type.GraphicsSceneWheel)
    self.other = QGraphicsSceneWheelEvent(QEvent.Type.GraphicsSceneWheel)

  def test_pos(self) -> None:
    """What 'pos' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsSceneWheelEvent::pos() const
    self.assertAnswer(one.pos(), QPointF(0.0, 0.0))
    self.assertAnswer(other.pos(), QPointF(0.0, 0.0))

  def test_scene_pos(self) -> None:
    """What 'scenePos' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsSceneWheelEvent::scenePos() const
    self.assertAnswer(one.scenePos(), QPointF(0.0, 0.0))
    self.assertAnswer(other.scenePos(), QPointF(0.0, 0.0))

  def test_screen_pos(self) -> None:
    """What 'screenPos' answers."""
    one, other = self.one, self.other
    #  QPoint QGraphicsSceneWheelEvent::screenPos() const
    self.assertAnswer(one.screenPos(), QPoint(0, 0))
    self.assertAnswer(other.screenPos(), QPoint(0, 0))

  def test_buttons(self) -> None:
    """What 'buttons' answers."""
    one, other = self.one, self.other
    #  Qt::MouseButtons QGraphicsSceneWheelEvent::buttons() const
    self.assertAnswer(one.buttons(), Qt.MouseButtons.NoButton)
    self.assertAnswer(other.buttons(), Qt.MouseButtons.NoButton)

  def test_modifiers(self) -> None:
    """What 'modifiers' answers."""
    one, other = self.one, self.other
    #  Qt::KeyboardModifiers QGraphicsSceneWheelEvent::modifiers() const
    self.assertAnswer(one.modifiers(), Qt.KeyboardModifiers.NoModifier)
    self.assertAnswer(other.modifiers(), Qt.KeyboardModifiers.NoModifier)

  def test_delta(self) -> None:
    """What 'delta' answers."""
    one, other = self.one, self.other
    #  int QGraphicsSceneWheelEvent::delta() const
    self.assertAnswer(one.delta(), 0)
    self.assertAnswer(other.delta(), 0)

  def test_orientation(self) -> None:
    """What 'orientation' answers."""
    one, other = self.one, self.other
    #  Qt::Orientation QGraphicsSceneWheelEvent::orientation() const
    self.assertAnswer(one.orientation(), Qt.Orientation.Horizontal)
    self.assertAnswer(other.orientation(), Qt.Orientation.Horizontal)

  def test_phase(self) -> None:
    """What 'phase' answers."""
    one, other = self.one, self.other
    #  Qt::ScrollPhase QGraphicsSceneWheelEvent::phase() const
    self.assertAnswer(one.phase(), Qt.ScrollPhase.NoScrollPhase)
    self.assertAnswer(other.phase(), Qt.ScrollPhase.NoScrollPhase)

  def test_pixel_delta(self) -> None:
    """What 'pixelDelta' answers."""
    one, other = self.one, self.other
    #  QPoint QGraphicsSceneWheelEvent::pixelDelta() const
    self.assertAnswer(one.pixelDelta(), QPoint(0, 0))
    self.assertAnswer(other.pixelDelta(), QPoint(0, 0))

  def test_is_inverted(self) -> None:
    """What 'isInverted' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsSceneWheelEvent::isInverted() const
    self.assertAnswer(one.isInverted(), False)
    self.assertAnswer(other.isInverted(), False)

  def test_set_pos(self) -> None:
    """What 'setPos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneWheelEvent::setPos(const QPointF &pos)
    one.setPos(QPointF(1.5, -2.0))
    self.assertAnswer(one.pos(), QPointF(1.5, -2.0))
    other.setPos(QPointF(-0.75, 3.25))
    self.assertAnswer(other.pos(), QPointF(-0.75, 3.25))

  def test_set_scene_pos(self) -> None:
    """What 'setScenePos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneWheelEvent::setScenePos(const QPointF &pos)
    one.setScenePos(QPointF(1.5, -2.0))
    self.assertAnswer(one.scenePos(), QPointF(1.5, -2.0))
    other.setScenePos(QPointF(-0.75, 3.25))
    self.assertAnswer(other.scenePos(), QPointF(-0.75, 3.25))

  def test_set_screen_pos(self) -> None:
    """What 'setScreenPos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneWheelEvent::setScreenPos(const QPoint &pos)
    one.setScreenPos(QPoint(3, -4))
    self.assertAnswer(one.screenPos(), QPoint(3, -4))
    other.setScreenPos(QPoint(-7, 5))
    self.assertAnswer(other.screenPos(), QPoint(-7, 5))

  def test_set_buttons(self) -> None:
    """What 'setButtons' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneWheelEvent::setButtons(Qt::MouseButtons buttons)
    one.setButtons(Qt.MouseButtons.LeftButton)
    self.assertAnswer(one.buttons(), Qt.MouseButtons.LeftButton)
    other.setButtons(Qt.MouseButtons.MouseButtonMask)
    self.assertAnswer(other.buttons(), Qt.MouseButtons.MouseButtonMask)

  def test_set_modifiers(self) -> None:
    """What 'setModifiers' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneWheelEvent::setModifiers(Qt::KeyboardModifiers
    #      modifiers)
    one.setModifiers(Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(one.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    other.setModifiers(Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertAnswer(
        other.modifiers(), Qt.KeyboardModifiers.KeyboardModifierMask)

  def test_set_delta(self) -> None:
    """What 'setDelta' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneWheelEvent::setDelta(int delta)
    one.setDelta(2)
    self.assertAnswer(one.delta(), 2)
    other.setDelta(3)
    self.assertAnswer(other.delta(), 3)

  def test_set_orientation(self) -> None:
    """What 'setOrientation' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneWheelEvent::setOrientation(Qt::Orientation
    #      orientation)
    one.setOrientation(Qt.Orientation.Horizontal)
    other.setOrientation(Qt.Orientation.Vertical)
    self.assertAnswer(other.orientation(), Qt.Orientation.Vertical)

  def test_set_phase(self) -> None:
    """What 'setPhase' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneWheelEvent::setPhase(Qt::ScrollPhase scrollPhase)
    one.setPhase(Qt.ScrollPhase.ScrollBegin)
    self.assertAnswer(one.phase(), Qt.ScrollPhase.ScrollBegin)
    other.setPhase(Qt.ScrollPhase.ScrollMomentum)
    self.assertAnswer(other.phase(), Qt.ScrollPhase.ScrollMomentum)

  def test_set_pixel_delta(self) -> None:
    """What 'setPixelDelta' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneWheelEvent::setPixelDelta(QPoint delta)
    one.setPixelDelta(QPoint(3, -4))
    self.assertAnswer(one.pixelDelta(), QPoint(3, -4))
    other.setPixelDelta(QPoint(-7, 5))
    self.assertAnswer(other.pixelDelta(), QPoint(-7, 5))

  def test_set_inverted(self) -> None:
    """What 'setInverted' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneWheelEvent::setInverted(bool inverted)
    one.setInverted(True)
    self.assertAnswer(one.isInverted(), True)
    other.setInverted(False)

  def test_made(self) -> None:
    """What a new QGraphicsSceneWheelEvent answers."""
    #  QGraphicsSceneWheelEvent::QGraphicsSceneWheelEvent(Type type)
    made = QGraphicsSceneWheelEvent(QEvent.Type.Timer)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    made = QGraphicsSceneWheelEvent(QEvent.Type.MaxUser)
    self.assertAnswer(made.type(), QEvent.Type.MaxUser)
    made = QGraphicsSceneWheelEvent()
    self.assertAnswer(made.type(), QEvent.Type.NULL)
