"""
TestQNetworkCookie asks each function of QNetworkCookie what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QByteArrayView, QDate, QDateTime
from cutienator.QtCore import QTime, QTimeZone, QUrl
from cutienator.QtNetwork import QNetworkCookie

from tests.charon_test import CharonTest


class TestQNetworkCookie(CharonTest):
  """The functions of QNetworkCookie."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNetworkCookie(
        QByteArray(b'Hello World'), QByteArray(b'abcdefgh'))
    self.other = QNetworkCookie()

  def test_parse_cookies(self) -> None:
    """What 'parseCookies' answers."""
    #  QList<QNetworkCookie> QNetworkCookie::parseCookies(QByteArrayView
    #      cookieString)
    self.assertEqual(
        len(QNetworkCookie.parseCookies(QByteArrayView(b'Hello World'))), 0)
    self.assertEqual(
        len(QNetworkCookie.parseCookies(QByteArrayView(b'abcdefgh'))), 0)

  def test_is_secure(self) -> None:
    """What 'isSecure' answers."""
    one, other = self.one, self.other
    #  bool QNetworkCookie::isSecure() const
    self.assertAnswer(one.isSecure(), False)
    self.assertAnswer(other.isSecure(), False)

  def test_is_http_only(self) -> None:
    """What 'isHttpOnly' answers."""
    one, other = self.one, self.other
    #  bool QNetworkCookie::isHttpOnly() const
    self.assertAnswer(one.isHttpOnly(), False)
    self.assertAnswer(other.isHttpOnly(), False)

  def test_same_site_policy(self) -> None:
    """What 'sameSitePolicy' answers."""
    one, other = self.one, self.other
    #  SameSite QNetworkCookie::sameSitePolicy() const
    self.assertAnswer(one.sameSitePolicy(), QNetworkCookie.SameSite.Default)
    self.assertAnswer(
        other.sameSitePolicy(), QNetworkCookie.SameSite.Default)

  def test_is_session_cookie(self) -> None:
    """What 'isSessionCookie' answers."""
    one, other = self.one, self.other
    #  bool QNetworkCookie::isSessionCookie() const
    self.assertAnswer(one.isSessionCookie(), True)
    self.assertAnswer(other.isSessionCookie(), True)

  def test_expiration_date(self) -> None:
    """What 'expirationDate' answers."""
    one, other = self.one, self.other
    #  QDateTime QNetworkCookie::expirationDate() const
    self.assertAnswer(one.expirationDate(), QDateTime())
    self.assertAnswer(other.expirationDate(), QDateTime())

  def test_domain(self) -> None:
    """What 'domain' answers."""
    one, other = self.one, self.other
    #  QString QNetworkCookie::domain() const
    self.assertAnswer(one.domain(), '')
    self.assertAnswer(other.domain(), '')

  def test_path(self) -> None:
    """What 'path' answers."""
    one, other = self.one, self.other
    #  QString QNetworkCookie::path() const
    self.assertAnswer(one.path(), '')
    self.assertAnswer(other.path(), '')

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QByteArray QNetworkCookie::name() const
    self.assertAnswer(one.name(), QByteArray(b'Hello World'))
    self.assertAnswer(other.name(), QByteArray(b''))

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QByteArray QNetworkCookie::value() const
    self.assertAnswer(one.value(), QByteArray(b'abcdefgh'))
    self.assertAnswer(other.value(), QByteArray(b''))

  def test_to_raw_form(self) -> None:
    """What 'toRawForm' answers."""
    one, other = self.one, self.other
    #  QByteArray QNetworkCookie::toRawForm(RawForm form) const
    self.assertAnswer(
        one.toRawForm(QNetworkCookie.RawForm.Full),
        QByteArray(b'Hello World=abcdefgh'))
    self.assertAnswer(
        other.toRawForm(QNetworkCookie.RawForm.Full), QByteArray(b''))
    self.assertAnswer(one.toRawForm(), QByteArray(b'Hello World=abcdefgh'))

  def test_has_same_identifier(self) -> None:
    """What 'hasSameIdentifier' answers."""
    one, other = self.one, self.other
    #  bool QNetworkCookie::hasSameIdentifier(const QNetworkCookie &other)
    #      const
    self.assertAnswer(one.hasSameIdentifier(other), False)
    self.assertAnswer(other.hasSameIdentifier(one), False)
    self.assertAnswer(one.hasSameIdentifier(one), True)
    self.assertAnswer(
        other.hasSameIdentifier(
            QNetworkCookie(
                QByteArray(b'Hello World'), QByteArray(b'abcdefgh'))),
        False)

  def test_set_secure(self) -> None:
    """What 'setSecure' answers."""
    one, other = self.one, self.other
    #  void QNetworkCookie::setSecure(bool enable)
    one.setSecure(True)
    self.assertAnswer(one.isSecure(), True)
    other.setSecure(False)

  def test_set_http_only(self) -> None:
    """What 'setHttpOnly' answers."""
    one, other = self.one, self.other
    #  void QNetworkCookie::setHttpOnly(bool enable)
    one.setHttpOnly(True)
    self.assertAnswer(one.isHttpOnly(), True)
    other.setHttpOnly(False)

  def test_set_same_site_policy(self) -> None:
    """What 'setSameSitePolicy' answers."""
    one, other = self.one, self.other
    #  void QNetworkCookie::setSameSitePolicy(SameSite sameSite)
    one.setSameSitePolicy(QNetworkCookie.SameSite.NULL)
    self.assertAnswer(one.sameSitePolicy(), QNetworkCookie.SameSite.NULL)
    other.setSameSitePolicy(QNetworkCookie.SameSite.Strict)
    self.assertAnswer(other.sameSitePolicy(), QNetworkCookie.SameSite.Strict)

  def test_set_expiration_date(self) -> None:
    """What 'setExpirationDate' answers."""
    one, other = self.one, self.other
    #  void QNetworkCookie::setExpirationDate(const QDateTime &date)
    one.setExpirationDate(
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(one.isSessionCookie(), False)
    self.assertAnswer(
        one.expirationDate(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    other.setExpirationDate(
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(other.isSessionCookie(), False)
    self.assertAnswer(
        other.expirationDate(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_set_domain(self) -> None:
    """What 'setDomain' answers."""
    one, other = self.one, self.other
    #  void QNetworkCookie::setDomain(const QString &domain)
    one.setDomain('Hello World')
    self.assertAnswer(one.domain(), 'Hello World')
    other.setDomain('abcdefgh')
    self.assertAnswer(other.domain(), 'abcdefgh')

  def test_set_path(self) -> None:
    """What 'setPath' answers."""
    one, other = self.one, self.other
    #  void QNetworkCookie::setPath(const QString &path)
    one.setPath('Hello World')
    self.assertAnswer(one.path(), 'Hello World')
    other.setPath('abcdefgh')
    self.assertAnswer(other.path(), 'abcdefgh')

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void QNetworkCookie::setName(const QByteArray &cookieName)
    one.setName(QByteArray(b'Hello World'))
    other.setName(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.name(), QByteArray(b'abcdefgh'))

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QNetworkCookie::setValue(const QByteArray &value)
    one.setValue(QByteArray(b'Hello World'))
    self.assertAnswer(one.value(), QByteArray(b'Hello World'))
    other.setValue(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.value(), QByteArray(b'abcdefgh'))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QNetworkCookie::operator==(const QNetworkCookie &other) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QNetworkCookie(
            QByteArray(b'Hello World'), QByteArray(b'abcdefgh')),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QNetworkCookie::operator!=(const QNetworkCookie &other) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QNetworkCookie(
            QByteArray(b'Hello World'), QByteArray(b'abcdefgh')),
        True)

  def test_made(self) -> None:
    """What a new QNetworkCookie answers."""
    one, other = self.one, self.other
    #  QNetworkCookie::QNetworkCookie(const QByteArray &name, const
    #      QByteArray &value)
    made = QNetworkCookie(
        QByteArray(b'Hello World'), QByteArray(b'abcdefgh'))
    made = QNetworkCookie(QByteArray(b'abcdefgh'), QByteArray(b'x=1; y=2'))
    self.assertAnswer(made.name(), QByteArray(b'abcdefgh'))
    self.assertAnswer(made.value(), QByteArray(b'x=1; y=2'))
    made = QNetworkCookie()
    self.assertAnswer(made.name(), QByteArray(b''))
    self.assertAnswer(made.value(), QByteArray(b''))
    made = QNetworkCookie(QByteArray(b'Hello World'))
    self.assertAnswer(made.value(), QByteArray(b''))
    #  QNetworkCookie::QNetworkCookie(const QNetworkCookie &other)
    made = QNetworkCookie(other)
    self.assertAnswer(made.name(), QByteArray(b''))
    self.assertAnswer(made.value(), QByteArray(b''))
    made = QNetworkCookie(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QNetworkCookie::swap(QNetworkCookie &other)
    one.swap(other)
    self.assertAnswer(one.name(), QByteArray(b''))
    self.assertAnswer(one.value(), QByteArray(b''))
    other.swap(one)

  def test_normalize(self) -> None:
    """What 'normalize' answers."""
    one, other = self.one, self.other
    #  void QNetworkCookie::normalize(const QUrl &url)
    one.normalize(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(one.domain(), 'example.org')
    self.assertAnswer(one.path(), '/a/')
    other.normalize(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.path(), '/home/me/')
