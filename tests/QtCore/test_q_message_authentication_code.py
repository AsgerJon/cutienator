"""
TestQMessageAuthenticationCode asks each function of
QMessageAuthenticationCode what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QByteArray, QByteArrayView
from cutienator.QtCore import QCryptographicHash, QMessageAuthenticationCode

from tests.charon_test import CharonTest


class TestQMessageAuthenticationCode(CharonTest):
  """The functions of QMessageAuthenticationCode."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMessageAuthenticationCode(
        QCryptographicHash.Algorithm.Md5, QByteArrayView(b'Hello World'))
    self.other = QMessageAuthenticationCode(
        QCryptographicHash.Algorithm.Blake2s_256)

  def test_hash(self) -> None:
    """What 'hash' answers."""
    #  QByteArray QMessageAuthenticationCode::hash(QByteArrayView message,
    #      QByteArrayView key, QCryptographicHash::Algorithm method)
    self.assertAnswer(
        QMessageAuthenticationCode.hash(
            QByteArrayView(b'Hello World'),
            QByteArrayView(b'abcdefgh'),
            QCryptographicHash.Algorithm.Md5),
        QByteArray(b'znV\xf9x\x8b\x8d\xb1Y$\x98\xef\x19\x04\xc0\xe3'))
    self.assertAnswer(
        QMessageAuthenticationCode.hash(
            QByteArrayView(b'abcdefgh'),
            QByteArrayView(b'x=1; y=2'),
            QCryptographicHash.Algorithm.Blake2s_256),
        QByteArray(
            b'\xe0\xc7\x94\x90\xf3\xdd\xde=\xcb\xae2G]\xc00Ae<\x17\xdd5'
            b'\xc35\xa1e\xdb\x16\xfb\xe5\x0e\x87\x8c'))

  def test_result_view(self) -> None:
    """What 'resultView' answers."""
    one, other = self.one, self.other
    #  QByteArrayView QMessageAuthenticationCode::resultView() const
    self.assertAnswer(
        one.resultView(),
        QByteArrayView(b'\x17\xef\x0b\x13D\xd4\xa6gT[7\x8a\xfb"\xa1+'))
    self.assertAnswer(
        other.resultView(),
        QByteArrayView(
            b'\xea\xf4\xbb%\x93\x8fM \xe7&V\xbb\xbcz\x9b\xf6<\x0c\x18Ss3'
            b'\xc3[\xdbg\xdb\x14\x02f\x1a\xcd'))

  def test_result(self) -> None:
    """What 'result' answers."""
    one, other = self.one, self.other
    #  QByteArray QMessageAuthenticationCode::result() const
    self.assertAnswer(
        one.result(),
        QByteArray(b'\x17\xef\x0b\x13D\xd4\xa6gT[7\x8a\xfb"\xa1+'))
    self.assertAnswer(
        other.result(),
        QByteArray(
            b'\xea\xf4\xbb%\x93\x8fM \xe7&V\xbb\xbcz\x9b\xf6<\x0c\x18Ss3'
            b'\xc3[\xdbg\xdb\x14\x02f\x1a\xcd'))

  def test_set_key(self) -> None:
    """What 'setKey' answers."""
    one, other = self.one, self.other
    #  void QMessageAuthenticationCode::setKey(QByteArrayView key)
    one.setKey(QByteArrayView(b'Hello World'))
    other.setKey(QByteArrayView(b'abcdefgh'))

  def test_made(self) -> None:
    """What a new QMessageAuthenticationCode answers."""
    #  QMessageAuthenticationCode::QMessageAuthenticationCode(
    #      QCryptographicHash::Algorithm method, QByteArrayView key)
    made = QMessageAuthenticationCode(
        QCryptographicHash.Algorithm.Md5, QByteArrayView(b'Hello World'))
    made = QMessageAuthenticationCode(
        QCryptographicHash.Algorithm.Blake2s_256,
        QByteArrayView(b'abcdefgh'))
    made = QMessageAuthenticationCode(QCryptographicHash.Algorithm.Md5)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QMessageAuthenticationCode::swap(QMessageAuthenticationCode
    #      &other)
    one.swap(other)
    other.swap(one)

  def test_reset(self) -> None:
    """What 'reset' answers."""
    one, other = self.one, self.other
    #  void QMessageAuthenticationCode::reset()
    one.reset()
    other.reset()

  def test_add_data(self) -> None:
    """What 'addData' answers."""
    one, other = self.one, self.other
    #  void QMessageAuthenticationCode::addData(QByteArrayView data)
    one.addData(QByteArrayView(b'Hello World'))
    other.addData(QByteArrayView(b'abcdefgh'))
    #  bool QMessageAuthenticationCode::addData(QIODevice *device)
    device = QBuffer()
    self.assertAnswer(one.addData(device), False)
    device2 = QBuffer()
    self.assertAnswer(other.addData(device2), False)
    device3 = QBuffer()
    self.assertAnswer(one.addData(device3), False)
    device4 = QBuffer()
    self.assertAnswer(other.addData(device4), False)
