"""
TestQQuickImageProvider asks each function of QQuickImageProvider what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QSize
from cutienator.QtGui import QGuiApplication, QImage, QPixmap
from cutienator.QtQml import QQmlImageProviderBase
from cutienator.QtQuick import QQuickImageProvider

from tests.charon_test import CharonTest


class TestQQuickImageProvider(CharonTest):
  """The functions of QQuickImageProvider."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQuickImageProvider(QQmlImageProviderBase.ImageType.Image)
    self.other = QQuickImageProvider(
        QQmlImageProviderBase.ImageType.ImageResponse)

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QQuickImageProvider::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QQuickImageProvider.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QQuickImageProvider.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QQuickImageProvider.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QQuickImageProvider.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QQuickImageProvider::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_image_type(self) -> None:
    """What 'imageType' answers."""
    one, other = self.one, self.other
    #  ImageType QQuickImageProvider::imageType() const
    self.assertAnswer(one.imageType(), QQmlImageProviderBase.ImageType.Image)
    self.assertAnswer(
        other.imageType(), QQmlImageProviderBase.ImageType.ImageResponse)

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  Flags QQuickImageProvider::flags() const
    self.assertAnswer(one.flags(), QQmlImageProviderBase.Flags(0))
    self.assertAnswer(other.flags(), QQmlImageProviderBase.Flags(0))

  def test_made(self) -> None:
    """What a new QQuickImageProvider answers."""
    #  QQuickImageProvider::QQuickImageProvider(ImageType type, Flags flags)
    made = QQuickImageProvider(
        QQmlImageProviderBase.ImageType.Image,
        QQmlImageProviderBase.Flags.ForceAsynchronousImageLoading)
    made = QQuickImageProvider(
        QQmlImageProviderBase.ImageType.ImageResponse,
        QQmlImageProviderBase.Flags.ForceAsynchronousImageLoading)
    made = QQuickImageProvider(QQmlImageProviderBase.ImageType.Image)

  def test_request_image(self) -> None:
    """What 'requestImage' answers."""
    one, other = self.one, self.other
    #  QImage QQuickImageProvider::requestImage(const QString &id, QSize
    #      *size, const QSize &requestedSize)
    size = QSize(30, 20)
    self.assertAnswer(
        one.requestImage('Hello World', size, QSize(7, 45)), QImage())
    self.assertAnswer(size, QSize(30, 20))
    size = QSize(7, 45)
    self.assertAnswer(
        other.requestImage('abcdefgh', size, QSize(16, 12)), QImage())
    self.assertAnswer(size, QSize(7, 45))

  def test_request_pixmap(self) -> None:
    """What 'requestPixmap' answers."""
    one, other = self.one, self.other
    #  QPixmap QQuickImageProvider::requestPixmap(const QString &id, QSize
    #      *size, const QSize &requestedSize)
    size = QSize(30, 20)
    given = one.requestPixmap('Hello World', size, QSize(7, 45))
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(size, QSize(30, 20))
    size = QSize(7, 45)
    given = other.requestPixmap('abcdefgh', size, QSize(16, 12))
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(size, QSize(7, 45))

  def test_request_texture(self) -> None:
    """What 'requestTexture' answers."""
    one, other = self.one, self.other
    #  QQuickTextureFactory *QQuickImageProvider::requestTexture(const
    #      QString &id, QSize *size, const QSize &requestedSize)
    size = QSize(30, 20)
    self.assertIsNone(one.requestTexture('Hello World', size, QSize(7, 45)))
    self.assertAnswer(size, QSize(30, 20))
    size = QSize(7, 45)
    self.assertIsNone(other.requestTexture('abcdefgh', size, QSize(16, 12)))
    self.assertAnswer(size, QSize(7, 45))

class TestQQuickImageProviderOfQt(TestQQuickImageProvider):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
