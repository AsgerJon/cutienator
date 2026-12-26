"""
TestLedgerP373LeftOut calls the functions whose last arguments C++ fills in
and Python asked for all the same, and reads values whose class stands inside
another one, or in a namespace, out of a QVariant.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import unittest
import uuid
from importlib import import_module

from cutienator.QtCore import QMetaType, QNativeIpcKey, QObject
from cutienator.QtCore import QSharedMemory, QSystemSemaphore, QTimer
from cutienator.QtCore import QUntypedBindable, QVariant
from cutienator.occult import Rituals

from worktoy.work_test import BaseTest

#  A package, and the way to a class in it.
INNER = (
    ('QtGui', 'QTextLayout.FormatRange'), ('QtGui', 'QTextOption.Tab'),
    ('Qt3DCore', 'QNodeId'), ('QtNetwork', 'QHostAddress'),
    ('Qt3DRender', 'QLevelOfDetailBoundingSphere'),
    ('QtCore', 'QTimeZone.OffsetData'))


class TestLedgerP373LeftOut(BaseTest):
  """The ledger's P372 and P373."""

  def test_native_keys(self) -> None:
    """A name alone is a key of the kind the machine has always had."""
    word = 'cute%s' % uuid.uuid4().hex[:8]
    kind = QNativeIpcKey.legacyDefaultTypeForOs()
    memory = QSharedMemory()
    memory.setNativeKey(word)
    self.assertEqual(memory.nativeIpcKey(), QNativeIpcKey(word, kind))
    lock = QSystemSemaphore(QNativeIpcKey())
    for more in ((), (0,), (0, QSystemSemaphore.AccessMode.Open)):
      with self.subTest(more=len(more)):
        lock.setNativeKey(word, *more)
        self.assertEqual(lock.nativeIpcKey(), QNativeIpcKey(word, kind))

  def test_binding(self) -> None:
    """A property that stands for another one, made with no word of where."""
    one = QTimer()
    name = QObject()
    name.setObjectName('hay')
    bindable = name.bindableObjectName()
    self.assertIsInstance(bindable, QUntypedBindable)
    made = bindable.makeBinding()
    self.assertFalse(made.isNull())
    one.bindableObjectName().setBinding(made)
    self.assertEqual(one.objectName(), 'hay')
    name.setObjectName('needle')
    self.assertEqual(one.objectName(), 'needle')

  def test_grpc(self) -> None:
    """A status is fine, and a format the common one, if nothing is said."""
    if 'QtGrpc' not in Rituals.getInstalledParts():
      self.skipTest('QtGrpc is not installed here')
    from cutienator import QtGrpc
    from cutienator.QtGrpc import QGrpcSerializationFormat, QGrpcStatus
    self.assertEqual(QGrpcStatus().code(), QtGrpc.StatusCode.Ok)
    self.assertTrue(QGrpcStatus().isOk())
    self.assertEqual(
        QGrpcSerializationFormat().suffix(), QGrpcSerializationFormat(
            QtGrpc.SerializationFormat.Default).suffix())

  def test_held_in_a_variant(self) -> None:
    """A value comes back out as an object of its own class."""
    for part, way in INNER:
      if part not in Rituals.getInstalledParts():
        continue
      with self.subTest(way=way):
        found = import_module('cutienator.%s' % part)
        for each in way.split('.'):
          found = getattr(found, each)
        held = QVariant(QMetaType.fromType(found))
        self.assertIs(type(held.value()), found)


if __name__ == '__main__':
  unittest.main()
