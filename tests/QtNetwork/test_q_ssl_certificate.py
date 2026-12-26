"""
TestQSslCertificate asks each function of QSslCertificate what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QByteArray, QCryptographicHash
from cutienator.QtCore import QDateTime, QList, QStringList
from cutienator.QtNetwork import QSsl, QSslCertificate, QSslKey

from tests.charon_test import CharonTest


class TestQSslCertificate(CharonTest):
  """The functions of QSslCertificate."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSslCertificate(
        QByteArray(b'Hello World'), QSsl.EncodingFormat.Der)
    self.other = QSslCertificate()

  def test_from_path(self) -> None:
    """What 'fromPath' answers."""
    #  QList<QSslCertificate> QSslCertificate::fromPath(const QString &path,
    #      QSsl::EncodingFormat format, PatternSyntax syntax)
    self.assertEqual(
        len(
            QSslCertificate.fromPath(
                'Hello World',
                QSsl.EncodingFormat.Der,
                QSslCertificate.PatternSyntax.Wildcard)),
        0)
    self.assertEqual(
        len(
            QSslCertificate.fromPath(
                'abcdefgh',
                QSsl.EncodingFormat.Der,
                QSslCertificate.PatternSyntax.FixedString)),
        0)
    self.assertEqual(len(QSslCertificate.fromPath('Hello World')), 0)
    self.assertEqual(
        len(
            QSslCertificate.fromPath(
                'Hello World', QSsl.EncodingFormat.Der)),
        0)

  def test_from_device(self) -> None:
    """What 'fromDevice' answers."""
    #  QList<QSslCertificate> QSslCertificate::fromDevice(QIODevice *device,
    #      QSsl::EncodingFormat format)
    device = QBuffer()
    self.assertEqual(
        len(QSslCertificate.fromDevice(device, QSsl.EncodingFormat.Der)), 0)
    device2 = QBuffer()
    self.assertEqual(
        len(QSslCertificate.fromDevice(device2, QSsl.EncodingFormat.Der)), 0)
    device3 = QBuffer()
    self.assertEqual(len(QSslCertificate.fromDevice(device3)), 0)

  def test_from_data(self) -> None:
    """What 'fromData' answers."""
    #  QList<QSslCertificate> QSslCertificate::fromData(const QByteArray
    #      &data, QSsl::EncodingFormat format)
    self.assertEqual(
        len(
            QSslCertificate.fromData(
                QByteArray(b'Hello World'), QSsl.EncodingFormat.Der)),
        0)
    self.assertEqual(
        len(
            QSslCertificate.fromData(
                QByteArray(b'abcdefgh'), QSsl.EncodingFormat.Der)),
        0)
    self.assertEqual(
        len(QSslCertificate.fromData(QByteArray(b'Hello World'))), 0)

  def test_from_file(self) -> None:
    """What 'fromFile' answers."""
    #  QList<QSslCertificate> QSslCertificate::fromFile(const QString
    #      &filePath, QSsl::EncodingFormat format)
    self.assertEqual(
        len(
            QSslCertificate.fromFile(
                'Hello World', QSsl.EncodingFormat.Der)),
        0)
    self.assertEqual(
        len(QSslCertificate.fromFile('abcdefgh', QSsl.EncodingFormat.Der)),
        0)
    self.assertEqual(len(QSslCertificate.fromFile('Hello World')), 0)

  def test_verify(self) -> None:
    """What 'verify' answers."""
    #  QList<QSslError> QSslCertificate::verify(const QList<QSslCertificate>
    #      &certificateChain, const QString &hostName)
    self.assertEqual(
        len(
            QSslCertificate.verify(
                QList[QSslCertificate](
                    [
                        QSslCertificate(
                            QByteArray(b'Hello World'),
                            QSsl.EncodingFormat.Der),
                        QSslCertificate(),
                        QSslCertificate(
                            QByteArray(b'Hello World'),
                            QSsl.EncodingFormat.Der)]),
                'Hello World')),
        1)
    self.assertEqual(
        len(
            QSslCertificate.verify(
                QList[QSslCertificate](
                    [
                        QSslCertificate(),
                        QSslCertificate(
                            QByteArray(b'Hello World'),
                            QSsl.EncodingFormat.Der),
                        QSslCertificate()]),
                'abcdefgh')),
        1)
    self.assertEqual(
        len(
            QSslCertificate.verify(
                QList[QSslCertificate](
                    [
                        QSslCertificate(
                            QByteArray(b'Hello World'),
                            QSsl.EncodingFormat.Der),
                        QSslCertificate(),
                        QSslCertificate(
                            QByteArray(b'Hello World'),
                            QSsl.EncodingFormat.Der)]))),
        0)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QSslCertificate::isNull() const
    self.assertAnswer(one.isNull(), True)
    self.assertAnswer(other.isNull(), True)

  def test_is_blacklisted(self) -> None:
    """What 'isBlacklisted' answers."""
    one, other = self.one, self.other
    #  bool QSslCertificate::isBlacklisted() const
    self.assertAnswer(one.isBlacklisted(), False)
    self.assertAnswer(other.isBlacklisted(), False)

  def test_is_self_signed(self) -> None:
    """What 'isSelfSigned' answers."""
    one, other = self.one, self.other
    #  bool QSslCertificate::isSelfSigned() const
    self.assertAnswer(one.isSelfSigned(), False)
    self.assertAnswer(other.isSelfSigned(), False)

  def test_version(self) -> None:
    """What 'version' answers."""
    one, other = self.one, self.other
    #  QByteArray QSslCertificate::version() const
    self.assertAnswer(one.version(), QByteArray(b''))
    self.assertAnswer(other.version(), QByteArray(b''))

  def test_serial_number(self) -> None:
    """What 'serialNumber' answers."""
    one, other = self.one, self.other
    #  QByteArray QSslCertificate::serialNumber() const
    self.assertAnswer(one.serialNumber(), QByteArray(b''))
    self.assertAnswer(other.serialNumber(), QByteArray(b''))

  def test_digest(self) -> None:
    """What 'digest' answers."""
    one, other = self.one, self.other
    #  QByteArray QSslCertificate::digest(QCryptographicHash::Algorithm
    #      algorithm) const
    self.assertAnswer(
        one.digest(QCryptographicHash.Algorithm.Md5),
        QByteArray(
            b'\xd4\x1d\x8c\xd9\x8f\x00\xb2\x04\xe9\x80\t\x98\xec\xf8B~'))
    self.assertAnswer(
        other.digest(QCryptographicHash.Algorithm.Blake2s_256),
        QByteArray(
            b'i!z0y\x90\x80\x94\xe1\x11!\xd0B5J|\x1fU\xb6H,\xa1\xa5\x1e'
            b'\x1b%\r\xfd\x1e\xd0\xee\xf9'))
    self.assertAnswer(
        one.digest(),
        QByteArray(
            b'\xd4\x1d\x8c\xd9\x8f\x00\xb2\x04\xe9\x80\t\x98\xec\xf8B~'))

  def test_issuer_info(self) -> None:
    """What 'issuerInfo' answers."""
    one, other = self.one, self.other
    #  QStringList QSslCertificate::issuerInfo(SubjectInfo info) const
    self.assertAnswer(
        one.issuerInfo(QSslCertificate.SubjectInfo.CommonName),
        QStringList([]))
    self.assertAnswer(
        other.issuerInfo(QSslCertificate.SubjectInfo.EmailAddress),
        QStringList([]))
    #  QStringList QSslCertificate::issuerInfo(const QByteArray &attribute)
    #      const
    self.assertAnswer(
        one.issuerInfo(QByteArray(b'Hello World')), QStringList([]))
    self.assertAnswer(
        other.issuerInfo(QByteArray(b'abcdefgh')), QStringList([]))

  def test_subject_info(self) -> None:
    """What 'subjectInfo' answers."""
    one, other = self.one, self.other
    #  QStringList QSslCertificate::subjectInfo(SubjectInfo info) const
    self.assertAnswer(
        one.subjectInfo(QSslCertificate.SubjectInfo.CommonName),
        QStringList([]))
    self.assertAnswer(
        other.subjectInfo(QSslCertificate.SubjectInfo.EmailAddress),
        QStringList([]))
    #  QStringList QSslCertificate::subjectInfo(const QByteArray &attribute)
    #      const
    self.assertAnswer(
        one.subjectInfo(QByteArray(b'Hello World')), QStringList([]))
    self.assertAnswer(
        other.subjectInfo(QByteArray(b'abcdefgh')), QStringList([]))

  def test_issuer_display_name(self) -> None:
    """What 'issuerDisplayName' answers."""
    one, other = self.one, self.other
    #  QString QSslCertificate::issuerDisplayName() const
    self.assertAnswer(one.issuerDisplayName(), '')
    self.assertAnswer(other.issuerDisplayName(), '')

  def test_subject_display_name(self) -> None:
    """What 'subjectDisplayName' answers."""
    one, other = self.one, self.other
    #  QString QSslCertificate::subjectDisplayName() const
    self.assertAnswer(one.subjectDisplayName(), '')
    self.assertAnswer(other.subjectDisplayName(), '')

  def test_subject_info_attributes(self) -> None:
    """What 'subjectInfoAttributes' answers."""
    one, other = self.one, self.other
    #  QList<QByteArray> QSslCertificate::subjectInfoAttributes() const
    self.assertAnswer(one.subjectInfoAttributes(), QList[QByteArray]([]))
    self.assertAnswer(other.subjectInfoAttributes(), QList[QByteArray]([]))

  def test_issuer_info_attributes(self) -> None:
    """What 'issuerInfoAttributes' answers."""
    one, other = self.one, self.other
    #  QList<QByteArray> QSslCertificate::issuerInfoAttributes() const
    self.assertAnswer(one.issuerInfoAttributes(), QList[QByteArray]([]))
    self.assertAnswer(other.issuerInfoAttributes(), QList[QByteArray]([]))

  def test_effective_date(self) -> None:
    """What 'effectiveDate' answers."""
    one, other = self.one, self.other
    #  QDateTime QSslCertificate::effectiveDate() const
    self.assertAnswer(one.effectiveDate(), QDateTime())
    self.assertAnswer(other.effectiveDate(), QDateTime())

  def test_expiry_date(self) -> None:
    """What 'expiryDate' answers."""
    one, other = self.one, self.other
    #  QDateTime QSslCertificate::expiryDate() const
    self.assertAnswer(one.expiryDate(), QDateTime())
    self.assertAnswer(other.expiryDate(), QDateTime())

  def test_public_key(self) -> None:
    """What 'publicKey' answers."""
    one, other = self.one, self.other
    #  QSslKey QSslCertificate::publicKey() const
    given = one.publicKey()
    self.assertIs(type(given), QSslKey)
    given = other.publicKey()
    self.assertIs(type(given), QSslKey)

  def test_extensions(self) -> None:
    """What 'extensions' answers."""
    one, other = self.one, self.other
    #  QList<QSslCertificateExtension> QSslCertificate::extensions() const
    self.assertEqual(len(one.extensions()), 0)
    self.assertEqual(len(other.extensions()), 0)

  def test_to_pem(self) -> None:
    """What 'toPem' answers."""
    one, other = self.one, self.other
    #  QByteArray QSslCertificate::toPem() const
    self.assertAnswer(one.toPem(), QByteArray(b''))
    self.assertAnswer(other.toPem(), QByteArray(b''))

  def test_to_der(self) -> None:
    """What 'toDer' answers."""
    one, other = self.one, self.other
    #  QByteArray QSslCertificate::toDer() const
    self.assertAnswer(one.toDer(), QByteArray(b''))
    self.assertAnswer(other.toDer(), QByteArray(b''))

  def test_to_text(self) -> None:
    """What 'toText' answers."""
    one, other = self.one, self.other
    #  QString QSslCertificate::toText() const
    self.assertAnswer(one.toText(), '')
    self.assertAnswer(other.toText(), '')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QSslCertificate::operator==(const QSslCertificate &other) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QSslCertificate(
            QByteArray(b'Hello World'), QSsl.EncodingFormat.Der),
        True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QSslCertificate::operator!=(const QSslCertificate &other) const
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QSslCertificate(
            QByteArray(b'Hello World'), QSsl.EncodingFormat.Der),
        False)

  def test_made(self) -> None:
    """What a new QSslCertificate answers."""
    one, other = self.one, self.other
    #  QSslCertificate::QSslCertificate(QIODevice *device,
    #      QSsl::EncodingFormat format)
    device3 = QBuffer()
    made = QSslCertificate(device3, QSsl.EncodingFormat.Der)
    device4 = QBuffer()
    made = QSslCertificate(device4, QSsl.EncodingFormat.Der)
    device5 = QBuffer()
    made = QSslCertificate(device5)
    #  QSslCertificate::QSslCertificate(const QByteArray &data,
    #      QSsl::EncodingFormat format)
    made = QSslCertificate(
        QByteArray(b'Hello World'), QSsl.EncodingFormat.Der)
    made = QSslCertificate(QByteArray(b'abcdefgh'), QSsl.EncodingFormat.Der)
    made = QSslCertificate()
    made = QSslCertificate(QByteArray(b'Hello World'))
    #  QSslCertificate::QSslCertificate(const QSslCertificate &other)
    made = QSslCertificate(other)
    made = QSslCertificate(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QSslCertificate::swap(QSslCertificate &other)
    one.swap(other)
    other.swap(one)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QSslCertificate::clear()
    one.clear()
    other.clear()
