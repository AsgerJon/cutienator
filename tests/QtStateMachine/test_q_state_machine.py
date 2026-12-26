"""
TestQStateMachine asks each function of QStateMachine what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QObject, QPauseAnimation
from cutienator.QtGui import QGuiApplication
from cutienator.QtStateMachine import QFinalState, QState, QStateMachine

from tests.charon_test import CharonTest


class TestQStateMachine(CharonTest):
  """The functions of QStateMachine."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStateMachine()
    self.other = QStateMachine()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QStateMachine::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QStateMachine.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QStateMachine.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QStateMachine.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QStateMachine.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QStateMachine::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  Error QStateMachine::error() const
    self.assertAnswer(one.error(), QStateMachine.Error.NoError)
    self.assertAnswer(other.error(), QStateMachine.Error.NoError)

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other = self.one, self.other
    #  QString QStateMachine::errorString() const
    self.assertAnswer(one.errorString(), '')
    self.assertAnswer(other.errorString(), '')

  def test_is_running(self) -> None:
    """What 'isRunning' answers."""
    one, other = self.one, self.other
    #  bool QStateMachine::isRunning() const
    self.assertAnswer(one.isRunning(), False)
    self.assertAnswer(other.isRunning(), False)

  def test_is_animated(self) -> None:
    """What 'isAnimated' answers."""
    one, other = self.one, self.other
    #  bool QStateMachine::isAnimated() const
    self.assertAnswer(one.isAnimated(), True)
    self.assertAnswer(other.isAnimated(), True)

  def test_default_animations(self) -> None:
    """What 'defaultAnimations' answers."""
    one, other = self.one, self.other
    #  QList<QAbstractAnimation *> QStateMachine::defaultAnimations() const
    self.assertEqual(len(one.defaultAnimations()), 0)
    self.assertEqual(len(other.defaultAnimations()), 0)

  def test_global_restore_policy(self) -> None:
    """What 'globalRestorePolicy' answers."""
    one, other = self.one, self.other
    #  QState::RestorePolicy QStateMachine::globalRestorePolicy() const
    self.assertAnswer(
        one.globalRestorePolicy(),
        QState.RestorePolicy.DontRestoreProperties)
    self.assertAnswer(
        other.globalRestorePolicy(),
        QState.RestorePolicy.DontRestoreProperties)

  def test_set_animated(self) -> None:
    """What 'setAnimated' answers."""
    one, other = self.one, self.other
    #  void QStateMachine::setAnimated(bool enabled)
    one.setAnimated(True)
    other.setAnimated(False)
    self.assertAnswer(other.isAnimated(), False)

  def test_set_global_restore_policy(self) -> None:
    """What 'setGlobalRestorePolicy' answers."""
    one, other = self.one, self.other
    #  void QStateMachine::setGlobalRestorePolicy(QState::RestorePolicy
    #      restorePolicy)
    one.setGlobalRestorePolicy(QState.RestorePolicy.RestoreProperties)
    self.assertAnswer(
        one.globalRestorePolicy(), QState.RestorePolicy.RestoreProperties)
    other.setGlobalRestorePolicy(QState.RestorePolicy.RestoreProperties)
    self.assertAnswer(
        other.globalRestorePolicy(), QState.RestorePolicy.RestoreProperties)

  def test_set_running(self) -> None:
    """What 'setRunning' answers."""
    one, other = self.one, self.other
    #  void QStateMachine::setRunning(bool running)
    one.setRunning(True)
    other.setRunning(False)

  def test_made(self) -> None:
    """What a new QStateMachine answers."""
    #  QStateMachine::QStateMachine(QObject *parent)
    parent = QObject()
    made = QStateMachine(parent)
    parent2 = QObject()
    made = QStateMachine(parent2)
    made = QStateMachine()
    #  QStateMachine::QStateMachine(QState::ChildMode childMode, QObject
    #      *parent)
    parent3 = QObject()
    made = QStateMachine(QState.ChildMode.ParallelStates, parent3)
    self.assertAnswer(made.childMode(), QState.ChildMode.ParallelStates)
    parent4 = QObject()
    made = QStateMachine(QState.ChildMode.ParallelStates, parent4)
    self.assertAnswer(made.childMode(), QState.ChildMode.ParallelStates)
    made = QStateMachine(QState.ChildMode.ParallelStates)
    self.assertAnswer(made.childMode(), QState.ChildMode.ParallelStates)

  def test_add_state(self) -> None:
    """What 'addState' answers."""
    one, other = self.one, self.other
    #  void QStateMachine::addState(QAbstractState *state)
    state = QFinalState()
    one.addState(state)
    self.assertEqual(len(one.children()), 1)
    state2 = QFinalState()
    other.addState(state2)
    self.assertEqual(len(other.children()), 1)

  def test_remove_state(self) -> None:
    """What 'removeState' answers."""
    one, other = self.one, self.other
    #  void QStateMachine::removeState(QAbstractState *state)
    state = QFinalState()
    one.removeState(state)
    state2 = QFinalState()
    other.removeState(state2)

  def test_clear_error(self) -> None:
    """What 'clearError' answers."""
    one, other = self.one, self.other
    #  void QStateMachine::clearError()
    one.clearError()
    other.clearError()

  def test_add_default_animation(self) -> None:
    """What 'addDefaultAnimation' answers."""
    one, other = self.one, self.other
    #  void QStateMachine::addDefaultAnimation(QAbstractAnimation *animation)
    animation = QPauseAnimation(100)
    one.addDefaultAnimation(animation)
    self.assertEqual(len(one.defaultAnimations()), 1)
    animation2 = QPauseAnimation(250)
    other.addDefaultAnimation(animation2)
    self.assertEqual(len(other.defaultAnimations()), 1)

  def test_remove_default_animation(self) -> None:
    """What 'removeDefaultAnimation' answers."""
    one, other = self.one, self.other
    #  void QStateMachine::removeDefaultAnimation(QAbstractAnimation
    #      *animation)
    animation = QPauseAnimation(100)
    one.removeDefaultAnimation(animation)
    animation2 = QPauseAnimation(250)
    other.removeDefaultAnimation(animation2)

  def test_post_event(self) -> None:
    """What 'postEvent' answers."""
    one, other = self.one, self.other
    #  void QStateMachine::postEvent(QEvent *event, EventPriority priority)
    event = QEvent(QEvent.Type.EnabledChange)
    one.postEvent(event, QStateMachine.EventPriority.HighPriority)
    event = QEvent(QEvent.Type.Leave)
    other.postEvent(event, QStateMachine.EventPriority.HighPriority)
    event = QEvent(QEvent.Type.EnabledChange)
    one.postEvent(event)

  def test_post_delayed_event(self) -> None:
    """What 'postDelayedEvent' answers."""
    one, other = self.one, self.other
    #  int QStateMachine::postDelayedEvent(QEvent *event, int delay)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.postDelayedEvent(event, 2), -1)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.postDelayedEvent(event, 3), -1)

  def test_cancel_delayed_event(self) -> None:
    """What 'cancelDelayedEvent' answers."""
    one, other = self.one, self.other
    #  bool QStateMachine::cancelDelayedEvent(int id)
    self.assertAnswer(one.cancelDelayedEvent(2), False)
    self.assertAnswer(other.cancelDelayedEvent(3), False)
    self.assertAnswer(one.cancelDelayedEvent(5), False)
    self.assertAnswer(other.cancelDelayedEvent(7), False)

  def test_event_filter(self) -> None:
    """What 'eventFilter' answers."""
    one, other = self.one, self.other
    #  bool QStateMachine::eventFilter(QObject *watched, QEvent *event)
    watched = QObject()
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(watched, event), False)
    watched2 = QObject()
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(watched2, event), False)
    watched3 = QObject()
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(watched3, event), False)
    watched4 = QObject()
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(watched4, event), False)

  def test_start(self) -> None:
    """What 'start' answers."""
    one, other = self.one, self.other
    #  void QStateMachine::start()
    one.start()
    other.start()

  def test_stop(self) -> None:
    """What 'stop' answers."""
    one, other = self.one, self.other
    #  void QStateMachine::stop()
    one.stop()
    other.stop()

  def test_running_changed(self) -> None:
    """What 'runningChanged' answers."""
    one, other = self.one, self.other
    #  void QStateMachine::runningChanged(bool running)
    self.assertEmits(one.runningChanged, (True,), (True,))
    self.assertEmits(other.runningChanged, (False,), (False,))

  def test_on_entry(self) -> None:
    """What 'onEntry' answers."""
    one, other = self.one, self.other
    #  void QStateMachine::onEntry(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.onEntry(event)
    event = QEvent(QEvent.Type.Leave)
    other.onEntry(event)

  def test_on_exit(self) -> None:
    """What 'onExit' answers."""
    one, other = self.one, self.other
    #  void QStateMachine::onExit(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.onExit(event)
    event = QEvent(QEvent.Type.Leave)
    other.onExit(event)

  def test_begin_select_transitions(self) -> None:
    """What 'beginSelectTransitions' answers."""
    one, other = self.one, self.other
    #  void QStateMachine::beginSelectTransitions(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.beginSelectTransitions(event)
    event = QEvent(QEvent.Type.Leave)
    other.beginSelectTransitions(event)

  def test_end_select_transitions(self) -> None:
    """What 'endSelectTransitions' answers."""
    one, other = self.one, self.other
    #  void QStateMachine::endSelectTransitions(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.endSelectTransitions(event)
    event = QEvent(QEvent.Type.Leave)
    other.endSelectTransitions(event)

  def test_begin_microstep(self) -> None:
    """What 'beginMicrostep' answers."""
    one, other = self.one, self.other
    #  void QStateMachine::beginMicrostep(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.beginMicrostep(event)
    event = QEvent(QEvent.Type.Leave)
    other.beginMicrostep(event)

  def test_end_microstep(self) -> None:
    """What 'endMicrostep' answers."""
    one, other = self.one, self.other
    #  void QStateMachine::endMicrostep(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.endMicrostep(event)
    event = QEvent(QEvent.Type.Leave)
    other.endMicrostep(event)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QStateMachine::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), False)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), False)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), False)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), False)

class TestQStateMachineOfQt(TestQStateMachine):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
