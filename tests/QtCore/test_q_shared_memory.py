"""
TestQSharedMemory asks each function of QSharedMemory what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QNativeIpcKey, QObject, QSharedMemory

from tests.charon_test import CharonTest


class TestQSharedMemory(CharonTest):
  """The functions of QSharedMemory."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSharedMemory()
    self.other = QSharedMemory()

  def test_key(self) -> None:
    """What 'key' answers."""
    one, other = self.one, self.other
    #  QString QSharedMemory::key() const
    self.assertAnswer(one.key(), '')
    self.assertAnswer(other.key(), '')

  def test_native_key(self) -> None:
    """What 'nativeKey' answers."""
    one, other = self.one, self.other
    #  QString QSharedMemory::nativeKey() const
    self.assertAnswer(one.nativeKey(), '')
    self.assertAnswer(other.nativeKey(), '')

  def test_set_key(self) -> None:
    """What 'setKey' answers."""
    one, other = self.one, self.other
    #  void QSharedMemory::setKey(const QString &key)
    one.setKey('Hello World')
    self.assertAnswer(one.key(), 'Hello World')
    other.setKey('abcdefgh')
    self.assertAnswer(other.key(), 'abcdefgh')

  def test_set_native_key(self) -> None:
    """What 'setNativeKey' answers."""
    one, other = self.one, self.other
    #  void QSharedMemory::setNativeKey(const QNativeIpcKey &key)
    one.setNativeKey(
        QNativeIpcKey('Hello World', QNativeIpcKey.Type.SystemV))
    self.assertAnswer(one.nativeKey(), 'Hello World')
    other.setNativeKey(QNativeIpcKey())
    #  void QSharedMemory::setNativeKey(const QString &key,
    #      QNativeIpcKey::Type type)
    one.setNativeKey('Hello World', QNativeIpcKey.Type.SystemV)
    other.setNativeKey('abcdefgh', QNativeIpcKey.Type.Windows)
    one.setNativeKey('Hello World')

  def test_made(self) -> None:
    """What a new QSharedMemory answers."""
    #  QSharedMemory::QSharedMemory(QObject *parent)
    parent = QObject()
    made = QSharedMemory(parent)
    parent2 = QObject()
    made = QSharedMemory(parent2)
    made = QSharedMemory()
    #  QSharedMemory::QSharedMemory(const QNativeIpcKey &key, QObject
    #      *parent)
    parent3 = QObject()
    made = QSharedMemory(
        QNativeIpcKey('Hello World', QNativeIpcKey.Type.SystemV), parent3)
    self.assertAnswer(made.nativeKey(), 'Hello World')
    parent4 = QObject()
    made = QSharedMemory(QNativeIpcKey(), parent4)
    made = QSharedMemory(
        QNativeIpcKey('Hello World', QNativeIpcKey.Type.SystemV))
    self.assertAnswer(made.nativeKey(), 'Hello World')
    #  QSharedMemory::QSharedMemory(const QString &key, QObject *parent)
    parent5 = QObject()
    made = QSharedMemory('Hello World', parent5)
    self.assertAnswer(made.key(), 'Hello World')
    parent6 = QObject()
    made = QSharedMemory('abcdefgh', parent6)
    self.assertAnswer(made.key(), 'abcdefgh')
    made = QSharedMemory('Hello World')
    self.assertAnswer(made.key(), 'Hello World')
