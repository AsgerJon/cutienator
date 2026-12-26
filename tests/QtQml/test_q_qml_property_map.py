"""
TestQQmlPropertyMap asks each function of QQmlPropertyMap what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication, QHash, QObject, QStringList
from cutienator.QtCore import QVariant
from cutienator.QtQml import QQmlPropertyMap

from tests.charon_test import CharonTest


class TestQQmlPropertyMap(CharonTest):
  """The functions of QQmlPropertyMap."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQmlPropertyMap()
    self.other = QQmlPropertyMap()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QQmlPropertyMap::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QQmlPropertyMap.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QQmlPropertyMap.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QQmlPropertyMap.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QQmlPropertyMap.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_create(self) -> None:
    """What 'create' answers."""
    #  QQmlPropertyMap *QQmlPropertyMap::create(QObject *parent)
    parent = QObject()
    self.assertIs(type(QQmlPropertyMap.create(parent)), QQmlPropertyMap)
    parent2 = QObject()
    self.assertIs(type(QQmlPropertyMap.create(parent2)), QQmlPropertyMap)
    self.assertIs(type(QQmlPropertyMap.create()), QQmlPropertyMap)

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QQmlPropertyMap::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QVariant QQmlPropertyMap::value(const QString &key) const
    self.assertAnswer(one.value('Hello World'), QVariant())
    self.assertAnswer(other.value('abcdefgh'), QVariant())

  def test_keys(self) -> None:
    """What 'keys' answers."""
    one, other = self.one, self.other
    #  QStringList QQmlPropertyMap::keys() const
    self.assertAnswer(one.keys(), QStringList([]))
    self.assertAnswer(other.keys(), QStringList([]))

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QQmlPropertyMap::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  int QQmlPropertyMap::size() const
    self.assertAnswer(one.size(), 0)
    self.assertAnswer(other.size(), 0)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QQmlPropertyMap::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QQmlPropertyMap::contains(const QString &key) const
    self.assertAnswer(one.contains('Hello World'), False)
    self.assertAnswer(other.contains('abcdefgh'), False)
    self.assertAnswer(one.contains('x=1; y=2'), False)
    self.assertAnswer(other.contains('Hello World'), False)

  def test_getitem(self) -> None:
    """What 'operator[]' answers."""
    one, other = self.one, self.other
    #  QVariant &QQmlPropertyMap::operator[](const QString &key)
    self.assertAnswer(one['Hello World'], QVariant())
    self.assertAnswer(one.keys(), QStringList(['Hello World']))
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.size(), 1)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(other['abcdefgh'], QVariant())
    self.assertAnswer(other.keys(), QStringList(['abcdefgh']))
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.size(), 1)
    self.assertAnswer(other.isEmpty(), False)

  def test_made(self) -> None:
    """What a new QQmlPropertyMap answers."""
    #  QQmlPropertyMap::QQmlPropertyMap(QObject *parent)
    parent = QObject()
    made = QQmlPropertyMap(parent)
    parent2 = QObject()
    made = QQmlPropertyMap(parent2)
    made = QQmlPropertyMap()

  def test_insert(self) -> None:
    """What 'insert' answers."""
    one, other = self.one, self.other
    #  void QQmlPropertyMap::insert(const QString &key, const QVariant
    #      &value)
    one.insert('Hello World', QVariant(5))
    self.assertAnswer(one.keys(), QStringList(['Hello World']))
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.size(), 1)
    self.assertAnswer(one.isEmpty(), False)
    other.insert('abcdefgh', QVariant('12'))
    self.assertAnswer(other.keys(), QStringList(['abcdefgh']))
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.size(), 1)
    self.assertAnswer(other.isEmpty(), False)
    #  void QQmlPropertyMap::insert(const QVariantHash &values)
    one.insert(
        QHash[str, QVariant](
            {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}))
    self.assertAnswer(one.keys(), QStringList(['Hello World', 'abcdefgh']))
    self.assertAnswer(one.count(), 2)
    self.assertAnswer(one.size(), 2)
    other.insert(
        QHash[str, QVariant](
            {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)}))
    self.assertAnswer(other.keys(), QStringList(['abcdefgh', 'Hello World']))
    self.assertAnswer(other.count(), 2)
    self.assertAnswer(other.size(), 2)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QQmlPropertyMap::clear(const QString &key)
    one.clear('Hello World')
    self.assertAnswer(one.keys(), QStringList(['Hello World']))
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.size(), 1)
    self.assertAnswer(one.isEmpty(), False)
    other.clear('abcdefgh')
    self.assertAnswer(other.keys(), QStringList(['abcdefgh']))
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.size(), 1)
    self.assertAnswer(other.isEmpty(), False)

  def test_freeze(self) -> None:
    """What 'freeze' answers."""
    one, other = self.one, self.other
    #  void QQmlPropertyMap::freeze()
    one.freeze()
    self.assertAnswer(one.isQmlExposed(), True)
    other.freeze()
    self.assertAnswer(other.isQmlExposed(), True)

  def test_value_changed(self) -> None:
    """What 'valueChanged' answers."""
    one, other = self.one, self.other
    #  void QQmlPropertyMap::valueChanged(const QString &key, const QVariant
    #      &value)
    self.assertEmits(
        one.valueChanged,
        ('Hello World', QVariant(5)),
        ('Hello World', QVariant(5)))
    self.assertEmits(
        other.valueChanged,
        ('abcdefgh', QVariant('12')),
        ('abcdefgh', QVariant('12')))

  def test_update_value(self) -> None:
    """What 'updateValue' answers."""
    one, other = self.one, self.other
    #  QVariant QQmlPropertyMap::updateValue(const QString &key, const
    #      QVariant &input)
    self.assertAnswer(
        one.updateValue('Hello World', QVariant(5)), QVariant(5))
    self.assertAnswer(
        other.updateValue('abcdefgh', QVariant('12')), QVariant('12'))

class TestQQmlPropertyMapOfQt(TestQQmlPropertyMap):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
