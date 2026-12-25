"""
TestQDataStream asks each function of QDataStream what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QByteArray, QDataStream, QIODeviceBase

from tests.charon_test import CharonTest


class TestQDataStream(CharonTest):
  """The functions of QDataStream."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDataStream()
    self.other = QDataStream()

  def test_device(self) -> None:
    """What 'device' answers."""
    one, other = self.one, self.other
    #  QIODevice *QDataStream::device() const
    self.assertIsNone(one.device())
    self.assertIsNone(other.device())

  def test_at_end(self) -> None:
    """What 'atEnd' answers."""
    one, other = self.one, self.other
    #  bool QDataStream::atEnd() const
    self.assertAnswer(one.atEnd(), True)
    self.assertAnswer(other.atEnd(), True)

  def test_status(self) -> None:
    """What 'status' answers."""
    one, other = self.one, self.other
    #  Status QDataStream::status() const
    self.assertAnswer(one.status(), QDataStream.Status.Ok)
    self.assertAnswer(other.status(), QDataStream.Status.Ok)

  def test_floating_point_precision(self) -> None:
    """What 'floatingPointPrecision' answers."""
    one, other = self.one, self.other
    #  FloatingPointPrecision QDataStream::floatingPointPrecision() const
    self.assertAnswer(
        one.floatingPointPrecision(),
        QDataStream.FloatingPointPrecision.DoublePrecision)
    self.assertAnswer(
        other.floatingPointPrecision(),
        QDataStream.FloatingPointPrecision.DoublePrecision)

  def test_byte_order(self) -> None:
    """What 'byteOrder' answers."""
    one, other = self.one, self.other
    #  ByteOrder QDataStream::byteOrder() const
    self.assertAnswer(one.byteOrder(), QDataStream.ByteOrder.BigEndian)
    self.assertAnswer(other.byteOrder(), QDataStream.ByteOrder.BigEndian)

  def test_version(self) -> None:
    """What 'version' answers."""
    one, other = self.one, self.other
    #  int QDataStream::version() const
    self.assertAnswer(one.version(), 24)
    self.assertAnswer(other.version(), 24)

  def test_is_device_transaction_started(self) -> None:
    """What 'isDeviceTransactionStarted' answers."""
    one, other = self.one, self.other
    #  bool QDataStream::isDeviceTransactionStarted() const
    self.assertAnswer(one.isDeviceTransactionStarted(), False)
    self.assertAnswer(other.isDeviceTransactionStarted(), False)

  def test_set_device(self) -> None:
    """What 'setDevice' answers."""
    one, other = self.one, self.other
    #  void QDataStream::setDevice(QIODevice *a0)
    a0 = QBuffer()
    one.setDevice(a0)
    a02 = QBuffer()
    other.setDevice(a02)

  def test_set_status(self) -> None:
    """What 'setStatus' answers."""
    one, other = self.one, self.other
    #  void QDataStream::setStatus(Status status)
    one.setStatus(QDataStream.Status.ReadPastEnd)
    self.assertAnswer(one.status(), QDataStream.Status.ReadPastEnd)
    other.setStatus(QDataStream.Status.SizeLimitExceeded)
    self.assertAnswer(other.status(), QDataStream.Status.SizeLimitExceeded)

  def test_set_floating_point_precision(self) -> None:
    """What 'setFloatingPointPrecision' answers."""
    one, other = self.one, self.other
    #  void QDataStream::setFloatingPointPrecision(FloatingPointPrecision
    #      precision)
    one.setFloatingPointPrecision(
        QDataStream.FloatingPointPrecision.DoublePrecision)
    other.setFloatingPointPrecision(
        QDataStream.FloatingPointPrecision.DoublePrecision)

  def test_set_byte_order(self) -> None:
    """What 'setByteOrder' answers."""
    one, other = self.one, self.other
    #  void QDataStream::setByteOrder(ByteOrder a0)
    one.setByteOrder(QDataStream.ByteOrder.LittleEndian)
    self.assertAnswer(one.byteOrder(), QDataStream.ByteOrder.LittleEndian)
    other.setByteOrder(QDataStream.ByteOrder.LittleEndian)
    self.assertAnswer(other.byteOrder(), QDataStream.ByteOrder.LittleEndian)

  def test_set_version(self) -> None:
    """What 'setVersion' answers."""
    one, other = self.one, self.other
    #  void QDataStream::setVersion(int a0)
    one.setVersion(2)
    self.assertAnswer(one.version(), 2)
    other.setVersion(3)
    self.assertAnswer(other.version(), 3)

  def test_lshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &QDataStream::operator<<(const char *str)
    one << 'Hello World'
    other << 'abcdefgh'
    #  QDataStream &QDataStream::operator<<(qint32 i)
    one << 2
    other << 3
    #  QDataStream &QDataStream::operator<<(bool i)
    one << True
    other << False
    #  QDataStream &QDataStream::operator<<(double f)
    one << 1.5
    other << 0.25
    #  QDataStream &QDataStream::operator<<(const char *str)
    one << 'Hello World'
    other << 'abcdefgh'

  def test_bool(self) -> None:
    """What 'operator bool' answers."""
    one, other = self.one, self.other
    #  bool QDataStream::operator bool() const
    self.assertAnswer(bool(one), True)
    self.assertAnswer(bool(other), True)

  def test_made(self) -> None:
    """What a new QDataStream answers."""
    #  QDataStream::QDataStream()
    made = QDataStream()
    #  QDataStream::QDataStream(QIODevice *a0)
    a03 = QBuffer()
    made = QDataStream(a03)
    a04 = QBuffer()
    made = QDataStream(a04)
    #  QDataStream::QDataStream(QByteArray *a0, OpenMode flags)
    a0 = QByteArray(b'Hello World')
    made = QDataStream(a0, QIODeviceBase.OpenMode.ReadOnly)
    self.assertAnswer(a0, QByteArray(b'Hello World'))
    self.assertAnswer(made.atEnd(), False)
    a0 = QByteArray(b'abcdefgh')
    made = QDataStream(a0, QIODeviceBase.OpenMode.ExistingOnly)
    self.assertAnswer(a0, QByteArray(b'abcdefgh'))
    #  QDataStream::QDataStream(const QByteArray &a0)
    made = QDataStream(QByteArray(b'Hello World'))
    self.assertAnswer(made.atEnd(), False)
    made = QDataStream(QByteArray(b'abcdefgh'))
    self.assertAnswer(made.atEnd(), False)

  def test_reset_status(self) -> None:
    """What 'resetStatus' answers."""
    one, other = self.one, self.other
    #  void QDataStream::resetStatus()
    one.resetStatus()
    other.resetStatus()

  def test_skip_raw_data(self) -> None:
    """What 'skipRawData' answers."""
    one, other = self.one, self.other
    #  qint64 QDataStream::skipRawData(qint64 len)
    self.assertAnswer(one.skipRawData(2), -1)
    self.assertAnswer(other.skipRawData(3), -1)

  def test_start_transaction(self) -> None:
    """What 'startTransaction' answers."""
    one, other = self.one, self.other
    #  void QDataStream::startTransaction()
    one.startTransaction()
    other.startTransaction()

  def test_commit_transaction(self) -> None:
    """What 'commitTransaction' answers."""
    one, other = self.one, self.other
    #  bool QDataStream::commitTransaction()
    self.assertAnswer(one.commitTransaction(), False)
    self.assertAnswer(other.commitTransaction(), False)

  def test_rollback_transaction(self) -> None:
    """What 'rollbackTransaction' answers."""
    one, other = self.one, self.other
    #  void QDataStream::rollbackTransaction()
    one.rollbackTransaction()
    self.assertAnswer(one.status(), QDataStream.Status.ReadPastEnd)
    other.rollbackTransaction()
    self.assertAnswer(other.status(), QDataStream.Status.ReadPastEnd)

  def test_abort_transaction(self) -> None:
    """What 'abortTransaction' answers."""
    one, other = self.one, self.other
    #  void QDataStream::abortTransaction()
    one.abortTransaction()
    self.assertAnswer(one.status(), QDataStream.Status.ReadCorruptData)
    other.abortTransaction()
    self.assertAnswer(other.status(), QDataStream.Status.ReadCorruptData)
