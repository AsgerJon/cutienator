"""
TestQNetworkCacheMetaData asks each function of QNetworkCacheMetaData what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QDate, QDateTime, QHash, QTime, QTimeZone, QUrl
from cutienator.QtCore import QVariant
from cutienator.QtNetwork import QHttpHeaders, QNetworkCacheMetaData
from cutienator.QtNetwork import QNetworkRequest

from tests.charon_test import CharonTest


class TestQNetworkCacheMetaData(CharonTest):
  """The functions of QNetworkCacheMetaData."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNetworkCacheMetaData()
    self.other = QNetworkCacheMetaData()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QNetworkCacheMetaData::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_url(self) -> None:
    """What 'url' answers."""
    one, other = self.one, self.other
    #  QUrl QNetworkCacheMetaData::url() const
    self.assertAnswer(one.url(), QUrl())
    self.assertAnswer(other.url(), QUrl())

  def test_headers(self) -> None:
    """What 'headers' answers."""
    one, other = self.one, self.other
    #  QHttpHeaders QNetworkCacheMetaData::headers() const
    given = one.headers()
    self.assertIs(type(given), QHttpHeaders)
    given = other.headers()
    self.assertIs(type(given), QHttpHeaders)

  def test_last_modified(self) -> None:
    """What 'lastModified' answers."""
    one, other = self.one, self.other
    #  QDateTime QNetworkCacheMetaData::lastModified() const
    self.assertAnswer(one.lastModified(), QDateTime())
    self.assertAnswer(other.lastModified(), QDateTime())

  def test_expiration_date(self) -> None:
    """What 'expirationDate' answers."""
    one, other = self.one, self.other
    #  QDateTime QNetworkCacheMetaData::expirationDate() const
    self.assertAnswer(one.expirationDate(), QDateTime())
    self.assertAnswer(other.expirationDate(), QDateTime())

  def test_save_to_disk(self) -> None:
    """What 'saveToDisk' answers."""
    one, other = self.one, self.other
    #  bool QNetworkCacheMetaData::saveToDisk() const
    self.assertAnswer(one.saveToDisk(), True)
    self.assertAnswer(other.saveToDisk(), True)

  def test_attributes(self) -> None:
    """What 'attributes' answers."""
    one, other = self.one, self.other
    #  AttributesMap QNetworkCacheMetaData::attributes() const
    self.assertAnswer(
        one.attributes(), QHash[QNetworkRequest.Attribute, QVariant]({}))
    self.assertAnswer(
        other.attributes(), QHash[QNetworkRequest.Attribute, QVariant]({}))

  def test_set_url(self) -> None:
    """What 'setUrl' answers."""
    one, other = self.one, self.other
    #  void QNetworkCacheMetaData::setUrl(const QUrl &url)
    one.setUrl(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(
        one.url(), QUrl('https://me@example.org:8080/a/b.txt?x=1&y=2'))
    other.setUrl(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(other.url(), QUrl('file:///home/me/notes.txt'))

  def test_set_headers(self) -> None:
    """What 'setHeaders' answers."""
    one, other = self.one, self.other
    #  void QNetworkCacheMetaData::setHeaders(const QHttpHeaders &headers)
    one.setHeaders(QHttpHeaders())
    other.setHeaders(QHttpHeaders())

  def test_set_last_modified(self) -> None:
    """What 'setLastModified' answers."""
    one, other = self.one, self.other
    #  void QNetworkCacheMetaData::setLastModified(const QDateTime &dateTime)
    one.setLastModified(
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(
        one.lastModified(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    other.setLastModified(
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(
        other.lastModified(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_set_expiration_date(self) -> None:
    """What 'setExpirationDate' answers."""
    one, other = self.one, self.other
    #  void QNetworkCacheMetaData::setExpirationDate(const QDateTime
    #      &dateTime)
    one.setExpirationDate(
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(one.isValid(), True)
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
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(
        other.expirationDate(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_set_save_to_disk(self) -> None:
    """What 'setSaveToDisk' answers."""
    one, other = self.one, self.other
    #  void QNetworkCacheMetaData::setSaveToDisk(bool allow)
    one.setSaveToDisk(True)
    other.setSaveToDisk(False)
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(other.saveToDisk(), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QNetworkCacheMetaData::operator==(const QNetworkCacheMetaData
    #      &other) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QNetworkCacheMetaData(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QNetworkCacheMetaData::operator!=(const QNetworkCacheMetaData
    #      &other) const
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QNetworkCacheMetaData(), False)

  def test_made(self) -> None:
    """What a new QNetworkCacheMetaData answers."""
    one, other = self.one, self.other
    #  QNetworkCacheMetaData::QNetworkCacheMetaData()
    made = QNetworkCacheMetaData()
    #  QNetworkCacheMetaData::QNetworkCacheMetaData(const
    #      QNetworkCacheMetaData &other)
    made = QNetworkCacheMetaData(other)
    made = QNetworkCacheMetaData(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QNetworkCacheMetaData::swap(QNetworkCacheMetaData &other)
    one.swap(other)
    other.swap(one)

  def test_raw_headers(self) -> None:
    """What 'rawHeaders' answers."""
    one, other = self.one, self.other
    #  RawHeaderList QNetworkCacheMetaData::rawHeaders() const
    self.assertAnswer(one.rawHeaders(), [])
    self.assertAnswer(other.rawHeaders(), [])
