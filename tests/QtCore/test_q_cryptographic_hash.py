"""
TestQCryptographicHash asks each function of QCryptographicHash what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QByteArray, QByteArrayView
from cutienator.QtCore import QCryptographicHash

from tests.charon_test import CharonTest


class TestQCryptographicHash(CharonTest):
  """The functions of QCryptographicHash."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCryptographicHash(QCryptographicHash.Algorithm.Md5)
    self.other = QCryptographicHash(QCryptographicHash.Algorithm.Blake2s_256)

  def test_hash(self) -> None:
    """What 'hash' answers."""
    #  QByteArray QCryptographicHash::hash(QByteArrayView data, Algorithm
    #      method)
    self.assertAnswer(
        QCryptographicHash.hash(
            QByteArrayView(b'Hello World'),
            QCryptographicHash.Algorithm.Md5),
        QByteArray(b'\xb1\n\x8d\xb1d\xe0uA\x05\xb7\xa9\x9b\xe7.?\xe5'))
    self.assertAnswer(
        QCryptographicHash.hash(
            QByteArrayView(b'abcdefgh'),
            QCryptographicHash.Algorithm.Blake2s_256),
        QByteArray(
            b'\xdae\x1c\x96]k\x93\xcav\x11\xc9\xe9\x96\xfb\x8c\x15\xa2P'
            b'\xb3R\x06\xd17c\xff=S\x85\x1e\xefU\xf9'))

  def test_hash_length(self) -> None:
    """What 'hashLength' answers."""
    #  int QCryptographicHash::hashLength(Algorithm method)
    self.assertAnswer(
        QCryptographicHash.hashLength(QCryptographicHash.Algorithm.Md5), 16)
    self.assertAnswer(
        QCryptographicHash.hashLength(
            QCryptographicHash.Algorithm.Blake2s_256),
        32)

  def test_supports_algorithm(self) -> None:
    """What 'supportsAlgorithm' answers."""
    #  bool QCryptographicHash::supportsAlgorithm(Algorithm method)
    self.assertAnswer(
        QCryptographicHash.supportsAlgorithm(
            QCryptographicHash.Algorithm.Md5),
        True)
    self.assertAnswer(
        QCryptographicHash.supportsAlgorithm(
            QCryptographicHash.Algorithm.Blake2s_256),
        True)
    self.assertAnswer(
        QCryptographicHash.supportsAlgorithm(
            QCryptographicHash.Algorithm.RealSha3_512),
        True)
    self.assertAnswer(
        QCryptographicHash.supportsAlgorithm(
            QCryptographicHash.Algorithm.Keccak_384),
        True)

  def test_algorithm(self) -> None:
    """What 'algorithm' answers."""
    one, other = self.one, self.other
    #  Algorithm QCryptographicHash::algorithm() const
    self.assertAnswer(one.algorithm(), QCryptographicHash.Algorithm.Md5)
    self.assertAnswer(
        other.algorithm(), QCryptographicHash.Algorithm.Blake2s_256)

  def test_result(self) -> None:
    """What 'result' answers."""
    one, other = self.one, self.other
    #  QByteArray QCryptographicHash::result() const
    self.assertAnswer(
        one.result(),
        QByteArray(
            b'\xd4\x1d\x8c\xd9\x8f\x00\xb2\x04\xe9\x80\t\x98\xec\xf8B~'))
    self.assertAnswer(
        other.result(),
        QByteArray(
            b'i!z0y\x90\x80\x94\xe1\x11!\xd0B5J|\x1fU\xb6H,\xa1\xa5\x1e'
            b'\x1b%\r\xfd\x1e\xd0\xee\xf9'))

  def test_result_view(self) -> None:
    """What 'resultView' answers."""
    one, other = self.one, self.other
    #  QByteArrayView QCryptographicHash::resultView() const
    self.assertAnswer(
        one.resultView(),
        QByteArrayView(
            b'\xd4\x1d\x8c\xd9\x8f\x00\xb2\x04\xe9\x80\t\x98\xec\xf8B~'))
    self.assertAnswer(
        other.resultView(),
        QByteArrayView(
            b'i!z0y\x90\x80\x94\xe1\x11!\xd0B5J|\x1fU\xb6H,\xa1\xa5\x1e'
            b'\x1b%\r\xfd\x1e\xd0\xee\xf9'))

  def test_made(self) -> None:
    """What a new QCryptographicHash answers."""
    #  QCryptographicHash::QCryptographicHash(Algorithm method)
    made = QCryptographicHash(QCryptographicHash.Algorithm.Md5)
    made = QCryptographicHash(QCryptographicHash.Algorithm.Blake2s_256)
    self.assertAnswer(
        made.algorithm(), QCryptographicHash.Algorithm.Blake2s_256)
    self.assertAnswer(
        made.result(),
        QByteArray(
            b'i!z0y\x90\x80\x94\xe1\x11!\xd0B5J|\x1fU\xb6H,\xa1\xa5\x1e'
            b'\x1b%\r\xfd\x1e\xd0\xee\xf9'))
    self.assertAnswer(
        made.resultView(),
        QByteArrayView(
            b'i!z0y\x90\x80\x94\xe1\x11!\xd0B5J|\x1fU\xb6H,\xa1\xa5\x1e'
            b'\x1b%\r\xfd\x1e\xd0\xee\xf9'))

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QCryptographicHash::swap(QCryptographicHash &other)
    one.swap(other)
    self.assertAnswer(
        one.algorithm(), QCryptographicHash.Algorithm.Blake2s_256)
    self.assertAnswer(
        one.result(),
        QByteArray(
            b'i!z0y\x90\x80\x94\xe1\x11!\xd0B5J|\x1fU\xb6H,\xa1\xa5\x1e'
            b'\x1b%\r\xfd\x1e\xd0\xee\xf9'))
    self.assertAnswer(
        one.resultView(),
        QByteArrayView(
            b'i!z0y\x90\x80\x94\xe1\x11!\xd0B5J|\x1fU\xb6H,\xa1\xa5\x1e'
            b'\x1b%\r\xfd\x1e\xd0\xee\xf9'))
    other.swap(one)

  def test_reset(self) -> None:
    """What 'reset' answers."""
    one, other = self.one, self.other
    #  void QCryptographicHash::reset()
    one.reset()
    other.reset()

  def test_add_data(self) -> None:
    """What 'addData' answers."""
    one, other = self.one, self.other
    #  void QCryptographicHash::addData(QByteArrayView data)
    one.addData(QByteArrayView(b'Hello World'))
    self.assertAnswer(
        one.result(),
        QByteArray(b'\xb1\n\x8d\xb1d\xe0uA\x05\xb7\xa9\x9b\xe7.?\xe5'))
    self.assertAnswer(
        one.resultView(),
        QByteArrayView(b'\xb1\n\x8d\xb1d\xe0uA\x05\xb7\xa9\x9b\xe7.?\xe5'))
    other.addData(QByteArrayView(b'abcdefgh'))
    self.assertAnswer(
        other.result(),
        QByteArray(
            b'\xdae\x1c\x96]k\x93\xcav\x11\xc9\xe9\x96\xfb\x8c\x15\xa2P'
            b'\xb3R\x06\xd17c\xff=S\x85\x1e\xefU\xf9'))
    self.assertAnswer(
        other.resultView(),
        QByteArrayView(
            b'\xdae\x1c\x96]k\x93\xcav\x11\xc9\xe9\x96\xfb\x8c\x15\xa2P'
            b'\xb3R\x06\xd17c\xff=S\x85\x1e\xefU\xf9'))
    #  bool QCryptographicHash::addData(QIODevice *device)
    device = QBuffer()
    self.assertAnswer(one.addData(device), False)
    device2 = QBuffer()
    self.assertAnswer(other.addData(device2), False)
    device3 = QBuffer()
    self.assertAnswer(one.addData(device3), False)
    device4 = QBuffer()
    self.assertAnswer(other.addData(device4), False)
