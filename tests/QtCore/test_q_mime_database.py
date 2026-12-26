"""
TestQMimeDatabase asks each function of QMimeDatabase what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QByteArray, QFileInfo, QList
from cutienator.QtCore import QMimeDatabase, QMimeType, QUrl

from tests.charon_test import CharonTest


class TestQMimeDatabase(CharonTest):
  """The functions of QMimeDatabase."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMimeDatabase()
    self.other = QMimeDatabase()

  def test_mime_type_for_name(self) -> None:
    """What 'mimeTypeForName' answers."""
    one, other = self.one, self.other
    #  QMimeType QMimeDatabase::mimeTypeForName(const QString &nameOrAlias)
    #      const
    self.assertAnswer(one.mimeTypeForName('Hello World'), QMimeType())
    self.assertAnswer(other.mimeTypeForName('abcdefgh'), QMimeType())

  def test_mime_type_for_file(self) -> None:
    """What 'mimeTypeForFile' answers."""
    one, other = self.one, self.other
    #  QMimeType QMimeDatabase::mimeTypeForFile(const QString &fileName,
    #      MatchMode mode) const
    self.assertAnswer(
        one.mimeTypeForFile(
            'Hello World', QMimeDatabase.MatchMode.MatchExtension),
        QMimeDatabase().mimeTypeForName('application/octet-stream'))
    self.assertAnswer(
        other.mimeTypeForFile(
            'abcdefgh', QMimeDatabase.MatchMode.MatchContent),
        QMimeDatabase().mimeTypeForName('application/octet-stream'))
    self.assertAnswer(
        one.mimeTypeForFile('Hello World'),
        QMimeDatabase().mimeTypeForName('application/octet-stream'))
    #  QMimeType QMimeDatabase::mimeTypeForFile(const QFileInfo &fileInfo,
    #      MatchMode mode) const
    self.assertAnswer(
        one.mimeTypeForFile(
            QFileInfo('a/b.txt'), QMimeDatabase.MatchMode.MatchExtension),
        QMimeDatabase().mimeTypeForName('text/plain'))
    self.assertAnswer(
        other.mimeTypeForFile(
            QFileInfo('c.tar.gz'), QMimeDatabase.MatchMode.MatchContent),
        QMimeDatabase().mimeTypeForName('application/octet-stream'))
    self.assertAnswer(
        one.mimeTypeForFile(QFileInfo('a/b.txt')),
        QMimeDatabase().mimeTypeForName('text/plain'))

  def test_mime_types_for_file_name(self) -> None:
    """What 'mimeTypesForFileName' answers."""
    one, other = self.one, self.other
    #  QList<QMimeType> QMimeDatabase::mimeTypesForFileName(const QString
    #      &fileName) const
    self.assertAnswer(
        one.mimeTypesForFileName('Hello World'), QList[QMimeType]([]))
    self.assertAnswer(
        other.mimeTypesForFileName('abcdefgh'), QList[QMimeType]([]))

  def test_mime_type_for_data(self) -> None:
    """What 'mimeTypeForData' answers."""
    one, other = self.one, self.other
    #  QMimeType QMimeDatabase::mimeTypeForData(const QByteArray &data) const
    self.assertAnswer(
        one.mimeTypeForData(QByteArray(b'Hello World')),
        QMimeDatabase().mimeTypeForName('text/plain'))
    self.assertAnswer(
        other.mimeTypeForData(QByteArray(b'abcdefgh')),
        QMimeDatabase().mimeTypeForName('text/plain'))
    #  QMimeType QMimeDatabase::mimeTypeForData(QIODevice *device) const
    device = QBuffer()
    self.assertAnswer(
        one.mimeTypeForData(device),
        QMimeDatabase().mimeTypeForName('application/x-zerosize'))
    device2 = QBuffer()
    self.assertAnswer(
        other.mimeTypeForData(device2),
        QMimeDatabase().mimeTypeForName('application/x-zerosize'))

  def test_mime_type_for_url(self) -> None:
    """What 'mimeTypeForUrl' answers."""
    one, other = self.one, self.other
    #  QMimeType QMimeDatabase::mimeTypeForUrl(const QUrl &url) const
    self.assertAnswer(
        one.mimeTypeForUrl(
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')),
        QMimeDatabase().mimeTypeForName('application/octet-stream'))
    self.assertAnswer(
        other.mimeTypeForUrl(QUrl('file:///home/me/notes.txt')),
        QMimeDatabase().mimeTypeForName('text/plain'))

  def test_mime_type_for_file_name_and_data(self) -> None:
    """What 'mimeTypeForFileNameAndData' answers."""
    one, other = self.one, self.other
    #  QMimeType QMimeDatabase::mimeTypeForFileNameAndData(const QString
    #      &fileName, QIODevice *device) const
    device = QBuffer()
    self.assertAnswer(
        one.mimeTypeForFileNameAndData('Hello World', device),
        QMimeDatabase().mimeTypeForName('application/x-zerosize'))
    device2 = QBuffer()
    self.assertAnswer(
        other.mimeTypeForFileNameAndData('abcdefgh', device2),
        QMimeDatabase().mimeTypeForName('application/x-zerosize'))
    #  QMimeType QMimeDatabase::mimeTypeForFileNameAndData(const QString
    #      &fileName, const QByteArray &data) const
    self.assertAnswer(
        one.mimeTypeForFileNameAndData(
            'Hello World', QByteArray(b'Hello World')),
        QMimeDatabase().mimeTypeForName('text/plain'))
    self.assertAnswer(
        other.mimeTypeForFileNameAndData(
            'abcdefgh', QByteArray(b'abcdefgh')),
        QMimeDatabase().mimeTypeForName('text/plain'))

  def test_suffix_for_file_name(self) -> None:
    """What 'suffixForFileName' answers."""
    one, other = self.one, self.other
    #  QString QMimeDatabase::suffixForFileName(const QString &fileName)
    #      const
    self.assertAnswer(one.suffixForFileName('Hello World'), '')
    self.assertAnswer(other.suffixForFileName('abcdefgh'), '')

  def test_made(self) -> None:
    """What a new QMimeDatabase answers."""
    #  QMimeDatabase::QMimeDatabase()
    made = QMimeDatabase()
