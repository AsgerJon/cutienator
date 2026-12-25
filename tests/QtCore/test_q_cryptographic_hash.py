"""
TestQCryptographicHash asks each function of QCryptographicHash what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QByteArrayView, QCryptographicHash

from tests.charon_test import CharonTest


class TestQCryptographicHash(CharonTest):
  """The functions of QCryptographicHash."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCryptographicHash(QCryptographicHash.Algorithm.Md5)
    self.other = QCryptographicHash(
        QCryptographicHash.Algorithm.NumAlgorithms)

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
            QCryptographicHash.Algorithm.NumAlgorithms),
        QByteArray(b''))

  def test_hash_length(self) -> None:
    """What 'hashLength' answers."""
    #  int QCryptographicHash::hashLength(Algorithm method)
    self.assertAnswer(
        QCryptographicHash.hashLength(QCryptographicHash.Algorithm.Md5), 16)
    self.assertAnswer(
        QCryptographicHash.hashLength(
            QCryptographicHash.Algorithm.NumAlgorithms),
        0)

  def test_supports_algorithm(self) -> None:
    """What 'supportsAlgorithm' answers."""
    #  bool QCryptographicHash::supportsAlgorithm(Algorithm method)
    self.assertAnswer(
        QCryptographicHash.supportsAlgorithm(
            QCryptographicHash.Algorithm.Md5),
        True)
    self.assertAnswer(
        QCryptographicHash.supportsAlgorithm(
            QCryptographicHash.Algorithm.NumAlgorithms),
        False)
    self.assertAnswer(
        QCryptographicHash.supportsAlgorithm(
            QCryptographicHash.Algorithm.Md5),
        True)
    self.assertAnswer(
        QCryptographicHash.supportsAlgorithm(
            QCryptographicHash.Algorithm.NumAlgorithms),
        False)

  def test_algorithm(self) -> None:
    """What 'algorithm' answers."""
    one, other = self.one, self.other
    #  Algorithm QCryptographicHash::algorithm() const
    self.assertAnswer(one.algorithm(), QCryptographicHash.Algorithm.Md5)
    self.assertAnswer(
        other.algorithm(), QCryptographicHash.Algorithm.NumAlgorithms)

  def test_result(self) -> None:
    """What 'result' answers."""
    one, other = self.one, self.other
    #  QByteArray QCryptographicHash::result() const
    self.assertAnswer(
        one.result(),
        QByteArray(
            b'\xd4\x1d\x8c\xd9\x8f\x00\xb2\x04\xe9\x80\t\x98\xec\xf8B~'))
    self.assertAnswer(other.result(), QByteArray(b''))

  def test_result_view(self) -> None:
    """What 'resultView' answers."""
    one, other = self.one, self.other
    #  QByteArrayView QCryptographicHash::resultView() const
    self.assertAnswer(
        one.resultView(),
        QByteArrayView(
            b'\xd4\x1d\x8c\xd9\x8f\x00\xb2\x04\xe9\x80\t\x98\xec\xf8B~'))
    self.assertAnswer(other.resultView(), QByteArrayView(b''))

  def test_made(self) -> None:
    """What a new QCryptographicHash answers."""
    #  QCryptographicHash::QCryptographicHash(Algorithm method)
    made = QCryptographicHash(QCryptographicHash.Algorithm.Md5)
    made = QCryptographicHash(QCryptographicHash.Algorithm.NumAlgorithms)
    self.assertAnswer(
        made.algorithm(), QCryptographicHash.Algorithm.NumAlgorithms)
    self.assertAnswer(made.result(), QByteArray(b''))
    self.assertAnswer(made.resultView(), QByteArrayView(b''))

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
