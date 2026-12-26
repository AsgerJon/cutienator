"""
TestQDnsDomainNameRecord asks each function of QDnsDomainNameRecord what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtNetwork import QDnsDomainNameRecord

from tests.charon_test import CharonTest


class TestQDnsDomainNameRecord(CharonTest):
  """The functions of QDnsDomainNameRecord."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDnsDomainNameRecord()
    self.other = QDnsDomainNameRecord()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QDnsDomainNameRecord::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_time_to_live(self) -> None:
    """What 'timeToLive' answers."""
    one, other = self.one, self.other
    #  quint32 QDnsDomainNameRecord::timeToLive() const
    self.assertAnswer(one.timeToLive(), 0)
    self.assertAnswer(other.timeToLive(), 0)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QString QDnsDomainNameRecord::value() const
    self.assertAnswer(one.value(), '')
    self.assertAnswer(other.value(), '')

  def test_made(self) -> None:
    """What a new QDnsDomainNameRecord answers."""
    one, other = self.one, self.other
    #  QDnsDomainNameRecord::QDnsDomainNameRecord()
    made = QDnsDomainNameRecord()
    #  QDnsDomainNameRecord::QDnsDomainNameRecord(const QDnsDomainNameRecord
    #      &other)
    made = QDnsDomainNameRecord(other)
    made = QDnsDomainNameRecord(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QDnsDomainNameRecord::swap(QDnsDomainNameRecord &other)
    one.swap(other)
    other.swap(one)
