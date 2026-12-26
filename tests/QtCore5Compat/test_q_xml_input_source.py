"""
TestQXmlInputSource asks each function of QXmlInputSource what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QByteArray, QChar
from cutienator.QtCore5Compat import QXmlInputSource

from tests.charon_test import CharonTest


class TestQXmlInputSource(CharonTest):
  """The functions of QXmlInputSource."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QXmlInputSource()
    self.other = QXmlInputSource()

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QString QXmlInputSource::data() const
    self.assertAnswer(one.data(), '')
    self.assertAnswer(other.data(), '')

  def test_set_data(self) -> None:
    """What 'setData' answers."""
    one, other = self.one, self.other
    #  void QXmlInputSource::setData(const QString &dat)
    one.setData('Hello World')
    self.assertAnswer(one.data(), 'Hello World')
    other.setData('abcdefgh')
    self.assertAnswer(other.data(), 'abcdefgh')
    #  void QXmlInputSource::setData(const QByteArray &dat)
    one.setData(QByteArray(b'Hello World'))
    other.setData(QByteArray(b'abcdefgh'))

  def test_made(self) -> None:
    """What a new QXmlInputSource answers."""
    #  QXmlInputSource::QXmlInputSource()
    made = QXmlInputSource()
    #  QXmlInputSource::QXmlInputSource(QIODevice *dev)
    dev3 = QBuffer()
    made = QXmlInputSource(dev3)
    dev4 = QBuffer()
    made = QXmlInputSource(dev4)

  def test_fetch_data(self) -> None:
    """What 'fetchData' answers."""
    one, other = self.one, self.other
    #  void QXmlInputSource::fetchData()
    one.fetchData()
    other.fetchData()

  def test_next(self) -> None:
    """What 'next' answers."""
    one, other = self.one, self.other
    #  QChar QXmlInputSource::next()
    self.assertAnswer(one.next(), QChar('\uffff'))
    self.assertAnswer(other.next(), QChar('\uffff'))

  def test_reset(self) -> None:
    """What 'reset' answers."""
    one, other = self.one, self.other
    #  void QXmlInputSource::reset()
    one.reset()
    other.reset()

  def test_from_raw_data(self) -> None:
    """What 'fromRawData' answers."""
    one, other = self.one, self.other
    #  QString QXmlInputSource::fromRawData(const QByteArray &data, bool
    #      beginning)
    self.assertAnswer(
        one.fromRawData(QByteArray(b'Hello World'), True), 'Hello World')
    self.assertAnswer(
        other.fromRawData(QByteArray(b'abcdefgh'), False), 'abcdefgh')
    self.assertAnswer(
        one.fromRawData(QByteArray(b'Hello World')), 'Hello World')

class TestQXmlInputSourceOfQt(TestQXmlInputSource):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
