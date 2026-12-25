"""
TestQMessageAuthenticationCode asks each function of
QMessageAuthenticationCode what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtCore import QByteArrayView
from cutienator.QtCore import QCryptographicHash
from cutienator.QtCore import QMessageAuthenticationCode

from tests.charon_test import CharonTest


class TestQMessageAuthenticationCode(CharonTest):
  """The functions of QMessageAuthenticationCode."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMessageAuthenticationCode(QCryptographicHash.Algorithm.Md5)
    self.other = QMessageAuthenticationCode(
        QCryptographicHash.Algorithm.NumAlgorithms)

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
            QCryptographicHash.Algorithm.NumAlgorithms),
        QByteArray(b''))

  def test_result_view(self) -> None:
    """What 'resultView' answers."""
    one, other = self.one, self.other
    #  QByteArrayView QMessageAuthenticationCode::resultView() const
    self.assertAnswer(
        one.resultView(),
        QByteArrayView(
            b't\xe6\xf7)\x8a\x9c-\x16\x895\xf5\x8c\x00\x1b\xad\x88'))
    self.assertAnswer(other.resultView(), QByteArrayView(b''))

  def test_result(self) -> None:
    """What 'result' answers."""
    one, other = self.one, self.other
    #  QByteArray QMessageAuthenticationCode::result() const
    self.assertAnswer(
        one.result(),
        QByteArray(b't\xe6\xf7)\x8a\x9c-\x16\x895\xf5\x8c\x00\x1b\xad\x88'))
    self.assertAnswer(other.result(), QByteArray(b''))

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
        QCryptographicHash.Algorithm.NumAlgorithms,
        QByteArrayView(b'abcdefgh'))
    made = QMessageAuthenticationCode(QCryptographicHash.Algorithm.Md5)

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
