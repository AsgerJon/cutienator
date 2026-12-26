"""
TestQAbstractObjectRegistryRef asks each function of
QAbstractObjectRegistryRef what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication, QEvent
from cutienator.QtQmlDesignSupport import QAbstractObjectRegistryRef
from cutienator.QtQmlDesignSupport import QMultiObjectRegistryRef

from tests.charon_test import CharonTest


class TestQAbstractObjectRegistryRef(CharonTest):
  """The functions of QAbstractObjectRegistryRef."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMultiObjectRegistryRef()
    self.other = QMultiObjectRegistryRef()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstractObjectRegistryRef::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QAbstractObjectRegistryRef.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QAbstractObjectRegistryRef.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QAbstractObjectRegistryRef.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractObjectRegistryRef.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAbstractObjectRegistryRef::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_key(self) -> None:
    """What 'key' answers."""
    one, other = self.one, self.other
    #  QString QAbstractObjectRegistryRef::key() const
    self.assertAnswer(one.key(), '')
    self.assertAnswer(other.key(), '')

  def test_set_key(self) -> None:
    """What 'setKey' answers."""
    one, other = self.one, self.other
    #  void QAbstractObjectRegistryRef::setKey(const QString &key)
    one.setKey('Hello World')
    self.assertAnswer(one.key(), 'Hello World')
    other.setKey('abcdefgh')
    self.assertAnswer(other.key(), 'abcdefgh')

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QAbstractObjectRegistryRef::event(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), False)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), False)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), False)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), False)

  def test_key_changed(self) -> None:
    """What 'keyChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractObjectRegistryRef::keyChanged(const QString &key)
    self.assertEmits(one.keyChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.keyChanged, ('abcdefgh',), ('abcdefgh',))

  def test_data_changed(self) -> None:
    """What 'dataChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractObjectRegistryRef::dataChanged()
    self.assertEmits(one.dataChanged, (), ())
    self.assertEmits(other.dataChanged, (), ())

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QQmlListProperty<QObject> QAbstractObjectRegistryRef::data()
    one.data()
    other.data()

class TestQAbstractObjectRegistryRefOfQt(TestQAbstractObjectRegistryRef):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
