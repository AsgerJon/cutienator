"""
TestQInputSequence asks each function of QInputSequence what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DInput import QActionInput, QInputSequence
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQInputSequence(CharonTest):
  """The functions of QInputSequence."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QInputSequence()
    self.other = QInputSequence()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DInput::QInputSequence::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QInputSequence.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QInputSequence.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QInputSequence.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QInputSequence.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DInput::QInputSequence::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_timeout(self) -> None:
    """What 'timeout' answers."""
    one, other = self.one, self.other
    #  int Qt3DInput::QInputSequence::timeout() const
    self.assertAnswer(one.timeout(), 0)
    self.assertAnswer(other.timeout(), 0)

  def test_button_interval(self) -> None:
    """What 'buttonInterval' answers."""
    one, other = self.one, self.other
    #  int Qt3DInput::QInputSequence::buttonInterval() const
    self.assertAnswer(one.buttonInterval(), 0)
    self.assertAnswer(other.buttonInterval(), 0)

  def test_sequences(self) -> None:
    """What 'sequences' answers."""
    one, other = self.one, self.other
    #  QList<QAbstractActionInput *> Qt3DInput::QInputSequence::sequences()
    #      const
    self.assertEqual(len(one.sequences()), 0)
    self.assertEqual(len(other.sequences()), 0)

  def test_set_timeout(self) -> None:
    """What 'setTimeout' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QInputSequence::setTimeout(int timeout)
    one.setTimeout(2)
    self.assertAnswer(one.timeout(), 2)
    other.setTimeout(3)
    self.assertAnswer(other.timeout(), 3)

  def test_set_button_interval(self) -> None:
    """What 'setButtonInterval' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QInputSequence::setButtonInterval(int buttonInterval)
    one.setButtonInterval(2)
    self.assertAnswer(one.buttonInterval(), 2)
    other.setButtonInterval(3)
    self.assertAnswer(other.buttonInterval(), 3)

  def test_made(self) -> None:
    """What a new QInputSequence answers."""
    #  Qt3DInput::QInputSequence::QInputSequence(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QInputSequence(parent)
    parent2 = QNode()
    made = QInputSequence(parent2)
    made = QInputSequence()

  def test_add_sequence(self) -> None:
    """What 'addSequence' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QInputSequence::addSequence(QAbstractActionInput
    #      *input)
    input = QActionInput()
    one.addSequence(input)
    self.assertEqual(len(one.sequences()), 1)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    input2 = QActionInput()
    other.addSequence(input2)
    self.assertEqual(len(other.sequences()), 1)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_remove_sequence(self) -> None:
    """What 'removeSequence' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QInputSequence::removeSequence(QAbstractActionInput
    #      *input)
    input = QActionInput()
    one.removeSequence(input)
    input2 = QActionInput()
    other.removeSequence(input2)

  def test_timeout_changed(self) -> None:
    """What 'timeoutChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QInputSequence::timeoutChanged(int timeout)
    self.assertEmits(one.timeoutChanged, (2,), (2,))
    self.assertEmits(other.timeoutChanged, (3,), (3,))

  def test_button_interval_changed(self) -> None:
    """What 'buttonIntervalChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QInputSequence::buttonIntervalChanged(int
    #      buttonInterval)
    self.assertEmits(one.buttonIntervalChanged, (2,), (2,))
    self.assertEmits(other.buttonIntervalChanged, (3,), (3,))
