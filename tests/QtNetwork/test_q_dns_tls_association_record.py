"""
TestQDnsTlsAssociationRecord asks each function of QDnsTlsAssociationRecord
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtNetwork import QDnsTlsAssociationRecord

from tests.charon_test import CharonTest


class TestQDnsTlsAssociationRecord(CharonTest):
  """The functions of QDnsTlsAssociationRecord."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDnsTlsAssociationRecord()
    self.other = QDnsTlsAssociationRecord()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QDnsTlsAssociationRecord::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_time_to_live(self) -> None:
    """What 'timeToLive' answers."""
    one, other = self.one, self.other
    #  quint32 QDnsTlsAssociationRecord::timeToLive() const
    self.assertAnswer(one.timeToLive(), 0)
    self.assertAnswer(other.timeToLive(), 0)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QByteArray QDnsTlsAssociationRecord::value() const
    self.assertAnswer(one.value(), QByteArray(b''))
    self.assertAnswer(other.value(), QByteArray(b''))

  def test_made(self) -> None:
    """What a new QDnsTlsAssociationRecord answers."""
    one, other = self.one, self.other
    #  QDnsTlsAssociationRecord::QDnsTlsAssociationRecord()
    made = QDnsTlsAssociationRecord()
    #  QDnsTlsAssociationRecord::QDnsTlsAssociationRecord(const
    #      QDnsTlsAssociationRecord &other)
    made = QDnsTlsAssociationRecord(other)
    made = QDnsTlsAssociationRecord(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QDnsTlsAssociationRecord::swap(QDnsTlsAssociationRecord &other)
    one.swap(other)
    other.swap(one)
