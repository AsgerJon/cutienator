"""
TestQJSValue asks each function of QJSValue what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication, QDateTime, QLatin1String
from cutienator.QtCore import QList, QVariant
from cutienator.QtQml import QJSPrimitiveValue, QJSValue

from tests.charon_test import CharonTest


class TestQJSValue(CharonTest):
  """The functions of QJSValue."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QJSValue(QJSValue.SpecialValue.UndefinedValue)
    self.other = QJSValue()

  def test_is_bool(self) -> None:
    """What 'isBool' answers."""
    one, other = self.one, self.other
    #  bool QJSValue::isBool() const
    self.assertAnswer(one.isBool(), False)
    self.assertAnswer(other.isBool(), False)

  def test_is_number(self) -> None:
    """What 'isNumber' answers."""
    one, other = self.one, self.other
    #  bool QJSValue::isNumber() const
    self.assertAnswer(one.isNumber(), False)
    self.assertAnswer(other.isNumber(), False)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QJSValue::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)

  def test_is_string(self) -> None:
    """What 'isString' answers."""
    one, other = self.one, self.other
    #  bool QJSValue::isString() const
    self.assertAnswer(one.isString(), False)
    self.assertAnswer(other.isString(), False)

  def test_is_undefined(self) -> None:
    """What 'isUndefined' answers."""
    one, other = self.one, self.other
    #  bool QJSValue::isUndefined() const
    self.assertAnswer(one.isUndefined(), True)
    self.assertAnswer(other.isUndefined(), True)

  def test_is_variant(self) -> None:
    """What 'isVariant' answers."""
    one, other = self.one, self.other
    #  bool QJSValue::isVariant() const
    self.assertAnswer(one.isVariant(), False)
    self.assertAnswer(other.isVariant(), False)

  def test_is_qobject(self) -> None:
    """What 'isQObject' answers."""
    one, other = self.one, self.other
    #  bool QJSValue::isQObject() const
    self.assertAnswer(one.isQObject(), False)
    self.assertAnswer(other.isQObject(), False)

  def test_is_qmeta_object(self) -> None:
    """What 'isQMetaObject' answers."""
    one, other = self.one, self.other
    #  bool QJSValue::isQMetaObject() const
    self.assertAnswer(one.isQMetaObject(), False)
    self.assertAnswer(other.isQMetaObject(), False)

  def test_is_object(self) -> None:
    """What 'isObject' answers."""
    one, other = self.one, self.other
    #  bool QJSValue::isObject() const
    self.assertAnswer(one.isObject(), False)
    self.assertAnswer(other.isObject(), False)

  def test_is_date(self) -> None:
    """What 'isDate' answers."""
    one, other = self.one, self.other
    #  bool QJSValue::isDate() const
    self.assertAnswer(one.isDate(), False)
    self.assertAnswer(other.isDate(), False)

  def test_is_reg_exp(self) -> None:
    """What 'isRegExp' answers."""
    one, other = self.one, self.other
    #  bool QJSValue::isRegExp() const
    self.assertAnswer(one.isRegExp(), False)
    self.assertAnswer(other.isRegExp(), False)

  def test_is_array(self) -> None:
    """What 'isArray' answers."""
    one, other = self.one, self.other
    #  bool QJSValue::isArray() const
    self.assertAnswer(one.isArray(), False)
    self.assertAnswer(other.isArray(), False)

  def test_is_error(self) -> None:
    """What 'isError' answers."""
    one, other = self.one, self.other
    #  bool QJSValue::isError() const
    self.assertAnswer(one.isError(), False)
    self.assertAnswer(other.isError(), False)

  def test_is_url(self) -> None:
    """What 'isUrl' answers."""
    one, other = self.one, self.other
    #  bool QJSValue::isUrl() const
    self.assertAnswer(one.isUrl(), False)
    self.assertAnswer(other.isUrl(), False)

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QJSValue::toString() const
    self.assertAnswer(one.toString(), 'undefined')
    self.assertAnswer(other.toString(), 'undefined')

  def test_to_number(self) -> None:
    """What 'toNumber' answers."""
    one, other = self.one, self.other
    #  double QJSValue::toNumber() const
    self.assertAnswer(one.toNumber(), float('nan'))
    self.assertAnswer(other.toNumber(), float('nan'))

  def test_to_int(self) -> None:
    """What 'toInt' answers."""
    one, other = self.one, self.other
    #  qint32 QJSValue::toInt() const
    self.assertAnswer(one.toInt(), 0)
    self.assertAnswer(other.toInt(), 0)

  def test_to_uint(self) -> None:
    """What 'toUInt' answers."""
    one, other = self.one, self.other
    #  quint32 QJSValue::toUInt() const
    self.assertAnswer(one.toUInt(), 0)
    self.assertAnswer(other.toUInt(), 0)

  def test_to_bool(self) -> None:
    """What 'toBool' answers."""
    one, other = self.one, self.other
    #  bool QJSValue::toBool() const
    self.assertAnswer(one.toBool(), False)
    self.assertAnswer(other.toBool(), False)

  def test_to_variant(self) -> None:
    """What 'toVariant' answers."""
    one, other = self.one, self.other
    #  QVariant QJSValue::toVariant() const
    self.assertAnswer(one.toVariant(), QVariant())
    self.assertAnswer(other.toVariant(), QVariant())
    #  QVariant QJSValue::toVariant(ObjectConversionBehavior behavior) const
    self.assertAnswer(
        one.toVariant(QJSValue.ObjectConversionBehavior.RetainJSObjects),
        QVariant())
    self.assertAnswer(
        other.toVariant(QJSValue.ObjectConversionBehavior.RetainJSObjects),
        QVariant())

  def test_to_primitive(self) -> None:
    """What 'toPrimitive' answers."""
    one, other = self.one, self.other
    #  QJSPrimitiveValue QJSValue::toPrimitive() const
    given = one.toPrimitive()
    self.assertIs(type(given), QJSPrimitiveValue)
    given = other.toPrimitive()
    self.assertIs(type(given), QJSPrimitiveValue)

  def test_to_qobject(self) -> None:
    """What 'toQObject' answers."""
    one, other = self.one, self.other
    #  QObject *QJSValue::toQObject() const
    self.assertIsNone(one.toQObject())
    self.assertIsNone(other.toQObject())

  def test_to_qmeta_object(self) -> None:
    """What 'toQMetaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QJSValue::toQMetaObject() const
    self.assertIsNone(one.toQMetaObject())
    self.assertIsNone(other.toQMetaObject())

  def test_to_date_time(self) -> None:
    """What 'toDateTime' answers."""
    one, other = self.one, self.other
    #  QDateTime QJSValue::toDateTime() const
    self.assertAnswer(one.toDateTime(), QDateTime())
    self.assertAnswer(other.toDateTime(), QDateTime())

  def test_equals(self) -> None:
    """What 'equals' answers."""
    one, other = self.one, self.other
    #  bool QJSValue::equals(const QJSValue &other) const
    self.assertAnswer(one.equals(other), True)
    self.assertAnswer(other.equals(one), True)
    self.assertAnswer(one.equals(one), True)
    self.assertAnswer(
        other.equals(QJSValue(QJSValue.SpecialValue.UndefinedValue)), True)

  def test_strictly_equals(self) -> None:
    """What 'strictlyEquals' answers."""
    one, other = self.one, self.other
    #  bool QJSValue::strictlyEquals(const QJSValue &other) const
    self.assertAnswer(one.strictlyEquals(other), True)
    self.assertAnswer(other.strictlyEquals(one), True)
    self.assertAnswer(one.strictlyEquals(one), True)
    self.assertAnswer(
        other.strictlyEquals(QJSValue(QJSValue.SpecialValue.UndefinedValue)),
        True)

  def test_prototype(self) -> None:
    """What 'prototype' answers."""
    one, other = self.one, self.other
    #  QJSValue QJSValue::prototype() const
    given = one.prototype()
    self.assertIs(type(given), QJSValue)
    given = other.prototype()
    self.assertIs(type(given), QJSValue)

  def test_property(self) -> None:
    """What 'property' answers."""
    one, other = self.one, self.other
    #  QJSValue QJSValue::property(const QString &name) const
    given = one.property('Hello World')
    self.assertIs(type(given), QJSValue)
    given = other.property('abcdefgh')
    self.assertIs(type(given), QJSValue)
    #  QJSValue QJSValue::property(quint32 arrayIndex) const
    given = one.property(2)
    self.assertIs(type(given), QJSValue)
    given = other.property(3)
    self.assertIs(type(given), QJSValue)

  def test_has_property(self) -> None:
    """What 'hasProperty' answers."""
    one, other = self.one, self.other
    #  bool QJSValue::hasProperty(const QString &name) const
    self.assertAnswer(one.hasProperty('Hello World'), False)
    self.assertAnswer(other.hasProperty('abcdefgh'), False)
    self.assertAnswer(one.hasProperty('x=1; y=2'), False)
    self.assertAnswer(other.hasProperty('Hello World'), False)

  def test_has_own_property(self) -> None:
    """What 'hasOwnProperty' answers."""
    one, other = self.one, self.other
    #  bool QJSValue::hasOwnProperty(const QString &name) const
    self.assertAnswer(one.hasOwnProperty('Hello World'), False)
    self.assertAnswer(other.hasOwnProperty('abcdefgh'), False)
    self.assertAnswer(one.hasOwnProperty('x=1; y=2'), False)
    self.assertAnswer(other.hasOwnProperty('Hello World'), False)

  def test_is_callable(self) -> None:
    """What 'isCallable' answers."""
    one, other = self.one, self.other
    #  bool QJSValue::isCallable() const
    self.assertAnswer(one.isCallable(), False)
    self.assertAnswer(other.isCallable(), False)

  def test_call(self) -> None:
    """What 'call' answers."""
    one, other = self.one, self.other
    #  QJSValue QJSValue::call(const QJSValueList &args) const
    given = one.call(
        QList[QJSValue](
            [
                QJSValue(QJSValue.SpecialValue.UndefinedValue),
                QJSValue(),
                QJSValue(QJSValue.SpecialValue.UndefinedValue)]))
    self.assertIs(type(given), QJSValue)
    given = other.call(
        QList[QJSValue](
            [
                QJSValue(),
                QJSValue(QJSValue.SpecialValue.UndefinedValue),
                QJSValue()]))
    self.assertIs(type(given), QJSValue)
    given = one.call()
    self.assertIs(type(given), QJSValue)

  def test_call_with_instance(self) -> None:
    """What 'callWithInstance' answers."""
    one, other = self.one, self.other
    #  QJSValue QJSValue::callWithInstance(const QJSValue &instance, const
    #      QJSValueList &args) const
    given = one.callWithInstance(
        other,
        QList[QJSValue](
            [
                QJSValue(QJSValue.SpecialValue.UndefinedValue),
                QJSValue(),
                QJSValue(QJSValue.SpecialValue.UndefinedValue)]))
    self.assertIs(type(given), QJSValue)
    given = other.callWithInstance(
        one,
        QList[QJSValue](
            [
                QJSValue(),
                QJSValue(QJSValue.SpecialValue.UndefinedValue),
                QJSValue()]))
    self.assertIs(type(given), QJSValue)
    given = one.callWithInstance(other)
    self.assertIs(type(given), QJSValue)

  def test_call_as_constructor(self) -> None:
    """What 'callAsConstructor' answers."""
    one, other = self.one, self.other
    #  QJSValue QJSValue::callAsConstructor(const QJSValueList &args) const
    given = one.callAsConstructor(
        QList[QJSValue](
            [
                QJSValue(QJSValue.SpecialValue.UndefinedValue),
                QJSValue(),
                QJSValue(QJSValue.SpecialValue.UndefinedValue)]))
    self.assertIs(type(given), QJSValue)
    given = other.callAsConstructor(
        QList[QJSValue](
            [
                QJSValue(),
                QJSValue(QJSValue.SpecialValue.UndefinedValue),
                QJSValue()]))
    self.assertIs(type(given), QJSValue)
    given = one.callAsConstructor()
    self.assertIs(type(given), QJSValue)

  def test_error_type(self) -> None:
    """What 'errorType' answers."""
    one, other = self.one, self.other
    #  ErrorType QJSValue::errorType() const
    self.assertAnswer(one.errorType(), QJSValue.ErrorType.NoError)
    self.assertAnswer(other.errorType(), QJSValue.ErrorType.NoError)

  def test_set_prototype(self) -> None:
    """What 'setPrototype' answers."""
    one, other = self.one, self.other
    #  void QJSValue::setPrototype(const QJSValue &prototype)
    one.setPrototype(other)
    other.setPrototype(one)

  def test_set_property(self) -> None:
    """What 'setProperty' answers."""
    one, other = self.one, self.other
    #  void QJSValue::setProperty(const QString &name, const QJSValue &value)
    one.setProperty('Hello World', other)
    other.setProperty('abcdefgh', one)
    #  void QJSValue::setProperty(quint32 arrayIndex, const QJSValue &value)
    one.setProperty(2, other)
    other.setProperty(3, one)

  def test_made(self) -> None:
    """What a new QJSValue answers."""
    one, other = self.one, self.other
    #  QJSValue::QJSValue(SpecialValue value)
    made = QJSValue(QJSValue.SpecialValue.UndefinedValue)
    made = QJSValue(QJSValue.SpecialValue.UndefinedValue)
    made = QJSValue()
    #  QJSValue::QJSValue(const QJSValue &other)
    made = QJSValue(other)
    made = QJSValue(one)
    #  QJSValue::QJSValue(bool value)
    made = QJSValue(True)
    self.assertAnswer(made.isBool(), True)
    self.assertAnswer(made.isUndefined(), False)
    self.assertAnswer(made.toString(), 'true')
    self.assertAnswer(made.toNumber(), 1.0)
    self.assertAnswer(made.toInt(), 1)
    self.assertAnswer(made.toUInt(), 1)
    self.assertAnswer(made.toBool(), True)
    self.assertAnswer(made.toVariant(), QVariant(True))
    made = QJSValue(False)
    self.assertAnswer(made.isBool(), True)
    self.assertAnswer(made.isUndefined(), False)
    self.assertAnswer(made.toString(), 'false')
    self.assertAnswer(made.toNumber(), 0.0)
    self.assertAnswer(made.toVariant(), QVariant(False))
    #  QJSValue::QJSValue(int value)
    made = QJSValue(2)
    self.assertAnswer(made.isNumber(), True)
    self.assertAnswer(made.isUndefined(), False)
    self.assertAnswer(made.toString(), '2')
    self.assertAnswer(made.toNumber(), 2.0)
    self.assertAnswer(made.toInt(), 2)
    self.assertAnswer(made.toUInt(), 2)
    self.assertAnswer(made.toBool(), True)
    self.assertAnswer(made.toVariant(), QVariant(2))
    made = QJSValue(3)
    self.assertAnswer(made.isNumber(), True)
    self.assertAnswer(made.isUndefined(), False)
    self.assertAnswer(made.toString(), '3')
    self.assertAnswer(made.toNumber(), 3.0)
    self.assertAnswer(made.toInt(), 3)
    self.assertAnswer(made.toUInt(), 3)
    self.assertAnswer(made.toBool(), True)
    self.assertAnswer(made.toVariant(), QVariant(3))
    #  QJSValue::QJSValue(double value)
    made = QJSValue(1.5)
    self.assertAnswer(made.isNumber(), True)
    self.assertAnswer(made.isUndefined(), False)
    self.assertAnswer(made.toString(), '1.5')
    self.assertAnswer(made.toNumber(), 1.5)
    self.assertAnswer(made.toInt(), 1)
    self.assertAnswer(made.toUInt(), 1)
    self.assertAnswer(made.toBool(), True)
    self.assertAnswer(made.toVariant(), QVariant(1.5))
    made = QJSValue(0.25)
    self.assertAnswer(made.isNumber(), True)
    self.assertAnswer(made.isUndefined(), False)
    self.assertAnswer(made.toString(), '0.25')
    self.assertAnswer(made.toNumber(), 0.25)
    self.assertAnswer(made.toBool(), True)
    self.assertAnswer(made.toVariant(), QVariant(0.25))
    #  QJSValue::QJSValue(const QString &value)
    made = QJSValue('Hello World')
    self.assertAnswer(made.isString(), True)
    self.assertAnswer(made.isUndefined(), False)
    self.assertAnswer(made.toString(), 'Hello World')
    self.assertAnswer(made.toBool(), True)
    self.assertAnswer(made.toVariant(), QVariant('Hello World'))
    made = QJSValue('abcdefgh')
    self.assertAnswer(made.isString(), True)
    self.assertAnswer(made.isUndefined(), False)
    self.assertAnswer(made.toString(), 'abcdefgh')
    self.assertAnswer(made.toBool(), True)
    self.assertAnswer(made.toVariant(), QVariant('abcdefgh'))
    #  QJSValue::QJSValue(const QLatin1String &value)
    made = QJSValue(QLatin1String('Hello World'))
    self.assertAnswer(made.isString(), True)
    self.assertAnswer(made.isUndefined(), False)
    self.assertAnswer(made.toString(), 'Hello World')
    self.assertAnswer(made.toBool(), True)
    self.assertAnswer(made.toVariant(), QVariant('Hello World'))
    made = QJSValue(QLatin1String('abcdefgh'))
    self.assertAnswer(made.isString(), True)
    self.assertAnswer(made.isUndefined(), False)
    self.assertAnswer(made.toString(), 'abcdefgh')
    self.assertAnswer(made.toBool(), True)
    self.assertAnswer(made.toVariant(), QVariant('abcdefgh'))
    #  QJSValue::QJSValue(const char *str)
    made = QJSValue('Hello World')
    self.assertAnswer(made.isString(), True)
    self.assertAnswer(made.isUndefined(), False)
    self.assertAnswer(made.toString(), 'Hello World')
    self.assertAnswer(made.toBool(), True)
    self.assertAnswer(made.toVariant(), QVariant('Hello World'))
    made = QJSValue('abcdefgh')
    self.assertAnswer(made.isString(), True)
    self.assertAnswer(made.isUndefined(), False)
    self.assertAnswer(made.toString(), 'abcdefgh')
    self.assertAnswer(made.toBool(), True)
    self.assertAnswer(made.toVariant(), QVariant('abcdefgh'))
