"""
The ledger's P226: memory Qt lends for a while, as a memoryview that is
released before Qt takes the memory away.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import tempfile
import unittest
import weakref

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QCoreApplication, QEvent, QFile  # NOQA
from cutienator.QtCore import QFileDevice, QIODevice, QObject  # NOQA
from cutienator.QtCore import QResource, QSharedMemory, QSize  # NOQA
from cutienator.QtCore import QTemporaryFile  # NOQA


def remove(held: QObject) -> None:
  """Has Qt remove a QObject now."""
  held.deleteLater()
  QCoreApplication.sendPostedEvents(held, QEvent.Type.DeferredDelete.value)


class TestLedgerP226LentMemory(unittest.TestCase):
  """What is lent, and how it ends."""

  @classmethod
  def setUpClass(cls) -> None:
    """Events need an application."""
    cls.app = QCoreApplication.instance() or QCoreApplication(['p226'])

  def _file(self, data: bytes = b'hello world') -> str:
    """Writes a file and gives its path."""
    number, path = tempfile.mkstemp()
    os.write(number, data)
    os.close(number)
    self.addCleanup(lambda: os.path.exists(path) and os.remove(path))
    return path

  def test_closed(self) -> None:
    """A view of a file closed since raises ValueError."""
    file = QFile(self._file())
    self.assertTrue(file.open(QIODevice.OpenModeFlag.ReadOnly))
    view, other = file.map(0, 5), file.map(6, 5)
    self.assertEqual((bytes(view), bytes(other)), (b'hello', b'world'))
    self.assertTrue(view.readonly)
    file.close()
    for one in (view, other):
      with self.assertRaises(ValueError):
        bytes(one)

  def test_a_piece_is_held(self) -> None:
    """The file stays open while a piece of a view reads it."""
    file = QFile(self._file())
    self.assertTrue(file.open(QIODevice.OpenModeFlag.ReadOnly))
    view = file.map(0, 11)
    piece = view[6:]
    with self.assertRaises(BufferError):
      file.close()
    self.assertTrue(file.isOpen())
    self.assertEqual(bytes(piece), b'world')
    del piece
    file.close()
    self.assertFalse(file.isOpen())
    #  In a circle nothing else holds.
    self.assertTrue(file.open(QIODevice.OpenModeFlag.ReadOnly))
    circle = [file.map(0, 11)[2:]]
    circle.append(circle)
    del circle
    file.close()

  def test_unmapped(self) -> None:
    """'unmap' takes the view 'map' gave."""
    path = self._file()
    file = QFile(path)
    self.assertTrue(file.open(QIODevice.OpenModeFlag.ReadWrite))
    view = file.map(0, 5)
    view[:5] = b'HELLO'
    self.assertTrue(file.unmap(view))
    with self.assertRaises(ValueError):
      view[0] = 0
    self.assertFalse(file.unmap(view))
    self.assertFalse(file.unmap(memoryview(b'abc')))
    self.assertNotEqual(file.error(), QFileDevice.FileError.NoError)
    self.assertEqual(bytes(file.map(0, 11)), b'HELLO world')
    file.close()

  def test_closed_by_others(self) -> None:
    """Removed, renamed, let go of, and removed with its parent."""
    for how in ('remove', 'rename', 'moveToTrash'):
      if how == 'moveToTrash':
        #  The trash of the one who runs the test is left alone.
        continue
      path = self._file()
      file = QFile(path)
      self.assertTrue(file.open(QIODevice.OpenModeFlag.ReadOnly))
      view = file.map(0, 5)
      if how == 'remove':
        self.assertTrue(file.remove())
      else:
        self.assertTrue(file.rename(path + '.other'))
        os.rename(path + '.other', path)
      with self.assertRaises(ValueError):
        bytes(view)
    parent = QObject()
    file = QFile(self._file(), parent)
    self.assertTrue(file.open(QIODevice.OpenModeFlag.ReadOnly))
    view = file.map(0, 5)
    remove(parent)
    with self.assertRaises(ValueError):
      bytes(view)
    file = QTemporaryFile()
    self.assertTrue(file.open())
    file.write(b'abc')
    file.flush()
    held, view = weakref.ref(file), file.map(0, 3)
    del file
    gc.collect()
    self.assertEqual(bytes(view), b'abc')
    del view
    gc.collect()
    self.assertIsNone(held())

  def test_shared(self) -> None:
    """Two that share memory, one of them to read alone."""
    key = 'cutie-p226-%d' % os.getpid()
    mine, other = QSharedMemory(key), QSharedMemory(key)
    self.assertIsNone(mine.data())
    self.assertTrue(mine.create(16), mine.errorString())
    self.assertTrue(other.attach(QSharedMemory.AccessMode.ReadOnly))
    self.assertTrue(mine.lock())
    mine.data()[:5] = b'hello'
    self.assertTrue(mine.unlock())
    seen = other.data()
    self.assertEqual((bytes(seen[:5]), seen.readonly), (b'hello', True))
    self.assertGreaterEqual(len(seen), 16)
    self.assertTrue(mine.constData().readonly)
    piece = seen[1:3]
    with self.assertRaises(BufferError):
      other.detach()
    self.assertEqual(bytes(piece), b'el')
    del piece
    seen = other.data()
    self.assertTrue(other.detach())
    with self.assertRaises(ValueError):
      bytes(seen)
    self.assertIsNone(other.data())
    parent = QObject()
    third = QSharedMemory(key, parent)
    self.assertTrue(third.attach())
    view = third.data()
    remove(parent)
    with self.assertRaises(ValueError):
      bytes(view)
    self.assertTrue(mine.detach())

  def test_a_resource(self) -> None:
    """The bytes of one of Qt's own."""
    from cutienator.QtWidgets import QApplication
    self.assertIsNotNone(QApplication)
    self.assertIsNone(QResource(':/none').data())
    found = next(
        (one for one in ('/qt-project.org/qlogging_core.qrc',
                         '/qt-project.org/imports')
         if QResource(':' + one).isValid()), None)
    resource = QResource(':/qt-project.org/styles/commonstyle/images')
    self.assertIsNone(resource.data())
    if found is not None:
      data = QResource(':' + found).data()
      self.assertIsInstance(data, (bytes, type(None)))

  def test_a_video_frame(self) -> None:
    """Between 'map' and the last 'unmap', of a copy too."""
    from cutienator.QtMultimedia import QVideoFrame, QVideoFrameFormat
    mode = QVideoFrame.MapMode
    frame = QVideoFrame(QVideoFrameFormat(
        QSize(8, 4), QVideoFrameFormat.PixelFormat.Format_BGRA8888))
    self.assertIsNone(frame.bits(0))
    self.assertTrue(frame.map(mode.WriteOnly))
    view = frame.bits(0)
    self.assertEqual(len(view), frame.mappedBytes(0))
    view[:4] = b'\x01\x02\x03\x04'
    self.assertIsNone(frame.bits(1))
    frame.unmap()
    with self.assertRaises(ValueError):
      bytes(view)
    self.assertTrue(frame.map(mode.ReadOnly))
    self.assertTrue(frame.map(mode.ReadOnly))
    view = frame.bits(0)
    self.assertTrue(view.readonly)
    self.assertEqual(bytes(view[:4]), b'\x01\x02\x03\x04')
    frame.unmap()
    self.assertEqual(view[0], 1)
    twin = QVideoFrame(frame)
    twin.unmap()
    with self.assertRaises(ValueError):
      bytes(view)
    #  The frame goes, the view goes on.
    self.assertTrue(frame.map(mode.ReadOnly))
    view = frame.bits(0)
    del frame, twin
    gc.collect()
    self.assertEqual(view[3], 4)


if __name__ == '__main__':  # pragma: no cover, no mutate
  unittest.main()
