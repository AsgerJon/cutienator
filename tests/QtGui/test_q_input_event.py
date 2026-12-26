"""
TestQInputEvent asks each function of QInputEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, Qt
from cutienator.QtGui import QGuiApplication, QInputDevice, QInputEvent

from tests.charon_test import CharonTest


class TestQInputEvent(CharonTest):
  """The functions of QInputEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QInputEvent(
        QEvent.Type.Timer,
        QInputDevice(),
        Qt.KeyboardModifiers.ShiftModifier)
    self.other = QInputEvent(QEvent.Type.MaxUser, QInputDevice())

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QInputEvent *QInputEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_device(self) -> None:
    """What 'device' answers."""
    one, other = self.one, self.other
    #  const QInputDevice *QInputEvent::device() const
    self.assertIs(type(one.device()), QInputDevice)
    self.assertIs(type(other.device()), QInputDevice)

  def test_device_type(self) -> None:
    """What 'deviceType' answers."""
    one, other = self.one, self.other
    #  QInputDevice::DeviceType QInputEvent::deviceType() const
    self.assertAnswer(one.deviceType(), QInputDevice.DeviceType.Unknown)
    self.assertAnswer(other.deviceType(), QInputDevice.DeviceType.Unknown)

  def test_modifiers(self) -> None:
    """What 'modifiers' answers."""
    one, other = self.one, self.other
    #  Qt::KeyboardModifiers QInputEvent::modifiers() const
    self.assertAnswer(one.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(other.modifiers(), Qt.KeyboardModifiers.NoModifier)

  def test_timestamp(self) -> None:
    """What 'timestamp' answers."""
    one, other = self.one, self.other
    #  quint64 QInputEvent::timestamp() const
    self.assertAnswer(one.timestamp(), 0)
    self.assertAnswer(other.timestamp(), 0)

  def test_set_modifiers(self) -> None:
    """What 'setModifiers' answers."""
    one, other = self.one, self.other
    #  void QInputEvent::setModifiers(Qt::KeyboardModifiers modifiers)
    one.setModifiers(Qt.KeyboardModifiers.ShiftModifier)
    other.setModifiers(Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertAnswer(
        other.modifiers(), Qt.KeyboardModifiers.KeyboardModifierMask)

  def test_set_timestamp(self) -> None:
    """What 'setTimestamp' answers."""
    one, other = self.one, self.other
    #  void QInputEvent::setTimestamp(quint64 timestamp)
    one.setTimestamp(2)
    self.assertAnswer(one.timestamp(), 2)
    other.setTimestamp(3)
    self.assertAnswer(other.timestamp(), 3)

  def test_made(self) -> None:
    """What a new QInputEvent answers."""
    one, other = self.one, self.other
    #  QInputEvent::QInputEvent(const QInputEvent &a0)
    made = QInputEvent(other)
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.NoModifier)
    self.assertAnswer(made.type(), QEvent.Type.MaxUser)
    made = QInputEvent(one)
    #  QInputEvent::QInputEvent(Type type, const QInputDevice *m_dev,
    #      Qt::KeyboardModifiers modifiers)
    m_dev3 = QInputDevice()
    made = QInputEvent(
        QEvent.Type.Timer, m_dev3, Qt.KeyboardModifiers.ShiftModifier)
    m_dev4 = QInputDevice()
    made = QInputEvent(
        QEvent.Type.MaxUser,
        m_dev4,
        Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertAnswer(
        made.modifiers(), Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertAnswer(made.type(), QEvent.Type.MaxUser)
    m_dev5 = QInputDevice()
    made = QInputEvent(QEvent.Type.Timer, m_dev5)
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.NoModifier)

class TestQInputEventOfQt(TestQInputEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
