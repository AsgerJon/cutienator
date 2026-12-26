"""
TestQDnsTextRecord asks each function of QDnsTextRecord what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QList
from cutienator.QtNetwork import QDnsTextRecord

from tests.charon_test import CharonTest


class TestQDnsTextRecord(CharonTest):
  """The functions of QDnsTextRecord."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDnsTextRecord()
    self.other = QDnsTextRecord()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QDnsTextRecord::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_time_to_live(self) -> None:
    """What 'timeToLive' answers."""
    one, other = self.one, self.other
    #  quint32 QDnsTextRecord::timeToLive() const
    self.assertAnswer(one.timeToLive(), 0)
    self.assertAnswer(other.timeToLive(), 0)

  def test_values(self) -> None:
    """What 'values' answers."""
    one, other = self.one, self.other
    #  QList<QByteArray> QDnsTextRecord::values() const
    self.assertAnswer(one.values(), QList[QByteArray]([]))
    self.assertAnswer(other.values(), QList[QByteArray]([]))

  def test_made(self) -> None:
    """What a new QDnsTextRecord answers."""
    one, other = self.one, self.other
    #  QDnsTextRecord::QDnsTextRecord()
    made = QDnsTextRecord()
    #  QDnsTextRecord::QDnsTextRecord(const QDnsTextRecord &other)
    made = QDnsTextRecord(other)
    made = QDnsTextRecord(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QDnsTextRecord::swap(QDnsTextRecord &other)
    one.swap(other)
    other.swap(one)
