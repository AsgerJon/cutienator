"""
TestQIODevice asks each function of QIODevice what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QByteArray, QIODevice, QIODeviceBase

from tests.charon_test import CharonTest


class TestQIODevice(CharonTest):
  """The functions of QIODevice."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBuffer()
    self.other = QBuffer()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QIODevice::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QIODevice.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QIODevice.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QIODevice.tr('Hello World'), 'Hello World')
    self.assertAnswer(QIODevice.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QIODevice::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_open_mode(self) -> None:
    """What 'openMode' answers."""
    one, other = self.one, self.other
    #  QIODeviceBase::OpenMode QIODevice::openMode() const
    self.assertAnswer(one.openMode(), QIODeviceBase.OpenMode.NotOpen)
    self.assertAnswer(other.openMode(), QIODeviceBase.OpenMode.NotOpen)

  def test_is_text_mode_enabled(self) -> None:
    """What 'isTextModeEnabled' answers."""
    one, other = self.one, self.other
    #  bool QIODevice::isTextModeEnabled() const
    self.assertAnswer(one.isTextModeEnabled(), False)
    self.assertAnswer(other.isTextModeEnabled(), False)

  def test_is_open(self) -> None:
    """What 'isOpen' answers."""
    one, other = self.one, self.other
    #  bool QIODevice::isOpen() const
    self.assertAnswer(one.isOpen(), False)
    self.assertAnswer(other.isOpen(), False)

  def test_is_readable(self) -> None:
    """What 'isReadable' answers."""
    one, other = self.one, self.other
    #  bool QIODevice::isReadable() const
    self.assertAnswer(one.isReadable(), False)
    self.assertAnswer(other.isReadable(), False)

  def test_is_writable(self) -> None:
    """What 'isWritable' answers."""
    one, other = self.one, self.other
    #  bool QIODevice::isWritable() const
    self.assertAnswer(one.isWritable(), False)
    self.assertAnswer(other.isWritable(), False)

  def test_is_sequential(self) -> None:
    """What 'isSequential' answers."""
    one, other = self.one, self.other
    #  bool QIODevice::isSequential() const
    self.assertAnswer(one.isSequential(), False)
    self.assertAnswer(other.isSequential(), False)

  def test_read_channel_count(self) -> None:
    """What 'readChannelCount' answers."""
    one, other = self.one, self.other
    #  int QIODevice::readChannelCount() const
    self.assertAnswer(one.readChannelCount(), 0)
    self.assertAnswer(other.readChannelCount(), 0)

  def test_write_channel_count(self) -> None:
    """What 'writeChannelCount' answers."""
    one, other = self.one, self.other
    #  int QIODevice::writeChannelCount() const
    self.assertAnswer(one.writeChannelCount(), 0)
    self.assertAnswer(other.writeChannelCount(), 0)

  def test_current_read_channel(self) -> None:
    """What 'currentReadChannel' answers."""
    one, other = self.one, self.other
    #  int QIODevice::currentReadChannel() const
    self.assertAnswer(one.currentReadChannel(), 0)
    self.assertAnswer(other.currentReadChannel(), 0)

  def test_current_write_channel(self) -> None:
    """What 'currentWriteChannel' answers."""
    one, other = self.one, self.other
    #  int QIODevice::currentWriteChannel() const
    self.assertAnswer(one.currentWriteChannel(), 0)
    self.assertAnswer(other.currentWriteChannel(), 0)

  def test_pos(self) -> None:
    """What 'pos' answers."""
    one, other = self.one, self.other
    #  qint64 QIODevice::pos() const
    self.assertAnswer(one.pos(), 0)
    self.assertAnswer(other.pos(), 0)

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  qint64 QIODevice::size() const
    self.assertAnswer(one.size(), 0)
    self.assertAnswer(other.size(), 0)

  def test_at_end(self) -> None:
    """What 'atEnd' answers."""
    one, other = self.one, self.other
    #  bool QIODevice::atEnd() const
    self.assertAnswer(one.atEnd(), True)
    self.assertAnswer(other.atEnd(), True)

  def test_bytes_available(self) -> None:
    """What 'bytesAvailable' answers."""
    one, other = self.one, self.other
    #  qint64 QIODevice::bytesAvailable() const
    self.assertAnswer(one.bytesAvailable(), 0)
    self.assertAnswer(other.bytesAvailable(), 0)

  def test_bytes_to_write(self) -> None:
    """What 'bytesToWrite' answers."""
    one, other = self.one, self.other
    #  qint64 QIODevice::bytesToWrite() const
    self.assertAnswer(one.bytesToWrite(), 0)
    self.assertAnswer(other.bytesToWrite(), 0)

  def test_can_read_line(self) -> None:
    """What 'canReadLine' answers."""
    one, other = self.one, self.other
    #  bool QIODevice::canReadLine() const
    self.assertAnswer(one.canReadLine(), False)
    self.assertAnswer(other.canReadLine(), False)

  def test_is_transaction_started(self) -> None:
    """What 'isTransactionStarted' answers."""
    one, other = self.one, self.other
    #  bool QIODevice::isTransactionStarted() const
    self.assertAnswer(one.isTransactionStarted(), False)
    self.assertAnswer(other.isTransactionStarted(), False)

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other = self.one, self.other
    #  QString QIODevice::errorString() const
    self.assertAnswer(one.errorString(), 'Unknown error')
    self.assertAnswer(other.errorString(), 'Unknown error')

  def test_set_text_mode_enabled(self) -> None:
    """What 'setTextModeEnabled' answers."""
    one, other = self.one, self.other
    #  void QIODevice::setTextModeEnabled(bool enabled)
    one.setTextModeEnabled(True)
    other.setTextModeEnabled(False)

  def test_set_current_read_channel(self) -> None:
    """What 'setCurrentReadChannel' answers."""
    one, other = self.one, self.other
    #  void QIODevice::setCurrentReadChannel(int channel)
    one.setCurrentReadChannel(2)
    self.assertAnswer(one.currentReadChannel(), 2)
    other.setCurrentReadChannel(3)
    self.assertAnswer(other.currentReadChannel(), 3)

  def test_set_current_write_channel(self) -> None:
    """What 'setCurrentWriteChannel' answers."""
    one, other = self.one, self.other
    #  void QIODevice::setCurrentWriteChannel(int channel)
    one.setCurrentWriteChannel(2)
    self.assertAnswer(one.currentWriteChannel(), 2)
    other.setCurrentWriteChannel(3)
    self.assertAnswer(other.currentWriteChannel(), 3)

  def test_set_open_mode(self) -> None:
    """What 'setOpenMode' answers."""
    one, other = self.one, self.other
    #  void QIODevice::setOpenMode(QIODeviceBase::OpenMode openMode)
    one.setOpenMode(QIODeviceBase.OpenMode.ReadOnly)
    self.assertAnswer(one.openMode(), QIODeviceBase.OpenMode.ReadOnly)
    self.assertAnswer(one.isOpen(), True)
    self.assertAnswer(one.isReadable(), True)
    self.assertAnswer(one.readChannelCount(), 1)
    other.setOpenMode(QIODeviceBase.OpenMode.ExistingOnly)
    self.assertAnswer(other.openMode(), QIODeviceBase.OpenMode.ExistingOnly)
    self.assertAnswer(other.isOpen(), True)

  def test_set_error_string(self) -> None:
    """What 'setErrorString' answers."""
    one, other = self.one, self.other
    #  void QIODevice::setErrorString(const QString &errorString)
    one.setErrorString('Hello World')
    self.assertAnswer(one.errorString(), 'Hello World')
    other.setErrorString('abcdefgh')
    self.assertAnswer(other.errorString(), 'abcdefgh')

  def test_open(self) -> None:
    """What 'open' answers."""
    one, other = self.one, self.other
    #  bool QIODevice::open(QIODeviceBase::OpenMode mode)
    self.assertAnswer(one.open(QIODeviceBase.OpenMode.ReadOnly), True)
    self.assertAnswer(
        one.openMode(),
        QIODeviceBase.OpenMode.ReadOnly | QIODeviceBase.OpenMode.Unbuffered)
    self.assertAnswer(one.isOpen(), True)
    self.assertAnswer(one.isReadable(), True)
    self.assertAnswer(one.readChannelCount(), 1)
    self.assertAnswer(other.open(QIODeviceBase.OpenMode.ExistingOnly), False)
    self.assertAnswer(one.open(QIODeviceBase.OpenMode.Truncate), True)
    self.assertAnswer(
        one.openMode(),
        QIODeviceBase.OpenMode.WriteOnly |
        QIODeviceBase.OpenMode.Truncate |
        QIODeviceBase.OpenMode.Unbuffered)
    self.assertAnswer(one.isReadable(), False)
    self.assertAnswer(one.isWritable(), True)
    self.assertAnswer(one.readChannelCount(), 0)
    self.assertAnswer(one.writeChannelCount(), 1)
    self.assertAnswer(other.open(QIODeviceBase.OpenMode.Append), True)
    self.assertAnswer(
        other.openMode(),
        QIODeviceBase.OpenMode.WriteOnly |
        QIODeviceBase.OpenMode.Append |
        QIODeviceBase.OpenMode.Unbuffered)
    self.assertAnswer(other.isOpen(), True)
    self.assertAnswer(other.isWritable(), True)
    self.assertAnswer(other.writeChannelCount(), 1)

  def test_close(self) -> None:
    """What 'close' answers."""
    one, other = self.one, self.other
    #  void QIODevice::close()
    one.close()
    other.close()

  def test_seek(self) -> None:
    """What 'seek' answers."""
    one, other = self.one, self.other
    #  bool QIODevice::seek(qint64 pos)
    self.assertAnswer(one.seek(2), False)
    self.assertAnswer(other.seek(3), False)
    self.assertAnswer(one.seek(5), False)
    self.assertAnswer(other.seek(7), False)

  def test_reset(self) -> None:
    """What 'reset' answers."""
    one, other = self.one, self.other
    #  bool QIODevice::reset()
    self.assertAnswer(one.reset(), False)
    self.assertAnswer(other.reset(), False)

  def test_read(self) -> None:
    """What 'read' answers."""
    one, other = self.one, self.other
    #  QByteArray QIODevice::read(qint64 maxlen)
    self.assertAnswer(one.read(2), QByteArray(b''))
    self.assertAnswer(other.read(3), QByteArray(b''))

  def test_read_all(self) -> None:
    """What 'readAll' answers."""
    one, other = self.one, self.other
    #  QByteArray QIODevice::readAll()
    self.assertAnswer(one.readAll(), QByteArray(b''))
    self.assertAnswer(other.readAll(), QByteArray(b''))

  def test_read_line(self) -> None:
    """What 'readLine' answers."""
    one, other = self.one, self.other
    #  QByteArray QIODevice::readLine(qint64 maxlen)
    self.assertAnswer(one.readLine(2), QByteArray(b''))
    self.assertAnswer(other.readLine(3), QByteArray(b''))
    self.assertAnswer(one.readLine(), QByteArray(b''))

  def test_read_line_into(self) -> None:
    """What 'readLineInto' answers."""
    one, other = self.one, self.other
    #  bool QIODevice::readLineInto(QByteArray *result, qint64 maxlen)
    result = QByteArray(b'Hello World')
    self.assertAnswer(one.readLineInto(result, 2), False)
    self.assertAnswer(result, QByteArray(b''))
    result = QByteArray(b'abcdefgh')
    self.assertAnswer(other.readLineInto(result, 3), False)
    self.assertAnswer(result, QByteArray(b''))
    result = QByteArray(b'x=1; y=2')
    self.assertAnswer(one.readLineInto(result, 5), False)
    self.assertAnswer(result, QByteArray(b''))
    result = QByteArray(b'Hello World')
    self.assertAnswer(other.readLineInto(result, 7), False)
    self.assertAnswer(result, QByteArray(b''))
    result = QByteArray(b'Hello World')
    self.assertAnswer(one.readLineInto(result), False)
    self.assertAnswer(result, QByteArray(b''))

  def test_start_transaction(self) -> None:
    """What 'startTransaction' answers."""
    one, other = self.one, self.other
    #  void QIODevice::startTransaction()
    one.startTransaction()
    self.assertAnswer(one.isTransactionStarted(), True)
    other.startTransaction()
    self.assertAnswer(other.isTransactionStarted(), True)

  def test_commit_transaction(self) -> None:
    """What 'commitTransaction' answers."""
    one, other = self.one, self.other
    #  void QIODevice::commitTransaction()
    one.commitTransaction()
    other.commitTransaction()

  def test_rollback_transaction(self) -> None:
    """What 'rollbackTransaction' answers."""
    one, other = self.one, self.other
    #  void QIODevice::rollbackTransaction()
    one.rollbackTransaction()
    other.rollbackTransaction()

  def test_peek(self) -> None:
    """What 'peek' answers."""
    one, other = self.one, self.other
    #  QByteArray QIODevice::peek(qint64 maxlen)
    self.assertAnswer(one.peek(2), QByteArray(b''))
    self.assertAnswer(other.peek(3), QByteArray(b''))

  def test_skip(self) -> None:
    """What 'skip' answers."""
    one, other = self.one, self.other
    #  qint64 QIODevice::skip(qint64 maxSize)
    self.assertAnswer(one.skip(2), -1)
    self.assertAnswer(other.skip(3), -1)

  def test_wait_for_ready_read(self) -> None:
    """What 'waitForReadyRead' answers."""
    one, other = self.one, self.other
    #  bool QIODevice::waitForReadyRead(int msecs)
    self.assertAnswer(one.waitForReadyRead(2), False)
    self.assertAnswer(other.waitForReadyRead(3), False)
    self.assertAnswer(one.waitForReadyRead(5), False)
    self.assertAnswer(other.waitForReadyRead(7), False)

  def test_wait_for_bytes_written(self) -> None:
    """What 'waitForBytesWritten' answers."""
    one, other = self.one, self.other
    #  bool QIODevice::waitForBytesWritten(int msecs)
    self.assertAnswer(one.waitForBytesWritten(2), False)
    self.assertAnswer(other.waitForBytesWritten(3), False)
    self.assertAnswer(one.waitForBytesWritten(5), False)
    self.assertAnswer(other.waitForBytesWritten(7), False)

  def test_unget_char(self) -> None:
    """What 'ungetChar' answers."""
    one, other = self.one, self.other
    #  void QIODevice::ungetChar(char c)
    one.ungetChar('l')
    other.ungetChar('b')

  def test_put_char(self) -> None:
    """What 'putChar' answers."""
    one, other = self.one, self.other
    #  bool QIODevice::putChar(char c)
    self.assertAnswer(one.putChar('l'), False)
    self.assertAnswer(other.putChar('b'), False)
    self.assertAnswer(one.putChar('='), False)
    self.assertAnswer(other.putChar('l'), False)

  def test_ready_read(self) -> None:
    """What 'readyRead' answers."""
    one, other = self.one, self.other
    #  void QIODevice::readyRead()
    self.assertEmits(one.readyRead, (), ())
    self.assertEmits(other.readyRead, (), ())

  def test_channel_ready_read(self) -> None:
    """What 'channelReadyRead' answers."""
    one, other = self.one, self.other
    #  void QIODevice::channelReadyRead(int channel)
    self.assertEmits(one.channelReadyRead, (2,), (2,))
    self.assertEmits(other.channelReadyRead, (3,), (3,))

  def test_bytes_written(self) -> None:
    """What 'bytesWritten' answers."""
    one, other = self.one, self.other
    #  void QIODevice::bytesWritten(qint64 bytes)
    self.assertEmits(one.bytesWritten, (2,), (2,))
    self.assertEmits(other.bytesWritten, (3,), (3,))

  def test_channel_bytes_written(self) -> None:
    """What 'channelBytesWritten' answers."""
    one, other = self.one, self.other
    #  void QIODevice::channelBytesWritten(int channel, qint64 bytes)
    self.assertEmits(one.channelBytesWritten, (2, 2), (2, 2))
    self.assertEmits(other.channelBytesWritten, (3, 3), (3, 3))

  def test_about_to_close(self) -> None:
    """What 'aboutToClose' answers."""
    one, other = self.one, self.other
    #  void QIODevice::aboutToClose()
    self.assertEmits(one.aboutToClose, (), ())
    self.assertEmits(other.aboutToClose, (), ())

  def test_read_channel_finished(self) -> None:
    """What 'readChannelFinished' answers."""
    one, other = self.one, self.other
    #  void QIODevice::readChannelFinished()
    self.assertEmits(one.readChannelFinished, (), ())
    self.assertEmits(other.readChannelFinished, (), ())

class TestQIODeviceOfQt(TestQIODevice):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
