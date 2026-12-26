"""
TestQMetaType asks each function of QMetaType what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArrayView, QMetaType

from tests.charon_test import CharonTest


class TestQMetaType(CharonTest):
  """The functions of QMetaType."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMetaType.fromName(b'QString')
    self.other = QMetaType.fromName(b'int')
    self.empty = QMetaType()

  def test_type(self) -> None:
    """What 'type' answers."""
    #  int QMetaType::type(const char *typeName)
    self.assertAnswer(QMetaType.type('Hello World'), 0)
    self.assertAnswer(QMetaType.type('abcdefgh'), 0)

  def test_type_name(self) -> None:
    """What 'typeName' answers."""
    #  const char *QMetaType::typeName(int type)
    self.assertAnswer(QMetaType.typeName(2), 'int')
    self.assertAnswer(QMetaType.typeName(3), 'uint')

  def test_size_of(self) -> None:
    """What 'sizeOf' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QMetaType::sizeOf(int type)
    self.assertAnswer(QMetaType.sizeOf(2), 4)
    self.assertAnswer(QMetaType.sizeOf(3), 4)
    #  qsizetype QMetaType::sizeOf() const
    self.assertAnswer(one.sizeOf(), 24)
    self.assertAnswer(other.sizeOf(), 4)
    self.assertAnswer(empty.sizeOf(), 0)

  def test_type_flags(self) -> None:
    """What 'typeFlags' answers."""
    #  TypeFlags QMetaType::typeFlags(int type)
    self.assertAnswer(
        QMetaType.typeFlags(2), QMetaType.TypeFlags.RelocatableType)
    self.assertAnswer(
        QMetaType.typeFlags(3), QMetaType.TypeFlags.RelocatableType)

  def test_meta_object_for_type(self) -> None:
    """What 'metaObjectForType' answers."""
    #  const QMetaObject *QMetaType::metaObjectForType(int type)
    self.assertIsNone(QMetaType.metaObjectForType(2))
    self.assertIsNone(QMetaType.metaObjectForType(3))

  def test_is_registered(self) -> None:
    """What 'isRegistered' answers."""
    #  bool QMetaType::isRegistered(int type)
    self.assertAnswer(QMetaType.isRegistered(2), True)
    self.assertAnswer(QMetaType.isRegistered(3), True)
    self.assertAnswer(QMetaType.isRegistered(5), True)
    self.assertAnswer(QMetaType.isRegistered(7), True)

  def test_from_name(self) -> None:
    """What 'fromName' answers."""
    #  QMetaType QMetaType::fromName(QByteArrayView name)
    self.assertAnswer(
        QMetaType.fromName(QByteArrayView(b'Hello World')), QMetaType())
    self.assertAnswer(
        QMetaType.fromName(QByteArrayView(b'abcdefgh')), QMetaType())

  def test_can_convert(self) -> None:
    """What 'canConvert' answers."""
    #  bool QMetaType::canConvert(QMetaType fromType, QMetaType toType)
    self.assertAnswer(
        QMetaType.canConvert(
            QMetaType.fromName(b'int'), QMetaType.fromName(b'double')),
        True)
    self.assertAnswer(
        QMetaType.canConvert(
            QMetaType.fromName(b'double'), QMetaType.fromName(b'QString')),
        True)
    self.assertAnswer(
        QMetaType.canConvert(
            QMetaType.fromName(b'QString'), QMetaType.fromName(b'int')),
        True)
    self.assertAnswer(
        QMetaType.canConvert(
            QMetaType.fromName(b'int'), QMetaType.fromName(b'double')),
        True)

  def test_can_view(self) -> None:
    """What 'canView' answers."""
    #  bool QMetaType::canView(QMetaType fromType, QMetaType toType)
    self.assertAnswer(
        QMetaType.canView(
            QMetaType.fromName(b'int'), QMetaType.fromName(b'double')),
        False)
    self.assertAnswer(
        QMetaType.canView(
            QMetaType.fromName(b'double'), QMetaType.fromName(b'QString')),
        False)
    self.assertAnswer(
        QMetaType.canView(
            QMetaType.fromName(b'QString'), QMetaType.fromName(b'int')),
        False)
    self.assertAnswer(
        QMetaType.canView(
            QMetaType.fromName(b'int'), QMetaType.fromName(b'double')),
        False)

  def test_has_registered_converter_function(self) -> None:
    """What 'hasRegisteredConverterFunction' answers."""
    #  bool QMetaType::hasRegisteredConverterFunction(QMetaType fromType,
    #      QMetaType toType)
    self.assertAnswer(
        QMetaType.hasRegisteredConverterFunction(
            QMetaType.fromName(b'int'), QMetaType.fromName(b'double')),
        False)
    self.assertAnswer(
        QMetaType.hasRegisteredConverterFunction(
            QMetaType.fromName(b'double'), QMetaType.fromName(b'QString')),
        False)
    self.assertAnswer(
        QMetaType.hasRegisteredConverterFunction(
            QMetaType.fromName(b'QString'), QMetaType.fromName(b'int')),
        False)
    self.assertAnswer(
        QMetaType.hasRegisteredConverterFunction(
            QMetaType.fromName(b'int'), QMetaType.fromName(b'double')),
        False)

  def test_has_registered_mutable_view_function(self) -> None:
    """What 'hasRegisteredMutableViewFunction' answers."""
    #  bool QMetaType::hasRegisteredMutableViewFunction(QMetaType fromType,
    #      QMetaType toType)
    self.assertAnswer(
        QMetaType.hasRegisteredMutableViewFunction(
            QMetaType.fromName(b'int'), QMetaType.fromName(b'double')),
        False)
    self.assertAnswer(
        QMetaType.hasRegisteredMutableViewFunction(
            QMetaType.fromName(b'double'), QMetaType.fromName(b'QString')),
        False)
    self.assertAnswer(
        QMetaType.hasRegisteredMutableViewFunction(
            QMetaType.fromName(b'QString'), QMetaType.fromName(b'int')),
        False)
    self.assertAnswer(
        QMetaType.hasRegisteredMutableViewFunction(
            QMetaType.fromName(b'int'), QMetaType.fromName(b'double')),
        False)

  def test_id(self) -> None:
    """What 'id' answers."""
    one, other = self.one, self.other
    #  int QMetaType::id(int a0) const
    self.assertAnswer(one.id(2), 10)
    self.assertAnswer(other.id(3), 2)
    self.assertAnswer(one.id(), 10)

  def test_raw_id(self) -> None:
    """What 'rawId' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QMetaType::rawId() const
    self.assertAnswer(one.rawId(), 10)
    self.assertAnswer(other.rawId(), 2)
    self.assertAnswer(empty.rawId(), 0)

  def test_align_of(self) -> None:
    """What 'alignOf' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qsizetype QMetaType::alignOf() const
    self.assertAnswer(one.alignOf(), 8)
    self.assertAnswer(other.alignOf(), 4)
    self.assertAnswer(empty.alignOf(), 0)

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  TypeFlags QMetaType::flags() const
    self.assertAnswer(
        one.flags(),
        QMetaType.TypeFlags.NeedsConstruction |
        QMetaType.TypeFlags.NeedsDestruction |
        QMetaType.TypeFlags.RelocatableType |
        QMetaType.TypeFlags.NeedsCopyConstruction |
        QMetaType.TypeFlags.NeedsMoveConstruction)
    self.assertAnswer(other.flags(), QMetaType.TypeFlags.RelocatableType)
    self.assertAnswer(empty.flags(), QMetaType.TypeFlags(0))

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  const QMetaObject *QMetaType::metaObject() const
    self.assertIsNone(one.metaObject())
    self.assertIsNone(other.metaObject())
    self.assertIsNone(empty.metaObject())

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  const char *QMetaType::name() const
    self.assertAnswer(one.name(), 'QString')
    self.assertAnswer(other.name(), 'int')
    empty.name()

  def test_is_default_constructible(self) -> None:
    """What 'isDefaultConstructible' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QMetaType::isDefaultConstructible() const
    self.assertAnswer(one.isDefaultConstructible(), True)
    self.assertAnswer(other.isDefaultConstructible(), True)
    self.assertAnswer(empty.isDefaultConstructible(), False)

  def test_is_copy_constructible(self) -> None:
    """What 'isCopyConstructible' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QMetaType::isCopyConstructible() const
    self.assertAnswer(one.isCopyConstructible(), True)
    self.assertAnswer(other.isCopyConstructible(), True)
    self.assertAnswer(empty.isCopyConstructible(), False)

  def test_is_move_constructible(self) -> None:
    """What 'isMoveConstructible' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QMetaType::isMoveConstructible() const
    self.assertAnswer(one.isMoveConstructible(), True)
    self.assertAnswer(other.isMoveConstructible(), True)
    self.assertAnswer(empty.isMoveConstructible(), False)

  def test_is_destructible(self) -> None:
    """What 'isDestructible' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QMetaType::isDestructible() const
    self.assertAnswer(one.isDestructible(), True)
    self.assertAnswer(other.isDestructible(), True)
    self.assertAnswer(empty.isDestructible(), False)

  def test_is_equality_comparable(self) -> None:
    """What 'isEqualityComparable' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QMetaType::isEqualityComparable() const
    self.assertAnswer(one.isEqualityComparable(), True)
    self.assertAnswer(other.isEqualityComparable(), True)
    self.assertAnswer(empty.isEqualityComparable(), False)

  def test_is_ordered(self) -> None:
    """What 'isOrdered' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QMetaType::isOrdered() const
    self.assertAnswer(one.isOrdered(), True)
    self.assertAnswer(other.isOrdered(), True)
    self.assertAnswer(empty.isOrdered(), False)

  def test_has_registered_data_stream_operators(self) -> None:
    """What 'hasRegisteredDataStreamOperators' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QMetaType::hasRegisteredDataStreamOperators() const
    self.assertAnswer(one.hasRegisteredDataStreamOperators(), True)
    self.assertAnswer(other.hasRegisteredDataStreamOperators(), True)
    self.assertAnswer(empty.hasRegisteredDataStreamOperators(), False)

  def test_underlying_type(self) -> None:
    """What 'underlyingType' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QMetaType QMetaType::underlyingType() const
    self.assertAnswer(one.underlyingType(), QMetaType())
    self.assertAnswer(other.underlyingType(), QMetaType())
    self.assertAnswer(empty.underlyingType(), QMetaType())

  def test_has_registered_debug_stream_operator(self) -> None:
    """What 'hasRegisteredDebugStreamOperator' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QMetaType::hasRegisteredDebugStreamOperator() const
    self.assertAnswer(one.hasRegisteredDebugStreamOperator(), True)
    self.assertAnswer(other.hasRegisteredDebugStreamOperator(), True)
    self.assertAnswer(empty.hasRegisteredDebugStreamOperator(), False)
    #  bool QMetaType::hasRegisteredDebugStreamOperator(int typeId)
    self.assertAnswer(QMetaType.hasRegisteredDebugStreamOperator(2), True)
    self.assertAnswer(QMetaType.hasRegisteredDebugStreamOperator(3), True)
    self.assertAnswer(QMetaType.hasRegisteredDebugStreamOperator(5), True)
    self.assertAnswer(QMetaType.hasRegisteredDebugStreamOperator(7), True)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QMetaType &lhs, const QMetaType &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QMetaType.fromName(b'int'), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QMetaType &lhs, const QMetaType &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QMetaType.fromName(b'int'), False)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug d, QMetaType m)
    self.assertAnswer(self.debugged(one), 'QMetaType(QString) ')
    self.assertAnswer(self.debugged(other), 'QMetaType(int) ')

  def test_made(self) -> None:
    """What a new QMetaType answers."""
    #  QMetaType::QMetaType(int type)
    self.assertAnswer(QMetaType(2), QMetaType.fromName(b'int'))
    self.assertAnswer(QMetaType(3), QMetaType.fromName(b'uint'))
    #  QMetaType::QMetaType()
    self.assertAnswer(QMetaType(), QMetaType())
    #  QMetaType::QMetaType(const QMetaType &other)
    self.assertAnswer(
        QMetaType(QMetaType.fromName(b'int')), QMetaType.fromName(b'int'))
    self.assertAnswer(
        QMetaType(QMetaType.fromName(b'double')),
        QMetaType.fromName(b'double'))

  def test_register_type(self) -> None:
    """What 'registerType' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QMetaType::registerType() const
    one.registerType()
    other.registerType()
    empty.registerType()
