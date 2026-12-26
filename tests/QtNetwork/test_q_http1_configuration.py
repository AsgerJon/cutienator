"""
TestQHttp1Configuration asks each function of QHttp1Configuration what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtNetwork import QHttp1Configuration

from tests.charon_test import CharonTest


class TestQHttp1Configuration(CharonTest):
  """The functions of QHttp1Configuration."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHttp1Configuration()
    self.other = QHttp1Configuration()

  def test_number_of_connections_per_host(self) -> None:
    """What 'numberOfConnectionsPerHost' answers."""
    one, other = self.one, self.other
    #  qsizetype QHttp1Configuration::numberOfConnectionsPerHost() const
    self.assertAnswer(one.numberOfConnectionsPerHost(), 6)
    self.assertAnswer(other.numberOfConnectionsPerHost(), 6)

  def test_set_number_of_connections_per_host(self) -> None:
    """What 'setNumberOfConnectionsPerHost' answers."""
    one, other = self.one, self.other
    #  void QHttp1Configuration::setNumberOfConnectionsPerHost(qsizetype
    #      amount)
    one.setNumberOfConnectionsPerHost(2)
    self.assertAnswer(one.numberOfConnectionsPerHost(), 2)
    other.setNumberOfConnectionsPerHost(3)
    self.assertAnswer(other.numberOfConnectionsPerHost(), 3)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QHttp1Configuration &lhs, const
    #      QHttp1Configuration &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QHttp1Configuration(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QHttp1Configuration &lhs, const
    #      QHttp1Configuration &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QHttp1Configuration(), False)

  def test_made(self) -> None:
    """What a new QHttp1Configuration answers."""
    one, other = self.one, self.other
    #  QHttp1Configuration::QHttp1Configuration()
    made = QHttp1Configuration()
    #  QHttp1Configuration::QHttp1Configuration(const QHttp1Configuration
    #      &other)
    made = QHttp1Configuration(other)
    made = QHttp1Configuration(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QHttp1Configuration::swap(QHttp1Configuration &other)
    one.swap(other)
    other.swap(one)
