"""
TestQObjectCleanupHandler asks each function of QObjectCleanupHandler what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QObjectCleanupHandler

from tests.charon_test import CharonTest


class TestQObjectCleanupHandler(CharonTest):
  """The functions of QObjectCleanupHandler."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QObjectCleanupHandler()
    self.other = QObjectCleanupHandler()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QObjectCleanupHandler::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QObjectCleanupHandler.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QObjectCleanupHandler.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QObjectCleanupHandler.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QObjectCleanupHandler.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QObjectCleanupHandler::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QObjectCleanupHandler::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_made(self) -> None:
    """What a new QObjectCleanupHandler answers."""
    #  QObjectCleanupHandler::QObjectCleanupHandler()
    made = QObjectCleanupHandler()

  def test_add(self) -> None:
    """What 'add' answers."""
    one, other = self.one, self.other
    #  QObject *QObjectCleanupHandler::add(QObject *object)
    object = QObject()
    self.assertIs(type(one.add(object)), QObject)
    self.assertAnswer(one.isEmpty(), False)
    object2 = QObject()
    self.assertIs(type(other.add(object2)), QObject)
    self.assertAnswer(other.isEmpty(), False)

  def test_remove(self) -> None:
    """What 'remove' answers."""
    one, other = self.one, self.other
    #  void QObjectCleanupHandler::remove(QObject *object)
    object = QObject()
    one.remove(object)
    object2 = QObject()
    other.remove(object2)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QObjectCleanupHandler::clear()
    one.clear()
    other.clear()
