"""
TestQMqttTopicFilter asks each function of QMqttTopicFilter what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QLatin1String
from cutienator.QtMqtt import QMqttTopicFilter, QMqttTopicName

from tests.charon_test import CharonTest


class TestQMqttTopicFilter(CharonTest):
  """The functions of QMqttTopicFilter."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMqttTopicFilter('Hello World')
    self.other = QMqttTopicFilter()

  def test_filter(self) -> None:
    """What 'filter' answers."""
    one, other = self.one, self.other
    #  QString QMqttTopicFilter::filter() const
    self.assertAnswer(one.filter(), 'Hello World')
    self.assertAnswer(other.filter(), '')

  def test_shared_subscription_name(self) -> None:
    """What 'sharedSubscriptionName' answers."""
    one, other = self.one, self.other
    #  QString QMqttTopicFilter::sharedSubscriptionName() const
    self.assertAnswer(one.sharedSubscriptionName(), '')
    self.assertAnswer(other.sharedSubscriptionName(), '')

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QMqttTopicFilter::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), False)

  def test_match(self) -> None:
    """What 'match' answers."""
    one, other = self.one, self.other
    #  bool QMqttTopicFilter::match(const QMqttTopicName &name, MatchOptions
    #      matchOptions) const
    self.assertAnswer(
        one.match(
            QMqttTopicName('Hello World'),
            QMqttTopicFilter.MatchOptions
            .WildcardsDontMatchDollarTopicMatchOption),
        True)
    self.assertAnswer(
        other.match(
            QMqttTopicName(),
            QMqttTopicFilter.MatchOptions
            .WildcardsDontMatchDollarTopicMatchOption),
        False)
    self.assertAnswer(
        one.match(
            QMqttTopicName('Hello World'),
            QMqttTopicFilter.MatchOptions
            .WildcardsDontMatchDollarTopicMatchOption),
        True)
    self.assertAnswer(
        other.match(
            QMqttTopicName(),
            QMqttTopicFilter.MatchOptions
            .WildcardsDontMatchDollarTopicMatchOption),
        False)
    self.assertAnswer(one.match(QMqttTopicName('Hello World')), True)

  def test_set_filter(self) -> None:
    """What 'setFilter' answers."""
    one, other = self.one, self.other
    #  void QMqttTopicFilter::setFilter(const QString &filter)
    one.setFilter('Hello World')
    other.setFilter('abcdefgh')
    self.assertAnswer(other.filter(), 'abcdefgh')
    self.assertAnswer(other.isValid(), True)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QMqttTopicFilter &lhs, const QMqttTopicFilter
    #      &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QMqttTopicFilter('Hello World'), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QMqttTopicFilter &lhs, const QMqttTopicFilter
    #      &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QMqttTopicFilter('Hello World'), True)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const QMqttTopicFilter &lhs, const QMqttTopicFilter
    #      &rhs)
    self.assertAnswer(one < other, False)
    self.assertAnswer(other < one, True)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < QMqttTopicFilter('Hello World'), True)

  def test_made(self) -> None:
    """What a new QMqttTopicFilter answers."""
    one, other = self.one, self.other
    #  QMqttTopicFilter::QMqttTopicFilter(const QString &filter)
    made = QMqttTopicFilter('Hello World')
    made = QMqttTopicFilter('abcdefgh')
    self.assertAnswer(made.filter(), 'abcdefgh')
    made = QMqttTopicFilter()
    self.assertAnswer(made.filter(), '')
    self.assertAnswer(made.isValid(), False)
    #  QMqttTopicFilter::QMqttTopicFilter(const QLatin1String &filter)
    made = QMqttTopicFilter(QLatin1String('Hello World'))
    made = QMqttTopicFilter(QLatin1String('abcdefgh'))
    self.assertAnswer(made.filter(), 'abcdefgh')
    #  QMqttTopicFilter::QMqttTopicFilter(const QMqttTopicFilter &filter)
    made = QMqttTopicFilter(other)
    self.assertAnswer(made.filter(), '')
    self.assertAnswer(made.isValid(), False)
    made = QMqttTopicFilter(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QMqttTopicFilter::swap(QMqttTopicFilter &other)
    one.swap(other)
    self.assertAnswer(one.filter(), '')
    self.assertAnswer(one.isValid(), False)
    other.swap(one)
