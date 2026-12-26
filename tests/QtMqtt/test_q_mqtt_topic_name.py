"""
TestQMqttTopicName asks each function of QMqttTopicName what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QLatin1String, QStringList
from cutienator.QtMqtt import QMqttTopicName

from tests.charon_test import CharonTest


class TestQMqttTopicName(CharonTest):
  """The functions of QMqttTopicName."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMqttTopicName('Hello World')
    self.other = QMqttTopicName()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QMqttTopicName::name() const
    self.assertAnswer(one.name(), 'Hello World')
    self.assertAnswer(other.name(), '')

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QMqttTopicName::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), False)

  def test_level_count(self) -> None:
    """What 'levelCount' answers."""
    one, other = self.one, self.other
    #  int QMqttTopicName::levelCount() const
    self.assertAnswer(one.levelCount(), 1)
    self.assertAnswer(other.levelCount(), 0)

  def test_levels(self) -> None:
    """What 'levels' answers."""
    one, other = self.one, self.other
    #  QStringList QMqttTopicName::levels() const
    self.assertAnswer(one.levels(), QStringList(['Hello World']))
    self.assertAnswer(other.levels(), QStringList(['']))

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void QMqttTopicName::setName(const QString &name)
    one.setName('Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(other.levelCount(), 1)
    self.assertAnswer(other.levels(), QStringList(['abcdefgh']))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QMqttTopicName &lhs, const QMqttTopicName &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QMqttTopicName('Hello World'), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QMqttTopicName &lhs, const QMqttTopicName &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QMqttTopicName('Hello World'), True)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const QMqttTopicName &lhs, const QMqttTopicName &rhs)
    self.assertAnswer(one < other, False)
    self.assertAnswer(other < one, True)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < QMqttTopicName('Hello World'), True)

  def test_made(self) -> None:
    """What a new QMqttTopicName answers."""
    one, other = self.one, self.other
    #  QMqttTopicName::QMqttTopicName(const QString &name)
    made = QMqttTopicName('Hello World')
    made = QMqttTopicName('abcdefgh')
    self.assertAnswer(made.name(), 'abcdefgh')
    self.assertAnswer(made.levels(), QStringList(['abcdefgh']))
    made = QMqttTopicName()
    self.assertAnswer(made.name(), '')
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.levelCount(), 0)
    self.assertAnswer(made.levels(), QStringList(['']))
    #  QMqttTopicName::QMqttTopicName(const QLatin1String &name)
    made = QMqttTopicName(QLatin1String('Hello World'))
    made = QMqttTopicName(QLatin1String('abcdefgh'))
    self.assertAnswer(made.name(), 'abcdefgh')
    self.assertAnswer(made.levels(), QStringList(['abcdefgh']))
    #  QMqttTopicName::QMqttTopicName(const QMqttTopicName &name)
    made = QMqttTopicName(other)
    self.assertAnswer(made.name(), '')
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.levelCount(), 0)
    self.assertAnswer(made.levels(), QStringList(['']))
    made = QMqttTopicName(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QMqttTopicName::swap(QMqttTopicName &other)
    one.swap(other)
    self.assertAnswer(one.name(), '')
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(one.levelCount(), 0)
    self.assertAnswer(one.levels(), QStringList(['']))
    other.swap(one)
