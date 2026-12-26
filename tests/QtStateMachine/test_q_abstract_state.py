"""
TestQAbstractState asks each function of QAbstractState what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent
from cutienator.QtGui import QGuiApplication
from cutienator.QtStateMachine import QAbstractState, QFinalState

from tests.charon_test import CharonTest


class TestQAbstractState(CharonTest):
  """The functions of QAbstractState."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFinalState()
    self.other = QFinalState()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstractState::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAbstractState.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAbstractState.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractState.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractState.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAbstractState::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_parent_state(self) -> None:
    """What 'parentState' answers."""
    one, other = self.one, self.other
    #  QState *QAbstractState::parentState() const
    self.assertIsNone(one.parentState())
    self.assertIsNone(other.parentState())

  def test_machine(self) -> None:
    """What 'machine' answers."""
    one, other = self.one, self.other
    #  QStateMachine *QAbstractState::machine() const
    self.assertIsNone(one.machine())
    self.assertIsNone(other.machine())

  def test_active(self) -> None:
    """What 'active' answers."""
    one, other = self.one, self.other
    #  bool QAbstractState::active() const
    self.assertAnswer(one.active(), False)
    self.assertAnswer(other.active(), False)

  def test_active_changed(self) -> None:
    """What 'activeChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractState::activeChanged(bool active)
    self.assertEmits(one.activeChanged, (True,), (True,))
    self.assertEmits(other.activeChanged, (False,), (False,))

  def test_on_entry(self) -> None:
    """What 'onEntry' answers."""
    one, other = self.one, self.other
    #  void QAbstractState::onEntry(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.onEntry(event)
    event = QEvent(QEvent.Type.Leave)
    other.onEntry(event)

  def test_on_exit(self) -> None:
    """What 'onExit' answers."""
    one, other = self.one, self.other
    #  void QAbstractState::onExit(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.onExit(event)
    event = QEvent(QEvent.Type.Leave)
    other.onExit(event)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QAbstractState::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), False)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), False)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), False)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), False)

class TestQAbstractStateOfQt(TestQAbstractState):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
