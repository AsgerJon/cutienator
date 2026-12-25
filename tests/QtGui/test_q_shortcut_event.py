"""
TestQShortcutEvent asks each function of QShortcutEvent what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QKeySequence, QShortcutEvent

from tests.charon_test import CharonTest


class TestQShortcutEvent(CharonTest):
  """The functions of QShortcutEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QShortcutEvent(QKeySequence('Ctrl+A'))
    self.other = QShortcutEvent(QKeySequence('Alt+F4'))

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QShortcutEvent *QShortcutEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_key(self) -> None:
    """What 'key' answers."""
    one, other = self.one, self.other
    #  const QKeySequence &QShortcutEvent::key() const
    self.assertAnswer(one.key(), QKeySequence('Ctrl+A'))
    self.assertAnswer(other.key(), QKeySequence('Alt+F4'))

  def test_shortcut_id(self) -> None:
    """What 'shortcutId' answers."""
    one, other = self.one, self.other
    #  int QShortcutEvent::shortcutId() const
    self.assertAnswer(one.shortcutId(), 0)
    self.assertAnswer(other.shortcutId(), 0)

  def test_is_ambiguous(self) -> None:
    """What 'isAmbiguous' answers."""
    one, other = self.one, self.other
    #  bool QShortcutEvent::isAmbiguous() const
    self.assertAnswer(one.isAmbiguous(), False)
    self.assertAnswer(other.isAmbiguous(), False)

  def test_made(self) -> None:
    """What a new QShortcutEvent answers."""
    #  QShortcutEvent::QShortcutEvent(const QKeySequence &key, int id, bool
    #      ambiguous)
    made = QShortcutEvent(QKeySequence('Ctrl+A'), 2, True)
    self.assertAnswer(made.shortcutId(), 2)
    self.assertAnswer(made.isAmbiguous(), True)
    made = QShortcutEvent(QKeySequence('Alt+F4'), 3, False)
    self.assertAnswer(made.key(), QKeySequence('Alt+F4'))
    self.assertAnswer(made.shortcutId(), 3)
    made = QShortcutEvent(QKeySequence('Ctrl+A'), 2)
    self.assertAnswer(made.shortcutId(), 2)
    #  QShortcutEvent::QShortcutEvent(const QKeySequence &key, const
    #      QShortcut *shortcut, bool ambiguous)
    made = QShortcutEvent(QKeySequence('Ctrl+A'))
