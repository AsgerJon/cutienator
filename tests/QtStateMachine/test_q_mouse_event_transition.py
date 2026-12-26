"""
TestQMouseEventTransition asks each function of QMouseEventTransition what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QObject, QPointF, Qt
from cutienator.QtGui import QGuiApplication, QPainterPath
from cutienator.QtStateMachine import QMouseEventTransition, QState

from tests.charon_test import CharonTest


class TestQMouseEventTransition(CharonTest):
  """The functions of QMouseEventTransition."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMouseEventTransition()
    self.other = QMouseEventTransition()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QMouseEventTransition::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QMouseEventTransition.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QMouseEventTransition.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QMouseEventTransition.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QMouseEventTransition.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QMouseEventTransition::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_button(self) -> None:
    """What 'button' answers."""
    one, other = self.one, self.other
    #  Qt::MouseButton QMouseEventTransition::button() const
    self.assertAnswer(one.button(), Qt.MouseButton.NoButton)
    self.assertAnswer(other.button(), Qt.MouseButton.NoButton)

  def test_modifier_mask(self) -> None:
    """What 'modifierMask' answers."""
    one, other = self.one, self.other
    #  Qt::KeyboardModifiers QMouseEventTransition::modifierMask() const
    self.assertAnswer(one.modifierMask(), Qt.KeyboardModifiers.NoModifier)
    self.assertAnswer(other.modifierMask(), Qt.KeyboardModifiers.NoModifier)

  def test_hit_test_path(self) -> None:
    """What 'hitTestPath' answers."""
    one, other = self.one, self.other
    #  QPainterPath QMouseEventTransition::hitTestPath() const
    given = one.hitTestPath()
    self.assertIs(type(given), QPainterPath)
    given = other.hitTestPath()
    self.assertIs(type(given), QPainterPath)

  def test_set_button(self) -> None:
    """What 'setButton' answers."""
    one, other = self.one, self.other
    #  void QMouseEventTransition::setButton(Qt::MouseButton button)
    one.setButton(Qt.MouseButton.LeftButton)
    self.assertAnswer(one.button(), Qt.MouseButton.LeftButton)
    other.setButton(Qt.MouseButton.MouseButtonMask)
    self.assertAnswer(other.button(), Qt.MouseButton.MouseButtonMask)

  def test_set_modifier_mask(self) -> None:
    """What 'setModifierMask' answers."""
    one, other = self.one, self.other
    #  void QMouseEventTransition::setModifierMask(Qt::KeyboardModifiers
    #      modifiers)
    one.setModifierMask(Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(one.modifierMask(), Qt.KeyboardModifiers.ShiftModifier)
    other.setModifierMask(Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertAnswer(
        other.modifierMask(), Qt.KeyboardModifiers.KeyboardModifierMask)

  def test_set_hit_test_path(self) -> None:
    """What 'setHitTestPath' answers."""
    one, other = self.one, self.other
    #  void QMouseEventTransition::setHitTestPath(const QPainterPath &path)
    one.setHitTestPath(QPainterPath(QPointF(1.5, -2.0)))
    other.setHitTestPath(QPainterPath(QPointF(4.0, 0.5)))

  def test_made(self) -> None:
    """What a new QMouseEventTransition answers."""
    #  QMouseEventTransition::QMouseEventTransition(QState *sourceState)
    sourceState = QState()
    made = QMouseEventTransition(sourceState)
    sourceState2 = QState()
    made = QMouseEventTransition(sourceState2)
    made = QMouseEventTransition()
    #  QMouseEventTransition::QMouseEventTransition(QObject *object,
    #      QEvent::Type type, Qt::MouseButton button, QState *sourceState)
    object3 = QObject()
    sourceState3 = QState()
    made = QMouseEventTransition(
        object3, QEvent.Type.Timer, Qt.MouseButton.LeftButton, sourceState3)
    self.assertAnswer(made.button(), Qt.MouseButton.LeftButton)
    self.assertAnswer(made.eventType(), QEvent.Type.Timer)
    object4 = QObject()
    sourceState4 = QState()
    made = QMouseEventTransition(
        object4,
        QEvent.Type.MaxUser,
        Qt.MouseButton.MouseButtonMask,
        sourceState4)
    self.assertAnswer(made.button(), Qt.MouseButton.MouseButtonMask)
    self.assertAnswer(made.eventType(), QEvent.Type.MaxUser)
    object5 = QObject()
    made = QMouseEventTransition(
        object5, QEvent.Type.Timer, Qt.MouseButton.LeftButton)
    self.assertAnswer(made.button(), Qt.MouseButton.LeftButton)
    self.assertAnswer(made.eventType(), QEvent.Type.Timer)

  def test_on_transition(self) -> None:
    """What 'onTransition' answers."""
    one, other = self.one, self.other
    #  void QMouseEventTransition::onTransition(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.onTransition(event)
    event = QEvent(QEvent.Type.Leave)
    other.onTransition(event)

  def test_event_test(self) -> None:
    """What 'eventTest' answers."""
    one, other = self.one, self.other
    #  bool QMouseEventTransition::eventTest(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventTest(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventTest(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventTest(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventTest(event), False)

class TestQMouseEventTransitionOfQt(TestQMouseEventTransition):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
