"""
TestQScxmlEvent asks each function of QScxmlEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QVariant
from cutienator.QtScxml import QScxmlEvent

from tests.charon_test import CharonTest


class TestQScxmlEvent(CharonTest):
  """The functions of QScxmlEvent."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QScxmlEvent()
    self.other = QScxmlEvent()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QScxmlEvent::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_event_type(self) -> None:
    """What 'eventType' answers."""
    one, other = self.one, self.other
    #  EventType QScxmlEvent::eventType() const
    self.assertAnswer(one.eventType(), QScxmlEvent.EventType.ExternalEvent)
    self.assertAnswer(other.eventType(), QScxmlEvent.EventType.ExternalEvent)

  def test_scxml_type(self) -> None:
    """What 'scxmlType' answers."""
    one, other = self.one, self.other
    #  QString QScxmlEvent::scxmlType() const
    self.assertAnswer(one.scxmlType(), 'external')
    self.assertAnswer(other.scxmlType(), 'external')

  def test_send_id(self) -> None:
    """What 'sendId' answers."""
    one, other = self.one, self.other
    #  QString QScxmlEvent::sendId() const
    self.assertAnswer(one.sendId(), '')
    self.assertAnswer(other.sendId(), '')

  def test_origin(self) -> None:
    """What 'origin' answers."""
    one, other = self.one, self.other
    #  QString QScxmlEvent::origin() const
    self.assertAnswer(one.origin(), '')
    self.assertAnswer(other.origin(), '')

  def test_origin_type(self) -> None:
    """What 'originType' answers."""
    one, other = self.one, self.other
    #  QString QScxmlEvent::originType() const
    self.assertAnswer(one.originType(), '')
    self.assertAnswer(other.originType(), '')

  def test_invoke_id(self) -> None:
    """What 'invokeId' answers."""
    one, other = self.one, self.other
    #  QString QScxmlEvent::invokeId() const
    self.assertAnswer(one.invokeId(), '')
    self.assertAnswer(other.invokeId(), '')

  def test_delay(self) -> None:
    """What 'delay' answers."""
    one, other = self.one, self.other
    #  int QScxmlEvent::delay() const
    self.assertAnswer(one.delay(), 0)
    self.assertAnswer(other.delay(), 0)

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QVariant QScxmlEvent::data() const
    self.assertAnswer(one.data(), QVariant())
    self.assertAnswer(other.data(), QVariant())

  def test_is_error_event(self) -> None:
    """What 'isErrorEvent' answers."""
    one, other = self.one, self.other
    #  bool QScxmlEvent::isErrorEvent() const
    self.assertAnswer(one.isErrorEvent(), False)
    self.assertAnswer(other.isErrorEvent(), False)

  def test_error_message(self) -> None:
    """What 'errorMessage' answers."""
    one, other = self.one, self.other
    #  QString QScxmlEvent::errorMessage() const
    self.assertAnswer(one.errorMessage(), '')
    self.assertAnswer(other.errorMessage(), '')

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void QScxmlEvent::setName(const QString &name)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_set_send_id(self) -> None:
    """What 'setSendId' answers."""
    one, other = self.one, self.other
    #  void QScxmlEvent::setSendId(const QString &sendId)
    one.setSendId('Hello World')
    self.assertAnswer(one.sendId(), 'Hello World')
    other.setSendId('abcdefgh')
    self.assertAnswer(other.sendId(), 'abcdefgh')

  def test_set_origin(self) -> None:
    """What 'setOrigin' answers."""
    one, other = self.one, self.other
    #  void QScxmlEvent::setOrigin(const QString &origin)
    one.setOrigin('Hello World')
    self.assertAnswer(one.origin(), 'Hello World')
    other.setOrigin('abcdefgh')
    self.assertAnswer(other.origin(), 'abcdefgh')

  def test_set_origin_type(self) -> None:
    """What 'setOriginType' answers."""
    one, other = self.one, self.other
    #  void QScxmlEvent::setOriginType(const QString &originType)
    one.setOriginType('Hello World')
    self.assertAnswer(one.originType(), 'Hello World')
    other.setOriginType('abcdefgh')
    self.assertAnswer(other.originType(), 'abcdefgh')

  def test_set_invoke_id(self) -> None:
    """What 'setInvokeId' answers."""
    one, other = self.one, self.other
    #  void QScxmlEvent::setInvokeId(const QString &invokeId)
    one.setInvokeId('Hello World')
    self.assertAnswer(one.invokeId(), 'Hello World')
    other.setInvokeId('abcdefgh')
    self.assertAnswer(other.invokeId(), 'abcdefgh')

  def test_set_delay(self) -> None:
    """What 'setDelay' answers."""
    one, other = self.one, self.other
    #  void QScxmlEvent::setDelay(int delayInMiliSecs)
    one.setDelay(2)
    self.assertAnswer(one.delay(), 2)
    other.setDelay(3)
    self.assertAnswer(other.delay(), 3)

  def test_set_data(self) -> None:
    """What 'setData' answers."""
    one, other = self.one, self.other
    #  void QScxmlEvent::setData(const QVariant &data)
    one.setData(QVariant(5))
    self.assertAnswer(one.data(), QVariant(5))
    other.setData(QVariant('12'))
    self.assertAnswer(other.data(), QVariant('12'))

  def test_set_error_message(self) -> None:
    """What 'setErrorMessage' answers."""
    one, other = self.one, self.other
    #  void QScxmlEvent::setErrorMessage(const QString &message)
    one.setErrorMessage('Hello World')
    other.setErrorMessage('abcdefgh')

  def test_made(self) -> None:
    """What a new QScxmlEvent answers."""
    one, other = self.one, self.other
    #  QScxmlEvent::QScxmlEvent()
    made = QScxmlEvent()
    #  QScxmlEvent::QScxmlEvent(const QScxmlEvent &other)
    made = QScxmlEvent(other)
    made = QScxmlEvent(one)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QScxmlEvent::clear()
    one.clear()
    other.clear()

  def test_set_event_type(self) -> None:
    """What 'setEventType' answers."""
    one, other = self.one, self.other
    #  void QScxmlEvent::setEventType(const EventType &type)
    one.setEventType(QScxmlEvent.EventType.InternalEvent)
    self.assertAnswer(one.eventType(), QScxmlEvent.EventType.InternalEvent)
    self.assertAnswer(one.scxmlType(), 'internal')
    other.setEventType(QScxmlEvent.EventType.ExternalEvent)
