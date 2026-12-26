"""
TestQDnsServiceRecord asks each function of QDnsServiceRecord what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtNetwork import QDnsServiceRecord

from tests.charon_test import CharonTest


class TestQDnsServiceRecord(CharonTest):
  """The functions of QDnsServiceRecord."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDnsServiceRecord()
    self.other = QDnsServiceRecord()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QDnsServiceRecord::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_port(self) -> None:
    """What 'port' answers."""
    one, other = self.one, self.other
    #  quint16 QDnsServiceRecord::port() const
    self.assertAnswer(one.port(), 0)
    self.assertAnswer(other.port(), 0)

  def test_priority(self) -> None:
    """What 'priority' answers."""
    one, other = self.one, self.other
    #  quint16 QDnsServiceRecord::priority() const
    self.assertAnswer(one.priority(), 0)
    self.assertAnswer(other.priority(), 0)

  def test_target(self) -> None:
    """What 'target' answers."""
    one, other = self.one, self.other
    #  QString QDnsServiceRecord::target() const
    self.assertAnswer(one.target(), '')
    self.assertAnswer(other.target(), '')

  def test_time_to_live(self) -> None:
    """What 'timeToLive' answers."""
    one, other = self.one, self.other
    #  quint32 QDnsServiceRecord::timeToLive() const
    self.assertAnswer(one.timeToLive(), 0)
    self.assertAnswer(other.timeToLive(), 0)

  def test_weight(self) -> None:
    """What 'weight' answers."""
    one, other = self.one, self.other
    #  quint16 QDnsServiceRecord::weight() const
    self.assertAnswer(one.weight(), 0)
    self.assertAnswer(other.weight(), 0)

  def test_made(self) -> None:
    """What a new QDnsServiceRecord answers."""
    one, other = self.one, self.other
    #  QDnsServiceRecord::QDnsServiceRecord()
    made = QDnsServiceRecord()
    #  QDnsServiceRecord::QDnsServiceRecord(const QDnsServiceRecord &other)
    made = QDnsServiceRecord(other)
    made = QDnsServiceRecord(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QDnsServiceRecord::swap(QDnsServiceRecord &other)
    one.swap(other)
    other.swap(one)
