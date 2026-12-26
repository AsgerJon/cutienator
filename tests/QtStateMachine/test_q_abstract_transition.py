"""
TestQAbstractTransition asks each function of QAbstractTransition what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QList, QPauseAnimation
from cutienator.QtGui import QGuiApplication
from cutienator.QtStateMachine import QAbstractState, QAbstractTransition
from cutienator.QtStateMachine import QEventTransition, QFinalState

from tests.charon_test import CharonTest


class TestQAbstractTransition(CharonTest):
  """The functions of QAbstractTransition."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QEventTransition()
    self.other = QEventTransition()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstractTransition::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAbstractTransition.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAbstractTransition.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractTransition.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractTransition.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAbstractTransition::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_source_state(self) -> None:
    """What 'sourceState' answers."""
    one, other = self.one, self.other
    #  QState *QAbstractTransition::sourceState() const
    self.assertIsNone(one.sourceState())
    self.assertIsNone(other.sourceState())

  def test_target_state(self) -> None:
    """What 'targetState' answers."""
    one, other = self.one, self.other
    #  QAbstractState *QAbstractTransition::targetState() const
    self.assertIsNone(one.targetState())
    self.assertIsNone(other.targetState())

  def test_target_states(self) -> None:
    """What 'targetStates' answers."""
    one, other = self.one, self.other
    #  QList<QAbstractState *> QAbstractTransition::targetStates() const
    self.assertEqual(len(one.targetStates()), 0)
    self.assertEqual(len(other.targetStates()), 0)

  def test_transition_type(self) -> None:
    """What 'transitionType' answers."""
    one, other = self.one, self.other
    #  TransitionType QAbstractTransition::transitionType() const
    self.assertAnswer(
        one.transitionType(),
        QAbstractTransition.TransitionType.ExternalTransition)
    self.assertAnswer(
        other.transitionType(),
        QAbstractTransition.TransitionType.ExternalTransition)

  def test_machine(self) -> None:
    """What 'machine' answers."""
    one, other = self.one, self.other
    #  QStateMachine *QAbstractTransition::machine() const
    self.assertIsNone(one.machine())
    self.assertIsNone(other.machine())

  def test_animations(self) -> None:
    """What 'animations' answers."""
    one, other = self.one, self.other
    #  QList<QAbstractAnimation *> QAbstractTransition::animations() const
    self.assertEqual(len(one.animations()), 0)
    self.assertEqual(len(other.animations()), 0)

  def test_set_target_state(self) -> None:
    """What 'setTargetState' answers."""
    one, other = self.one, self.other
    #  void QAbstractTransition::setTargetState(QAbstractState *target)
    target = QFinalState()
    one.setTargetState(target)
    self.assertEqual(len(one.targetStates()), 1)
    target2 = QFinalState()
    other.setTargetState(target2)
    self.assertEqual(len(other.targetStates()), 1)

  def test_set_target_states(self) -> None:
    """What 'setTargetStates' answers."""
    one, other = self.one, self.other
    #  void QAbstractTransition::setTargetStates(const QList<QAbstractState
    #      *> &targets)
    one.setTargetStates(
        QList[QAbstractState]([QFinalState(), QFinalState()]))
    self.assertEqual(len(one.targetStates()), 2)
    other.setTargetStates(
        QList[QAbstractState]([QFinalState(), QFinalState()]))
    self.assertEqual(len(other.targetStates()), 2)

  def test_set_transition_type(self) -> None:
    """What 'setTransitionType' answers."""
    one, other = self.one, self.other
    #  void QAbstractTransition::setTransitionType(TransitionType type)
    one.setTransitionType(
        QAbstractTransition.TransitionType.InternalTransition)
    self.assertAnswer(
        one.transitionType(),
        QAbstractTransition.TransitionType.InternalTransition)
    other.setTransitionType(
        QAbstractTransition.TransitionType.InternalTransition)
    self.assertAnswer(
        other.transitionType(),
        QAbstractTransition.TransitionType.InternalTransition)

  def test_add_animation(self) -> None:
    """What 'addAnimation' answers."""
    one, other = self.one, self.other
    #  void QAbstractTransition::addAnimation(QAbstractAnimation *animation)
    animation = QPauseAnimation(100)
    one.addAnimation(animation)
    self.assertEqual(len(one.animations()), 1)
    animation2 = QPauseAnimation(250)
    other.addAnimation(animation2)
    self.assertEqual(len(other.animations()), 1)

  def test_remove_animation(self) -> None:
    """What 'removeAnimation' answers."""
    one, other = self.one, self.other
    #  void QAbstractTransition::removeAnimation(QAbstractAnimation
    #      *animation)
    animation = QPauseAnimation(100)
    one.removeAnimation(animation)
    animation2 = QPauseAnimation(250)
    other.removeAnimation(animation2)

  def test_event_test(self) -> None:
    """What 'eventTest' answers."""
    one, other = self.one, self.other
    #  bool QAbstractTransition::eventTest(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventTest(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventTest(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventTest(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventTest(event), False)

  def test_on_transition(self) -> None:
    """What 'onTransition' answers."""
    one, other = self.one, self.other
    #  void QAbstractTransition::onTransition(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.onTransition(event)
    event = QEvent(QEvent.Type.Leave)
    other.onTransition(event)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QAbstractTransition::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), False)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), False)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), False)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), False)

class TestQAbstractTransitionOfQt(TestQAbstractTransition):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
