"""
The ledger's P65 (his word of 2026-12-13): Python removes the C++ object
of a class C++ cannot copy when its cute object goes, where nothing of Qt
takes such an object over: the class is not built on QObject and has no
function Qt calls itself. The destructor then runs, as it does in C++ at
the end of a block: the folder of a QTemporaryDir is removed, and a
QSignalBlocker lets the signals through again. An object handed to Qt by
its address is Python's no more. See 'ClassGenerator.isLeftToPython'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
from unittest import TestCase, main


class TestLedgerP65LeftToPython(TestCase):
  """What goes with the cute object, and what does not."""

  def test_the_classes_name_their_delete_ritual(self) -> None:
    """Classes left to Python name the ritual that removes one."""
    from cutienator.QtCore import (
        QSignalBlocker, QTemporaryDir, QReadLocker, QWriteLocker,
        QLockFile, QMutex, QXmlStreamWriter)
    from cutienator.QtGui import QPainter, QImageWriter
    for cls in (QSignalBlocker, QTemporaryDir, QReadLocker, QWriteLocker,
                QLockFile, QMutex, QXmlStreamWriter, QPainter,
                QImageWriter):
      self.assertIsInstance(cls.__delete_ritual__, str, cls.__name__)

  def test_classes_qt_takes_over_name_none(self) -> None:
    """A class with a function Qt calls itself, as an item of a scene,
    names none: Qt may hold and remove its objects."""
    from cutienator.QtCore import QRunnable
    from cutienator.QtGui import QUndoCommand
    for cls in (QRunnable, QUndoCommand):
      self.assertIsNone(cls.__delete_ritual__, cls.__name__)

  def test_a_temporary_folder_goes_with_its_object(self) -> None:
    """The folder of a QTemporaryDir is there while the object lives,
    and removed when it goes, as Qt's destructor removes it."""
    from cutienator.QtCore import QTemporaryDir
    folder = QTemporaryDir()
    path = folder.path()
    self.assertTrue(os.path.isdir(path))
    del folder
    gc.collect()
    self.assertFalse(os.path.isdir(path))

  def test_a_signal_blocker_blocks_while_it_lives(self) -> None:
    """A QSignalBlocker blocks from the line that makes it, as in C++,
    and the signals come through again when it goes."""
    from cutienator.QtCore import QObject, QSignalBlocker
    watched = QObject()
    self.assertFalse(watched.signalsBlocked())
    blocker = QSignalBlocker(watched)
    self.assertTrue(watched.signalsBlocked())
    del blocker
    gc.collect()
    self.assertFalse(watched.signalsBlocked())

  def test_a_read_locker_lets_go_of_its_lock(self) -> None:
    """A QReadLocker holds its lock for reading while it lives: no
    writer gets in. When it goes, one does."""
    from cutienator.QtCore import QReadLocker, QReadWriteLock
    lock = QReadWriteLock()
    locker = QReadLocker(lock)
    self.assertFalse(lock.tryLockForWrite())
    del locker
    gc.collect()
    self.assertTrue(lock.tryLockForWrite())
    lock.unlock()

  def test_handed_to_qt_it_is_pythons_no_more(self) -> None:
    """An object handed to Qt by its address is never removed by
    Python: the lock a QReadLocker was handed."""
    from cutienator.QtCore import QReadLocker, QReadWriteLock
    lock = QReadWriteLock()
    self.assertTrue(lock.uglySide.isOwned())
    locker = QReadLocker(lock)
    self.assertTrue(locker.uglySide.isOwned())
    self.assertFalse(lock.uglySide.isOwned())


if __name__ == '__main__':
  main()
