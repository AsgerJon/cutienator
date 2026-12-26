"""
TestQFinalState asks each function of QFinalState what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent
from cutienator.QtGui import QGuiApplication
from cutienator.QtStateMachine import QFinalState, QState

from tests.charon_test import CharonTest


class TestQFinalState(CharonTest):
  """The functions of QFinalState."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFinalState()
    self.other = QFinalState()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QFinalState::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QFinalState.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QFinalState.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QFinalState.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QFinalState.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QFinalState::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QFinalState answers."""
    #  QFinalState::QFinalState(QState *parent)
    parent = QState()
    made = QFinalState(parent)
    parent2 = QState()
    made = QFinalState(parent2)
    made = QFinalState()

  def test_on_entry(self) -> None:
    """What 'onEntry' answers."""
    one, other = self.one, self.other
    #  void QFinalState::onEntry(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.onEntry(event)
    event = QEvent(QEvent.Type.Leave)
    other.onEntry(event)

  def test_on_exit(self) -> None:
    """What 'onExit' answers."""
    one, other = self.one, self.other
    #  void QFinalState::onExit(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.onExit(event)
    event = QEvent(QEvent.Type.Leave)
    other.onExit(event)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QFinalState::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), False)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), False)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), False)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), False)

class TestQFinalStateOfQt(TestQFinalState):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
