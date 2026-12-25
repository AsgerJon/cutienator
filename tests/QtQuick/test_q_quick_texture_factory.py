"""
TestQQuickTextureFactory asks each function of QQuickTextureFactory what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtGui import QGuiApplication, QImage
from cutienator.QtQuick import QQuickTextureFactory

from tests.charon_test import CharonTest


class TestQQuickTextureFactory(CharonTest):
  """The functions of QQuickTextureFactory."""

  __needed_application__ = QGuiApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QQuickTextureFactory::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QQuickTextureFactory.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QQuickTextureFactory.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QQuickTextureFactory.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QQuickTextureFactory.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_texture_factory_for_image(self) -> None:
    """What 'textureFactoryForImage' answers."""
    #  QQuickTextureFactory
    #      *QQuickTextureFactory::textureFactoryForImage(const QImage &image)
    self.assertIs(
        type(
            QQuickTextureFactory.textureFactoryForImage(
                QImage.fromData(
                    QByteArray(
                        b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 2'
                        b'00 100 50 9 8 7 ')))),
        QQuickTextureFactory)
    self.assertIs(
        type(
            QQuickTextureFactory.textureFactoryForImage(
                QImage.fromData(
                    QByteArray(
                        b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))),
        QQuickTextureFactory)
