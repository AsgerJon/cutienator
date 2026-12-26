"""
TestQQmlProperty asks each function of QQmlProperty what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication, QMetaMethod, QMetaProperty
from cutienator.QtCore import QMetaType, QObject, QVariant
from cutienator.QtQml import QQmlContext, QQmlEngine, QQmlProperty

from tests.charon_test import CharonTest


class TestQQmlProperty(CharonTest):
  """The functions of QQmlProperty."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQmlProperty(
        QObject(), 'Hello World', QQmlContext(QQmlEngine()))
    self.other = QQmlProperty()

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  Type QQmlProperty::type() const
    self.assertAnswer(one.type(), QQmlProperty.Type.Invalid)
    self.assertAnswer(other.type(), QQmlProperty.Type.Invalid)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QQmlProperty::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_is_property(self) -> None:
    """What 'isProperty' answers."""
    one, other = self.one, self.other
    #  bool QQmlProperty::isProperty() const
    self.assertAnswer(one.isProperty(), False)
    self.assertAnswer(other.isProperty(), False)

  def test_is_signal_property(self) -> None:
    """What 'isSignalProperty' answers."""
    one, other = self.one, self.other
    #  bool QQmlProperty::isSignalProperty() const
    self.assertAnswer(one.isSignalProperty(), False)
    self.assertAnswer(other.isSignalProperty(), False)

  def test_property_type(self) -> None:
    """What 'propertyType' answers."""
    one, other = self.one, self.other
    #  int QQmlProperty::propertyType() const
    self.assertAnswer(one.propertyType(), 0)
    self.assertAnswer(other.propertyType(), 0)

  def test_property_meta_type(self) -> None:
    """What 'propertyMetaType' answers."""
    one, other = self.one, self.other
    #  QMetaType QQmlProperty::propertyMetaType() const
    self.assertAnswer(one.propertyMetaType(), QMetaType())
    self.assertAnswer(other.propertyMetaType(), QMetaType())

  def test_property_type_category(self) -> None:
    """What 'propertyTypeCategory' answers."""
    one, other = self.one, self.other
    #  PropertyTypeCategory QQmlProperty::propertyTypeCategory() const
    self.assertAnswer(
        one.propertyTypeCategory(),
        QQmlProperty.PropertyTypeCategory.InvalidCategory)
    self.assertAnswer(
        other.propertyTypeCategory(),
        QQmlProperty.PropertyTypeCategory.InvalidCategory)

  def test_property_type_name(self) -> None:
    """What 'propertyTypeName' answers."""
    one, other = self.one, self.other
    #  const char *QQmlProperty::propertyTypeName() const
    one.propertyTypeName()
    other.propertyTypeName()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QQmlProperty::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_read(self) -> None:
    """What 'read' answers."""
    one, other = self.one, self.other
    #  QVariant QQmlProperty::read() const
    self.assertAnswer(one.read(), QVariant())
    self.assertAnswer(other.read(), QVariant())
    #  QVariant QQmlProperty::read(const QObject *a0, const QString &a1)
    a0 = QObject()
    self.assertAnswer(QQmlProperty.read(a0, 'Hello World'), QVariant())
    a02 = QObject()
    self.assertAnswer(QQmlProperty.read(a02, 'abcdefgh'), QVariant())
    #  QVariant QQmlProperty::read(const QObject *a0, const QString &a1,
    #      QQmlContext *a2)
    a03 = QObject()
    a2 = QQmlContext(QQmlEngine())
    self.assertAnswer(QQmlProperty.read(a03, 'Hello World', a2), QVariant())
    a04 = QObject()
    a22 = QQmlContext(QQmlEngine())
    self.assertAnswer(QQmlProperty.read(a04, 'abcdefgh', a22), QVariant())
    #  QVariant QQmlProperty::read(const QObject *a0, const QString &a1,
    #      QQmlEngine *a2)
    a05 = QObject()
    a23 = QQmlEngine()
    self.assertAnswer(QQmlProperty.read(a05, 'Hello World', a23), QVariant())
    a06 = QObject()
    a24 = QQmlEngine()
    self.assertAnswer(QQmlProperty.read(a06, 'abcdefgh', a24), QVariant())

  def test_write(self) -> None:
    """What 'write' answers."""
    one, other = self.one, self.other
    #  bool QQmlProperty::write(const QVariant &a0) const
    self.assertAnswer(one.write(QVariant(5)), False)
    self.assertAnswer(other.write(QVariant('12')), False)
    self.assertAnswer(one.write(QVariant(2.5)), False)
    self.assertAnswer(other.write(QVariant(5)), False)

  def test_reset(self) -> None:
    """What 'reset' answers."""
    one, other = self.one, self.other
    #  bool QQmlProperty::reset() const
    self.assertAnswer(one.reset(), False)
    self.assertAnswer(other.reset(), False)

  def test_has_notify_signal(self) -> None:
    """What 'hasNotifySignal' answers."""
    one, other = self.one, self.other
    #  bool QQmlProperty::hasNotifySignal() const
    self.assertAnswer(one.hasNotifySignal(), False)
    self.assertAnswer(other.hasNotifySignal(), False)

  def test_needs_notify_signal(self) -> None:
    """What 'needsNotifySignal' answers."""
    one, other = self.one, self.other
    #  bool QQmlProperty::needsNotifySignal() const
    self.assertAnswer(one.needsNotifySignal(), False)
    self.assertAnswer(other.needsNotifySignal(), False)

  def test_connect_notify_signal(self) -> None:
    """What 'connectNotifySignal' answers."""
    one, other = self.one, self.other
    #  bool QQmlProperty::connectNotifySignal(QObject *dest, const char
    #      *slot) const
    dest = QObject()
    self.assertAnswer(one.connectNotifySignal(dest, 'Hello World'), False)
    dest2 = QObject()
    self.assertAnswer(other.connectNotifySignal(dest2, 'abcdefgh'), False)
    dest3 = QObject()
    self.assertAnswer(one.connectNotifySignal(dest3, 'x=1; y=2'), False)
    dest4 = QObject()
    self.assertAnswer(other.connectNotifySignal(dest4, 'Hello World'), False)
    #  bool QQmlProperty::connectNotifySignal(QObject *dest, int method)
    #      const
    dest5 = QObject()
    self.assertAnswer(one.connectNotifySignal(dest5, 2), False)
    dest6 = QObject()
    self.assertAnswer(other.connectNotifySignal(dest6, 3), False)
    dest7 = QObject()
    self.assertAnswer(one.connectNotifySignal(dest7, 5), False)
    dest8 = QObject()
    self.assertAnswer(other.connectNotifySignal(dest8, 7), False)

  def test_is_writable(self) -> None:
    """What 'isWritable' answers."""
    one, other = self.one, self.other
    #  bool QQmlProperty::isWritable() const
    self.assertAnswer(one.isWritable(), False)
    self.assertAnswer(other.isWritable(), False)

  def test_is_bindable(self) -> None:
    """What 'isBindable' answers."""
    one, other = self.one, self.other
    #  bool QQmlProperty::isBindable() const
    self.assertAnswer(one.isBindable(), False)
    self.assertAnswer(other.isBindable(), False)

  def test_is_designable(self) -> None:
    """What 'isDesignable' answers."""
    one, other = self.one, self.other
    #  bool QQmlProperty::isDesignable() const
    self.assertAnswer(one.isDesignable(), False)
    self.assertAnswer(other.isDesignable(), False)

  def test_is_resettable(self) -> None:
    """What 'isResettable' answers."""
    one, other = self.one, self.other
    #  bool QQmlProperty::isResettable() const
    self.assertAnswer(one.isResettable(), False)
    self.assertAnswer(other.isResettable(), False)

  def test_object(self) -> None:
    """What 'object' answers."""
    one, other = self.one, self.other
    #  QObject *QQmlProperty::object() const
    self.assertIsNone(one.object())
    self.assertIsNone(other.object())

  def test_index(self) -> None:
    """What 'index' answers."""
    one, other = self.one, self.other
    #  int QQmlProperty::index() const
    self.assertAnswer(one.index(), -1)
    self.assertAnswer(other.index(), -1)

  def test_property(self) -> None:
    """What 'property' answers."""
    one, other = self.one, self.other
    #  QMetaProperty QQmlProperty::property() const
    given = one.property()
    self.assertIs(type(given), QMetaProperty)
    given = other.property()
    self.assertIs(type(given), QMetaProperty)

  def test_method(self) -> None:
    """What 'method' answers."""
    one, other = self.one, self.other
    #  QMetaMethod QQmlProperty::method() const
    given = one.method()
    self.assertIs(type(given), QMetaMethod)
    given = other.method()
    self.assertIs(type(given), QMetaMethod)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QQmlProperty::operator==(const QQmlProperty &a0) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QQmlProperty(
            QObject(), 'Hello World', QQmlContext(QQmlEngine())),
        False)

  def test_made(self) -> None:
    """What a new QQmlProperty answers."""
    one, other = self.one, self.other
    #  QQmlProperty::QQmlProperty()
    made = QQmlProperty()
    #  QQmlProperty::QQmlProperty(QObject *a0)
    a013 = QObject()
    made = QQmlProperty(a013)
    a014 = QObject()
    made = QQmlProperty(a014)
    #  QQmlProperty::QQmlProperty(QObject *a0, QQmlContext *a1)
    a015 = QObject()
    a15 = QQmlContext(QQmlEngine())
    made = QQmlProperty(a015, a15)
    a016 = QObject()
    a16 = QQmlContext(QQmlEngine())
    made = QQmlProperty(a016, a16)
    #  QQmlProperty::QQmlProperty(QObject *a0, QQmlEngine *a1)
    a017 = QObject()
    a17 = QQmlEngine()
    made = QQmlProperty(a017, a17)
    a018 = QObject()
    a18 = QQmlEngine()
    made = QQmlProperty(a018, a18)
    #  QQmlProperty::QQmlProperty(QObject *a0, const QString &a1)
    a019 = QObject()
    made = QQmlProperty(a019, 'Hello World')
    a020 = QObject()
    made = QQmlProperty(a020, 'abcdefgh')
    #  QQmlProperty::QQmlProperty(QObject *a0, const QString &a1, QQmlContext
    #      *a2)
    a021 = QObject()
    a25 = QQmlContext(QQmlEngine())
    made = QQmlProperty(a021, 'Hello World', a25)
    a022 = QObject()
    a26 = QQmlContext(QQmlEngine())
    made = QQmlProperty(a022, 'abcdefgh', a26)
    #  QQmlProperty::QQmlProperty(QObject *a0, const QString &a1, QQmlEngine
    #      *a2)
    a023 = QObject()
    a27 = QQmlEngine()
    made = QQmlProperty(a023, 'Hello World', a27)
    a024 = QObject()
    a28 = QQmlEngine()
    made = QQmlProperty(a024, 'abcdefgh', a28)
    #  QQmlProperty::QQmlProperty(const QQmlProperty &a0)
    made = QQmlProperty(other)
    made = QQmlProperty(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QQmlProperty::swap(QQmlProperty &other)
    one.swap(other)
    other.swap(one)
