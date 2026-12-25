"""
TestQDtlsClientVerifier asks each function of QDtlsClientVerifier what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QObject
from cutienator.QtNetwork import QDtlsClientVerifier, QDtlsError

from tests.charon_test import CharonTest


class TestQDtlsClientVerifier(CharonTest):
  """The functions of QDtlsClientVerifier."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDtlsClientVerifier()
    self.other = QDtlsClientVerifier()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QDtlsClientVerifier::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QDtlsClientVerifier.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QDtlsClientVerifier.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QDtlsClientVerifier.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QDtlsClientVerifier.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QDtlsClientVerifier::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_verified_hello(self) -> None:
    """What 'verifiedHello' answers."""
    one, other = self.one, self.other
    #  QByteArray QDtlsClientVerifier::verifiedHello() const
    self.assertAnswer(one.verifiedHello(), QByteArray(b''))
    self.assertAnswer(other.verifiedHello(), QByteArray(b''))

  def test_dtls_error(self) -> None:
    """What 'dtlsError' answers."""
    one, other = self.one, self.other
    #  QDtlsError QDtlsClientVerifier::dtlsError() const
    self.assertAnswer(one.dtlsError(), QDtlsError.NoError)
    self.assertAnswer(other.dtlsError(), QDtlsError.NoError)

  def test_dtls_error_string(self) -> None:
    """What 'dtlsErrorString' answers."""
    one, other = self.one, self.other
    #  QString QDtlsClientVerifier::dtlsErrorString() const
    self.assertAnswer(one.dtlsErrorString(), '')
    self.assertAnswer(other.dtlsErrorString(), '')

  def test_made(self) -> None:
    """What a new QDtlsClientVerifier answers."""
    #  QDtlsClientVerifier::QDtlsClientVerifier(QObject *parent)
    parent = QObject()
    made = QDtlsClientVerifier(parent)
    parent2 = QObject()
    made = QDtlsClientVerifier(parent2)
    made = QDtlsClientVerifier()
