"""
TestQHistoryState asks each function of QHistoryState what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent
from cutienator.QtGui import QGuiApplication
from cutienator.QtStateMachine import QEventTransition, QFinalState
from cutienator.QtStateMachine import QHistoryState, QState

from tests.charon_test import CharonTest


class TestQHistoryState(CharonTest):
  """The functions of QHistoryState."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHistoryState()
    self.other = QHistoryState()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QHistoryState::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QHistoryState.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QHistoryState.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QHistoryState.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QHistoryState.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QHistoryState::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_default_transition(self) -> None:
    """What 'defaultTransition' answers."""
    one, other = self.one, self.other
    #  QAbstractTransition *QHistoryState::defaultTransition() const
    self.assertIsNone(one.defaultTransition())
    self.assertIsNone(other.defaultTransition())

  def test_default_state(self) -> None:
    """What 'defaultState' answers."""
    one, other = self.one, self.other
    #  QAbstractState *QHistoryState::defaultState() const
    self.assertIsNone(one.defaultState())
    self.assertIsNone(other.defaultState())

  def test_history_type(self) -> None:
    """What 'historyType' answers."""
    one, other = self.one, self.other
    #  HistoryType QHistoryState::historyType() const
    self.assertAnswer(
        one.historyType(), QHistoryState.HistoryType.ShallowHistory)
    self.assertAnswer(
        other.historyType(), QHistoryState.HistoryType.ShallowHistory)

  def test_set_default_transition(self) -> None:
    """What 'setDefaultTransition' answers."""
    one, other = self.one, self.other
    #  void QHistoryState::setDefaultTransition(QAbstractTransition
    #      *transition)
    transition = QEventTransition()
    one.setDefaultTransition(transition)
    self.assertEqual(len(one.children()), 1)
    transition2 = QEventTransition()
    other.setDefaultTransition(transition2)
    self.assertEqual(len(other.children()), 1)

  def test_set_default_state(self) -> None:
    """What 'setDefaultState' answers."""
    one, other = self.one, self.other
    #  void QHistoryState::setDefaultState(QAbstractState *state)
    state = QFinalState()
    one.setDefaultState(state)
    self.assertEqual(len(one.children()), 1)
    state2 = QFinalState()
    other.setDefaultState(state2)
    self.assertEqual(len(other.children()), 1)

  def test_set_history_type(self) -> None:
    """What 'setHistoryType' answers."""
    one, other = self.one, self.other
    #  void QHistoryState::setHistoryType(HistoryType type)
    one.setHistoryType(QHistoryState.HistoryType.DeepHistory)
    self.assertAnswer(
        one.historyType(), QHistoryState.HistoryType.DeepHistory)
    other.setHistoryType(QHistoryState.HistoryType.DeepHistory)
    self.assertAnswer(
        other.historyType(), QHistoryState.HistoryType.DeepHistory)

  def test_made(self) -> None:
    """What a new QHistoryState answers."""
    #  QHistoryState::QHistoryState(QState *parent)
    parent = QState()
    made = QHistoryState(parent)
    parent2 = QState()
    made = QHistoryState(parent2)
    made = QHistoryState()
    #  QHistoryState::QHistoryState(HistoryType type, QState *parent)
    parent3 = QState()
    made = QHistoryState(QHistoryState.HistoryType.DeepHistory, parent3)
    self.assertAnswer(
        made.historyType(), QHistoryState.HistoryType.DeepHistory)
    parent4 = QState()
    made = QHistoryState(QHistoryState.HistoryType.DeepHistory, parent4)
    self.assertAnswer(
        made.historyType(), QHistoryState.HistoryType.DeepHistory)
    made = QHistoryState(QHistoryState.HistoryType.DeepHistory)
    self.assertAnswer(
        made.historyType(), QHistoryState.HistoryType.DeepHistory)

  def test_on_entry(self) -> None:
    """What 'onEntry' answers."""
    one, other = self.one, self.other
    #  void QHistoryState::onEntry(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.onEntry(event)
    event = QEvent(QEvent.Type.Leave)
    other.onEntry(event)

  def test_on_exit(self) -> None:
    """What 'onExit' answers."""
    one, other = self.one, self.other
    #  void QHistoryState::onExit(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.onExit(event)
    event = QEvent(QEvent.Type.Leave)
    other.onExit(event)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QHistoryState::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), False)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), False)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), False)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), False)

class TestQHistoryStateOfQt(TestQHistoryState):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
