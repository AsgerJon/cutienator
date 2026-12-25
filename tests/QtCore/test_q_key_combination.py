"""
TestQKeyCombination asks each function of QKeyCombination what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QKeyCombination, Qt

from tests.charon_test import CharonTest


class TestQKeyCombination(CharonTest):
  """The functions of QKeyCombination."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QKeyCombination(
        Qt.KeyboardModifier.ControlModifier, Qt.Key.Key_A)
    self.other = QKeyCombination(
        Qt.KeyboardModifier.ShiftModifier, Qt.Key.Key_F5)
    self.empty = QKeyCombination()

  def test_from_combined(self) -> None:
    """What 'fromCombined' answers."""
    #  QKeyCombination QKeyCombination::fromCombined(int combined)
    self.assertAnswer(
        QKeyCombination.fromCombined(2), QKeyCombination.fromCombined(2))
    self.assertAnswer(
        QKeyCombination.fromCombined(3), QKeyCombination.fromCombined(3))

  def test_keyboard_modifiers(self) -> None:
    """What 'keyboardModifiers' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  Qt::KeyboardModifiers QKeyCombination::keyboardModifiers() const
    self.assertAnswer(
        one.keyboardModifiers(), Qt.KeyboardModifiers.ControlModifier)
    self.assertAnswer(
        other.keyboardModifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(
        empty.keyboardModifiers(), Qt.KeyboardModifiers.NoModifier)

  def test_key(self) -> None:
    """What 'key' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  Qt::Key QKeyCombination::key() const
    self.assertAnswer(one.key(), Qt.Key.Key_A)
    self.assertAnswer(other.key(), Qt.Key.Key_F5)
    self.assertAnswer(empty.key(), Qt.Key.Key_unknown)

  def test_to_combined(self) -> None:
    """What 'toCombined' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QKeyCombination::toCombined() const
    self.assertAnswer(one.toCombined(), 67108929)
    self.assertAnswer(other.toCombined(), 50331700)
    self.assertAnswer(empty.toCombined(), 33554431)

  def test_int(self) -> None:
    """What 'operator int' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QKeyCombination::operator int() const
    self.assertAnswer(int(one), 67108929)
    self.assertAnswer(int(other), 50331700)
    self.assertAnswer(int(empty), 33554431)

  def test_index(self) -> None:
    """What 'operator int' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QKeyCombination::operator int() const
    self.assertAnswer(one.__index__(), 67108929)
    self.assertAnswer(other.__index__(), 50331700)
    self.assertAnswer(empty.__index__(), 33554431)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QKeyCombination &lhs, const QKeyCombination
    #      &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QKeyCombination(
            Qt.KeyboardModifier.ControlModifier, Qt.Key.Key_A),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QKeyCombination &lhs, const QKeyCombination
    #      &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QKeyCombination(
            Qt.KeyboardModifier.ControlModifier, Qt.Key.Key_A),
        True)

  def test_made(self) -> None:
    """What a new QKeyCombination answers."""
    #  QKeyCombination::QKeyCombination(Qt::Key key)
    self.assertAnswer(
        QKeyCombination(Qt.Key.Key_Space), QKeyCombination.fromCombined(32))
    self.assertAnswer(
        QKeyCombination(Qt.Key.Key_unknown),
        QKeyCombination.fromCombined(33554431))
    self.assertAnswer(
        QKeyCombination(), QKeyCombination.fromCombined(33554431))
    #  QKeyCombination::QKeyCombination(Qt::Modifiers modifiers, Qt::Key key)
    self.assertAnswer(
        QKeyCombination(Qt.Modifiers.META, Qt.Key.Key_Space),
        QKeyCombination.fromCombined(268435488))
    self.assertAnswer(
        QKeyCombination(Qt.Modifiers.MODIFIER_MASK, Qt.Key.Key_unknown),
        QKeyCombination.fromCombined(-1))
    self.assertAnswer(
        QKeyCombination(Qt.Modifiers.META),
        QKeyCombination.fromCombined(301989887))
    #  QKeyCombination::QKeyCombination(Qt::KeyboardModifiers modifiers,
    #      Qt::Key key)
    self.assertAnswer(
        QKeyCombination(
            Qt.KeyboardModifiers.ShiftModifier, Qt.Key.Key_Space),
        QKeyCombination.fromCombined(33554464))
    self.assertAnswer(
        QKeyCombination(
            Qt.KeyboardModifiers.KeyboardModifierMask, Qt.Key.Key_unknown),
        QKeyCombination.fromCombined(-1))
    self.assertAnswer(
        QKeyCombination(Qt.KeyboardModifiers.ShiftModifier),
        QKeyCombination.fromCombined(67108863))
    #  QKeyCombination::QKeyCombination(const QKeyCombination &other)
    self.assertAnswer(
        QKeyCombination(
            QKeyCombination(
                Qt.KeyboardModifier.ShiftModifier, Qt.Key.Key_F5)),
        QKeyCombination.fromCombined(50331700))
    self.assertAnswer(
        QKeyCombination(
            QKeyCombination(
                Qt.KeyboardModifier.ControlModifier, Qt.Key.Key_A)),
        QKeyCombination.fromCombined(67108929))
