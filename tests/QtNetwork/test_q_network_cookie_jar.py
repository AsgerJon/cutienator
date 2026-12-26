"""
TestQNetworkCookieJar asks each function of QNetworkCookieJar what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QList, QObject, QUrl
from cutienator.QtNetwork import QNetworkCookie, QNetworkCookieJar

from tests.charon_test import CharonTest


class TestQNetworkCookieJar(CharonTest):
  """The functions of QNetworkCookieJar."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNetworkCookieJar()
    self.other = QNetworkCookieJar()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QNetworkCookieJar::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QNetworkCookieJar.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QNetworkCookieJar.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QNetworkCookieJar.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QNetworkCookieJar.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QNetworkCookieJar::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_cookies_for_url(self) -> None:
    """What 'cookiesForUrl' answers."""
    one, other = self.one, self.other
    #  QList<QNetworkCookie> QNetworkCookieJar::cookiesForUrl(const QUrl
    #      &url) const
    self.assertEqual(
        len(
            one.cookiesForUrl(
                QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))),
        0)
    self.assertEqual(
        len(other.cookiesForUrl(QUrl('file:///home/me/notes.txt'))), 0)

  def test_all_cookies(self) -> None:
    """What 'allCookies' answers."""
    one, other = self.one, self.other
    #  QList<QNetworkCookie> QNetworkCookieJar::allCookies() const
    self.assertEqual(len(one.allCookies()), 0)
    self.assertEqual(len(other.allCookies()), 0)

  def test_validate_cookie(self) -> None:
    """What 'validateCookie' answers."""
    one, other = self.one, self.other
    #  bool QNetworkCookieJar::validateCookie(const QNetworkCookie &cookie,
    #      const QUrl &url) const
    self.assertAnswer(
        one.validateCookie(
            QNetworkCookie(
                QByteArray(b'Hello World'), QByteArray(b'abcdefgh')),
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')),
        False)
    self.assertAnswer(
        other.validateCookie(
            QNetworkCookie(), QUrl('file:///home/me/notes.txt')),
        True)
    self.assertAnswer(
        one.validateCookie(
            QNetworkCookie(
                QByteArray(b'Hello World'), QByteArray(b'abcdefgh')),
            QUrl('http://example.com/')),
        False)
    self.assertAnswer(
        other.validateCookie(
            QNetworkCookie(),
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')),
        False)

  def test_set_cookies_from_url(self) -> None:
    """What 'setCookiesFromUrl' answers."""
    one, other = self.one, self.other
    #  bool QNetworkCookieJar::setCookiesFromUrl(const QList<QNetworkCookie>
    #      &cookieList, const QUrl &url)
    self.assertAnswer(
        one.setCookiesFromUrl(
            QList[QNetworkCookie](
                [
                    QNetworkCookie(
                        QByteArray(b'Hello World'), QByteArray(b'abcdefgh')),
                    QNetworkCookie(),
                    QNetworkCookie(
                        QByteArray(b'Hello World'),
                        QByteArray(b'abcdefgh'))]),
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')),
        True)
    self.assertEqual(len(one.allCookies()), 2)
    self.assertAnswer(
        other.setCookiesFromUrl(
            QList[QNetworkCookie](
                [
                    QNetworkCookie(),
                    QNetworkCookie(
                        QByteArray(b'Hello World'), QByteArray(b'abcdefgh')),
                    QNetworkCookie()]),
            QUrl('file:///home/me/notes.txt')),
        True)
    self.assertEqual(len(other.allCookies()), 2)
    self.assertAnswer(
        one.setCookiesFromUrl(
            QList[QNetworkCookie](
                [
                    QNetworkCookie(
                        QByteArray(b'Hello World'), QByteArray(b'abcdefgh')),
                    QNetworkCookie(),
                    QNetworkCookie(
                        QByteArray(b'Hello World'),
                        QByteArray(b'abcdefgh'))]),
            QUrl('http://example.com/')),
        True)
    self.assertEqual(len(one.allCookies()), 4)
    self.assertAnswer(
        other.setCookiesFromUrl(
            QList[QNetworkCookie](
                [
                    QNetworkCookie(),
                    QNetworkCookie(
                        QByteArray(b'Hello World'), QByteArray(b'abcdefgh')),
                    QNetworkCookie()]),
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')),
        True)
    self.assertEqual(len(other.allCookies()), 4)

  def test_set_all_cookies(self) -> None:
    """What 'setAllCookies' answers."""
    one, other = self.one, self.other
    #  void QNetworkCookieJar::setAllCookies(const QList<QNetworkCookie>
    #      &cookieList)
    one.setAllCookies(
        QList[QNetworkCookie](
            [
                QNetworkCookie(
                    QByteArray(b'Hello World'), QByteArray(b'abcdefgh')),
                QNetworkCookie(),
                QNetworkCookie(
                    QByteArray(b'Hello World'), QByteArray(b'abcdefgh'))]))
    self.assertEqual(len(one.allCookies()), 3)
    other.setAllCookies(
        QList[QNetworkCookie](
            [
                QNetworkCookie(),
                QNetworkCookie(
                    QByteArray(b'Hello World'), QByteArray(b'abcdefgh')),
                QNetworkCookie()]))
    self.assertEqual(len(other.allCookies()), 3)

  def test_made(self) -> None:
    """What a new QNetworkCookieJar answers."""
    #  QNetworkCookieJar::QNetworkCookieJar(QObject *parent)
    parent = QObject()
    made = QNetworkCookieJar(parent)
    parent2 = QObject()
    made = QNetworkCookieJar(parent2)
    made = QNetworkCookieJar()

  def test_insert_cookie(self) -> None:
    """What 'insertCookie' answers."""
    one, other = self.one, self.other
    #  bool QNetworkCookieJar::insertCookie(const QNetworkCookie &cookie)
    self.assertAnswer(
        one.insertCookie(
            QNetworkCookie(
                QByteArray(b'Hello World'), QByteArray(b'abcdefgh'))),
        True)
    self.assertEqual(len(one.allCookies()), 1)
    self.assertAnswer(other.insertCookie(QNetworkCookie()), True)
    self.assertEqual(len(other.allCookies()), 1)
    self.assertAnswer(
        one.insertCookie(
            QNetworkCookie(
                QByteArray(b'Hello World'), QByteArray(b'abcdefgh'))),
        True)
    self.assertAnswer(other.insertCookie(QNetworkCookie()), True)

  def test_update_cookie(self) -> None:
    """What 'updateCookie' answers."""
    one, other = self.one, self.other
    #  bool QNetworkCookieJar::updateCookie(const QNetworkCookie &cookie)
    self.assertAnswer(
        one.updateCookie(
            QNetworkCookie(
                QByteArray(b'Hello World'), QByteArray(b'abcdefgh'))),
        False)
    self.assertAnswer(other.updateCookie(QNetworkCookie()), False)
    self.assertAnswer(
        one.updateCookie(
            QNetworkCookie(
                QByteArray(b'Hello World'), QByteArray(b'abcdefgh'))),
        False)
    self.assertAnswer(other.updateCookie(QNetworkCookie()), False)

  def test_delete_cookie(self) -> None:
    """What 'deleteCookie' answers."""
    one, other = self.one, self.other
    #  bool QNetworkCookieJar::deleteCookie(const QNetworkCookie &cookie)
    self.assertAnswer(
        one.deleteCookie(
            QNetworkCookie(
                QByteArray(b'Hello World'), QByteArray(b'abcdefgh'))),
        False)
    self.assertAnswer(other.deleteCookie(QNetworkCookie()), False)
    self.assertAnswer(
        one.deleteCookie(
            QNetworkCookie(
                QByteArray(b'Hello World'), QByteArray(b'abcdefgh'))),
        False)
    self.assertAnswer(other.deleteCookie(QNetworkCookie()), False)

class TestQNetworkCookieJarOfQt(TestQNetworkCookieJar):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
