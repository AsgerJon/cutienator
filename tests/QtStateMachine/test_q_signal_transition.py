"""
TestQSignalTransition asks each function of QSignalTransition what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QEvent, QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtStateMachine import QSignalTransition, QState

from tests.charon_test import CharonTest


class TestQSignalTransition(CharonTest):
  """The functions of QSignalTransition."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSignalTransition()
    self.other = QSignalTransition()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QSignalTransition::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QSignalTransition.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QSignalTransition.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSignalTransition.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSignalTransition.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QSignalTransition::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_sender_object(self) -> None:
    """What 'senderObject' answers."""
    one, other = self.one, self.other
    #  const QObject *QSignalTransition::senderObject() const
    self.assertIsNone(one.senderObject())
    self.assertIsNone(other.senderObject())

  def test_signal(self) -> None:
    """What 'signal' answers."""
    one, other = self.one, self.other
    #  QByteArray QSignalTransition::signal() const
    self.assertAnswer(one.signal(), QByteArray(b''))
    self.assertAnswer(other.signal(), QByteArray(b''))

  def test_set_sender_object(self) -> None:
    """What 'setSenderObject' answers."""
    one, other = self.one, self.other
    #  void QSignalTransition::setSenderObject(const QObject *sender)
    sender = QObject()
    one.setSenderObject(sender)
    sender2 = QObject()
    other.setSenderObject(sender2)

  def test_set_signal(self) -> None:
    """What 'setSignal' answers."""
    one, other = self.one, self.other
    #  void QSignalTransition::setSignal(const QByteArray &signal)
    one.setSignal(QByteArray(b'Hello World'))
    self.assertAnswer(one.signal(), QByteArray(b'Hello World'))
    other.setSignal(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.signal(), QByteArray(b'abcdefgh'))

  def test_made(self) -> None:
    """What a new QSignalTransition answers."""
    #  QSignalTransition::QSignalTransition(QState *sourceState)
    sourceState = QState()
    made = QSignalTransition(sourceState)
    sourceState2 = QState()
    made = QSignalTransition(sourceState2)
    made = QSignalTransition()
    #  QSignalTransition::QSignalTransition(const QObject *sender, const char
    #      *signal, QState *sourceState)
    sender5 = QObject()
    sourceState3 = QState()
    made = QSignalTransition(sender5, 'Hello World', sourceState3)
    self.assertAnswer(made.signal(), QByteArray(b'Hello World'))
    sender6 = QObject()
    sourceState4 = QState()
    made = QSignalTransition(sender6, 'abcdefgh', sourceState4)
    self.assertAnswer(made.signal(), QByteArray(b'abcdefgh'))
    sender7 = QObject()
    made = QSignalTransition(sender7, 'Hello World')
    self.assertAnswer(made.signal(), QByteArray(b'Hello World'))

  def test_event_test(self) -> None:
    """What 'eventTest' answers."""
    one, other = self.one, self.other
    #  bool QSignalTransition::eventTest(QEvent *event)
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
    #  void QSignalTransition::onTransition(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.onTransition(event)
    event = QEvent(QEvent.Type.Leave)
    other.onTransition(event)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QSignalTransition::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), False)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), False)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), False)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), False)

class TestQSignalTransitionOfQt(TestQSignalTransition):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
