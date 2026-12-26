"""
TestQBuffer asks each function of QBuffer what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QByteArray, QIODeviceBase, QMetaMethod
from cutienator.QtCore import QObject

from tests.charon_test import CharonTest


class TestQBuffer(CharonTest):
  """The functions of QBuffer."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBuffer()
    self.other = QBuffer()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QBuffer::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QBuffer.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QBuffer.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QBuffer.tr('Hello World'), 'Hello World')
    self.assertAnswer(QBuffer.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QBuffer::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  const QByteArray &QBuffer::data() const
    self.assertAnswer(one.data(), QByteArray(b''))
    self.assertAnswer(other.data(), QByteArray(b''))

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  qint64 QBuffer::size() const
    self.assertAnswer(one.size(), 0)
    self.assertAnswer(other.size(), 0)

  def test_pos(self) -> None:
    """What 'pos' answers."""
    one, other = self.one, self.other
    #  qint64 QBuffer::pos() const
    self.assertAnswer(one.pos(), 0)
    self.assertAnswer(other.pos(), 0)

  def test_at_end(self) -> None:
    """What 'atEnd' answers."""
    one, other = self.one, self.other
    #  bool QBuffer::atEnd() const
    self.assertAnswer(one.atEnd(), True)
    self.assertAnswer(other.atEnd(), True)

  def test_can_read_line(self) -> None:
    """What 'canReadLine' answers."""
    one, other = self.one, self.other
    #  bool QBuffer::canReadLine() const
    self.assertAnswer(one.canReadLine(), False)
    self.assertAnswer(other.canReadLine(), False)

  def test_set_buffer(self) -> None:
    """What 'setBuffer' answers."""
    one, other = self.one, self.other
    #  void QBuffer::setBuffer(QByteArray *a)
    a = QByteArray(b'Hello World')
    one.setBuffer(a)
    self.assertAnswer(a, QByteArray(b'Hello World'))
    self.assertAnswer(one.data(), QByteArray(b'Hello World'))
    self.assertAnswer(one.size(), 11)
    self.assertAnswer(one.bytesAvailable(), 11)
    a = QByteArray(b'abcdefgh')
    other.setBuffer(a)
    self.assertAnswer(a, QByteArray(b'abcdefgh'))
    self.assertAnswer(other.data(), QByteArray(b'abcdefgh'))
    self.assertAnswer(other.size(), 8)
    self.assertAnswer(other.bytesAvailable(), 8)

  def test_set_data(self) -> None:
    """What 'setData' answers."""
    one, other = self.one, self.other
    #  void QBuffer::setData(const QByteArray &data)
    one.setData(QByteArray(b'Hello World'))
    self.assertAnswer(one.data(), QByteArray(b'Hello World'))
    self.assertAnswer(one.size(), 11)
    self.assertAnswer(one.bytesAvailable(), 11)
    other.setData(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.data(), QByteArray(b'abcdefgh'))
    self.assertAnswer(other.size(), 8)
    self.assertAnswer(other.bytesAvailable(), 8)

  def test_made(self) -> None:
    """What a new QBuffer answers."""
    #  QBuffer::QBuffer(QObject *parent)
    parent = QObject()
    made = QBuffer(parent)
    parent2 = QObject()
    made = QBuffer(parent2)
    made = QBuffer()
    #  QBuffer::QBuffer(QByteArray *buf, QObject *parent)
    buf = QByteArray(b'Hello World')
    parent3 = QObject()
    made = QBuffer(buf, parent3)
    self.assertAnswer(buf, QByteArray(b'Hello World'))
    self.assertAnswer(made.data(), QByteArray(b'Hello World'))
    self.assertAnswer(made.size(), 11)
    self.assertAnswer(made.bytesAvailable(), 11)
    buf = QByteArray(b'abcdefgh')
    parent4 = QObject()
    made = QBuffer(buf, parent4)
    self.assertAnswer(buf, QByteArray(b'abcdefgh'))
    self.assertAnswer(made.data(), QByteArray(b'abcdefgh'))
    self.assertAnswer(made.size(), 8)
    self.assertAnswer(made.bytesAvailable(), 8)
    buf = QByteArray(b'Hello World')
    made = QBuffer(buf)
    self.assertAnswer(buf, QByteArray(b'Hello World'))
    self.assertAnswer(made.data(), QByteArray(b'Hello World'))
    self.assertAnswer(made.size(), 11)
    self.assertAnswer(made.bytesAvailable(), 11)

  def test_buffer(self) -> None:
    """What 'buffer' answers."""
    one, other = self.one, self.other
    #  QByteArray &QBuffer::buffer()
    self.assertAnswer(one.buffer(), QByteArray(b''))
    self.assertAnswer(other.buffer(), QByteArray(b''))

  def test_open(self) -> None:
    """What 'open' answers."""
    one, other = self.one, self.other
    #  bool QBuffer::open(OpenMode openMode)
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
    #  void QBuffer::close()
    one.close()
    other.close()

  def test_seek(self) -> None:
    """What 'seek' answers."""
    one, other = self.one, self.other
    #  bool QBuffer::seek(qint64 off)
    self.assertAnswer(one.seek(2), False)
    self.assertAnswer(other.seek(3), False)
    self.assertAnswer(one.seek(5), False)
    self.assertAnswer(other.seek(7), False)

  def test_connect_notify(self) -> None:
    """What 'connectNotify' answers."""
    one, other = self.one, self.other
    #  void QBuffer::connectNotify(const QMetaMethod &a0)
    one.connectNotify(QMetaMethod())
    other.connectNotify(QMetaMethod())

  def test_disconnect_notify(self) -> None:
    """What 'disconnectNotify' answers."""
    one, other = self.one, self.other
    #  void QBuffer::disconnectNotify(const QMetaMethod &a0)
    one.disconnectNotify(QMetaMethod())
    other.disconnectNotify(QMetaMethod())

class TestQBufferOfQt(TestQBuffer):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
