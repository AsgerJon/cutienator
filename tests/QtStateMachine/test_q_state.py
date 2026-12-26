"""
TestQState asks each function of QState what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QObject, QVariant
from cutienator.QtGui import QGuiApplication
from cutienator.QtStateMachine import QAbstractTransition, QEventTransition
from cutienator.QtStateMachine import QFinalState, QState

from tests.charon_test import CharonTest


class TestQState(CharonTest):
  """The functions of QState."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QState()
    self.other = QState()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QState::tr(const char *s, const char *c, int n)
    self.assertAnswer(QState.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QState.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QState.tr('Hello World'), 'Hello World')
    self.assertAnswer(QState.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QState::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_error_state(self) -> None:
    """What 'errorState' answers."""
    one, other = self.one, self.other
    #  QAbstractState *QState::errorState() const
    self.assertIsNone(one.errorState())
    self.assertIsNone(other.errorState())

  def test_transitions(self) -> None:
    """What 'transitions' answers."""
    one, other = self.one, self.other
    #  QList<QAbstractTransition *> QState::transitions() const
    self.assertEqual(len(one.transitions()), 0)
    self.assertEqual(len(other.transitions()), 0)

  def test_initial_state(self) -> None:
    """What 'initialState' answers."""
    one, other = self.one, self.other
    #  QAbstractState *QState::initialState() const
    self.assertIsNone(one.initialState())
    self.assertIsNone(other.initialState())

  def test_child_mode(self) -> None:
    """What 'childMode' answers."""
    one, other = self.one, self.other
    #  ChildMode QState::childMode() const
    self.assertAnswer(one.childMode(), QState.ChildMode.ExclusiveStates)
    self.assertAnswer(other.childMode(), QState.ChildMode.ExclusiveStates)

  def test_set_error_state(self) -> None:
    """What 'setErrorState' answers."""
    one, other = self.one, self.other
    #  void QState::setErrorState(QAbstractState *state)
    state = QFinalState()
    one.setErrorState(state)
    state2 = QFinalState()
    other.setErrorState(state2)

  def test_set_initial_state(self) -> None:
    """What 'setInitialState' answers."""
    one, other = self.one, self.other
    #  void QState::setInitialState(QAbstractState *state)
    state = QFinalState()
    one.setInitialState(state)
    state2 = QFinalState()
    other.setInitialState(state2)

  def test_set_child_mode(self) -> None:
    """What 'setChildMode' answers."""
    one, other = self.one, self.other
    #  void QState::setChildMode(ChildMode mode)
    one.setChildMode(QState.ChildMode.ParallelStates)
    self.assertAnswer(one.childMode(), QState.ChildMode.ParallelStates)
    other.setChildMode(QState.ChildMode.ParallelStates)
    self.assertAnswer(other.childMode(), QState.ChildMode.ParallelStates)

  def test_made(self) -> None:
    """What a new QState answers."""
    #  QState::QState(QState *parent)
    parent = QState()
    made = QState(parent)
    parent2 = QState()
    made = QState(parent2)
    made = QState()
    #  QState::QState(ChildMode childMode, QState *parent)
    parent3 = QState()
    made = QState(QState.ChildMode.ParallelStates, parent3)
    self.assertAnswer(made.childMode(), QState.ChildMode.ParallelStates)
    parent4 = QState()
    made = QState(QState.ChildMode.ParallelStates, parent4)
    self.assertAnswer(made.childMode(), QState.ChildMode.ParallelStates)
    made = QState(QState.ChildMode.ParallelStates)
    self.assertAnswer(made.childMode(), QState.ChildMode.ParallelStates)

  def test_add_transition(self) -> None:
    """What 'addTransition' answers."""
    one, other = self.one, self.other
    #  void QState::addTransition(QAbstractTransition *transition)
    transition = QEventTransition()
    one.addTransition(transition)
    self.assertEqual(len(one.transitions()), 1)
    self.assertEqual(len(one.children()), 1)
    transition2 = QEventTransition()
    other.addTransition(transition2)
    self.assertEqual(len(other.transitions()), 1)
    self.assertEqual(len(other.children()), 1)
    #  QSignalTransition *QState::addTransition(const QObject *sender, const
    #      char *signal, QAbstractState *target)
    sender = QObject()
    target = QFinalState()
    self.assertIsNone(one.addTransition(sender, 'Hello World', target))
    sender2 = QObject()
    target2 = QFinalState()
    self.assertIsNone(other.addTransition(sender2, 'abcdefgh', target2))
    #  QAbstractTransition *QState::addTransition(QAbstractState *target)
    target3 = QFinalState()
    self.assertIs(type(one.addTransition(target3)), QAbstractTransition)
    self.assertEqual(len(one.transitions()), 2)
    self.assertEqual(len(one.children()), 2)
    target4 = QFinalState()
    self.assertIs(type(other.addTransition(target4)), QAbstractTransition)
    self.assertEqual(len(other.transitions()), 2)
    self.assertEqual(len(other.children()), 2)

  def test_remove_transition(self) -> None:
    """What 'removeTransition' answers."""
    one, other = self.one, self.other
    #  void QState::removeTransition(QAbstractTransition *transition)
    transition = QEventTransition()
    one.removeTransition(transition)
    transition2 = QEventTransition()
    other.removeTransition(transition2)

  def test_assign_property(self) -> None:
    """What 'assignProperty' answers."""
    one, other = self.one, self.other
    #  void QState::assignProperty(QObject *object, const char *name, const
    #      QVariant &value)
    object = QObject()
    one.assignProperty(object, 'Hello World', QVariant(5))
    object2 = QObject()
    other.assignProperty(object2, 'abcdefgh', QVariant('12'))

  def test_on_entry(self) -> None:
    """What 'onEntry' answers."""
    one, other = self.one, self.other
    #  void QState::onEntry(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.onEntry(event)
    event = QEvent(QEvent.Type.Leave)
    other.onEntry(event)

  def test_on_exit(self) -> None:
    """What 'onExit' answers."""
    one, other = self.one, self.other
    #  void QState::onExit(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.onExit(event)
    event = QEvent(QEvent.Type.Leave)
    other.onExit(event)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QState::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), False)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), False)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), False)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), False)

class TestQStateOfQt(TestQState):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
