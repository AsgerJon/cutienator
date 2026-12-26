"""
TestQKeyEvent asks each function of QKeyEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QKeyCombination, Qt
from cutienator.QtGui import QGuiApplication, QInputDevice, QKeyEvent
from cutienator.QtGui import QKeySequence

from tests.charon_test import CharonTest


class TestQKeyEvent(CharonTest):
  """The functions of QKeyEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    self.other = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QKeyEvent *QKeyEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_key(self) -> None:
    """What 'key' answers."""
    one, other = self.one, self.other
    #  int QKeyEvent::key() const
    self.assertAnswer(one.key(), 32)
    self.assertAnswer(other.key(), 65)

  def test_matches(self) -> None:
    """What 'matches' answers."""
    one, other = self.one, self.other
    #  bool QKeyEvent::matches(QKeySequence::StandardKey key) const
    self.assertAnswer(
        one.matches(QKeySequence.StandardKey.HelpContents), False)
    self.assertAnswer(other.matches(QKeySequence.StandardKey.Cancel), False)
    self.assertAnswer(
        one.matches(QKeySequence.StandardKey.MoveToNextPage), False)
    self.assertAnswer(
        other.matches(QKeySequence.StandardKey.FindPrevious), False)

  def test_modifiers(self) -> None:
    """What 'modifiers' answers."""
    one, other = self.one, self.other
    #  Qt::KeyboardModifiers QKeyEvent::modifiers() const
    self.assertAnswer(one.modifiers(), Qt.KeyboardModifiers.NoModifier)
    self.assertAnswer(other.modifiers(), Qt.KeyboardModifiers.ShiftModifier)

  def test_key_combination(self) -> None:
    """What 'keyCombination' answers."""
    one, other = self.one, self.other
    #  QKeyCombination QKeyEvent::keyCombination() const
    self.assertAnswer(one.keyCombination(), QKeyCombination.fromCombined(32))
    self.assertAnswer(
        other.keyCombination(), QKeyCombination.fromCombined(33554497))

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString QKeyEvent::text() const
    self.assertAnswer(one.text(), ' ')
    self.assertAnswer(other.text(), 'A')

  def test_is_auto_repeat(self) -> None:
    """What 'isAutoRepeat' answers."""
    one, other = self.one, self.other
    #  bool QKeyEvent::isAutoRepeat() const
    self.assertAnswer(one.isAutoRepeat(), False)
    self.assertAnswer(other.isAutoRepeat(), False)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QKeyEvent::count() const
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(other.count(), 1)

  def test_native_scan_code(self) -> None:
    """What 'nativeScanCode' answers."""
    one, other = self.one, self.other
    #  quint32 QKeyEvent::nativeScanCode() const
    self.assertAnswer(one.nativeScanCode(), 0)
    self.assertAnswer(other.nativeScanCode(), 0)

  def test_native_virtual_key(self) -> None:
    """What 'nativeVirtualKey' answers."""
    one, other = self.one, self.other
    #  quint32 QKeyEvent::nativeVirtualKey() const
    self.assertAnswer(one.nativeVirtualKey(), 0)
    self.assertAnswer(other.nativeVirtualKey(), 0)

  def test_native_modifiers(self) -> None:
    """What 'nativeModifiers' answers."""
    one, other = self.one, self.other
    #  quint32 QKeyEvent::nativeModifiers() const
    self.assertAnswer(one.nativeModifiers(), 0)
    self.assertAnswer(other.nativeModifiers(), 0)

  def test_made(self) -> None:
    """What a new QKeyEvent answers."""
    one, other = self.one, self.other
    #  QKeyEvent::QKeyEvent(const QKeyEvent &a0)
    made = QKeyEvent(other)
    self.assertAnswer(made.key(), 65)
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(
        made.keyCombination(), QKeyCombination.fromCombined(33554497))
    self.assertAnswer(made.text(), 'A')
    self.assertAnswer(made.type(), QEvent.Type.KeyRelease)
    made = QKeyEvent(one)
    #  QKeyEvent::QKeyEvent(Type type, int key, Qt::KeyboardModifiers
    #      modifiers, const QString &text, bool autorep, quint16 count)
    made = QKeyEvent(
        QEvent.Type.Timer,
        2,
        Qt.KeyboardModifiers.ShiftModifier,
        'Hello World',
        True,
        2)
    self.assertAnswer(made.key(), 2)
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(
        made.keyCombination(), QKeyCombination.fromCombined(33554434))
    self.assertAnswer(made.text(), 'Hello World')
    self.assertAnswer(made.isAutoRepeat(), True)
    self.assertAnswer(made.count(), 2)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    made = QKeyEvent(
        QEvent.Type.MaxUser,
        3,
        Qt.KeyboardModifiers.KeyboardModifierMask,
        'abcdefgh',
        False,
        3)
    self.assertAnswer(made.key(), 3)
    self.assertAnswer(
        made.modifiers(), Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertAnswer(
        made.keyCombination(), QKeyCombination.fromCombined(-33554429))
    self.assertAnswer(made.text(), 'abcdefgh')
    self.assertAnswer(made.count(), 3)
    self.assertAnswer(made.type(), QEvent.Type.MaxUser)
    made = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.key(), 2)
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(
        made.keyCombination(), QKeyCombination.fromCombined(33554434))
    self.assertAnswer(made.text(), '')
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    made = QKeyEvent(
        QEvent.Type.Timer,
        2,
        Qt.KeyboardModifiers.ShiftModifier,
        'Hello World')
    self.assertAnswer(made.key(), 2)
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(
        made.keyCombination(), QKeyCombination.fromCombined(33554434))
    self.assertAnswer(made.text(), 'Hello World')
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    made = QKeyEvent(
        QEvent.Type.Timer,
        2,
        Qt.KeyboardModifiers.ShiftModifier,
        'Hello World',
        True)
    self.assertAnswer(made.key(), 2)
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(
        made.keyCombination(), QKeyCombination.fromCombined(33554434))
    self.assertAnswer(made.text(), 'Hello World')
    self.assertAnswer(made.isAutoRepeat(), True)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    #  QKeyEvent::QKeyEvent(Type type, int key, Qt::KeyboardModifiers
    #      modifiers, quint32 nativeScanCode, quint32 nativeVirtualKey,
    #      quint32 nativeModifiers, const QString &text, bool autorep,
    #      quint16 count, const QInputDevice *device)
    device = QInputDevice()
    made = QKeyEvent(
        QEvent.Type.Timer,
        2,
        Qt.KeyboardModifiers.ShiftModifier,
        2,
        3,
        5,
        'Hello World',
        True,
        2,
        device)
    self.assertAnswer(made.key(), 2)
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(
        made.keyCombination(), QKeyCombination.fromCombined(33554434))
    self.assertAnswer(made.text(), 'Hello World')
    self.assertAnswer(made.isAutoRepeat(), True)
    self.assertAnswer(made.count(), 2)
    self.assertAnswer(made.nativeScanCode(), 2)
    self.assertAnswer(made.nativeVirtualKey(), 3)
    self.assertAnswer(made.nativeModifiers(), 5)
    self.assertAnswer(made.deviceType(), QInputDevice.DeviceType.Unknown)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    device2 = QInputDevice()
    made = QKeyEvent(
        QEvent.Type.MaxUser,
        3,
        Qt.KeyboardModifiers.KeyboardModifierMask,
        3,
        5,
        7,
        'abcdefgh',
        False,
        3,
        device2)
    self.assertAnswer(made.key(), 3)
    self.assertAnswer(
        made.modifiers(), Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertAnswer(
        made.keyCombination(), QKeyCombination.fromCombined(-33554429))
    self.assertAnswer(made.text(), 'abcdefgh')
    self.assertAnswer(made.count(), 3)
    self.assertAnswer(made.nativeScanCode(), 3)
    self.assertAnswer(made.nativeVirtualKey(), 5)
    self.assertAnswer(made.nativeModifiers(), 7)
    self.assertAnswer(made.deviceType(), QInputDevice.DeviceType.Unknown)
    self.assertAnswer(made.type(), QEvent.Type.MaxUser)
    made = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier, 2, 3, 5)
    self.assertAnswer(made.key(), 2)
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(
        made.keyCombination(), QKeyCombination.fromCombined(33554434))
    self.assertAnswer(made.text(), '')
    self.assertAnswer(made.nativeScanCode(), 2)
    self.assertAnswer(made.nativeVirtualKey(), 3)
    self.assertAnswer(made.nativeModifiers(), 5)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    made = QKeyEvent(
        QEvent.Type.Timer,
        2,
        Qt.KeyboardModifiers.ShiftModifier,
        2,
        3,
        5,
        'Hello World')
    self.assertAnswer(made.key(), 2)
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(
        made.keyCombination(), QKeyCombination.fromCombined(33554434))
    self.assertAnswer(made.text(), 'Hello World')
    self.assertAnswer(made.nativeScanCode(), 2)
    self.assertAnswer(made.nativeVirtualKey(), 3)
    self.assertAnswer(made.nativeModifiers(), 5)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    made = QKeyEvent(
        QEvent.Type.Timer,
        2,
        Qt.KeyboardModifiers.ShiftModifier,
        2,
        3,
        5,
        'Hello World',
        True)
    self.assertAnswer(made.key(), 2)
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(
        made.keyCombination(), QKeyCombination.fromCombined(33554434))
    self.assertAnswer(made.text(), 'Hello World')
    self.assertAnswer(made.isAutoRepeat(), True)
    self.assertAnswer(made.nativeScanCode(), 2)
    self.assertAnswer(made.nativeVirtualKey(), 3)
    self.assertAnswer(made.nativeModifiers(), 5)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    made = QKeyEvent(
        QEvent.Type.Timer,
        2,
        Qt.KeyboardModifiers.ShiftModifier,
        2,
        3,
        5,
        'Hello World',
        True,
        2)
    self.assertAnswer(made.key(), 2)
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(
        made.keyCombination(), QKeyCombination.fromCombined(33554434))
    self.assertAnswer(made.text(), 'Hello World')
    self.assertAnswer(made.isAutoRepeat(), True)
    self.assertAnswer(made.count(), 2)
    self.assertAnswer(made.nativeScanCode(), 2)
    self.assertAnswer(made.nativeVirtualKey(), 3)
    self.assertAnswer(made.nativeModifiers(), 5)
    self.assertAnswer(made.type(), QEvent.Type.Timer)

class TestQKeyEventOfQt(TestQKeyEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
