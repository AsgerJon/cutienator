"""
TestQPlatformTextureList asks each function of QPlatformTextureList what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication, QPlatformTextureList

from tests.charon_test import CharonTest


class TestQPlatformTextureList(CharonTest):
  """The functions of QPlatformTextureList."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlatformTextureList()
    self.other = QPlatformTextureList()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  static QString QPlatformTextureList::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QPlatformTextureList.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPlatformTextureList.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPlatformTextureList.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPlatformTextureList.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPlatformTextureList::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QPlatformTextureList::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QPlatformTextureList::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_is_locked(self) -> None:
    """What 'isLocked' answers."""
    one, other = self.one, self.other
    #  bool QPlatformTextureList::isLocked() const
    self.assertAnswer(one.isLocked(), False)
    self.assertAnswer(other.isLocked(), False)

  def test_made(self) -> None:
    """What a new QPlatformTextureList answers."""
    #  QPlatformTextureList::QPlatformTextureList(QObject *parent)
    parent = QObject()
    made = QPlatformTextureList(parent)
    parent2 = QObject()
    made = QPlatformTextureList(parent2)
    made = QPlatformTextureList()

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QPlatformTextureList::clear()
    one.clear()
    other.clear()

  def test_lock(self) -> None:
    """What 'lock' answers."""
    one, other = self.one, self.other
    #  void QPlatformTextureList::lock(bool on)
    one.lock(True)
    self.assertAnswer(one.isLocked(), True)
    other.lock(False)

  def test_locked(self) -> None:
    """What 'locked' answers."""
    one, other = self.one, self.other
    #  void QPlatformTextureList::locked(bool)
    self.assertEmits(one.locked, (True,), (True,))
    self.assertEmits(other.locked, (False,), (False,))
