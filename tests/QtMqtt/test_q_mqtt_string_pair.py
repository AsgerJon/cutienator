"""
TestQMqttStringPair asks each function of QMqttStringPair what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtMqtt import QMqttStringPair

from tests.charon_test import CharonTest


class TestQMqttStringPair(CharonTest):
  """The functions of QMqttStringPair."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMqttStringPair('Hello World', 'abcdefgh')
    self.other = QMqttStringPair()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QMqttStringPair::name() const
    self.assertAnswer(one.name(), 'Hello World')
    self.assertAnswer(other.name(), '')

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QString QMqttStringPair::value() const
    self.assertAnswer(one.value(), 'abcdefgh')
    self.assertAnswer(other.value(), '')

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void QMqttStringPair::setName(const QString &n)
    one.setName('Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QMqttStringPair::setValue(const QString &v)
    one.setValue('Hello World')
    self.assertAnswer(one.value(), 'Hello World')
    other.setValue('abcdefgh')
    self.assertAnswer(other.value(), 'abcdefgh')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QMqttStringPair::operator==(const QMqttStringPair &other) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QMqttStringPair('Hello World', 'abcdefgh'), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QMqttStringPair::operator!=(const QMqttStringPair &other) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QMqttStringPair('Hello World', 'abcdefgh'), True)

  def test_made(self) -> None:
    """What a new QMqttStringPair answers."""
    one, other = self.one, self.other
    #  QMqttStringPair::QMqttStringPair()
    made = QMqttStringPair()
    self.assertAnswer(made.name(), '')
    self.assertAnswer(made.value(), '')
    #  QMqttStringPair::QMqttStringPair(const QString &name, const QString
    #      &value)
    made = QMqttStringPair('Hello World', 'abcdefgh')
    made = QMqttStringPair('abcdefgh', 'x=1; y=2')
    self.assertAnswer(made.name(), 'abcdefgh')
    self.assertAnswer(made.value(), 'x=1; y=2')
    #  QMqttStringPair::QMqttStringPair(const QMqttStringPair &a0)
    made = QMqttStringPair(other)
    self.assertAnswer(made.name(), '')
    self.assertAnswer(made.value(), '')
    made = QMqttStringPair(one)
