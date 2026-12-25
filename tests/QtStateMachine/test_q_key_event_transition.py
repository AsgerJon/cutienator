"""
TestQKeyEventTransition asks each function of QKeyEventTransition what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, Qt
from cutienator.QtGui import QGuiApplication
from cutienator.QtStateMachine import QKeyEventTransition

from tests.charon_test import CharonTest


class TestQKeyEventTransition(CharonTest):
  """The functions of QKeyEventTransition."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QKeyEventTransition()
    self.other = QKeyEventTransition()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QKeyEventTransition::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QKeyEventTransition.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QKeyEventTransition.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QKeyEventTransition.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QKeyEventTransition.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QKeyEventTransition::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_key(self) -> None:
    """What 'key' answers."""
    one, other = self.one, self.other
    #  int QKeyEventTransition::key() const
    self.assertAnswer(one.key(), 0)
    self.assertAnswer(other.key(), 0)

  def test_modifier_mask(self) -> None:
    """What 'modifierMask' answers."""
    one, other = self.one, self.other
    #  Qt::KeyboardModifiers QKeyEventTransition::modifierMask() const
    self.assertAnswer(one.modifierMask(), Qt.KeyboardModifiers.NoModifier)
    self.assertAnswer(other.modifierMask(), Qt.KeyboardModifiers.NoModifier)

  def test_set_key(self) -> None:
    """What 'setKey' answers."""
    one, other = self.one, self.other
    #  void QKeyEventTransition::setKey(int key)
    one.setKey(2)
    self.assertAnswer(one.key(), 2)
    other.setKey(3)
    self.assertAnswer(other.key(), 3)

  def test_set_modifier_mask(self) -> None:
    """What 'setModifierMask' answers."""
    one = self.one
    #  void QKeyEventTransition::setModifierMask(Qt::KeyboardModifiers
    #      modifiers)
    one.setModifierMask(Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(one.modifierMask(), Qt.KeyboardModifiers.ShiftModifier)

  def test_on_transition(self) -> None:
    """What 'onTransition' answers."""
    one, other = self.one, self.other
    #  void QKeyEventTransition::onTransition(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.onTransition(event)
    event = QEvent(QEvent.Type.Leave)
    other.onTransition(event)

  def test_event_test(self) -> None:
    """What 'eventTest' answers."""
    one, other = self.one, self.other
    #  bool QKeyEventTransition::eventTest(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventTest(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventTest(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventTest(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventTest(event), False)
