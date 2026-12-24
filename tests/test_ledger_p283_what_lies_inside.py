"""
TestWhatLiesInside tests what Qt hands out by an address inside of an object
that Python removes: it is a copy, or holds that object.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import sys
import unittest

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from worktoy.work_test import BaseTest  # NOQA

from cutienator.occult import Rituals  # NOQA
from cutienator.QtCore import QByteArray, QCoreApplication, QEvent  # NOQA
from cutienator.QtCore import QModelRoleData, QModelRoleDataSpan  # NOQA
from cutienator.QtCore import QSize, Qt  # NOQA
from cutienator.QtGui import QBackingStore, QImage, QRegion, QWindow  # NOQA
from cutienator.QtWidgets import QApplication  # NOQA


class TestWhatLiesInside(BaseTest):
  """The ledger's P283."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def _needs(self, part: str) -> None:
    """Skips where a part of Qt is not here."""
    if part not in Rituals.getInstalledParts():
      self.skipTest('%s is not here' % part)

  @staticmethod
  def _churn() -> list:
    """Uses memory that was let go of."""
    gc.collect()
    return [(QByteArray(bytes([165]) * size), QRegion(7, 7, 7, 7))
            for size in range(16, 400)]

  def test_the_rectangles_of_a_region(self) -> None:
    """The first is a copy, and behind the last there is nothing."""
    region = QRegion(1, 2, 3, 4) + QRegion(20, 20, 5, 6)
    first, again = region.begin(), region.cbegin()
    self.assertIsNone(region.end())
    self.assertIsNone(region.cend())
    del region
    held = self._churn()
    self.assertEqual((first.x(), first.width()), (1, 3))
    self.assertEqual((again.y(), again.height()), (2, 4))
    self.assertIsNone(QRegion().begin())
    self.assertIsNone(QRegion().cbegin())
    del held

  def test_meta_data(self) -> None:
    """What is read by a key is a copy, and is written by one."""
    self._needs('QtMultimedia')
    from cutienator.QtMultimedia import QMediaMetaData
    data, Key = QMediaMetaData(), QMediaMetaData.Key
    data[Key.Title] = 'a title'
    title, author = data[Key.Title], data[Key.Author]
    self.assertEqual(data.stringValue(Key.Title), 'a title')
    self.assertFalse(author.isValid())
    self.assertEqual(len(data.keys()), 1)
    for key in (Key.Comment, Key.Genre, Key.Publisher, Key.Copyright):
      data[key] = 'more'
    del data
    held = self._churn()
    self.assertEqual(title.toString(), 'a title')
    del held

  def test_the_result_of_a_query(self) -> None:
    """It holds its query, and ends where that gets another."""
    self._needs('QtSql')
    from cutienator.QtSql import QSqlDatabase, QSqlQuery
    base = QSqlDatabase.addDatabase('QSQLITE', 'p283')
    if not base.isValid():
      self.skipTest('SQLite is not here')
    base.setDatabaseName(':memory:')
    self.assertTrue(base.open())
    query = QSqlQuery(base)
    self.assertTrue(query.exec('select 5'))
    given = query.result()
    self.assertIs(query.result(), given)
    del query
    held = self._churn()
    given.handle()
    del given, held
    query, other = QSqlQuery(base), QSqlQuery(base)
    for change in (query.clear, lambda: query.swap(other)):
      query.exec('select 6')
      given = query.result()
      change()
      with self.assertRaises(RuntimeError):
        given.handle()
      self.assertIsNot(query.result(), given)
      query.result().handle()
    del query, other, given
    gc.collect()
    base.close()

  def test_the_buffer_of_a_frame(self) -> None:
    """It holds what the frame has."""
    self._needs('QtMultimedia')
    from cutienator.QtMultimedia import QVideoFrame
    frame = QVideoFrame(QImage(8, 6, QImage.Format.Format_ARGB32))
    given = frame.videoBuffer()
    if given is None:
      self.skipTest('such a frame tells of no buffer')
    width = given.format().frameWidth()
    del frame
    held = self._churn()
    self.assertEqual(given.format().frameWidth(), width)
    del held

  def test_the_device_of_a_store(self) -> None:
    """It holds the store it lies in."""
    window = QWindow()
    window.resize(20, 20)
    window.create()
    store = QBackingStore(window)
    store.resize(QSize(20, 20))
    store.beginPaint(QRegion(0, 0, 20, 20))
    device = store.paintDevice()
    store.endPaint()
    width = device.width()
    del store
    held = self._churn()
    self.assertEqual(device.width(), width)
    del held

  def test_an_extension_inside_of_itself(self) -> None:
    """Refused, and so is one that has the other already."""
    self._needs('QtWaylandCompositor')
    from cutienator.QtWaylandCompositor import QWaylandCompositorExtension

    class Extension(QWaylandCompositorExtension):
      """One of the program."""

      def extensionInterface(self) -> None:
        """Asked by Qt."""

    one, two, three = Extension(), Extension(), Extension()
    with self.assertRaises(ValueError):
      one.addExtension(one)
    one.addExtension(two)
    two.addExtension(three)
    for inner in (two, three):
      with self.assertRaises(ValueError):
        inner.addExtension(one)
    for each in (one, two, three):
      each.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  def test_the_data_of_a_role(self) -> None:
    """It holds the role it is of; and a span has nothing behind it."""
    role = QModelRoleData(Qt.ItemDataRole.DisplayRole)
    role.setData('a text')
    data = role.data()
    self.assertIsNone(QModelRoleDataSpan(role).end())
    del role
    held = self._churn()
    self.assertEqual(data.toString(), 'a text')
    del held


if __name__ == '__main__':
  unittest.main()
