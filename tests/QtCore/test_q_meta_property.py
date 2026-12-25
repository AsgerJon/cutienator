"""
TestQMetaProperty asks each function of QMetaProperty what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMetaEnum, QMetaMethod, QMetaProperty
from cutienator.QtCore import QMetaType, QObject, QVariant

from tests.charon_test import CharonTest


class TestQMetaProperty(CharonTest):
  """The functions of QMetaProperty."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMetaProperty()
    self.other = QMetaProperty()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  const char *QMetaProperty::name() const
    one.name()
    other.name()

  def test_type_name(self) -> None:
    """What 'typeName' answers."""
    one, other = self.one, self.other
    #  const char *QMetaProperty::typeName() const
    one.typeName()
    other.typeName()

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QVariant::Type QMetaProperty::type() const
    self.assertAnswer(one.type(), QVariant.Type.Invalid)
    self.assertAnswer(other.type(), QVariant.Type.Invalid)

  def test_user_type(self) -> None:
    """What 'userType' answers."""
    one, other = self.one, self.other
    #  int QMetaProperty::userType() const
    self.assertAnswer(one.userType(), 0)
    self.assertAnswer(other.userType(), 0)

  def test_type_id(self) -> None:
    """What 'typeId' answers."""
    one, other = self.one, self.other
    #  int QMetaProperty::typeId() const
    self.assertAnswer(one.typeId(), 0)
    self.assertAnswer(other.typeId(), 0)

  def test_meta_type(self) -> None:
    """What 'metaType' answers."""
    one, other = self.one, self.other
    #  QMetaType QMetaProperty::metaType() const
    self.assertAnswer(one.metaType(), QMetaType())
    self.assertAnswer(other.metaType(), QMetaType())

  def test_property_index(self) -> None:
    """What 'propertyIndex' answers."""
    one, other = self.one, self.other
    #  int QMetaProperty::propertyIndex() const
    self.assertAnswer(one.propertyIndex(), -1)
    self.assertAnswer(other.propertyIndex(), -1)

  def test_relative_property_index(self) -> None:
    """What 'relativePropertyIndex' answers."""
    one, other = self.one, self.other
    #  int QMetaProperty::relativePropertyIndex() const
    self.assertAnswer(one.relativePropertyIndex(), -1)
    self.assertAnswer(other.relativePropertyIndex(), -1)

  def test_is_readable(self) -> None:
    """What 'isReadable' answers."""
    one, other = self.one, self.other
    #  bool QMetaProperty::isReadable() const
    self.assertAnswer(one.isReadable(), False)
    self.assertAnswer(other.isReadable(), False)

  def test_is_writable(self) -> None:
    """What 'isWritable' answers."""
    one, other = self.one, self.other
    #  bool QMetaProperty::isWritable() const
    self.assertAnswer(one.isWritable(), False)
    self.assertAnswer(other.isWritable(), False)

  def test_is_resettable(self) -> None:
    """What 'isResettable' answers."""
    one, other = self.one, self.other
    #  bool QMetaProperty::isResettable() const
    self.assertAnswer(one.isResettable(), False)
    self.assertAnswer(other.isResettable(), False)

  def test_is_designable(self) -> None:
    """What 'isDesignable' answers."""
    one, other = self.one, self.other
    #  bool QMetaProperty::isDesignable() const
    self.assertAnswer(one.isDesignable(), False)
    self.assertAnswer(other.isDesignable(), False)

  def test_is_scriptable(self) -> None:
    """What 'isScriptable' answers."""
    one, other = self.one, self.other
    #  bool QMetaProperty::isScriptable() const
    self.assertAnswer(one.isScriptable(), False)
    self.assertAnswer(other.isScriptable(), False)

  def test_is_stored(self) -> None:
    """What 'isStored' answers."""
    one, other = self.one, self.other
    #  bool QMetaProperty::isStored() const
    self.assertAnswer(one.isStored(), False)
    self.assertAnswer(other.isStored(), False)

  def test_is_user(self) -> None:
    """What 'isUser' answers."""
    one, other = self.one, self.other
    #  bool QMetaProperty::isUser() const
    self.assertAnswer(one.isUser(), False)
    self.assertAnswer(other.isUser(), False)

  def test_is_constant(self) -> None:
    """What 'isConstant' answers."""
    one, other = self.one, self.other
    #  bool QMetaProperty::isConstant() const
    self.assertAnswer(one.isConstant(), False)
    self.assertAnswer(other.isConstant(), False)

  def test_is_final(self) -> None:
    """What 'isFinal' answers."""
    one, other = self.one, self.other
    #  bool QMetaProperty::isFinal() const
    self.assertAnswer(one.isFinal(), False)
    self.assertAnswer(other.isFinal(), False)

  def test_is_virtual(self) -> None:
    """What 'isVirtual' answers."""
    one, other = self.one, self.other
    #  bool QMetaProperty::isVirtual() const
    self.assertAnswer(one.isVirtual(), False)
    self.assertAnswer(other.isVirtual(), False)

  def test_is_override(self) -> None:
    """What 'isOverride' answers."""
    one, other = self.one, self.other
    #  bool QMetaProperty::isOverride() const
    self.assertAnswer(one.isOverride(), False)
    self.assertAnswer(other.isOverride(), False)

  def test_is_required(self) -> None:
    """What 'isRequired' answers."""
    one, other = self.one, self.other
    #  bool QMetaProperty::isRequired() const
    self.assertAnswer(one.isRequired(), False)
    self.assertAnswer(other.isRequired(), False)

  def test_is_bindable(self) -> None:
    """What 'isBindable' answers."""
    one, other = self.one, self.other
    #  bool QMetaProperty::isBindable() const
    self.assertAnswer(one.isBindable(), False)
    self.assertAnswer(other.isBindable(), False)

  def test_is_flag_type(self) -> None:
    """What 'isFlagType' answers."""
    one, other = self.one, self.other
    #  bool QMetaProperty::isFlagType() const
    self.assertAnswer(one.isFlagType(), False)
    self.assertAnswer(other.isFlagType(), False)

  def test_is_enum_type(self) -> None:
    """What 'isEnumType' answers."""
    one, other = self.one, self.other
    #  bool QMetaProperty::isEnumType() const
    self.assertAnswer(one.isEnumType(), False)
    self.assertAnswer(other.isEnumType(), False)

  def test_enumerator(self) -> None:
    """What 'enumerator' answers."""
    one, other = self.one, self.other
    #  QMetaEnum QMetaProperty::enumerator() const
    given = one.enumerator()
    self.assertIs(type(given), QMetaEnum)
    given = other.enumerator()
    self.assertIs(type(given), QMetaEnum)

  def test_has_notify_signal(self) -> None:
    """What 'hasNotifySignal' answers."""
    one, other = self.one, self.other
    #  bool QMetaProperty::hasNotifySignal() const
    self.assertAnswer(one.hasNotifySignal(), False)
    self.assertAnswer(other.hasNotifySignal(), False)

  def test_notify_signal(self) -> None:
    """What 'notifySignal' answers."""
    one, other = self.one, self.other
    #  QMetaMethod QMetaProperty::notifySignal() const
    given = one.notifySignal()
    self.assertIs(type(given), QMetaMethod)
    given = other.notifySignal()
    self.assertIs(type(given), QMetaMethod)

  def test_notify_signal_index(self) -> None:
    """What 'notifySignalIndex' answers."""
    one, other = self.one, self.other
    #  int QMetaProperty::notifySignalIndex() const
    self.assertAnswer(one.notifySignalIndex(), -1)
    self.assertAnswer(other.notifySignalIndex(), -1)

  def test_revision(self) -> None:
    """What 'revision' answers."""
    one, other = self.one, self.other
    #  int QMetaProperty::revision() const
    self.assertAnswer(one.revision(), 0)
    self.assertAnswer(other.revision(), 0)

  def test_read(self) -> None:
    """What 'read' answers."""
    one, other = self.one, self.other
    #  QVariant QMetaProperty::read(const QObject *obj) const
    obj = QObject()
    self.assertAnswer(one.read(obj), QVariant())
    obj2 = QObject()
    self.assertAnswer(other.read(obj2), QVariant())

  def test_write(self) -> None:
    """What 'write' answers."""
    one, other = self.one, self.other
    #  bool QMetaProperty::write(QObject *obj, const QVariant &value) const
    obj = QObject()
    self.assertAnswer(one.write(obj, QVariant(5)), False)
    obj2 = QObject()
    self.assertAnswer(other.write(obj2, QVariant('12')), False)
    obj3 = QObject()
    self.assertAnswer(one.write(obj3, QVariant(2.5)), False)
    obj4 = QObject()
    self.assertAnswer(other.write(obj4, QVariant(5)), False)

  def test_reset(self) -> None:
    """What 'reset' answers."""
    one, other = self.one, self.other
    #  bool QMetaProperty::reset(QObject *obj) const
    obj = QObject()
    self.assertAnswer(one.reset(obj), False)
    obj2 = QObject()
    self.assertAnswer(other.reset(obj2), False)
    obj3 = QObject()
    self.assertAnswer(one.reset(obj3), False)
    obj4 = QObject()
    self.assertAnswer(other.reset(obj4), False)

  def test_has_std_cpp_set(self) -> None:
    """What 'hasStdCppSet' answers."""
    one, other = self.one, self.other
    #  bool QMetaProperty::hasStdCppSet() const
    self.assertAnswer(one.hasStdCppSet(), False)
    self.assertAnswer(other.hasStdCppSet(), False)

  def test_is_alias(self) -> None:
    """What 'isAlias' answers."""
    one, other = self.one, self.other
    #  bool QMetaProperty::isAlias() const
    self.assertAnswer(one.isAlias(), False)
    self.assertAnswer(other.isAlias(), False)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QMetaProperty::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_enclosing_meta_object(self) -> None:
    """What 'enclosingMetaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QMetaProperty::enclosingMetaObject() const
    self.assertIsNone(one.enclosingMetaObject())
    self.assertIsNone(other.enclosingMetaObject())

  def test_made(self) -> None:
    """What a new QMetaProperty answers."""
    one, other = self.one, self.other
    #  QMetaProperty::QMetaProperty()
    made = QMetaProperty()
    #  QMetaProperty::QMetaProperty(const QMetaProperty &other)
    made = QMetaProperty(other)
    made = QMetaProperty(one)
