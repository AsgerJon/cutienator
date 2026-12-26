"""
TestQMultiObjectRegistryRef asks each function of QMultiObjectRegistryRef
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication, QEvent, QObject
from cutienator.QtQml import QQmlEngine
from cutienator.QtQmlDesignSupport import QMultiObjectRegistryRef

from tests.charon_test import CharonTest


class TestQMultiObjectRegistryRef(CharonTest):
  """The functions of QMultiObjectRegistryRef."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMultiObjectRegistryRef()
    self.other = QMultiObjectRegistryRef()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QMultiObjectRegistryRef::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QMultiObjectRegistryRef.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QMultiObjectRegistryRef.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QMultiObjectRegistryRef.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QMultiObjectRegistryRef.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QMultiObjectRegistryRef::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QMultiObjectRegistryRef answers."""
    #  QMultiObjectRegistryRef::QMultiObjectRegistryRef(QQmlEngine *engine,
    #      QObject *parent)
    engine5 = QQmlEngine()
    parent = QObject()
    made = QMultiObjectRegistryRef(engine5, parent)
    engine6 = QQmlEngine()
    parent2 = QObject()
    made = QMultiObjectRegistryRef(engine6, parent2)
    engine7 = QQmlEngine()
    made = QMultiObjectRegistryRef(engine7)
    #  QMultiObjectRegistryRef::QMultiObjectRegistryRef(QObject *parent)
    parent3 = QObject()
    made = QMultiObjectRegistryRef(parent3)
    parent4 = QObject()
    made = QMultiObjectRegistryRef(parent4)
    made = QMultiObjectRegistryRef()
    #  QMultiObjectRegistryRef::QMultiObjectRegistryRef(QQmlEngine *engine,
    #      const QString &key, QObject *parent)
    engine8 = QQmlEngine()
    parent5 = QObject()
    made = QMultiObjectRegistryRef(engine8, 'Hello World', parent5)
    self.assertAnswer(made.key(), 'Hello World')
    engine9 = QQmlEngine()
    parent6 = QObject()
    made = QMultiObjectRegistryRef(engine9, 'abcdefgh', parent6)
    self.assertAnswer(made.key(), 'abcdefgh')
    engine10 = QQmlEngine()
    made = QMultiObjectRegistryRef(engine10, 'Hello World')
    self.assertAnswer(made.key(), 'Hello World')

  def test_objects_list(self) -> None:
    """What 'objectsList' answers."""
    one, other = self.one, self.other
    #  QList<QObject *> QMultiObjectRegistryRef::objectsList()
    self.assertEqual(len(one.objectsList()), 0)
    self.assertEqual(len(other.objectsList()), 0)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QMultiObjectRegistryRef::event(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), False)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), False)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), False)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), False)

  def test_objects_changed(self) -> None:
    """What 'objectsChanged' answers."""
    one, other = self.one, self.other
    #  void QMultiObjectRegistryRef::objectsChanged()
    self.assertEmits(one.objectsChanged, (), ())
    self.assertEmits(other.objectsChanged, (), ())

  def test_object_added(self) -> None:
    """What 'objectAdded' answers."""
    one, other = self.one, self.other
    #  void QMultiObjectRegistryRef::objectAdded(QObject *obj)
    obj = QObject()
    self.assertEmits(one.objectAdded, (obj,), (obj,))
    obj2 = QObject()
    self.assertEmits(other.objectAdded, (obj2,), (obj2,))

  def test_object_removed(self) -> None:
    """What 'objectRemoved' answers."""
    one, other = self.one, self.other
    #  void QMultiObjectRegistryRef::objectRemoved(QObject *obj)
    obj = QObject()
    self.assertEmits(one.objectRemoved, (obj,), (obj,))
    obj2 = QObject()
    self.assertEmits(other.objectRemoved, (obj2,), (obj2,))

  def test_objects(self) -> None:
    """What 'objects' answers."""
    one, other = self.one, self.other
    #  QQmlListProperty<QObject> QMultiObjectRegistryRef::objects()
    one.objects()
    other.objects()

class TestQMultiObjectRegistryRefOfQt(TestQMultiObjectRegistryRef):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
