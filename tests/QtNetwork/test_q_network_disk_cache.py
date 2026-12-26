"""
TestQNetworkDiskCache asks each function of QNetworkDiskCache what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtNetwork import QNetworkDiskCache

from tests.charon_test import CharonTest


class TestQNetworkDiskCache(CharonTest):
  """The functions of QNetworkDiskCache."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNetworkDiskCache()
    self.other = QNetworkDiskCache()

  def test_cache_directory(self) -> None:
    """What 'cacheDirectory' answers."""
    one, other = self.one, self.other
    #  QString QNetworkDiskCache::cacheDirectory() const
    self.assertAnswer(one.cacheDirectory(), '')
    self.assertAnswer(other.cacheDirectory(), '')

  def test_maximum_cache_size(self) -> None:
    """What 'maximumCacheSize' answers."""
    one, other = self.one, self.other
    #  qint64 QNetworkDiskCache::maximumCacheSize() const
    self.assertAnswer(one.maximumCacheSize(), 52428800)
    self.assertAnswer(other.maximumCacheSize(), 52428800)

  def test_set_cache_directory(self) -> None:
    """What 'setCacheDirectory' answers."""
    one, other = self.one, self.other
    #  void QNetworkDiskCache::setCacheDirectory(const QString &cacheDir)
    one.setCacheDirectory('Hello World')
    other.setCacheDirectory('abcdefgh')

  def test_set_maximum_cache_size(self) -> None:
    """What 'setMaximumCacheSize' answers."""
    one, other = self.one, self.other
    #  void QNetworkDiskCache::setMaximumCacheSize(qint64 size)
    one.setMaximumCacheSize(2)
    self.assertAnswer(one.maximumCacheSize(), 2)
    other.setMaximumCacheSize(3)
    self.assertAnswer(other.maximumCacheSize(), 3)

  def test_made(self) -> None:
    """What a new QNetworkDiskCache answers."""
    #  QNetworkDiskCache::QNetworkDiskCache(QObject *parent)
    parent = QObject()
    made = QNetworkDiskCache(parent)
    parent2 = QObject()
    made = QNetworkDiskCache(parent2)
    made = QNetworkDiskCache()

class TestQNetworkDiskCacheOfQt(TestQNetworkDiskCache):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
