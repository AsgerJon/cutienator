"""
TestWithBlocks tests the guards of Qt and the painter as 'with' blocks, as
PySide6 has them, and QMutexLocker (the ledger's P194).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import os
import sys
import threading
from typing import TYPE_CHECKING

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QCoreApplication, QMutex, QMutexLocker
from cutienator.QtCore import QObject, QReadLocker, QReadWriteLock
from cutienator.QtCore import QRecursiveMutex, QSignalBlocker, QWriteLocker
from cutienator.QtGui import QImage, QPainter, QPainterStateGuard, QPen
from cutienator.QtWidgets import QApplication, QStylePainter, QWidget
from cutienator.occult import Ugly
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover
  from typing import Any


class Drawn(QWidget):
  """Paints itself by a QStylePainter in a 'with' block."""

  seen = None

  def paintEvent(self, event: Any) -> None:
    """Paints."""
    with QStylePainter(self) as painter:
      painter.drawLine(0, 0, 9, 9)
      inside = painter.isActive()
    self.seen = (type(painter), inside, painter.isActive())


class TestWithBlocks(BaseTest):
  """What begins on the line of a 'with' and ends with its block."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application."""
    cls.app = QCoreApplication.instance() or QApplication(sys.argv[:1])

  def _endedTwice(self, guard: Any) -> None:
    """A guard whose block ended is of no more use."""
    with self.assertRaises(RuntimeError) as caught:
      with guard:
        self.fail('its block ended before')  # pragma: no cover
    self.assertIn("its 'with' block ended", str(caught.exception))

  def test_the_lockers(self) -> None:
    """Locked inside, let go of after, also by an exception, and where the
    block unlocked by itself."""
    lock = QReadWriteLock()
    with QReadLocker(lock) as reading:
      self.assertIs(reading.readWriteLock(), lock)
      self.assertFalse(lock.tryLockForWrite())
      self.assertTrue(lock.tryLockForRead())
      lock.unlock()
    self._endedTwice(reading)
    with self.assertRaises(KeyError):
      with QWriteLocker(lock) as writing:
        self.assertFalse(lock.tryLockForRead())
        raise KeyError('of the block')
    self._endedTwice(writing)
    with QWriteLocker(lock) as writing:
      writing.unlock()
      self.assertTrue(lock.tryLockForRead())
      lock.unlock()
    self.assertTrue(lock.tryLockForWrite())
    lock.unlock()

  def test_the_signal_blocker(self) -> None:
    """The signals as they were before, after; Qt's object may go inside."""
    heard = []
    source = QObject()
    source.objectNameChanged.connect(heard.append)
    with QSignalBlocker(source) as outer:
      with QSignalBlocker(source):
        source.setObjectName('a')
      self.assertTrue(source.signalsBlocked())
      source.setObjectName('b')
    self.assertFalse(source.signalsBlocked())
    source.setObjectName('c')
    self.assertEqual([str(one) for one in heard], ['c'])
    self._endedTwice(outer)
    gone = QObject()
    with QSignalBlocker(gone):
      gone.deleteLater()
      QCoreApplication.sendPostedEvents(gone)

  def test_the_painter(self) -> None:
    """The painter ends with the block, so the image is free after; one that
    ended inside is left; the state guard gives the pen back."""
    image = QImage(8, 8, QImage.Format.Format_RGB32)
    image.fill(0xffffffff)
    with QPainter(image) as painter:
      width = painter.pen().width()
      with QPainterStateGuard(painter) as guard:
        painter.setPen(QPen(0xff000000))
        painter.setPen(QPen(painter.brush(), 5.0))
        self.assertEqual(painter.pen().width(), 5)
      self.assertEqual(painter.pen().width(), width)
      self._endedTwice(guard)
      painter.fillRect(0, 0, 8, 8, 0xff000000)
    self.assertFalse(painter.isActive())
    self.assertFalse(image.paintingActive())
    self.assertEqual(image.pixel(3, 3), 0xff000000)
    with painter:
      self.assertTrue(painter.begin(image))
    self.assertFalse(image.paintingActive())
    with QPainter(image) as painter:
      painter.end()
    with QPainter() as painter:
      self.assertFalse(painter.isActive())

  def test_the_style_painter(self) -> None:
    """In the 'paintEvent' of a widget."""
    if not isinstance(self.app, QApplication):  # pragma: no cover
      self.skipTest('another application was made before')
    widget = Drawn()
    widget.resize(20, 20)
    widget.grab()
    self.assertEqual(widget.seen, (QStylePainter, True, False))

  def test_the_mutex_locker(self) -> None:
    """Both classes of mutex; another thread waits for the block."""
    for mutex in (QMutex(), QRecursiveMutex()):
      with self.subTest(mutex=type(mutex).__name__):
        order = []
        reached = threading.Event()

        def other() -> None:
          """Waits for the mutex."""
          reached.set()
          with QMutexLocker(mutex):
            order.append('other')

        thread = threading.Thread(target=other)
        with QMutexLocker(mutex) as locker:
          self.assertIs(locker.mutex(), mutex)
          self.assertTrue(locker.isLocked())
          thread.start()
          self.assertTrue(reached.wait(5))
          order.append('first')
        thread.join(5)
        self.assertEqual(order, ['first', 'other'])
        self._endedTwice(locker)
        self.assertTrue(mutex.tryLock())
        mutex.unlock()

  def test_the_mutex_locker_by_name(self) -> None:
    """As in C++: 'unlock', 'relock', 'swap', and the end of the object."""
    mutex, second = QMutex(), QMutex()
    locker, other = QMutexLocker(mutex), QMutexLocker(second)
    locker.unlock()
    self.assertTrue(mutex.tryLock())
    mutex.unlock()
    with self.assertRaises(RuntimeError):
      locker.unlock()
    locker.relock()
    with self.assertRaises(RuntimeError):
      locker.relock()
    other.unlock()
    locker.swap(other)
    self.assertEqual((locker.isLocked(), other.isLocked()), (False, True))
    self.assertIs(other.mutex(), mutex)
    del locker, other
    for one in (mutex, second):
      self.assertTrue(one.tryLock())
      one.unlock()
    with self.assertRaises(KeyError):
      with QMutexLocker(mutex):
        raise KeyError('of the block')
    self.assertTrue(mutex.tryLock())
    mutex.unlock()
    nothing = QMutexLocker(None)
    self.assertEqual((nothing.mutex(), nothing.isLocked()), (None, False))
    for wrong in (nothing.unlock, nothing.relock):
      with self.assertRaises(RuntimeError):
        wrong()
    for copying in (copy.copy, copy.deepcopy):
      with self.assertRaises(TypeError):
        copying(nothing)

  def test_what_python_does_not_own(self) -> None:
    """The core removes at once only what is Python's own."""
    ugly = QObject().uglySide
    self.assertIsInstance(ugly, Ugly)
    with self.assertRaises(RuntimeError):
      ugly.removeNow('it is a QObject')
