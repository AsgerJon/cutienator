"""
TestQDnsMailExchangeRecord asks each function of QDnsMailExchangeRecord what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtNetwork import QDnsMailExchangeRecord

from tests.charon_test import CharonTest


class TestQDnsMailExchangeRecord(CharonTest):
  """The functions of QDnsMailExchangeRecord."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDnsMailExchangeRecord()
    self.other = QDnsMailExchangeRecord()

  def test_exchange(self) -> None:
    """What 'exchange' answers."""
    one, other = self.one, self.other
    #  QString QDnsMailExchangeRecord::exchange() const
    self.assertAnswer(one.exchange(), '')
    self.assertAnswer(other.exchange(), '')

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QDnsMailExchangeRecord::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_preference(self) -> None:
    """What 'preference' answers."""
    one, other = self.one, self.other
    #  quint16 QDnsMailExchangeRecord::preference() const
    self.assertAnswer(one.preference(), 0)
    self.assertAnswer(other.preference(), 0)

  def test_time_to_live(self) -> None:
    """What 'timeToLive' answers."""
    one, other = self.one, self.other
    #  quint32 QDnsMailExchangeRecord::timeToLive() const
    self.assertAnswer(one.timeToLive(), 0)
    self.assertAnswer(other.timeToLive(), 0)

  def test_made(self) -> None:
    """What a new QDnsMailExchangeRecord answers."""
    one, other = self.one, self.other
    #  QDnsMailExchangeRecord::QDnsMailExchangeRecord()
    made = QDnsMailExchangeRecord()
    #  QDnsMailExchangeRecord::QDnsMailExchangeRecord(const
    #      QDnsMailExchangeRecord &other)
    made = QDnsMailExchangeRecord(other)
    made = QDnsMailExchangeRecord(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QDnsMailExchangeRecord::swap(QDnsMailExchangeRecord &other)
    one.swap(other)
    other.swap(one)
