"""
TestQMimeData asks each function of QMimeData what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QList, QMetaType, QMimeData
from cutienator.QtCore import QStringList, QUrl, QVariant

from tests.charon_test import CharonTest


class TestQMimeData(CharonTest):
  """The functions of QMimeData."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMimeData()
    self.other = QMimeData()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QMimeData::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QMimeData.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QMimeData.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QMimeData.tr('Hello World'), 'Hello World')
    self.assertAnswer(QMimeData.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QMimeData::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_urls(self) -> None:
    """What 'urls' answers."""
    one, other = self.one, self.other
    #  QList<QUrl> QMimeData::urls() const
    self.assertAnswer(one.urls(), QList[QUrl]([]))
    self.assertAnswer(other.urls(), QList[QUrl]([]))

  def test_has_urls(self) -> None:
    """What 'hasUrls' answers."""
    one, other = self.one, self.other
    #  bool QMimeData::hasUrls() const
    self.assertAnswer(one.hasUrls(), False)
    self.assertAnswer(other.hasUrls(), False)

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString QMimeData::text() const
    self.assertAnswer(one.text(), '')
    self.assertAnswer(other.text(), '')

  def test_has_text(self) -> None:
    """What 'hasText' answers."""
    one, other = self.one, self.other
    #  bool QMimeData::hasText() const
    self.assertAnswer(one.hasText(), False)
    self.assertAnswer(other.hasText(), False)

  def test_html(self) -> None:
    """What 'html' answers."""
    one, other = self.one, self.other
    #  QString QMimeData::html() const
    self.assertAnswer(one.html(), '')
    self.assertAnswer(other.html(), '')

  def test_has_html(self) -> None:
    """What 'hasHtml' answers."""
    one, other = self.one, self.other
    #  bool QMimeData::hasHtml() const
    self.assertAnswer(one.hasHtml(), False)
    self.assertAnswer(other.hasHtml(), False)

  def test_image_data(self) -> None:
    """What 'imageData' answers."""
    one, other = self.one, self.other
    #  QVariant QMimeData::imageData() const
    self.assertAnswer(one.imageData(), QVariant())
    self.assertAnswer(other.imageData(), QVariant())

  def test_has_image(self) -> None:
    """What 'hasImage' answers."""
    one, other = self.one, self.other
    #  bool QMimeData::hasImage() const
    self.assertAnswer(one.hasImage(), False)
    self.assertAnswer(other.hasImage(), False)

  def test_color_data(self) -> None:
    """What 'colorData' answers."""
    one, other = self.one, self.other
    #  QVariant QMimeData::colorData() const
    self.assertAnswer(one.colorData(), QVariant())
    self.assertAnswer(other.colorData(), QVariant())

  def test_has_color(self) -> None:
    """What 'hasColor' answers."""
    one, other = self.one, self.other
    #  bool QMimeData::hasColor() const
    self.assertAnswer(one.hasColor(), False)
    self.assertAnswer(other.hasColor(), False)

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QByteArray QMimeData::data(const QString &mimetype) const
    self.assertAnswer(one.data('Hello World'), QByteArray(b''))
    self.assertAnswer(other.data('abcdefgh'), QByteArray(b''))

  def test_has_format(self) -> None:
    """What 'hasFormat' answers."""
    one, other = self.one, self.other
    #  bool QMimeData::hasFormat(const QString &mimetype) const
    self.assertAnswer(one.hasFormat('Hello World'), False)
    self.assertAnswer(other.hasFormat('abcdefgh'), False)
    self.assertAnswer(one.hasFormat('x=1; y=2'), False)
    self.assertAnswer(other.hasFormat('Hello World'), False)

  def test_formats(self) -> None:
    """What 'formats' answers."""
    one, other = self.one, self.other
    #  QStringList QMimeData::formats() const
    self.assertAnswer(one.formats(), QStringList([]))
    self.assertAnswer(other.formats(), QStringList([]))

  def test_retrieve_data(self) -> None:
    """What 'retrieveData' answers."""
    one, other = self.one, self.other
    #  QVariant QMimeData::retrieveData(const QString &mimetype, QMetaType
    #      preferredType) const
    self.assertAnswer(
        one.retrieveData('Hello World', QMetaType.fromName(b'QString')),
        QVariant())
    self.assertAnswer(
        other.retrieveData('abcdefgh', QMetaType.fromName(b'int')),
        QVariant())

  def test_set_urls(self) -> None:
    """What 'setUrls' answers."""
    one, other = self.one, self.other
    #  void QMimeData::setUrls(const QList<QUrl> &urls)
    one.setUrls(
        QList[QUrl](
            [
                QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
                QUrl('file:///home/me/notes.txt'),
                QUrl('http://example.com/')]))
    self.assertAnswer(
        one.urls(),
        QList[QUrl](
            [
                QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
                QUrl('file:///home/me/notes.txt'),
                QUrl('http://example.com/')]))
    self.assertAnswer(one.hasUrls(), True)
    self.assertAnswer(
        one.text(),
        'https://me@example.org:8080/a/b.txt?x=1&y=2#top\nfile:///home/me/n'
        'otes.txt\nhttp://example.com/\n')
    self.assertAnswer(one.hasText(), True)
    self.assertAnswer(one.formats(), QStringList(['text/uri-list']))
    other.setUrls(
        QList[QUrl](
            [
                QUrl('file:///home/me/notes.txt'),
                QUrl('http://example.com/'),
                QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')]))
    self.assertAnswer(
        other.urls(),
        QList[QUrl](
            [
                QUrl('file:///home/me/notes.txt'),
                QUrl('http://example.com/'),
                QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')]))
    self.assertAnswer(other.hasUrls(), True)
    self.assertAnswer(
        other.text(),
        'file:///home/me/notes.txt\nhttp://example.com/\nhttps://me@example'
        '.org:8080/a/b.txt?x=1&y=2#top\n')
    self.assertAnswer(other.hasText(), True)
    self.assertAnswer(other.formats(), QStringList(['text/uri-list']))

  def test_set_text(self) -> None:
    """What 'setText' answers."""
    one, other = self.one, self.other
    #  void QMimeData::setText(const QString &text)
    one.setText('Hello World')
    self.assertAnswer(one.text(), 'Hello World')
    self.assertAnswer(one.hasText(), True)
    self.assertAnswer(one.formats(), QStringList(['text/plain']))
    other.setText('abcdefgh')
    self.assertAnswer(other.text(), 'abcdefgh')
    self.assertAnswer(other.hasText(), True)
    self.assertAnswer(other.formats(), QStringList(['text/plain']))

  def test_set_html(self) -> None:
    """What 'setHtml' answers."""
    one, other = self.one, self.other
    #  void QMimeData::setHtml(const QString &html)
    one.setHtml('Hello World')
    self.assertAnswer(one.html(), 'Hello World')
    self.assertAnswer(one.hasHtml(), True)
    self.assertAnswer(one.formats(), QStringList(['text/html']))
    other.setHtml('abcdefgh')
    self.assertAnswer(other.html(), 'abcdefgh')
    self.assertAnswer(other.hasHtml(), True)
    self.assertAnswer(other.formats(), QStringList(['text/html']))

  def test_set_image_data(self) -> None:
    """What 'setImageData' answers."""
    one, other = self.one, self.other
    #  void QMimeData::setImageData(const QVariant &image)
    one.setImageData(QVariant(5))
    self.assertAnswer(one.imageData(), QVariant(5))
    self.assertAnswer(one.hasImage(), True)
    self.assertAnswer(one.formats(), QStringList(['application/x-qt-image']))
    other.setImageData(QVariant('12'))
    self.assertAnswer(other.imageData(), QVariant('12'))
    self.assertAnswer(other.hasImage(), True)
    self.assertAnswer(
        other.formats(), QStringList(['application/x-qt-image']))

  def test_set_color_data(self) -> None:
    """What 'setColorData' answers."""
    one, other = self.one, self.other
    #  void QMimeData::setColorData(const QVariant &color)
    one.setColorData(QVariant(5))
    self.assertAnswer(one.colorData(), QVariant(5))
    self.assertAnswer(one.hasColor(), True)
    self.assertAnswer(one.formats(), QStringList(['application/x-color']))
    other.setColorData(QVariant('12'))
    self.assertAnswer(other.colorData(), QVariant('12'))
    self.assertAnswer(other.hasColor(), True)
    self.assertAnswer(other.formats(), QStringList(['application/x-color']))

  def test_set_data(self) -> None:
    """What 'setData' answers."""
    one, other = self.one, self.other
    #  void QMimeData::setData(const QString &mimetype, const QByteArray
    #      &data)
    one.setData('Hello World', QByteArray(b'Hello World'))
    self.assertAnswer(one.formats(), QStringList(['Hello World']))
    other.setData('abcdefgh', QByteArray(b'abcdefgh'))
    self.assertAnswer(other.formats(), QStringList(['abcdefgh']))

  def test_made(self) -> None:
    """What a new QMimeData answers."""
    #  QMimeData::QMimeData()
    made = QMimeData()

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QMimeData::clear()
    one.clear()
    other.clear()

class TestQMimeDataOfQt(TestQMimeData):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
