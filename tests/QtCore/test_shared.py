"""
TestShared has two objects, and then two programs, work on the same memory.
By hand: Charon leaves what programs share to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import time

from cutienator.QtCore import QNativeIpcKey, QSharedMemory
from cutienator.QtCore import QSystemSemaphore

from tests.cute.own_program import runProgram
from tests.in_folder import InFolder

READ = QSharedMemory.AccessMode.ReadOnly
ERROR = QSharedMemory.SharedMemoryError

PROGRAM = """
import sys
from cutienator.QtCore import QNativeIpcKey, QSharedMemory
one = QSharedMemory(QNativeIpcKey.fromString(sys.argv[1]))
if not one.attach():
  sys.exit(one.errorString())
held = one.data()
print(bytes(held[:3]).decode())
held[0:3] = b'xyz'
one.detach()
"""


class TestShared(InFolder):
  """QSharedMemory and QSystemSemaphore."""

  def setUp(self) -> None:
    """A name nobody else has."""
    super().setUp()
    self.word = 'charon_%d_%d' % (os.getpid(), time.monotonic_ns() % 10**6)

  def test_between_two(self) -> None:
    """One writes, the other reads, here and in another program."""
    key = QSharedMemory.platformSafeKey(self.word)
    one, two = QSharedMemory(key), QSharedMemory(key)
    self.assertEqual(one.nativeIpcKey(), key)
    self.assertEqual(one.nativeKey(), key.nativeKey())
    self.assertFalse(one.isAttached())
    self.assertFalse(two.attach())
    self.assertEqual(two.error(), ERROR.NotFound)
    self.assertNotEqual(two.errorString(), '')
    self.assertTrue(one.create(100), one.errorString())
    self.addCleanup(one.detach)
    self.assertTrue(one.isAttached())
    self.assertGreaterEqual(one.size(), 100)
    self.assertFalse(two.create(100))
    self.assertEqual(two.error(), ERROR.AlreadyExists)
    self.assertTrue(two.attach(READ))
    self.assertTrue(one.lock())
    one.data()[0:3] = b'abc'
    self.assertTrue(one.unlock())
    self.assertEqual(bytes(two.constData()[:3]), b'abc')
    self.assertEqual(runProgram(PROGRAM, key.toString()).strip(), 'abc')
    self.assertEqual(bytes(two.constData()[:3]), b'xyz')
    self.assertTrue(two.detach())
    self.assertFalse(two.isAttached())
    self.assertFalse(two.detach())

  def test_keys(self) -> None:
    """An old word, and the key a machine makes of it."""
    one = QSharedMemory()
    self.assertEqual(one.key(), '')
    self.assertTrue(one.nativeIpcKey().isEmpty())
    one.setKey(self.word)
    self.assertEqual(one.key(), self.word)
    self.assertEqual(one.nativeIpcKey(),
                     QSharedMemory.legacyNativeKey(self.word))
    key = QSharedMemory.platformSafeKey(self.word)
    one.setNativeKey(key)
    self.assertEqual(one.nativeIpcKey(), key)
    self.assertEqual(one.key(), '')
    one.setNativeKey(key.nativeKey(), key.type())
    self.assertEqual(one.nativeIpcKey(), key)
    self.assertTrue(QSharedMemory.isKeyTypeSupported(key.type()))
    self.assertTrue(QSharedMemory.isKeyTypeSupported(
        QNativeIpcKey.DefaultTypeForOs))

  def test_semaphore(self) -> None:
    """What one takes the other has to wait for."""
    key = QSystemSemaphore.platformSafeKey(self.word)
    mode = QSystemSemaphore.AccessMode
    one = QSystemSemaphore(key, 2, mode.Create)
    none = QSystemSemaphore.SystemSemaphoreError.NoError
    self.assertEqual(one.error(), none, one.errorString())
    self.assertEqual(one.nativeIpcKey(), key)
    two = QSystemSemaphore(key, 0, mode.Open)
    self.assertTrue(one.acquire())
    self.assertTrue(two.acquire())
    self.assertTrue(two.release(2))
    self.assertTrue(one.acquire())
    self.assertTrue(one.release())
    self.assertEqual(one.error(), none)
    self.assertTrue(QSystemSemaphore.isKeyTypeSupported(key.type()))
    self.assertEqual(one.key(), '')
