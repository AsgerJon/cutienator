"""
TestQCanUniqueIdDescription asks each function of QCanUniqueIdDescription
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QSysInfo
from cutienator.QtSerialBus import QCanUniqueIdDescription, QtCanBus

from tests.charon_test import CharonTest


class TestQCanUniqueIdDescription(CharonTest):
  """The functions of QCanUniqueIdDescription."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCanUniqueIdDescription()
    self.other = QCanUniqueIdDescription()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QCanUniqueIdDescription::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_source(self) -> None:
    """What 'source' answers."""
    one, other = self.one, self.other
    #  QtCanBus::DataSource QCanUniqueIdDescription::source() const
    self.assertAnswer(one.source(), QtCanBus.DataSource.FrameId)
    self.assertAnswer(other.source(), QtCanBus.DataSource.FrameId)

  def test_start_bit(self) -> None:
    """What 'startBit' answers."""
    one, other = self.one, self.other
    #  quint16 QCanUniqueIdDescription::startBit() const
    self.assertAnswer(one.startBit(), 0)
    self.assertAnswer(other.startBit(), 0)

  def test_bit_length(self) -> None:
    """What 'bitLength' answers."""
    one, other = self.one, self.other
    #  quint8 QCanUniqueIdDescription::bitLength() const
    self.assertAnswer(one.bitLength(), 0)
    self.assertAnswer(other.bitLength(), 0)

  def test_endian(self) -> None:
    """What 'endian' answers."""
    one, other = self.one, self.other
    #  QSysInfo::Endian QCanUniqueIdDescription::endian() const
    self.assertAnswer(one.endian(), QSysInfo.Endian.LittleEndian)
    self.assertAnswer(other.endian(), QSysInfo.Endian.LittleEndian)

  def test_set_source(self) -> None:
    """What 'setSource' answers."""
    one, other = self.one, self.other
    #  void QCanUniqueIdDescription::setSource(QtCanBus::DataSource source)
    one.setSource(QtCanBus.DataSource.FrameId)
    other.setSource(QtCanBus.DataSource.FrameId)

  def test_set_start_bit(self) -> None:
    """What 'setStartBit' answers."""
    one, other = self.one, self.other
    #  void QCanUniqueIdDescription::setStartBit(quint16 bit)
    one.setStartBit(2)
    self.assertAnswer(one.startBit(), 2)
    other.setStartBit(3)
    self.assertAnswer(other.startBit(), 3)

  def test_set_bit_length(self) -> None:
    """What 'setBitLength' answers."""
    one, other = self.one, self.other
    #  void QCanUniqueIdDescription::setBitLength(quint8 length)
    one.setBitLength(2)
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(one.bitLength(), 2)
    other.setBitLength(3)
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(other.bitLength(), 3)

  def test_set_endian(self) -> None:
    """What 'setEndian' answers."""
    one, other = self.one, self.other
    #  void QCanUniqueIdDescription::setEndian(QSysInfo::Endian endian)
    one.setEndian(QSysInfo.Endian.LittleEndian)
    other.setEndian(QSysInfo.Endian.ByteOrder)

  def test_made(self) -> None:
    """What a new QCanUniqueIdDescription answers."""
    one, other = self.one, self.other
    #  QCanUniqueIdDescription::QCanUniqueIdDescription()
    made = QCanUniqueIdDescription()
    #  QCanUniqueIdDescription::QCanUniqueIdDescription(const
    #      QCanUniqueIdDescription &other)
    made = QCanUniqueIdDescription(other)
    made = QCanUniqueIdDescription(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QCanUniqueIdDescription::swap(QCanUniqueIdDescription &other)
    one.swap(other)
    other.swap(one)
