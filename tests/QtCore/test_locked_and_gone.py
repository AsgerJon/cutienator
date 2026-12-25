"""
TestLockedAndGone lets go of locks that are locked. By hand, on what Charon
found on 2026-12-25 (the ledger's P314).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import warnings

from worktoy.work_test import BaseTest

from cutienator.QtCore import QMutex, QReadWriteLock, QRecursiveMutex
from cutienator.QtCore import QSemaphore


class TestLockedAndGone(BaseTest):
  """Python lets go of a lock whenever nothing names it any more."""

  def test_read_write_lock(self) -> None:
    """One nobody else waited for, and one that was: Qt's destructor ended
    the program."""
    recursive = QReadWriteLock.RecursionMode.Recursive
    for args, ask, isWarned in (
        ((), 'tryLockForRead', True), ((), 'tryLockForWrite', True),
        ((recursive,), 'tryLockForWrite', False)):
      with self.subTest(ask=ask, isWarned=isWarned):
        made = QReadWriteLock(*args)
        self.assertTrue(getattr(made, ask)(1))
        getattr(made, ask)(1)
        with warnings.catch_warnings(record=True) as caught:
          warnings.simplefilter('always')
          del made
          gc.collect()
        said = [str(each.message) for each in caught]
        self.assertEqual(
            any("call 'unlock' first" in each for each in said), isWarned)

  def test_read_write_lock_unlocked(self) -> None:
    """One that is unlocked goes without a word, also after a wait."""
    made = QReadWriteLock()
    self.assertTrue(made.tryLockForWrite(1))
    self.assertFalse(made.tryLockForWrite(1))
    made.unlock()
    with warnings.catch_warnings(record=True) as caught:
      warnings.simplefilter('always')
      del made
      gc.collect()
    self.assertEqual([*caught], [])

  def test_others(self) -> None:
    """A mutex and a semaphore go as well."""
    for kind, args in ((QMutex, ()), (QRecursiveMutex, ()),
                       (QSemaphore, (2,))):
      with self.subTest(kind=kind.__name__):
        made = kind(*args)
        lock = getattr(made, 'tryLock', None) or made.tryAcquire
        self.assertTrue(lock(1))
        del made, lock
        gc.collect()
