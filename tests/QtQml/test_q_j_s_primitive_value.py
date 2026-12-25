"""
TestQJSPrimitiveValue asks each function of QJSPrimitiveValue what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMetaType, QVariant
from cutienator.QtQml import QJSPrimitiveValue

from tests.charon_test import CharonTest


class TestQJSPrimitiveValue(CharonTest):
  """The functions of QJSPrimitiveValue."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QJSPrimitiveValue()
    self.other = QJSPrimitiveValue()

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  Type QJSPrimitiveValue::type() const
    self.assertAnswer(one.type(), QJSPrimitiveValue.Type.Undefined)
    self.assertAnswer(other.type(), QJSPrimitiveValue.Type.Undefined)

  def test_meta_type(self) -> None:
    """What 'metaType' answers."""
    one, other = self.one, self.other
    #  QMetaType QJSPrimitiveValue::metaType() const
    self.assertAnswer(one.metaType(), QMetaType())
    self.assertAnswer(other.metaType(), QMetaType())

  def test_to_boolean(self) -> None:
    """What 'toBoolean' answers."""
    one, other = self.one, self.other
    #  bool QJSPrimitiveValue::toBoolean() const
    self.assertAnswer(one.toBoolean(), False)
    self.assertAnswer(other.toBoolean(), False)

  def test_to_integer(self) -> None:
    """What 'toInteger' answers."""
    one, other = self.one, self.other
    #  int QJSPrimitiveValue::toInteger() const
    self.assertAnswer(one.toInteger(), 0)
    self.assertAnswer(other.toInteger(), 0)

  def test_to_double(self) -> None:
    """What 'toDouble' answers."""
    one, other = self.one, self.other
    #  double QJSPrimitiveValue::toDouble() const
    self.assertAnswer(one.toDouble(), float('nan'))
    self.assertAnswer(other.toDouble(), float('nan'))

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QJSPrimitiveValue::toString() const
    self.assertAnswer(one.toString(), 'undefined')
    self.assertAnswer(other.toString(), 'undefined')

  def test_to_variant(self) -> None:
    """What 'toVariant' answers."""
    one, other = self.one, self.other
    #  QVariant QJSPrimitiveValue::toVariant() const
    self.assertAnswer(one.toVariant(), QVariant())
    self.assertAnswer(other.toVariant(), QVariant())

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
    self.assertAnswer(given.type(), QJSPrimitiveValue.Type.Double)
    self.assertAnswer(given.metaType(), QMetaType.fromName(b'double'))
    self.assertAnswer(given.toString(), 'NaN')
    self.assertAnswer(given.toVariant(), QVariant(float('nan')))
    self.assertAnswer(one.type(), QJSPrimitiveValue.Type.Double)
    self.assertAnswer(one.metaType(), QMetaType.fromName(b'double'))
    self.assertAnswer(one.toString(), 'NaN')
    self.assertAnswer(one.toVariant(), QVariant(float('nan')))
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
    self.assertAnswer(given.type(), QJSPrimitiveValue.Type.Double)
    self.assertAnswer(given.metaType(), QMetaType.fromName(b'double'))
    self.assertAnswer(given.toString(), 'NaN')
    self.assertAnswer(given.toVariant(), QVariant(float('nan')))
    self.assertAnswer(one.type(), QJSPrimitiveValue.Type.Double)
    self.assertAnswer(one.metaType(), QMetaType.fromName(b'double'))
    self.assertAnswer(one.toString(), 'NaN')
    self.assertAnswer(one.toVariant(), QVariant(float('nan')))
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

  def test_made(self) -> None:
    """What a new QJSPrimitiveValue answers."""
    one, other = self.one, self.other
    #  QJSPrimitiveValue::QJSPrimitiveValue()
    made = QJSPrimitiveValue()
    #  QJSPrimitiveValue::QJSPrimitiveValue(bool value)
    made = QJSPrimitiveValue(True)
    self.assertAnswer(made.type(), QJSPrimitiveValue.Type.Boolean)
    self.assertAnswer(made.metaType(), QMetaType.fromName(b'bool'))
    self.assertAnswer(made.toBoolean(), True)
    self.assertAnswer(made.toInteger(), 1)
    self.assertAnswer(made.toDouble(), 1.0)
    self.assertAnswer(made.toString(), 'true')
    self.assertAnswer(made.toVariant(), QVariant(True))
    made = QJSPrimitiveValue(False)
    self.assertAnswer(made.type(), QJSPrimitiveValue.Type.Boolean)
    self.assertAnswer(made.metaType(), QMetaType.fromName(b'bool'))
    self.assertAnswer(made.toDouble(), 0.0)
    self.assertAnswer(made.toString(), 'false')
    self.assertAnswer(made.toVariant(), QVariant(False))
    #  QJSPrimitiveValue::QJSPrimitiveValue(int value)
    made = QJSPrimitiveValue(2)
    self.assertAnswer(made.type(), QJSPrimitiveValue.Type.Integer)
    self.assertAnswer(made.metaType(), QMetaType.fromName(b'int'))
    self.assertAnswer(made.toBoolean(), True)
    self.assertAnswer(made.toInteger(), 2)
    self.assertAnswer(made.toDouble(), 2.0)
    self.assertAnswer(made.toString(), '2')
    self.assertAnswer(made.toVariant(), QVariant(2))
    made = QJSPrimitiveValue(3)
    self.assertAnswer(made.type(), QJSPrimitiveValue.Type.Integer)
    self.assertAnswer(made.metaType(), QMetaType.fromName(b'int'))
    self.assertAnswer(made.toBoolean(), True)
    self.assertAnswer(made.toInteger(), 3)
    self.assertAnswer(made.toDouble(), 3.0)
    self.assertAnswer(made.toString(), '3')
    self.assertAnswer(made.toVariant(), QVariant(3))
    #  QJSPrimitiveValue::QJSPrimitiveValue(double value)
    made = QJSPrimitiveValue(1.5)
    self.assertAnswer(made.type(), QJSPrimitiveValue.Type.Double)
    self.assertAnswer(made.metaType(), QMetaType.fromName(b'double'))
    self.assertAnswer(made.toBoolean(), True)
    self.assertAnswer(made.toInteger(), 1)
    self.assertAnswer(made.toDouble(), 1.5)
    self.assertAnswer(made.toString(), '1.5')
    self.assertAnswer(made.toVariant(), QVariant(1.5))
    made = QJSPrimitiveValue(0.25)
    self.assertAnswer(made.type(), QJSPrimitiveValue.Type.Double)
    self.assertAnswer(made.metaType(), QMetaType.fromName(b'double'))
    self.assertAnswer(made.toBoolean(), True)
    self.assertAnswer(made.toDouble(), 0.25)
    self.assertAnswer(made.toString(), '0.25')
    self.assertAnswer(made.toVariant(), QVariant(0.25))
    #  QJSPrimitiveValue::QJSPrimitiveValue(QString string)
    made = QJSPrimitiveValue('Hello World')
    self.assertAnswer(made.type(), QJSPrimitiveValue.Type.String)
    self.assertAnswer(made.metaType(), QMetaType.fromName(b'QString'))
    self.assertAnswer(made.toBoolean(), True)
    self.assertAnswer(made.toString(), 'Hello World')
    self.assertAnswer(made.toVariant(), QVariant('Hello World'))
    made = QJSPrimitiveValue('abcdefgh')
    self.assertAnswer(made.type(), QJSPrimitiveValue.Type.String)
    self.assertAnswer(made.metaType(), QMetaType.fromName(b'QString'))
    self.assertAnswer(made.toBoolean(), True)
    self.assertAnswer(made.toString(), 'abcdefgh')
    self.assertAnswer(made.toVariant(), QVariant('abcdefgh'))
    #  QJSPrimitiveValue::QJSPrimitiveValue(QMetaType type)
    made = QJSPrimitiveValue(QMetaType.fromName(b'QString'))
    self.assertAnswer(made.type(), QJSPrimitiveValue.Type.String)
    self.assertAnswer(made.metaType(), QMetaType.fromName(b'QString'))
    self.assertAnswer(made.toDouble(), 0.0)
    self.assertAnswer(made.toString(), '')
    self.assertAnswer(made.toVariant(), QVariant(''))
    made = QJSPrimitiveValue(QMetaType.fromName(b'int'))
    self.assertAnswer(made.type(), QJSPrimitiveValue.Type.Integer)
    self.assertAnswer(made.metaType(), QMetaType.fromName(b'int'))
    self.assertAnswer(made.toDouble(), 0.0)
    self.assertAnswer(made.toString(), '0')
    self.assertAnswer(made.toVariant(), QVariant(0))
    #  QJSPrimitiveValue::QJSPrimitiveValue(const QVariant &variant)
    made = QJSPrimitiveValue(QVariant(5))
    self.assertAnswer(made.type(), QJSPrimitiveValue.Type.Integer)
    self.assertAnswer(made.metaType(), QMetaType.fromName(b'int'))
    self.assertAnswer(made.toBoolean(), True)
    self.assertAnswer(made.toInteger(), 5)
    self.assertAnswer(made.toDouble(), 5.0)
    self.assertAnswer(made.toString(), '5')
    self.assertAnswer(made.toVariant(), QVariant(5))
    made = QJSPrimitiveValue(QVariant('12'))
    self.assertAnswer(made.type(), QJSPrimitiveValue.Type.String)
    self.assertAnswer(made.metaType(), QMetaType.fromName(b'QString'))
    self.assertAnswer(made.toBoolean(), True)
    self.assertAnswer(made.toInteger(), 12)
    self.assertAnswer(made.toDouble(), 12.0)
    self.assertAnswer(made.toString(), '12')
    self.assertAnswer(made.toVariant(), QVariant('12'))
    #  QJSPrimitiveValue::QJSPrimitiveValue(const QJSPrimitiveValue &other)
    made = QJSPrimitiveValue(other)
    made = QJSPrimitiveValue(one)

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  void *QJSPrimitiveValue::data()
    one.data()
    other.data()
