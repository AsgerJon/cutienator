"""
TestWhatIsKept keeps answers on the disk and in Python, and has a manager
give them without asking anybody. By hand: Charon leaves what works on files
to it, and makes no class of a program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import Any, List, Optional

from cutienator.QtCore import QBuffer, QByteArray, QCoreApplication
from cutienator.QtCore import QDateTime, QHash, QIODevice, QUrl, QVariant
from cutienator.QtNetwork import QAbstractNetworkCache
from cutienator.QtNetwork import QNetworkAccessManager
from cutienator.QtNetwork import QNetworkCacheMetaData, QNetworkDiskCache
from cutienator.QtNetwork import QNetworkProxy, QNetworkReply
from cutienator.QtNetwork import QNetworkRequest

from tests.in_folder import InFolder
from tests.noted_test import NotedTest

PAGE = QUrl('http://charon.test/page')
ATTRIBUTE = QNetworkRequest.Attribute
STATUS = ATTRIBUTE.HttpStatusCodeAttribute
AGO = QDateTime.fromSecsSinceEpoch(1000000000)


def about(url: QUrl = PAGE) -> QNetworkCacheMetaData:
  """Gives what is known of an answer."""
  out = QNetworkCacheMetaData()
  out.setUrl(url)
  out.setSaveToDisk(True)
  out.setLastModified(AGO)
  out.setRawHeaders([(QByteArray(b'X-Word'), QByteArray(b'hay'))])
  out.setAttributes(QHash[ATTRIBUTE, QVariant]({STATUS: QVariant(200)}))
  return out


class Kept(QAbstractNetworkCache):
  """Keeps one answer, in Python."""

  def __init__(self, words: Optional[bytes]) -> None:
    """Has it, or has none."""
    super().__init__()
    self.words, self.asked, self.held = words, [], None  # type: Any

  def metaData(self, url: QUrl) -> QNetworkCacheMetaData:
    """Says what is known of it."""
    self.asked.append(('metaData', url.toString()))
    if self.words is None:
      return QNetworkCacheMetaData()
    return about(url)

  def data(self, url: QUrl) -> Optional[QIODevice]:
    """Gives the words."""
    self.asked.append(('data', url.toString()))
    if self.words is None:
      return None
    self.held = QBuffer()
    self.held.setData(self.words)
    self.held.open(QIODevice.OpenModeFlag.ReadOnly)
    return self.held

  def updateMetaData(self, known: QNetworkCacheMetaData) -> None:
    """Notes it."""
    self.asked.append(('updateMetaData', known.url().toString()))

  def remove(self, url: QUrl) -> bool:
    """Lets it go."""
    self.asked.append(('remove', url.toString()))
    self.words = None
    return True

  def cacheSize(self) -> int:
    """How much it is."""
    return len(self.words or b'')

  def prepare(self, known: QNetworkCacheMetaData) -> Optional[QIODevice]:
    """Takes nothing."""
    return None

  def insert(self, device: Optional[QIODevice]) -> None:
    """Takes nothing."""

  def clear(self) -> None:
    """Lets it go."""
    self.words = None


class TestWhatIsKept(InFolder, NotedTest):
  """QNetworkDiskCache, QAbstractNetworkCache and what is known."""

  @classmethod
  def setUpClass(cls) -> None:
    """The network needs an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def files(self) -> List[str]:
    """Gives the files of the answers in the folder."""
    return [os.path.join(place, name).replace(os.sep, '/')
            for place, _, names in os.walk(self.folder)
            for name in names if name.endswith('.d')]

  def store(self, cache: QNetworkDiskCache, url: QUrl,
            words: bytes) -> None:
    """Has a cache keep an answer."""
    device = cache.prepare(about(url))
    self.assertIsNotNone(device)
    self.assertEqual(device.write(words), len(words))
    cache.insert(device)

  def test_known(self) -> None:
    """What is known of an answer, and its copy."""
    one = about()
    self.assertTrue(one.isValid())
    self.assertEqual(dict(one.attributes())[STATUS].value(), 200)
    copy = QNetworkCacheMetaData(one)
    self.assertTrue(copy == one)
    copy.setAttributes(
        QHash[ATTRIBUTE, QVariant]({STATUS: QVariant(404)}))
    self.assertEqual(dict(copy.attributes())[STATUS].value(), 404)
    #  Whether two are the same Qt says without a look at these.
    self.assertTrue(copy == one)
    copy.setUrl(QUrl('http://charon.test/other'))
    self.assertFalse(copy == one)

  def test_on_the_disk(self) -> None:
    """Kept, found, changed, counted and removed."""
    kind = self.noting(
        QNetworkDiskCache, 'prepare', 'insert', 'expire', 'updateMetaData',
        'metaData', 'data', 'remove', 'clear', 'cacheSize')
    cache, other = kind(), QUrl('http://charon.test/other')
    self.assertIsNone(cache.prepare(about()))
    cache.setCacheDirectory(self.folder)
    self.assertEqual(cache.cacheSize(), 0)
    self.assertIsNone(cache.data(PAGE))
    self.assertFalse(cache.metaData(PAGE).isValid())
    self.store(cache, PAGE, b'needle')
    #  To keep one more it has to look whether there is room.
    self.assertTrue([each for each in kind.notes if each[0] == 'expire'])
    self.assertEqual(bytes(cache.data(PAGE).readAll()), b'needle')
    known = cache.metaData(PAGE)
    self.assertEqual((known.url(), known.lastModified()), (PAGE, AGO))
    self.assertEqual(
        [(bytes(each), bytes(word)) for each, word in known.rawHeaders()],
        [(b'x-word', b'hay')])
    self.assertEqual(len(self.files()), 1)
    self.assertEqual(cache.fileMetaData(self.files()[0]).url(), PAGE)
    self.assertFalse(cache.fileMetaData(self.folder + '/none.d').isValid())
    self.assertEqual(
        cache.cacheSize(), os.path.getsize(self.files()[0]))
    #  What is known changes, and the words stay.
    known.setLastModified(AGO.addDays(1))
    cache.updateMetaData(known)
    self.assertEqual(cache.metaData(PAGE).lastModified(), AGO.addDays(1))
    self.assertEqual(bytes(cache.data(PAGE).readAll()), b'needle')
    self.store(cache, other, b'pin')
    self.assertEqual(len(self.files()), 2)
    self.assertTrue(cache.remove(PAGE))
    self.assertFalse(cache.remove(PAGE))
    self.assertIsNone(cache.data(PAGE))
    self.assertEqual(bytes(cache.data(other).readAll()), b'pin')
    cache.clear()
    self.assertEqual((self.files(), cache.cacheSize()), ([], 0))

  def test_no_more_room(self) -> None:
    """What is too much goes, the oldest first."""
    cache = self.noting(QNetworkDiskCache, 'expire')()
    cache.setCacheDirectory(self.folder)
    for number in range(4):
      self.store(cache, QUrl('http://charon.test/%d' % number), b'x' * 5000)
    self.assertEqual(len(self.files()), 4)
    whole = cache.cacheSize()
    self.assertEqual(cache.expire(), whole)
    cache.setMaximumCacheSize(10000)
    left = cache.expire()
    self.assertLess(left, 10000)
    self.assertLess(len(self.files()), 4)
    self.assertEqual(
        left, sum(os.path.getsize(each) for each in self.files()))

  def test_given_by_a_manager(self) -> None:
    """A manager that is told to ask nobody gives what is kept, from the
    disk or from Python."""
    disk = QNetworkDiskCache()
    disk.setCacheDirectory(self.folder)
    self.store(disk, PAGE, b'needle')
    for cache in (disk, Kept(b'needle')):
      with self.subTest(cache=type(cache).__name__):
        manager = QNetworkAccessManager()
        manager.setProxy(QNetworkProxy(
            QNetworkProxy.ProxyType.HttpProxy, '127.0.0.1', 9))
        manager.setCache(cache)
        self.assertIs(manager.cache(), cache)
        request = QNetworkRequest(PAGE)
        request.setAttribute(
            ATTRIBUTE.CacheLoadControlAttribute, QVariant(
                QNetworkRequest.CacheLoadControl.AlwaysCache.value))
        reply = manager.get(request)
        self.until(reply.isFinished)
        self.assertEqual(
            reply.error(), QNetworkReply.NetworkError.NoError)
        self.assertEqual(bytes(reply.readAll()), b'needle')
        self.assertEqual(bytes(reply.rawHeader('X-Word')), b'hay')
        self.assertEqual(reply.attribute(STATUS).value(), 200)
        self.assertTrue(reply.attribute(
            ATTRIBUTE.SourceIsFromCacheAttribute).value())
        if isinstance(cache, Kept):
          self.assertEqual(
              [each[0] for each in cache.asked], ['metaData', 'data'])
          self.assertEqual({each[1] for each in cache.asked},
                           {PAGE.toString()})
        cache.clear()
        reply = manager.get(request)
        self.until(reply.isFinished)
        self.assertEqual(
            reply.error(), QNetworkReply.NetworkError.ContentNotFoundError)
        manager.setCache(None)
