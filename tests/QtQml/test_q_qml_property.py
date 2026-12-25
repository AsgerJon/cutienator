"""
TestQQmlProperty asks each function of QQmlProperty what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMetaMethod, QMetaProperty, QMetaType, QObject
from cutienator.QtCore import QVariant
from cutienator.QtQml import QQmlProperty

from tests.charon_test import CharonTest


class TestQQmlProperty(CharonTest):
  """The functions of QQmlProperty."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQmlProperty()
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

  def test_made(self) -> None:
    """What a new QQmlProperty answers."""
    one, other = self.one, self.other
    #  QQmlProperty::QQmlProperty()
    made = QQmlProperty()
    #  QQmlProperty::QQmlProperty(QObject *a0)
    a09 = QObject()
    made = QQmlProperty(a09)
    a010 = QObject()
    made = QQmlProperty(a010)
    #  QQmlProperty::QQmlProperty(QObject *a0, const QString &a1)
    a013 = QObject()
    made = QQmlProperty(a013, 'Hello World')
    a014 = QObject()
    made = QQmlProperty(a014, 'abcdefgh')
    #  QQmlProperty::QQmlProperty(const QQmlProperty &a0)
    made = QQmlProperty(other)
    made = QQmlProperty(one)
