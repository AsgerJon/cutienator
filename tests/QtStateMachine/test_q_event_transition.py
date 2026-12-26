"""
TestQEventTransition asks each function of QEventTransition what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtStateMachine import QEventTransition, QState

from tests.charon_test import CharonTest


class TestQEventTransition(CharonTest):
  """The functions of QEventTransition."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QEventTransition()
    self.other = QEventTransition()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QEventTransition::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QEventTransition.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QEventTransition.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QEventTransition.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QEventTransition.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QEventTransition::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_event_source(self) -> None:
    """What 'eventSource' answers."""
    one, other = self.one, self.other
    #  QObject *QEventTransition::eventSource() const
    self.assertIsNone(one.eventSource())
    self.assertIsNone(other.eventSource())

  def test_event_type(self) -> None:
    """What 'eventType' answers."""
    one, other = self.one, self.other
    #  QEvent::Type QEventTransition::eventType() const
    self.assertAnswer(one.eventType(), QEvent.Type.NULL)
    self.assertAnswer(other.eventType(), QEvent.Type.NULL)

  def test_set_event_source(self) -> None:
    """What 'setEventSource' answers."""
    one, other = self.one, self.other
    #  void QEventTransition::setEventSource(QObject *object)
    object = QObject()
    one.setEventSource(object)
    object2 = QObject()
    other.setEventSource(object2)

  def test_set_event_type(self) -> None:
    """What 'setEventType' answers."""
    one, other = self.one, self.other
    #  void QEventTransition::setEventType(QEvent::Type type)
    one.setEventType(QEvent.Type.Timer)
    self.assertAnswer(one.eventType(), QEvent.Type.Timer)
    other.setEventType(QEvent.Type.MaxUser)
    self.assertAnswer(other.eventType(), QEvent.Type.MaxUser)

  def test_made(self) -> None:
    """What a new QEventTransition answers."""
    #  QEventTransition::QEventTransition(QState *sourceState)
    sourceState = QState()
    made = QEventTransition(sourceState)
    sourceState2 = QState()
    made = QEventTransition(sourceState2)
    made = QEventTransition()
    #  QEventTransition::QEventTransition(QObject *object, QEvent::Type type,
    #      QState *sourceState)
    object3 = QObject()
    sourceState3 = QState()
    made = QEventTransition(object3, QEvent.Type.Timer, sourceState3)
    self.assertAnswer(made.eventType(), QEvent.Type.Timer)
    object4 = QObject()
    sourceState4 = QState()
    made = QEventTransition(object4, QEvent.Type.MaxUser, sourceState4)
    self.assertAnswer(made.eventType(), QEvent.Type.MaxUser)
    object5 = QObject()
    made = QEventTransition(object5, QEvent.Type.Timer)
    self.assertAnswer(made.eventType(), QEvent.Type.Timer)

  def test_event_test(self) -> None:
    """What 'eventTest' answers."""
    one, other = self.one, self.other
    #  bool QEventTransition::eventTest(QEvent *event)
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
    #  void QEventTransition::onTransition(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.onTransition(event)
    event = QEvent(QEvent.Type.Leave)
    other.onTransition(event)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QEventTransition::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), False)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), False)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), False)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), False)

class TestQEventTransitionOfQt(TestQEventTransition):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
