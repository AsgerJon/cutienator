"""
TestQObjectRegistryRef asks each function of QObjectRegistryRef what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication, QEvent, QObject
from cutienator.QtQml import QQmlEngine
from cutienator.QtQmlDesignSupport import QObjectRegistryRef

from tests.charon_test import CharonTest


class TestQObjectRegistryRef(CharonTest):
  """The functions of QObjectRegistryRef."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QObjectRegistryRef()
    self.other = QObjectRegistryRef()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QObjectRegistryRef::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QObjectRegistryRef.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QObjectRegistryRef.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QObjectRegistryRef.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QObjectRegistryRef.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QObjectRegistryRef::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_object(self) -> None:
    """What 'object' answers."""
    one, other = self.one, self.other
    #  QObject *QObjectRegistryRef::object() const
    self.assertIsNone(one.object())
    self.assertIsNone(other.object())

  def test_made(self) -> None:
    """What a new QObjectRegistryRef answers."""
    #  QObjectRegistryRef::QObjectRegistryRef(QQmlEngine *engine, QObject
    #      *parent)
    engine5 = QQmlEngine()
    parent = QObject()
    made = QObjectRegistryRef(engine5, parent)
    engine6 = QQmlEngine()
    parent2 = QObject()
    made = QObjectRegistryRef(engine6, parent2)
    engine7 = QQmlEngine()
    made = QObjectRegistryRef(engine7)
    #  QObjectRegistryRef::QObjectRegistryRef(QObject *parent)
    parent3 = QObject()
    made = QObjectRegistryRef(parent3)
    parent4 = QObject()
    made = QObjectRegistryRef(parent4)
    made = QObjectRegistryRef()
    #  QObjectRegistryRef::QObjectRegistryRef(QQmlEngine *engine, const
    #      QString &key, QObject *parent)
    engine8 = QQmlEngine()
    parent5 = QObject()
    made = QObjectRegistryRef(engine8, 'Hello World', parent5)
    self.assertAnswer(made.key(), 'Hello World')
    engine9 = QQmlEngine()
    parent6 = QObject()
    made = QObjectRegistryRef(engine9, 'abcdefgh', parent6)
    self.assertAnswer(made.key(), 'abcdefgh')
    engine10 = QQmlEngine()
    made = QObjectRegistryRef(engine10, 'Hello World')
    self.assertAnswer(made.key(), 'Hello World')

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QObjectRegistryRef::event(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), False)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), False)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), False)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), False)

  def test_object_changed(self) -> None:
    """What 'objectChanged' answers."""
    one, other = self.one, self.other
    #  void QObjectRegistryRef::objectChanged(QObject *object)
    object = QObject()
    self.assertEmits(one.objectChanged, (object,), (object,))
    object2 = QObject()
    self.assertEmits(other.objectChanged, (object2,), (object2,))

class TestQObjectRegistryRefOfQt(TestQObjectRegistryRef):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
