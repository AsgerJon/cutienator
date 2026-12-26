"""
TestQDnsHostAddressRecord asks each function of QDnsHostAddressRecord what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtNetwork import QDnsHostAddressRecord, QHostAddress

from tests.charon_test import CharonTest


class TestQDnsHostAddressRecord(CharonTest):
  """The functions of QDnsHostAddressRecord."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDnsHostAddressRecord()
    self.other = QDnsHostAddressRecord()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QDnsHostAddressRecord::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_time_to_live(self) -> None:
    """What 'timeToLive' answers."""
    one, other = self.one, self.other
    #  quint32 QDnsHostAddressRecord::timeToLive() const
    self.assertAnswer(one.timeToLive(), 0)
    self.assertAnswer(other.timeToLive(), 0)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QHostAddress QDnsHostAddressRecord::value() const
    self.assertAnswer(one.value(), QHostAddress())
    self.assertAnswer(other.value(), QHostAddress())

  def test_made(self) -> None:
    """What a new QDnsHostAddressRecord answers."""
    one, other = self.one, self.other
    #  QDnsHostAddressRecord::QDnsHostAddressRecord()
    made = QDnsHostAddressRecord()
    #  QDnsHostAddressRecord::QDnsHostAddressRecord(const
    #      QDnsHostAddressRecord &other)
    made = QDnsHostAddressRecord(other)
    made = QDnsHostAddressRecord(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QDnsHostAddressRecord::swap(QDnsHostAddressRecord &other)
    one.swap(other)
    other.swap(one)
