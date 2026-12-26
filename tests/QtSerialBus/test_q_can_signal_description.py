"""
TestQCanSignalDescription asks each function of QCanSignalDescription what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QHash, QList, QSysInfo, QVariant
from cutienator.QtSerialBus import QCanSignalDescription, QtCanBus

from tests.charon_test import CharonTest


class TestQCanSignalDescription(CharonTest):
  """The functions of QCanSignalDescription."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCanSignalDescription()
    self.other = QCanSignalDescription()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QCanSignalDescription::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QCanSignalDescription::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_physical_unit(self) -> None:
    """What 'physicalUnit' answers."""
    one, other = self.one, self.other
    #  QString QCanSignalDescription::physicalUnit() const
    self.assertAnswer(one.physicalUnit(), '')
    self.assertAnswer(other.physicalUnit(), '')

  def test_receiver(self) -> None:
    """What 'receiver' answers."""
    one, other = self.one, self.other
    #  QString QCanSignalDescription::receiver() const
    self.assertAnswer(one.receiver(), '')
    self.assertAnswer(other.receiver(), '')

  def test_comment(self) -> None:
    """What 'comment' answers."""
    one, other = self.one, self.other
    #  QString QCanSignalDescription::comment() const
    self.assertAnswer(one.comment(), '')
    self.assertAnswer(other.comment(), '')

  def test_data_source(self) -> None:
    """What 'dataSource' answers."""
    one, other = self.one, self.other
    #  QtCanBus::DataSource QCanSignalDescription::dataSource() const
    self.assertAnswer(one.dataSource(), QtCanBus.DataSource.Payload)
    self.assertAnswer(other.dataSource(), QtCanBus.DataSource.Payload)

  def test_data_endian(self) -> None:
    """What 'dataEndian' answers."""
    one, other = self.one, self.other
    #  QSysInfo::Endian QCanSignalDescription::dataEndian() const
    self.assertAnswer(one.dataEndian(), QSysInfo.Endian.BigEndian)
    self.assertAnswer(other.dataEndian(), QSysInfo.Endian.BigEndian)

  def test_data_format(self) -> None:
    """What 'dataFormat' answers."""
    one, other = self.one, self.other
    #  QtCanBus::DataFormat QCanSignalDescription::dataFormat() const
    self.assertAnswer(one.dataFormat(), QtCanBus.DataFormat.SignedInteger)
    self.assertAnswer(other.dataFormat(), QtCanBus.DataFormat.SignedInteger)

  def test_start_bit(self) -> None:
    """What 'startBit' answers."""
    one, other = self.one, self.other
    #  quint16 QCanSignalDescription::startBit() const
    self.assertAnswer(one.startBit(), 0)
    self.assertAnswer(other.startBit(), 0)

  def test_bit_length(self) -> None:
    """What 'bitLength' answers."""
    one, other = self.one, self.other
    #  quint16 QCanSignalDescription::bitLength() const
    self.assertAnswer(one.bitLength(), 0)
    self.assertAnswer(other.bitLength(), 0)

  def test_factor(self) -> None:
    """What 'factor' answers."""
    one, other = self.one, self.other
    #  double QCanSignalDescription::factor() const
    self.assertAnswer(one.factor(), float('nan'))
    self.assertAnswer(other.factor(), float('nan'))

  def test_offset(self) -> None:
    """What 'offset' answers."""
    one, other = self.one, self.other
    #  double QCanSignalDescription::offset() const
    self.assertAnswer(one.offset(), float('nan'))
    self.assertAnswer(other.offset(), float('nan'))

  def test_scaling(self) -> None:
    """What 'scaling' answers."""
    one, other = self.one, self.other
    #  double QCanSignalDescription::scaling() const
    self.assertAnswer(one.scaling(), float('nan'))
    self.assertAnswer(other.scaling(), float('nan'))

  def test_minimum(self) -> None:
    """What 'minimum' answers."""
    one, other = self.one, self.other
    #  double QCanSignalDescription::minimum() const
    self.assertAnswer(one.minimum(), float('nan'))
    self.assertAnswer(other.minimum(), float('nan'))

  def test_maximum(self) -> None:
    """What 'maximum' answers."""
    one, other = self.one, self.other
    #  double QCanSignalDescription::maximum() const
    self.assertAnswer(one.maximum(), float('nan'))
    self.assertAnswer(other.maximum(), float('nan'))

  def test_multiplex_state(self) -> None:
    """What 'multiplexState' answers."""
    one, other = self.one, self.other
    #  QtCanBus::MultiplexState QCanSignalDescription::multiplexState() const
    self.assertAnswer(one.multiplexState(), QtCanBus.MultiplexState.NULL)
    self.assertAnswer(other.multiplexState(), QtCanBus.MultiplexState.NULL)

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void QCanSignalDescription::setName(const QString &name)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_set_physical_unit(self) -> None:
    """What 'setPhysicalUnit' answers."""
    one, other = self.one, self.other
    #  void QCanSignalDescription::setPhysicalUnit(const QString &unit)
    one.setPhysicalUnit('Hello World')
    self.assertAnswer(one.physicalUnit(), 'Hello World')
    other.setPhysicalUnit('abcdefgh')
    self.assertAnswer(other.physicalUnit(), 'abcdefgh')

  def test_set_receiver(self) -> None:
    """What 'setReceiver' answers."""
    one, other = self.one, self.other
    #  void QCanSignalDescription::setReceiver(const QString &receiver)
    one.setReceiver('Hello World')
    self.assertAnswer(one.receiver(), 'Hello World')
    other.setReceiver('abcdefgh')
    self.assertAnswer(other.receiver(), 'abcdefgh')

  def test_set_comment(self) -> None:
    """What 'setComment' answers."""
    one, other = self.one, self.other
    #  void QCanSignalDescription::setComment(const QString &text)
    one.setComment('Hello World')
    self.assertAnswer(one.comment(), 'Hello World')
    other.setComment('abcdefgh')
    self.assertAnswer(other.comment(), 'abcdefgh')

  def test_set_data_source(self) -> None:
    """What 'setDataSource' answers."""
    one, other = self.one, self.other
    #  void QCanSignalDescription::setDataSource(QtCanBus::DataSource source)
    one.setDataSource(QtCanBus.DataSource.FrameId)
    self.assertAnswer(one.dataSource(), QtCanBus.DataSource.FrameId)
    other.setDataSource(QtCanBus.DataSource.FrameId)
    self.assertAnswer(other.dataSource(), QtCanBus.DataSource.FrameId)

  def test_set_data_endian(self) -> None:
    """What 'setDataEndian' answers."""
    one, other = self.one, self.other
    #  void QCanSignalDescription::setDataEndian(QSysInfo::Endian endian)
    one.setDataEndian(QSysInfo.Endian.LittleEndian)
    self.assertAnswer(one.dataEndian(), QSysInfo.Endian.LittleEndian)
    other.setDataEndian(QSysInfo.Endian.ByteOrder)
    self.assertAnswer(other.dataEndian(), QSysInfo.Endian.LittleEndian)

  def test_set_data_format(self) -> None:
    """What 'setDataFormat' answers."""
    one, other = self.one, self.other
    #  void QCanSignalDescription::setDataFormat(QtCanBus::DataFormat format)
    one.setDataFormat(QtCanBus.DataFormat.UnsignedInteger)
    self.assertAnswer(one.dataFormat(), QtCanBus.DataFormat.UnsignedInteger)
    other.setDataFormat(QtCanBus.DataFormat.AsciiString)
    self.assertAnswer(other.dataFormat(), QtCanBus.DataFormat.AsciiString)

  def test_set_start_bit(self) -> None:
    """What 'setStartBit' answers."""
    one, other = self.one, self.other
    #  void QCanSignalDescription::setStartBit(quint16 bit)
    one.setStartBit(2)
    self.assertAnswer(one.startBit(), 2)
    other.setStartBit(3)
    self.assertAnswer(other.startBit(), 3)

  def test_set_bit_length(self) -> None:
    """What 'setBitLength' answers."""
    one, other = self.one, self.other
    #  void QCanSignalDescription::setBitLength(quint16 length)
    one.setBitLength(2)
    self.assertAnswer(one.bitLength(), 2)
    other.setBitLength(3)
    self.assertAnswer(other.bitLength(), 3)

  def test_set_factor(self) -> None:
    """What 'setFactor' answers."""
    one, other = self.one, self.other
    #  void QCanSignalDescription::setFactor(double factor)
    one.setFactor(1.5)
    self.assertAnswer(one.factor(), 1.5)
    other.setFactor(0.25)
    self.assertAnswer(other.factor(), 0.25)

  def test_set_offset(self) -> None:
    """What 'setOffset' answers."""
    one, other = self.one, self.other
    #  void QCanSignalDescription::setOffset(double offset)
    one.setOffset(1.5)
    self.assertAnswer(one.offset(), 1.5)
    other.setOffset(0.25)
    self.assertAnswer(other.offset(), 0.25)

  def test_set_scaling(self) -> None:
    """What 'setScaling' answers."""
    one, other = self.one, self.other
    #  void QCanSignalDescription::setScaling(double scaling)
    one.setScaling(1.5)
    self.assertAnswer(one.scaling(), 1.5)
    other.setScaling(0.25)
    self.assertAnswer(other.scaling(), 0.25)

  def test_set_range(self) -> None:
    """What 'setRange' answers."""
    one, other = self.one, self.other
    #  void QCanSignalDescription::setRange(double minimum, double maximum)
    one.setRange(1.5, 0.25)
    self.assertAnswer(one.minimum(), 0.25)
    self.assertAnswer(one.maximum(), 1.5)
    other.setRange(0.25, 3.0)
    self.assertAnswer(other.minimum(), 0.25)
    self.assertAnswer(other.maximum(), 3.0)

  def test_set_multiplex_state(self) -> None:
    """What 'setMultiplexState' answers."""
    one, other = self.one, self.other
    #  void QCanSignalDescription::setMultiplexState(QtCanBus::MultiplexState
    #      state)
    one.setMultiplexState(QtCanBus.MultiplexState.MultiplexorSwitch)
    self.assertAnswer(
        one.multiplexState(), QtCanBus.MultiplexState.MultiplexorSwitch)
    other.setMultiplexState(QtCanBus.MultiplexState.SwitchAndSignal)
    self.assertAnswer(
        other.multiplexState(), QtCanBus.MultiplexState.SwitchAndSignal)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug dbg, const QCanSignalDescription &sig)
    self.assertAnswer(
        self.debugged(one),
        'QCanSignalDescription("", Source = Payload, Format = SignedInteger'
        ', Endian = 0, StartBit = 0, BitLength = 0, Factor = nan, Offset = '
        'nan, Scaling = nan, Minimum = nan, Maximum = nan, Multiplex State '
        '= None) ')
    self.assertAnswer(
        self.debugged(other),
        'QCanSignalDescription("", Source = Payload, Format = SignedInteger'
        ', Endian = 0, StartBit = 0, BitLength = 0, Factor = nan, Offset = '
        'nan, Scaling = nan, Minimum = nan, Maximum = nan, Multiplex State '
        '= None) ')

  def test_made(self) -> None:
    """What a new QCanSignalDescription answers."""
    one, other = self.one, self.other
    #  QCanSignalDescription::QCanSignalDescription()
    made = QCanSignalDescription()
    #  QCanSignalDescription::QCanSignalDescription(const
    #      QCanSignalDescription &other)
    made = QCanSignalDescription(other)
    made = QCanSignalDescription(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QCanSignalDescription::swap(QCanSignalDescription &other)
    one.swap(other)
    other.swap(one)

  def test_clear_multiplex_signals(self) -> None:
    """What 'clearMultiplexSignals' answers."""
    one, other = self.one, self.other
    #  void QCanSignalDescription::clearMultiplexSignals()
    one.clearMultiplexSignals()
    other.clearMultiplexSignals()

  def test_add_multiplex_signal(self) -> None:
    """What 'addMultiplexSignal' answers."""
    one, other = self.one, self.other
    #  void QCanSignalDescription::addMultiplexSignal(const QString &name,
    #      const QVariant &value)
    one.addMultiplexSignal('Hello World', QVariant(5))
    other.addMultiplexSignal('abcdefgh', QVariant('12'))

  def test_multiplex_signals(self) -> None:
    """What 'multiplexSignals' answers."""
    one, other = self.one, self.other
    #  MultiplexSignalValues QCanSignalDescription::multiplexSignals() const
    self.assertAnswer(
        one.multiplexSignals(),
        QHash[str, QList[QCanSignalDescription.MultiplexValueRange]]({}))
    self.assertAnswer(
        other.multiplexSignals(),
        QHash[str, QList[QCanSignalDescription.MultiplexValueRange]]({}))
