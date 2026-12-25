"""
TestQPixmapCache asks each function of QPixmapCache what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtGui import QGuiApplication, QImage, QPixmap, QPixmapCache

from tests.charon_test import CharonTest


class TestQPixmapCache(CharonTest):
  """The functions of QPixmapCache."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPixmapCache()
    self.other = QPixmapCache()

  def test_cache_limit(self) -> None:
    """What 'cacheLimit' answers."""
    #  int QPixmapCache::cacheLimit()
    self.assertAnswer(QPixmapCache.cacheLimit(), 10240)

  def test_insert(self) -> None:
    """What 'insert' answers."""
    #  bool QPixmapCache::insert(const QString &key, const QPixmap &pixmap)
    self.assertAnswer(
        QPixmapCache.insert(
            'Hello World',
            QPixmap.fromImage(
                QImage.fromData(
                    QByteArray(
                        b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 2'
                        b'00 100 50 9 8 7 ')))),
        True)
    self.assertAnswer(
        QPixmapCache.insert(
            'abcdefgh',
            QPixmap.fromImage(
                QImage.fromData(
                    QByteArray(
                        b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))),
        True)
    self.assertAnswer(
        QPixmapCache.insert(
            'x=1; y=2',
            QPixmap.fromImage(
                QImage.fromData(
                    QByteArray(
                        b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 2'
                        b'00 100 50 9 8 7 ')))),
        True)
    self.assertAnswer(
        QPixmapCache.insert(
            'Hello World',
            QPixmap.fromImage(
                QImage.fromData(
                    QByteArray(
                        b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))),
        True)

  def test_made(self) -> None:
    """What a new QPixmapCache answers."""
    one, other = self.one, self.other
    #  QPixmapCache::QPixmapCache()
    made = QPixmapCache()
    #  QPixmapCache::QPixmapCache(const QPixmapCache &other)
    made = QPixmapCache(other)
    made = QPixmapCache(one)
