"""
TestQNdefNfcSmartPosterRecord asks each function of QNdefNfcSmartPosterRecord
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QList, QUrl
from cutienator.QtNfc import QNdefNfcIconRecord, QNdefNfcSmartPosterRecord
from cutienator.QtNfc import QNdefNfcTextRecord, QNdefNfcUriRecord
from cutienator.QtNfc import QNdefRecord

from tests.charon_test import CharonTest


class TestQNdefNfcSmartPosterRecord(CharonTest):
  """The functions of QNdefNfcSmartPosterRecord."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNdefNfcSmartPosterRecord()
    self.other = QNdefNfcSmartPosterRecord()

  def test_has_title(self) -> None:
    """What 'hasTitle' answers."""
    one, other = self.one, self.other
    #  bool QNdefNfcSmartPosterRecord::hasTitle(const QString &locale) const
    self.assertAnswer(one.hasTitle('Hello World'), False)
    self.assertAnswer(other.hasTitle('abcdefgh'), False)
    self.assertAnswer(one.hasTitle('x=1; y=2'), False)
    self.assertAnswer(other.hasTitle('Hello World'), False)
    self.assertAnswer(one.hasTitle(), False)

  def test_has_action(self) -> None:
    """What 'hasAction' answers."""
    one, other = self.one, self.other
    #  bool QNdefNfcSmartPosterRecord::hasAction() const
    self.assertAnswer(one.hasAction(), False)
    self.assertAnswer(other.hasAction(), False)

  def test_has_icon(self) -> None:
    """What 'hasIcon' answers."""
    one, other = self.one, self.other
    #  bool QNdefNfcSmartPosterRecord::hasIcon(const QByteArray &mimetype)
    #      const
    self.assertAnswer(one.hasIcon(QByteArray(b'Hello World')), False)
    self.assertAnswer(other.hasIcon(QByteArray(b'abcdefgh')), False)
    self.assertAnswer(one.hasIcon(QByteArray(b'x=1; y=2')), False)
    self.assertAnswer(other.hasIcon(QByteArray(b'Hello World')), False)
    self.assertAnswer(one.hasIcon(), False)

  def test_has_size(self) -> None:
    """What 'hasSize' answers."""
    one, other = self.one, self.other
    #  bool QNdefNfcSmartPosterRecord::hasSize() const
    self.assertAnswer(one.hasSize(), False)
    self.assertAnswer(other.hasSize(), False)

  def test_has_type_info(self) -> None:
    """What 'hasTypeInfo' answers."""
    one, other = self.one, self.other
    #  bool QNdefNfcSmartPosterRecord::hasTypeInfo() const
    self.assertAnswer(one.hasTypeInfo(), False)
    self.assertAnswer(other.hasTypeInfo(), False)

  def test_title_count(self) -> None:
    """What 'titleCount' answers."""
    one, other = self.one, self.other
    #  qsizetype QNdefNfcSmartPosterRecord::titleCount() const
    self.assertAnswer(one.titleCount(), 0)
    self.assertAnswer(other.titleCount(), 0)

  def test_title_record(self) -> None:
    """What 'titleRecord' answers."""
    one, other = self.one, self.other
    #  QNdefNfcTextRecord QNdefNfcSmartPosterRecord::titleRecord(qsizetype
    #      index) const
    given = one.titleRecord(2)
    self.assertIs(type(given), QNdefNfcTextRecord)
    given = other.titleRecord(3)
    self.assertIs(type(given), QNdefNfcTextRecord)

  def test_title(self) -> None:
    """What 'title' answers."""
    one, other = self.one, self.other
    #  QString QNdefNfcSmartPosterRecord::title(const QString &locale) const
    self.assertAnswer(one.title('Hello World'), '')
    self.assertAnswer(other.title('abcdefgh'), '')
    self.assertAnswer(one.title(), '')

  def test_title_records(self) -> None:
    """What 'titleRecords' answers."""
    one, other = self.one, self.other
    #  QList<QNdefNfcTextRecord> QNdefNfcSmartPosterRecord::titleRecords()
    #      const
    self.assertEqual(len(one.titleRecords()), 0)
    self.assertEqual(len(other.titleRecords()), 0)

  def test_uri(self) -> None:
    """What 'uri' answers."""
    one, other = self.one, self.other
    #  QUrl QNdefNfcSmartPosterRecord::uri() const
    self.assertAnswer(one.uri(), QUrl())
    self.assertAnswer(other.uri(), QUrl())

  def test_uri_record(self) -> None:
    """What 'uriRecord' answers."""
    one, other = self.one, self.other
    #  QNdefNfcUriRecord QNdefNfcSmartPosterRecord::uriRecord() const
    given = one.uriRecord()
    self.assertIs(type(given), QNdefNfcUriRecord)
    given = other.uriRecord()
    self.assertIs(type(given), QNdefNfcUriRecord)

  def test_action(self) -> None:
    """What 'action' answers."""
    one, other = self.one, self.other
    #  Action QNdefNfcSmartPosterRecord::action() const
    self.assertAnswer(
        one.action(), QNdefNfcSmartPosterRecord.Action.UnspecifiedAction)
    self.assertAnswer(
        other.action(), QNdefNfcSmartPosterRecord.Action.UnspecifiedAction)

  def test_icon_count(self) -> None:
    """What 'iconCount' answers."""
    one, other = self.one, self.other
    #  qsizetype QNdefNfcSmartPosterRecord::iconCount() const
    self.assertAnswer(one.iconCount(), 0)
    self.assertAnswer(other.iconCount(), 0)

  def test_icon_record(self) -> None:
    """What 'iconRecord' answers."""
    one, other = self.one, self.other
    #  QNdefNfcIconRecord QNdefNfcSmartPosterRecord::iconRecord(qsizetype
    #      index) const
    given = one.iconRecord(2)
    self.assertIs(type(given), QNdefNfcIconRecord)
    given = other.iconRecord(3)
    self.assertIs(type(given), QNdefNfcIconRecord)

  def test_icon(self) -> None:
    """What 'icon' answers."""
    one, other = self.one, self.other
    #  QByteArray QNdefNfcSmartPosterRecord::icon(const QByteArray &mimetype)
    #      const
    self.assertAnswer(one.icon(QByteArray(b'Hello World')), QByteArray(b''))
    self.assertAnswer(other.icon(QByteArray(b'abcdefgh')), QByteArray(b''))
    self.assertAnswer(one.icon(), QByteArray(b''))

  def test_icon_records(self) -> None:
    """What 'iconRecords' answers."""
    one, other = self.one, self.other
    #  QList<QNdefNfcIconRecord> QNdefNfcSmartPosterRecord::iconRecords()
    #      const
    self.assertEqual(len(one.iconRecords()), 0)
    self.assertEqual(len(other.iconRecords()), 0)

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  quint32 QNdefNfcSmartPosterRecord::size() const
    self.assertAnswer(one.size(), 0)
    self.assertAnswer(other.size(), 0)

  def test_type_info(self) -> None:
    """What 'typeInfo' answers."""
    one, other = self.one, self.other
    #  QString QNdefNfcSmartPosterRecord::typeInfo() const
    self.assertAnswer(one.typeInfo(), '')
    self.assertAnswer(other.typeInfo(), '')

  def test_set_payload(self) -> None:
    """What 'setPayload' answers."""
    one, other = self.one, self.other
    #  void QNdefNfcSmartPosterRecord::setPayload(const QByteArray &payload)
    one.setPayload(QByteArray(b'Hello World'))
    self.assertAnswer(one.payload(), QByteArray(b'Hello World'))
    self.assertAnswer(one.isEmpty(), False)
    other.setPayload(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.payload(), QByteArray(b'abcdefgh'))
    self.assertAnswer(other.isEmpty(), False)

  def test_set_titles(self) -> None:
    """What 'setTitles' answers."""
    one, other = self.one, self.other
    #  void QNdefNfcSmartPosterRecord::setTitles(const
    #      QList<QNdefNfcTextRecord> &titles)
    one.setTitles(
        QList[QNdefNfcTextRecord](
            [
                QNdefNfcTextRecord(),
                QNdefNfcTextRecord(),
                QNdefNfcTextRecord()]))
    self.assertAnswer(one.titleCount(), 3)
    self.assertEqual(len(one.titleRecords()), 3)
    self.assertAnswer(
        one.payload(),
        QByteArray(b'\x91\x01\x01T\x00\x11\x01\x01T\x00Q\x01\x01T\x00'))
    self.assertAnswer(one.isEmpty(), False)
    other.setTitles(
        QList[QNdefNfcTextRecord](
            [
                QNdefNfcTextRecord(),
                QNdefNfcTextRecord(),
                QNdefNfcTextRecord()]))
    self.assertAnswer(other.titleCount(), 3)
    self.assertEqual(len(other.titleRecords()), 3)
    self.assertAnswer(
        other.payload(),
        QByteArray(b'\x91\x01\x01T\x00\x11\x01\x01T\x00Q\x01\x01T\x00'))
    self.assertAnswer(other.isEmpty(), False)

  def test_set_uri(self) -> None:
    """What 'setUri' answers."""
    one, other = self.one, self.other
    #  void QNdefNfcSmartPosterRecord::setUri(const QNdefNfcUriRecord &url)
    one.setUri(QNdefNfcUriRecord())
    self.assertAnswer(one.payload(), QByteArray(b'\xd1\x01\x00U'))
    self.assertAnswer(one.isEmpty(), False)
    other.setUri(QNdefNfcUriRecord())
    self.assertAnswer(other.payload(), QByteArray(b'\xd1\x01\x00U'))
    self.assertAnswer(other.isEmpty(), False)
    #  void QNdefNfcSmartPosterRecord::setUri(const QUrl &url)
    one.setUri(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.uri(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.payload(),
        QByteArray(
            b'\xd1\x01+U\x04me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setUri(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.uri(), QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(
        other.payload(), QByteArray(b'\xd1\x01\x13U\x1d/home/me/notes.txt'))

  def test_set_action(self) -> None:
    """What 'setAction' answers."""
    one, other = self.one, self.other
    #  void QNdefNfcSmartPosterRecord::setAction(Action act)
    one.setAction(QNdefNfcSmartPosterRecord.Action.UnspecifiedAction)
    self.assertAnswer(one.hasAction(), True)
    self.assertAnswer(one.payload(), QByteArray(b'\xd1\x03\x01act\xff'))
    self.assertAnswer(one.isEmpty(), False)
    other.setAction(QNdefNfcSmartPosterRecord.Action.EditAction)
    self.assertAnswer(other.hasAction(), True)
    self.assertAnswer(
        other.action(), QNdefNfcSmartPosterRecord.Action.EditAction)
    self.assertAnswer(other.payload(), QByteArray(b'\xd1\x03\x01act\x02'))
    self.assertAnswer(other.isEmpty(), False)

  def test_set_icons(self) -> None:
    """What 'setIcons' answers."""
    one, other = self.one, self.other
    #  void QNdefNfcSmartPosterRecord::setIcons(const
    #      QList<QNdefNfcIconRecord> &icons)
    one.setIcons(
        QList[QNdefNfcIconRecord](
            [
                QNdefNfcIconRecord(),
                QNdefNfcIconRecord(),
                QNdefNfcIconRecord()]))
    self.assertAnswer(one.iconCount(), 3)
    self.assertEqual(len(one.iconRecords()), 3)
    self.assertAnswer(
        one.payload(), QByteArray(b'\x92\x00\x00\x12\x00\x00R\x00\x00'))
    self.assertAnswer(one.isEmpty(), False)
    other.setIcons(
        QList[QNdefNfcIconRecord](
            [
                QNdefNfcIconRecord(),
                QNdefNfcIconRecord(),
                QNdefNfcIconRecord()]))
    self.assertAnswer(other.iconCount(), 3)
    self.assertEqual(len(other.iconRecords()), 3)
    self.assertAnswer(
        other.payload(), QByteArray(b'\x92\x00\x00\x12\x00\x00R\x00\x00'))
    self.assertAnswer(other.isEmpty(), False)

  def test_set_size(self) -> None:
    """What 'setSize' answers."""
    one, other = self.one, self.other
    #  void QNdefNfcSmartPosterRecord::setSize(quint32 size)
    one.setSize(2)
    self.assertAnswer(one.hasSize(), True)
    self.assertAnswer(one.size(), 2)
    self.assertAnswer(
        one.payload(), QByteArray(b'\xd1\x01\x04s\x00\x00\x00\x02'))
    self.assertAnswer(one.isEmpty(), False)
    other.setSize(3)
    self.assertAnswer(other.hasSize(), True)
    self.assertAnswer(other.size(), 3)
    self.assertAnswer(
        other.payload(), QByteArray(b'\xd1\x01\x04s\x00\x00\x00\x03'))
    self.assertAnswer(other.isEmpty(), False)

  def test_set_type_info(self) -> None:
    """What 'setTypeInfo' answers."""
    one, other = self.one, self.other
    #  void QNdefNfcSmartPosterRecord::setTypeInfo(const QString &type)
    one.setTypeInfo('Hello World')
    self.assertAnswer(one.hasTypeInfo(), True)
    self.assertAnswer(one.typeInfo(), 'Hello World')
    self.assertAnswer(one.payload(), QByteArray(b'\xd1\x01\x0btHello World'))
    self.assertAnswer(one.isEmpty(), False)
    other.setTypeInfo('abcdefgh')
    self.assertAnswer(other.hasTypeInfo(), True)
    self.assertAnswer(other.typeInfo(), 'abcdefgh')
    self.assertAnswer(other.payload(), QByteArray(b'\xd1\x01\x08tabcdefgh'))
    self.assertAnswer(other.isEmpty(), False)

  def test_made(self) -> None:
    """What a new QNdefNfcSmartPosterRecord answers."""
    one, other = self.one, self.other
    #  QNdefNfcSmartPosterRecord::QNdefNfcSmartPosterRecord()
    made = QNdefNfcSmartPosterRecord()
    #  QNdefNfcSmartPosterRecord::QNdefNfcSmartPosterRecord(const
    #      QNdefNfcSmartPosterRecord &other)
    made = QNdefNfcSmartPosterRecord(other)
    made = QNdefNfcSmartPosterRecord(one)
    #  QNdefNfcSmartPosterRecord::QNdefNfcSmartPosterRecord(const QNdefRecord
    #      &other)
    made = QNdefNfcSmartPosterRecord(
        QNdefRecord(
            QNdefRecord.TypeNameFormat.NfcRtd, QByteArray(b'Hello World')))

  def test_add_title(self) -> None:
    """What 'addTitle' answers."""
    one, other = self.one, self.other
    #  bool QNdefNfcSmartPosterRecord::addTitle(const QNdefNfcTextRecord
    #      &text)
    self.assertAnswer(one.addTitle(QNdefNfcTextRecord()), True)
    self.assertAnswer(one.titleCount(), 1)
    self.assertEqual(len(one.titleRecords()), 1)
    self.assertAnswer(one.payload(), QByteArray(b'\xd1\x01\x01T\x00'))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(other.addTitle(QNdefNfcTextRecord()), True)
    self.assertAnswer(other.titleCount(), 1)
    self.assertEqual(len(other.titleRecords()), 1)
    self.assertAnswer(other.payload(), QByteArray(b'\xd1\x01\x01T\x00'))
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(one.addTitle(QNdefNfcTextRecord()), False)
    self.assertAnswer(other.addTitle(QNdefNfcTextRecord()), False)
    #  bool QNdefNfcSmartPosterRecord::addTitle(const QString &text, const
    #      QString &locale, QNdefNfcTextRecord::Encoding encoding)
    self.assertAnswer(
        one.addTitle(
            'Hello World', 'abcdefgh', QNdefNfcTextRecord.Encoding.Utf16),
        True)
    self.assertAnswer(one.titleCount(), 2)
    self.assertEqual(len(one.titleRecords()), 2)
    self.assertAnswer(
        one.payload(),
        QByteArray(
            b'\x91\x01\x01T\x00Q\x01!T\x88abcdefgh\xfe\xff\x00H\x00e\x00l'
            b'\x00l\x00o\x00 \x00W\x00o\x00r\x00l\x00d'))
    self.assertAnswer(
        other.addTitle(
            'abcdefgh', 'x=1; y=2', QNdefNfcTextRecord.Encoding.Utf16),
        True)
    self.assertAnswer(other.titleCount(), 2)
    self.assertEqual(len(other.titleRecords()), 2)
    self.assertAnswer(
        other.payload(),
        QByteArray(
            b'\x91\x01\x01T\x00Q\x01\x1bT\x88x=1; y=2\xfe\xff\x00a\x00b'
            b'\x00c\x00d\x00e\x00f\x00g\x00h'))
    self.assertAnswer(
        one.addTitle(
            'x=1; y=2', 'Hello World', QNdefNfcTextRecord.Encoding.Utf16),
        True)
    self.assertAnswer(one.titleCount(), 3)
    self.assertEqual(len(one.titleRecords()), 3)
    self.assertAnswer(
        one.payload(),
        QByteArray(
            b'\x91\x01\x01T\x00\x11\x01!T\x88abcdefgh\xfe\xff\x00H\x00e'
            b'\x00l\x00l\x00o\x00 \x00W\x00o\x00r\x00l\x00dQ\x01\x1eT\x8bH'
            b'ello World\xfe\xff\x00x\x00=\x001\x00;\x00 \x00y\x00=\x002'))
    self.assertAnswer(
        other.addTitle(
            'Hello World', 'abcdefgh', QNdefNfcTextRecord.Encoding.Utf16),
        True)
    self.assertAnswer(other.titleCount(), 3)
    self.assertEqual(len(other.titleRecords()), 3)
    self.assertAnswer(
        other.payload(),
        QByteArray(
            b'\x91\x01\x01T\x00\x11\x01\x1bT\x88x=1; y=2\xfe\xff\x00a\x00b'
            b'\x00c\x00d\x00e\x00f\x00g\x00hQ\x01!T\x88abcdefgh\xfe\xff'
            b'\x00H\x00e\x00l\x00l\x00o\x00 \x00W\x00o\x00r\x00l\x00d'))

  def test_remove_title(self) -> None:
    """What 'removeTitle' answers."""
    one, other = self.one, self.other
    #  bool QNdefNfcSmartPosterRecord::removeTitle(const QNdefNfcTextRecord
    #      &text)
    self.assertAnswer(one.removeTitle(QNdefNfcTextRecord()), False)
    self.assertAnswer(other.removeTitle(QNdefNfcTextRecord()), False)
    self.assertAnswer(one.removeTitle(QNdefNfcTextRecord()), False)
    self.assertAnswer(other.removeTitle(QNdefNfcTextRecord()), False)

  def test_add_icon(self) -> None:
    """What 'addIcon' answers."""
    one, other = self.one, self.other
    #  void QNdefNfcSmartPosterRecord::addIcon(const QNdefNfcIconRecord
    #      &icon)
    one.addIcon(QNdefNfcIconRecord())
    self.assertAnswer(one.iconCount(), 1)
    self.assertEqual(len(one.iconRecords()), 1)
    self.assertAnswer(one.payload(), QByteArray(b'\xd2\x00\x00'))
    self.assertAnswer(one.isEmpty(), False)
    other.addIcon(QNdefNfcIconRecord())
    self.assertAnswer(other.iconCount(), 1)
    self.assertEqual(len(other.iconRecords()), 1)
    self.assertAnswer(other.payload(), QByteArray(b'\xd2\x00\x00'))
    self.assertAnswer(other.isEmpty(), False)
    #  void QNdefNfcSmartPosterRecord::addIcon(const QByteArray &type, const
    #      QByteArray &data)
    one.addIcon(QByteArray(b'Hello World'), QByteArray(b'abcdefgh'))
    self.assertAnswer(one.iconCount(), 2)
    self.assertEqual(len(one.iconRecords()), 2)
    self.assertAnswer(
        one.payload(),
        QByteArray(b'\x92\x00\x00R\x0b\x08Hello Worldabcdefgh'))
    other.addIcon(QByteArray(b'abcdefgh'), QByteArray(b'x=1; y=2'))
    self.assertAnswer(other.iconCount(), 2)
    self.assertEqual(len(other.iconRecords()), 2)
    self.assertAnswer(
        other.payload(),
        QByteArray(b'\x92\x00\x00R\x08\x08abcdefghx=1; y=2'))

  def test_remove_icon(self) -> None:
    """What 'removeIcon' answers."""
    one, other = self.one, self.other
    #  bool QNdefNfcSmartPosterRecord::removeIcon(const QNdefNfcIconRecord
    #      &icon)
    self.assertAnswer(one.removeIcon(QNdefNfcIconRecord()), False)
    self.assertAnswer(other.removeIcon(QNdefNfcIconRecord()), False)
    self.assertAnswer(one.removeIcon(QNdefNfcIconRecord()), False)
    self.assertAnswer(other.removeIcon(QNdefNfcIconRecord()), False)
