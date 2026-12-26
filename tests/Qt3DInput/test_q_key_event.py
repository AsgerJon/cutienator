"""
TestQKeyEvent asks each function of QKeyEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DInput import QKeyEvent
from cutienator.QtCore import QEvent, Qt
from cutienator.QtGui import QGuiApplication, QKeySequence

from tests.charon_test import CharonTest


class TestQKeyEvent(CharonTest):
  """The functions of QKeyEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.other = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DInput::QKeyEvent::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QKeyEvent.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QKeyEvent.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QKeyEvent.tr('Hello World'), 'Hello World')
    self.assertAnswer(QKeyEvent.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DInput::QKeyEvent::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_key(self) -> None:
    """What 'key' answers."""
    one, other = self.one, self.other
    #  int Qt3DInput::QKeyEvent::key() const
    self.assertAnswer(one.key(), 2)
    self.assertAnswer(other.key(), 3)

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString Qt3DInput::QKeyEvent::text() const
    self.assertAnswer(one.text(), '')
    self.assertAnswer(other.text(), '')

  def test_modifiers(self) -> None:
    """What 'modifiers' answers."""
    one, other = self.one, self.other
    #  int Qt3DInput::QKeyEvent::modifiers() const
    self.assertAnswer(one.modifiers(), 33554432)
    self.assertAnswer(other.modifiers(), -33554432)

  def test_is_auto_repeat(self) -> None:
    """What 'isAutoRepeat' answers."""
    one, other = self.one, self.other
    #  bool Qt3DInput::QKeyEvent::isAutoRepeat() const
    self.assertAnswer(one.isAutoRepeat(), False)
    self.assertAnswer(other.isAutoRepeat(), False)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int Qt3DInput::QKeyEvent::count() const
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(other.count(), 1)

  def test_native_scan_code(self) -> None:
    """What 'nativeScanCode' answers."""
    one, other = self.one, self.other
    #  quint32 Qt3DInput::QKeyEvent::nativeScanCode() const
    self.assertAnswer(one.nativeScanCode(), 0)
    self.assertAnswer(other.nativeScanCode(), 0)

  def test_is_accepted(self) -> None:
    """What 'isAccepted' answers."""
    one, other = self.one, self.other
    #  bool Qt3DInput::QKeyEvent::isAccepted() const
    self.assertAnswer(one.isAccepted(), False)
    self.assertAnswer(other.isAccepted(), False)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QEvent::Type Qt3DInput::QKeyEvent::type() const
    self.assertAnswer(one.type(), QEvent.Type.Timer)
    self.assertAnswer(other.type(), QEvent.Type.MaxUser)

  def test_matches(self) -> None:
    """What 'matches' answers."""
    one, other = self.one, self.other
    #  bool Qt3DInput::QKeyEvent::matches(QKeySequence::StandardKey key_)
    #      const
    self.assertAnswer(
        one.matches(QKeySequence.StandardKey.HelpContents), False)
    self.assertAnswer(other.matches(QKeySequence.StandardKey.Cancel), False)
    self.assertAnswer(
        one.matches(QKeySequence.StandardKey.MoveToNextPage), False)
    self.assertAnswer(
        other.matches(QKeySequence.StandardKey.FindPrevious), False)

  def test_set_accepted(self) -> None:
    """What 'setAccepted' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyEvent::setAccepted(bool accepted)
    one.setAccepted(True)
    self.assertAnswer(one.isAccepted(), True)
    other.setAccepted(False)

  def test_made(self) -> None:
    """What a new QKeyEvent answers."""
    #  Qt3DInput::QKeyEvent::QKeyEvent(QEvent::Type type, int key,
    #      Qt::KeyboardModifiers modifiers, const QString &text, bool
    #      autorep, ushort count)
    made = QKeyEvent(
        QEvent.Type.Timer,
        2,
        Qt.KeyboardModifiers.ShiftModifier,
        'Hello World',
        True,
        2)
    self.assertAnswer(made.text(), 'Hello World')
    self.assertAnswer(made.isAutoRepeat(), True)
    self.assertAnswer(made.count(), 2)
    made = QKeyEvent(
        QEvent.Type.MaxUser,
        3,
        Qt.KeyboardModifiers.KeyboardModifierMask,
        'abcdefgh',
        False,
        3)
    self.assertAnswer(made.key(), 3)
    self.assertAnswer(made.text(), 'abcdefgh')
    self.assertAnswer(made.modifiers(), -33554432)
    self.assertAnswer(made.count(), 3)
    self.assertAnswer(made.type(), QEvent.Type.MaxUser)
    made = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    made = QKeyEvent(
        QEvent.Type.Timer,
        2,
        Qt.KeyboardModifiers.ShiftModifier,
        'Hello World')
    self.assertAnswer(made.text(), 'Hello World')
    made = QKeyEvent(
        QEvent.Type.Timer,
        2,
        Qt.KeyboardModifiers.ShiftModifier,
        'Hello World',
        True)
    self.assertAnswer(made.text(), 'Hello World')
    self.assertAnswer(made.isAutoRepeat(), True)
