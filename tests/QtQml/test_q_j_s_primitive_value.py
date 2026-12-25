"""
TestQJSPrimitiveValue asks each function of QJSPrimitiveValue what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication, QMetaType, QVariant
from cutienator.QtQml import QJSPrimitiveNull, QJSPrimitiveUndefined
from cutienator.QtQml import QJSPrimitiveValue

from tests.charon_test import CharonTest


class TestQJSPrimitiveValue(CharonTest):
  """The functions of QJSPrimitiveValue."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QJSPrimitiveValue(True)
    self.other = QJSPrimitiveValue()

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  Type QJSPrimitiveValue::type() const
    self.assertAnswer(one.type(), QJSPrimitiveValue.Type.Boolean)
    self.assertAnswer(other.type(), QJSPrimitiveValue.Type.Undefined)

  def test_meta_type(self) -> None:
    """What 'metaType' answers."""
    one, other = self.one, self.other
    #  QMetaType QJSPrimitiveValue::metaType() const
    self.assertAnswer(one.metaType(), QMetaType.fromName(b'bool'))
    self.assertAnswer(other.metaType(), QMetaType())

  def test_to_boolean(self) -> None:
    """What 'toBoolean' answers."""
    one, other = self.one, self.other
    #  bool QJSPrimitiveValue::toBoolean() const
    self.assertAnswer(one.toBoolean(), True)
    self.assertAnswer(other.toBoolean(), False)

  def test_to_integer(self) -> None:
    """What 'toInteger' answers."""
    one, other = self.one, self.other
    #  int QJSPrimitiveValue::toInteger() const
    self.assertAnswer(one.toInteger(), 1)
    self.assertAnswer(other.toInteger(), 0)

  def test_to_double(self) -> None:
    """What 'toDouble' answers."""
    one, other = self.one, self.other
    #  double QJSPrimitiveValue::toDouble() const
    self.assertAnswer(one.toDouble(), 1.0)
    self.assertAnswer(other.toDouble(), float('nan'))

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QJSPrimitiveValue::toString() const
    self.assertAnswer(one.toString(), 'true')
    self.assertAnswer(other.toString(), 'undefined')

  def test_to_variant(self) -> None:
    """What 'toVariant' answers."""
    one, other = self.one, self.other
    #  QVariant QJSPrimitiveValue::toVariant() const
    self.assertAnswer(one.toVariant(), QVariant(True))
    self.assertAnswer(other.toVariant(), QVariant())

  def test_strictly_equals(self) -> None:
    """What 'strictlyEquals' answers."""
    one, other = self.one, self.other
    #  bool QJSPrimitiveValue::strictlyEquals(const QJSPrimitiveValue &other)
    #      const
    self.assertAnswer(one.strictlyEquals(other), False)
    self.assertAnswer(other.strictlyEquals(one), False)
    self.assertAnswer(one.strictlyEquals(one), True)
    self.assertAnswer(other.strictlyEquals(QJSPrimitiveValue(True)), False)

  def test_equals(self) -> None:
    """What 'equals' answers."""
    one, other = self.one, self.other
    #  bool QJSPrimitiveValue::equals(const QJSPrimitiveValue &other) const
    self.assertAnswer(one.equals(other), False)
    self.assertAnswer(other.equals(one), False)
    self.assertAnswer(one.equals(one), True)
    self.assertAnswer(other.equals(QJSPrimitiveValue(True)), False)

  def test_add(self) -> None:
    """What 'operator+' answers."""
    one, other = self.one, self.other
    #  QJSPrimitiveValue operator+(const QJSPrimitiveValue &lhs, const
    #      QJSPrimitiveValue &rhs)
    given = one + other
    self.assertIs(type(given), QJSPrimitiveValue)
    self.assertAnswer(given.type(), QJSPrimitiveValue.Type.Double)
    self.assertAnswer(given.metaType(), QMetaType.fromName(b'double'))
    self.assertAnswer(given.toString(), 'NaN')
    self.assertAnswer(given.toVariant(), QVariant(float('nan')))
    given = other + one
    self.assertIs(type(given), QJSPrimitiveValue)
    self.assertAnswer(given.type(), QJSPrimitiveValue.Type.Double)
    self.assertAnswer(given.metaType(), QMetaType.fromName(b'double'))
    self.assertAnswer(given.toString(), 'NaN')
    self.assertAnswer(given.toVariant(), QVariant(float('nan')))

  def test_sub(self) -> None:
    """What 'operator-' answers."""
    one, other = self.one, self.other
    #  QJSPrimitiveValue operator-(const QJSPrimitiveValue &lhs, const
    #      QJSPrimitiveValue &rhs)
    given = one - other
    self.assertIs(type(given), QJSPrimitiveValue)
    self.assertAnswer(given.type(), QJSPrimitiveValue.Type.Double)
    self.assertAnswer(given.metaType(), QMetaType.fromName(b'double'))
    self.assertAnswer(given.toString(), 'NaN')
    self.assertAnswer(given.toVariant(), QVariant(float('nan')))
    given = other - one
    self.assertIs(type(given), QJSPrimitiveValue)
    self.assertAnswer(given.type(), QJSPrimitiveValue.Type.Double)
    self.assertAnswer(given.metaType(), QMetaType.fromName(b'double'))
    self.assertAnswer(given.toString(), 'NaN')
    self.assertAnswer(given.toVariant(), QVariant(float('nan')))

  def test_mul(self) -> None:
    """What 'operator*' answers."""
    one, other = self.one, self.other
    #  QJSPrimitiveValue operator*(const QJSPrimitiveValue &lhs, const
    #      QJSPrimitiveValue &rhs)
    given = one * other
    self.assertIs(type(given), QJSPrimitiveValue)
    self.assertAnswer(given.type(), QJSPrimitiveValue.Type.Double)
    self.assertAnswer(given.metaType(), QMetaType.fromName(b'double'))
    self.assertAnswer(given.toString(), 'NaN')
    self.assertAnswer(given.toVariant(), QVariant(float('nan')))
    given = other * one
    self.assertIs(type(given), QJSPrimitiveValue)
    self.assertAnswer(given.type(), QJSPrimitiveValue.Type.Double)
    self.assertAnswer(given.metaType(), QMetaType.fromName(b'double'))
    self.assertAnswer(given.toString(), 'NaN')
    self.assertAnswer(given.toVariant(), QVariant(float('nan')))

  def test_truediv(self) -> None:
    """What 'operator/' answers."""
    one, other = self.one, self.other
    #  QJSPrimitiveValue operator/(const QJSPrimitiveValue &lhs, const
    #      QJSPrimitiveValue &rhs)
    given = one / other
    self.assertIs(type(given), QJSPrimitiveValue)
    self.assertAnswer(given.type(), QJSPrimitiveValue.Type.Double)
    self.assertAnswer(given.metaType(), QMetaType.fromName(b'double'))
    self.assertAnswer(given.toString(), 'NaN')
    self.assertAnswer(given.toVariant(), QVariant(float('nan')))
    given = other / one
    self.assertIs(type(given), QJSPrimitiveValue)
    self.assertAnswer(given.type(), QJSPrimitiveValue.Type.Double)
    self.assertAnswer(given.metaType(), QMetaType.fromName(b'double'))
    self.assertAnswer(given.toString(), 'NaN')
    self.assertAnswer(given.toVariant(), QVariant(float('nan')))

  def test_mod(self) -> None:
    """What 'operator%' answers."""
    one, other = self.one, self.other
    #  QJSPrimitiveValue operator%(const QJSPrimitiveValue &lhs, const
    #      QJSPrimitiveValue &rhs)
    given = one % other
    self.assertIs(type(given), QJSPrimitiveValue)
    self.assertAnswer(given.type(), QJSPrimitiveValue.Type.Double)
    self.assertAnswer(given.metaType(), QMetaType.fromName(b'double'))
    self.assertAnswer(given.toString(), 'NaN')
    self.assertAnswer(given.toVariant(), QVariant(float('nan')))
    given = other % one
    self.assertIs(type(given), QJSPrimitiveValue)
    self.assertAnswer(given.type(), QJSPrimitiveValue.Type.Double)
    self.assertAnswer(given.metaType(), QMetaType.fromName(b'double'))
    self.assertAnswer(given.toString(), 'NaN')
    self.assertAnswer(given.toVariant(), QVariant(float('nan')))

  def test_pos(self) -> None:
    """What 'operator+' answers."""
    one, other = self.one, self.other
    #  QJSPrimitiveValue QJSPrimitiveValue::operator+()
    given = +one
    self.assertIs(type(given), QJSPrimitiveValue)
    self.assertAnswer(given.type(), QJSPrimitiveValue.Type.Integer)
    self.assertAnswer(given.metaType(), QMetaType.fromName(b'int'))
    self.assertAnswer(given.toBoolean(), True)
    self.assertAnswer(given.toInteger(), 1)
    self.assertAnswer(given.toDouble(), 1.0)
    self.assertAnswer(given.toString(), '1')
    self.assertAnswer(given.toVariant(), QVariant(1))
    self.assertAnswer(one.type(), QJSPrimitiveValue.Type.Integer)
    self.assertAnswer(one.metaType(), QMetaType.fromName(b'int'))
    self.assertAnswer(one.toString(), '1')
    self.assertAnswer(one.toVariant(), QVariant(1))
    given = +other
    self.assertIs(type(given), QJSPrimitiveValue)
    self.assertAnswer(given.type(), QJSPrimitiveValue.Type.Double)
    self.assertAnswer(given.metaType(), QMetaType.fromName(b'double'))
    self.assertAnswer(given.toString(), 'NaN')
    self.assertAnswer(given.toVariant(), QVariant(float('nan')))
    self.assertAnswer(other.type(), QJSPrimitiveValue.Type.Double)
    self.assertAnswer(other.metaType(), QMetaType.fromName(b'double'))
    self.assertAnswer(other.toString(), 'NaN')
    self.assertAnswer(other.toVariant(), QVariant(float('nan')))

  def test_neg(self) -> None:
    """What 'operator-' answers."""
    one, other = self.one, self.other
    #  QJSPrimitiveValue QJSPrimitiveValue::operator-()
    given = -one
    self.assertIs(type(given), QJSPrimitiveValue)
    self.assertAnswer(given.type(), QJSPrimitiveValue.Type.Integer)
    self.assertAnswer(given.metaType(), QMetaType.fromName(b'int'))
    self.assertAnswer(given.toBoolean(), True)
    self.assertAnswer(given.toInteger(), -1)
    self.assertAnswer(given.toDouble(), -1.0)
    self.assertAnswer(given.toString(), '-1')
    self.assertAnswer(given.toVariant(), QVariant(-1))
    self.assertAnswer(one.type(), QJSPrimitiveValue.Type.Integer)
    self.assertAnswer(one.metaType(), QMetaType.fromName(b'int'))
    self.assertAnswer(one.toInteger(), -1)
    self.assertAnswer(one.toDouble(), -1.0)
    self.assertAnswer(one.toString(), '-1')
    self.assertAnswer(one.toVariant(), QVariant(-1))
    given = -other
    self.assertIs(type(given), QJSPrimitiveValue)
    self.assertAnswer(given.type(), QJSPrimitiveValue.Type.Double)
    self.assertAnswer(given.metaType(), QMetaType.fromName(b'double'))
    self.assertAnswer(given.toString(), 'NaN')
    self.assertAnswer(given.toVariant(), QVariant(float('nan')))
    self.assertAnswer(other.type(), QJSPrimitiveValue.Type.Double)
    self.assertAnswer(other.metaType(), QMetaType.fromName(b'double'))
    self.assertAnswer(other.toString(), 'NaN')
    self.assertAnswer(other.toVariant(), QVariant(float('nan')))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QJSPrimitiveValue &lhs, const QJSPrimitiveValue
    #      &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QJSPrimitiveValue(True), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QJSPrimitiveValue &lhs, const QJSPrimitiveValue
    #      &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QJSPrimitiveValue(True), True)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const QJSPrimitiveValue &lhs, const QJSPrimitiveValue
    #      &rhs)
    self.assertAnswer(one < other, False)
    self.assertAnswer(other < one, False)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < QJSPrimitiveValue(True), False)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool operator>(const QJSPrimitiveValue &lhs, const QJSPrimitiveValue
    #      &rhs)
    self.assertAnswer(one > other, False)
    self.assertAnswer(other > one, False)
    self.assertAnswer(one > one, False)
    self.assertAnswer(other > QJSPrimitiveValue(True), False)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool operator<=(const QJSPrimitiveValue &lhs, const QJSPrimitiveValue
    #      &rhs)
    self.assertAnswer(one <= other, False)
    self.assertAnswer(other <= one, False)
    self.assertAnswer(one <= one, True)
    self.assertAnswer(other <= QJSPrimitiveValue(True), False)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool operator>=(const QJSPrimitiveValue &lhs, const QJSPrimitiveValue
    #      &rhs)
    self.assertAnswer(one >= other, False)
    self.assertAnswer(other >= one, False)
    self.assertAnswer(one >= one, True)
    self.assertAnswer(other >= QJSPrimitiveValue(True), False)

  def test_made(self) -> None:
    """What a new QJSPrimitiveValue answers."""
    one, other = self.one, self.other
    #  QJSPrimitiveValue::QJSPrimitiveValue()
    made = QJSPrimitiveValue()
    self.assertAnswer(made.type(), QJSPrimitiveValue.Type.Undefined)
    self.assertAnswer(made.metaType(), QMetaType())
    self.assertAnswer(made.toBoolean(), False)
    self.assertAnswer(made.toInteger(), 0)
    self.assertAnswer(made.toDouble(), float('nan'))
    self.assertAnswer(made.toString(), 'undefined')
    self.assertAnswer(made.toVariant(), QVariant())
    #  QJSPrimitiveValue::QJSPrimitiveValue(QJSPrimitiveUndefined undefined)
    made = QJSPrimitiveValue(QJSPrimitiveUndefined())
    self.assertAnswer(made.type(), QJSPrimitiveValue.Type.Undefined)
    self.assertAnswer(made.metaType(), QMetaType())
    self.assertAnswer(made.toBoolean(), False)
    self.assertAnswer(made.toInteger(), 0)
    self.assertAnswer(made.toDouble(), float('nan'))
    self.assertAnswer(made.toString(), 'undefined')
    self.assertAnswer(made.toVariant(), QVariant())
    made = QJSPrimitiveValue(QJSPrimitiveUndefined())
    self.assertAnswer(made.type(), QJSPrimitiveValue.Type.Undefined)
    self.assertAnswer(made.metaType(), QMetaType())
    self.assertAnswer(made.toBoolean(), False)
    self.assertAnswer(made.toInteger(), 0)
    self.assertAnswer(made.toDouble(), float('nan'))
    self.assertAnswer(made.toString(), 'undefined')
    self.assertAnswer(made.toVariant(), QVariant())
    #  QJSPrimitiveValue::QJSPrimitiveValue(QJSPrimitiveNull null)
    made = QJSPrimitiveValue(QJSPrimitiveNull())
    self.assertAnswer(made.type(), QJSPrimitiveValue.Type.Null)
    self.assertAnswer(made.metaType(), QMetaType.fromName(b'std::nullptr_t'))
    self.assertAnswer(made.toBoolean(), False)
    self.assertAnswer(made.toInteger(), 0)
    self.assertAnswer(made.toDouble(), 0.0)
    self.assertAnswer(made.toString(), 'null')
    made = QJSPrimitiveValue(QJSPrimitiveNull())
    self.assertAnswer(made.type(), QJSPrimitiveValue.Type.Null)
    self.assertAnswer(made.metaType(), QMetaType.fromName(b'std::nullptr_t'))
    self.assertAnswer(made.toBoolean(), False)
    self.assertAnswer(made.toInteger(), 0)
    self.assertAnswer(made.toDouble(), 0.0)
    self.assertAnswer(made.toString(), 'null')
    #  QJSPrimitiveValue::QJSPrimitiveValue(bool value)
    made = QJSPrimitiveValue(True)
    made = QJSPrimitiveValue(False)
    self.assertAnswer(made.toBoolean(), False)
    self.assertAnswer(made.toInteger(), 0)
    self.assertAnswer(made.toDouble(), 0.0)
    self.assertAnswer(made.toString(), 'false')
    self.assertAnswer(made.toVariant(), QVariant(False))
    #  QJSPrimitiveValue::QJSPrimitiveValue(int value)
    made = QJSPrimitiveValue(2)
    self.assertAnswer(made.type(), QJSPrimitiveValue.Type.Integer)
    self.assertAnswer(made.metaType(), QMetaType.fromName(b'int'))
    self.assertAnswer(made.toInteger(), 2)
    self.assertAnswer(made.toDouble(), 2.0)
    self.assertAnswer(made.toString(), '2')
    self.assertAnswer(made.toVariant(), QVariant(2))
    made = QJSPrimitiveValue(3)
    self.assertAnswer(made.type(), QJSPrimitiveValue.Type.Integer)
    self.assertAnswer(made.metaType(), QMetaType.fromName(b'int'))
    self.assertAnswer(made.toInteger(), 3)
    self.assertAnswer(made.toDouble(), 3.0)
    self.assertAnswer(made.toString(), '3')
    self.assertAnswer(made.toVariant(), QVariant(3))
    #  QJSPrimitiveValue::QJSPrimitiveValue(double value)
    made = QJSPrimitiveValue(1.5)
    self.assertAnswer(made.type(), QJSPrimitiveValue.Type.Double)
    self.assertAnswer(made.metaType(), QMetaType.fromName(b'double'))
    self.assertAnswer(made.toDouble(), 1.5)
    self.assertAnswer(made.toString(), '1.5')
    self.assertAnswer(made.toVariant(), QVariant(1.5))
    made = QJSPrimitiveValue(0.25)
    self.assertAnswer(made.type(), QJSPrimitiveValue.Type.Double)
    self.assertAnswer(made.metaType(), QMetaType.fromName(b'double'))
    self.assertAnswer(made.toInteger(), 0)
    self.assertAnswer(made.toDouble(), 0.25)
    self.assertAnswer(made.toString(), '0.25')
    self.assertAnswer(made.toVariant(), QVariant(0.25))
    #  QJSPrimitiveValue::QJSPrimitiveValue(QString string)
    made = QJSPrimitiveValue('Hello World')
    self.assertAnswer(made.type(), QJSPrimitiveValue.Type.String)
    self.assertAnswer(made.metaType(), QMetaType.fromName(b'QString'))
    self.assertAnswer(made.toInteger(), 0)
    self.assertAnswer(made.toDouble(), float('nan'))
    self.assertAnswer(made.toString(), 'Hello World')
    self.assertAnswer(made.toVariant(), QVariant('Hello World'))
    made = QJSPrimitiveValue('abcdefgh')
    self.assertAnswer(made.type(), QJSPrimitiveValue.Type.String)
    self.assertAnswer(made.metaType(), QMetaType.fromName(b'QString'))
    self.assertAnswer(made.toInteger(), 0)
    self.assertAnswer(made.toDouble(), float('nan'))
    self.assertAnswer(made.toString(), 'abcdefgh')
    self.assertAnswer(made.toVariant(), QVariant('abcdefgh'))
    #  QJSPrimitiveValue::QJSPrimitiveValue(QMetaType type)
    made = QJSPrimitiveValue(QMetaType.fromName(b'QString'))
    self.assertAnswer(made.type(), QJSPrimitiveValue.Type.String)
    self.assertAnswer(made.metaType(), QMetaType.fromName(b'QString'))
    self.assertAnswer(made.toBoolean(), False)
    self.assertAnswer(made.toInteger(), 0)
    self.assertAnswer(made.toDouble(), 0.0)
    self.assertAnswer(made.toString(), '')
    self.assertAnswer(made.toVariant(), QVariant(''))
    made = QJSPrimitiveValue(QMetaType.fromName(b'int'))
    self.assertAnswer(made.type(), QJSPrimitiveValue.Type.Integer)
    self.assertAnswer(made.metaType(), QMetaType.fromName(b'int'))
    self.assertAnswer(made.toBoolean(), False)
    self.assertAnswer(made.toInteger(), 0)
    self.assertAnswer(made.toDouble(), 0.0)
    self.assertAnswer(made.toString(), '0')
    self.assertAnswer(made.toVariant(), QVariant(0))
    #  QJSPrimitiveValue::QJSPrimitiveValue(const QVariant &variant)
    made = QJSPrimitiveValue(QVariant(5))
    self.assertAnswer(made.type(), QJSPrimitiveValue.Type.Integer)
    self.assertAnswer(made.metaType(), QMetaType.fromName(b'int'))
    self.assertAnswer(made.toInteger(), 5)
    self.assertAnswer(made.toDouble(), 5.0)
    self.assertAnswer(made.toString(), '5')
    self.assertAnswer(made.toVariant(), QVariant(5))
    made = QJSPrimitiveValue(QVariant('12'))
    self.assertAnswer(made.type(), QJSPrimitiveValue.Type.String)
    self.assertAnswer(made.metaType(), QMetaType.fromName(b'QString'))
    self.assertAnswer(made.toInteger(), 12)
    self.assertAnswer(made.toDouble(), 12.0)
    self.assertAnswer(made.toString(), '12')
    self.assertAnswer(made.toVariant(), QVariant('12'))
    #  QJSPrimitiveValue::QJSPrimitiveValue(const QJSPrimitiveValue &other)
    made = QJSPrimitiveValue(other)
    self.assertAnswer(made.type(), QJSPrimitiveValue.Type.Undefined)
    self.assertAnswer(made.metaType(), QMetaType())
    self.assertAnswer(made.toBoolean(), False)
    self.assertAnswer(made.toInteger(), 0)
    self.assertAnswer(made.toDouble(), float('nan'))
    self.assertAnswer(made.toString(), 'undefined')
    self.assertAnswer(made.toVariant(), QVariant())
    made = QJSPrimitiveValue(one)

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  void *QJSPrimitiveValue::data()
    one.data()
    other.data()
