"""
TestQJSManagedValue asks each function of QJSManagedValue what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QDateTime, QRegularExpression, QStringList
from cutienator.QtCore import QUrl, QVariant
from cutienator.QtQml import QJSManagedValue, QJSPrimitiveValue, QJSValue

from tests.charon_test import CharonTest


class TestQJSManagedValue(CharonTest):
  """The functions of QJSManagedValue."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QJSManagedValue()
    self.other = QJSManagedValue()

  def test_engine(self) -> None:
    """What 'engine' answers."""
    one, other = self.one, self.other
    #  QJSEngine *QJSManagedValue::engine() const
    self.assertIsNone(one.engine())
    self.assertIsNone(other.engine())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  Type QJSManagedValue::type() const
    self.assertAnswer(one.type(), QJSManagedValue.Type.Undefined)
    self.assertAnswer(other.type(), QJSManagedValue.Type.Undefined)

  def test_is_undefined(self) -> None:
    """What 'isUndefined' answers."""
    one, other = self.one, self.other
    #  bool QJSManagedValue::isUndefined() const
    self.assertAnswer(one.isUndefined(), True)
    self.assertAnswer(other.isUndefined(), True)

  def test_is_boolean(self) -> None:
    """What 'isBoolean' answers."""
    one, other = self.one, self.other
    #  bool QJSManagedValue::isBoolean() const
    self.assertAnswer(one.isBoolean(), False)
    self.assertAnswer(other.isBoolean(), False)

  def test_is_number(self) -> None:
    """What 'isNumber' answers."""
    one, other = self.one, self.other
    #  bool QJSManagedValue::isNumber() const
    self.assertAnswer(one.isNumber(), False)
    self.assertAnswer(other.isNumber(), False)

  def test_is_string(self) -> None:
    """What 'isString' answers."""
    one, other = self.one, self.other
    #  bool QJSManagedValue::isString() const
    self.assertAnswer(one.isString(), False)
    self.assertAnswer(other.isString(), False)

  def test_is_object(self) -> None:
    """What 'isObject' answers."""
    one, other = self.one, self.other
    #  bool QJSManagedValue::isObject() const
    self.assertAnswer(one.isObject(), False)
    self.assertAnswer(other.isObject(), False)

  def test_is_symbol(self) -> None:
    """What 'isSymbol' answers."""
    one, other = self.one, self.other
    #  bool QJSManagedValue::isSymbol() const
    self.assertAnswer(one.isSymbol(), False)
    self.assertAnswer(other.isSymbol(), False)

  def test_is_function(self) -> None:
    """What 'isFunction' answers."""
    one, other = self.one, self.other
    #  bool QJSManagedValue::isFunction() const
    self.assertAnswer(one.isFunction(), False)
    self.assertAnswer(other.isFunction(), False)

  def test_is_integer(self) -> None:
    """What 'isInteger' answers."""
    one, other = self.one, self.other
    #  bool QJSManagedValue::isInteger() const
    self.assertAnswer(one.isInteger(), False)
    self.assertAnswer(other.isInteger(), False)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QJSManagedValue::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)

  def test_is_regular_expression(self) -> None:
    """What 'isRegularExpression' answers."""
    one, other = self.one, self.other
    #  bool QJSManagedValue::isRegularExpression() const
    self.assertAnswer(one.isRegularExpression(), False)
    self.assertAnswer(other.isRegularExpression(), False)

  def test_is_array(self) -> None:
    """What 'isArray' answers."""
    one, other = self.one, self.other
    #  bool QJSManagedValue::isArray() const
    self.assertAnswer(one.isArray(), False)
    self.assertAnswer(other.isArray(), False)

  def test_is_url(self) -> None:
    """What 'isUrl' answers."""
    one, other = self.one, self.other
    #  bool QJSManagedValue::isUrl() const
    self.assertAnswer(one.isUrl(), False)
    self.assertAnswer(other.isUrl(), False)

  def test_is_variant(self) -> None:
    """What 'isVariant' answers."""
    one, other = self.one, self.other
    #  bool QJSManagedValue::isVariant() const
    self.assertAnswer(one.isVariant(), False)
    self.assertAnswer(other.isVariant(), False)

  def test_is_qobject(self) -> None:
    """What 'isQObject' answers."""
    one, other = self.one, self.other
    #  bool QJSManagedValue::isQObject() const
    self.assertAnswer(one.isQObject(), False)
    self.assertAnswer(other.isQObject(), False)

  def test_is_qmeta_object(self) -> None:
    """What 'isQMetaObject' answers."""
    one, other = self.one, self.other
    #  bool QJSManagedValue::isQMetaObject() const
    self.assertAnswer(one.isQMetaObject(), False)
    self.assertAnswer(other.isQMetaObject(), False)

  def test_is_date(self) -> None:
    """What 'isDate' answers."""
    one, other = self.one, self.other
    #  bool QJSManagedValue::isDate() const
    self.assertAnswer(one.isDate(), False)
    self.assertAnswer(other.isDate(), False)

  def test_is_error(self) -> None:
    """What 'isError' answers."""
    one, other = self.one, self.other
    #  bool QJSManagedValue::isError() const
    self.assertAnswer(one.isError(), False)
    self.assertAnswer(other.isError(), False)

  def test_is_js_meta_type(self) -> None:
    """What 'isJsMetaType' answers."""
    one, other = self.one, self.other
    #  bool QJSManagedValue::isJsMetaType() const
    self.assertAnswer(one.isJsMetaType(), False)
    self.assertAnswer(other.isJsMetaType(), False)

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QJSManagedValue::toString() const
    self.assertAnswer(one.toString(), 'undefined')
    self.assertAnswer(other.toString(), 'undefined')

  def test_to_number(self) -> None:
    """What 'toNumber' answers."""
    one, other = self.one, self.other
    #  double QJSManagedValue::toNumber() const
    self.assertAnswer(one.toNumber(), 0.0)
    self.assertAnswer(other.toNumber(), 0.0)

  def test_to_boolean(self) -> None:
    """What 'toBoolean' answers."""
    one, other = self.one, self.other
    #  bool QJSManagedValue::toBoolean() const
    self.assertAnswer(one.toBoolean(), False)
    self.assertAnswer(other.toBoolean(), False)

  def test_to_primitive(self) -> None:
    """What 'toPrimitive' answers."""
    one, other = self.one, self.other
    #  QJSPrimitiveValue QJSManagedValue::toPrimitive() const
    given = one.toPrimitive()
    self.assertIs(type(given), QJSPrimitiveValue)
    given = other.toPrimitive()
    self.assertIs(type(given), QJSPrimitiveValue)

  def test_to_jsvalue(self) -> None:
    """What 'toJSValue' answers."""
    one, other = self.one, self.other
    #  QJSValue QJSManagedValue::toJSValue() const
    given = one.toJSValue()
    self.assertIs(type(given), QJSValue)
    given = other.toJSValue()
    self.assertIs(type(given), QJSValue)

  def test_to_variant(self) -> None:
    """What 'toVariant' answers."""
    one, other = self.one, self.other
    #  QVariant QJSManagedValue::toVariant() const
    self.assertAnswer(one.toVariant(), QVariant())
    self.assertAnswer(other.toVariant(), QVariant())

  def test_to_integer(self) -> None:
    """What 'toInteger' answers."""
    one, other = self.one, self.other
    #  int QJSManagedValue::toInteger() const
    self.assertAnswer(one.toInteger(), 0)
    self.assertAnswer(other.toInteger(), 0)

  def test_to_regular_expression(self) -> None:
    """What 'toRegularExpression' answers."""
    one, other = self.one, self.other
    #  QRegularExpression QJSManagedValue::toRegularExpression() const
    self.assertAnswer(
        one.toRegularExpression(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        other.toRegularExpression(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))

  def test_to_url(self) -> None:
    """What 'toUrl' answers."""
    one, other = self.one, self.other
    #  QUrl QJSManagedValue::toUrl() const
    self.assertAnswer(one.toUrl(), QUrl())
    self.assertAnswer(other.toUrl(), QUrl())

  def test_to_qobject(self) -> None:
    """What 'toQObject' answers."""
    one, other = self.one, self.other
    #  QObject *QJSManagedValue::toQObject() const
    self.assertIsNone(one.toQObject())
    self.assertIsNone(other.toQObject())

  def test_to_qmeta_object(self) -> None:
    """What 'toQMetaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QJSManagedValue::toQMetaObject() const
    self.assertIsNone(one.toQMetaObject())
    self.assertIsNone(other.toQMetaObject())

  def test_to_date_time(self) -> None:
    """What 'toDateTime' answers."""
    one, other = self.one, self.other
    #  QDateTime QJSManagedValue::toDateTime() const
    self.assertAnswer(one.toDateTime(), QDateTime())
    self.assertAnswer(other.toDateTime(), QDateTime())

  def test_has_property(self) -> None:
    """What 'hasProperty' answers."""
    one, other = self.one, self.other
    #  bool QJSManagedValue::hasProperty(const QString &name) const
    self.assertAnswer(one.hasProperty('Hello World'), False)
    self.assertAnswer(other.hasProperty('abcdefgh'), False)
    self.assertAnswer(one.hasProperty('x=1; y=2'), False)
    self.assertAnswer(other.hasProperty('Hello World'), False)
    #  bool QJSManagedValue::hasProperty(quint32 arrayIndex) const
    self.assertAnswer(one.hasProperty(2), False)
    self.assertAnswer(other.hasProperty(3), False)
    self.assertAnswer(one.hasProperty(5), False)
    self.assertAnswer(other.hasProperty(7), False)

  def test_has_own_property(self) -> None:
    """What 'hasOwnProperty' answers."""
    one, other = self.one, self.other
    #  bool QJSManagedValue::hasOwnProperty(const QString &name) const
    self.assertAnswer(one.hasOwnProperty('Hello World'), False)
    self.assertAnswer(other.hasOwnProperty('abcdefgh'), False)
    self.assertAnswer(one.hasOwnProperty('x=1; y=2'), False)
    self.assertAnswer(other.hasOwnProperty('Hello World'), False)
    #  bool QJSManagedValue::hasOwnProperty(quint32 arrayIndex) const
    self.assertAnswer(one.hasOwnProperty(2), False)
    self.assertAnswer(other.hasOwnProperty(3), False)
    self.assertAnswer(one.hasOwnProperty(5), False)
    self.assertAnswer(other.hasOwnProperty(7), False)

  def test_property(self) -> None:
    """What 'property' answers."""
    one, other = self.one, self.other
    #  QJSValue QJSManagedValue::property(const QString &name) const
    given = one.property('Hello World')
    self.assertIs(type(given), QJSValue)
    given = other.property('abcdefgh')
    self.assertIs(type(given), QJSValue)
    #  QJSValue QJSManagedValue::property(quint32 arrayIndex) const
    given = one.property(2)
    self.assertIs(type(given), QJSValue)
    given = other.property(3)
    self.assertIs(type(given), QJSValue)

  def test_js_meta_members(self) -> None:
    """What 'jsMetaMembers' answers."""
    one, other = self.one, self.other
    #  QStringList QJSManagedValue::jsMetaMembers() const
    self.assertAnswer(one.jsMetaMembers(), QStringList([]))
    self.assertAnswer(other.jsMetaMembers(), QStringList([]))

  def test_set_prototype(self) -> None:
    """What 'setPrototype' answers."""
    one, other = self.one, self.other
    #  void QJSManagedValue::setPrototype(const QJSManagedValue &prototype)
    one.setPrototype(other)
    other.setPrototype(one)

  def test_made(self) -> None:
    """What a new QJSManagedValue answers."""
    #  QJSManagedValue::QJSManagedValue()
    made = QJSManagedValue()

  def test_delete_property(self) -> None:
    """What 'deleteProperty' answers."""
    one, other = self.one, self.other
    #  bool QJSManagedValue::deleteProperty(quint32 arrayIndex)
    self.assertAnswer(one.deleteProperty(2), False)
    self.assertAnswer(other.deleteProperty(3), False)
    self.assertAnswer(one.deleteProperty(5), False)
    self.assertAnswer(other.deleteProperty(7), False)

  def test_js_meta_type(self) -> None:
    """What 'jsMetaType' answers."""
    one, other = self.one, self.other
    #  QJSManagedValue QJSManagedValue::jsMetaType() const
    given = one.jsMetaType()
    self.assertIs(type(given), QJSManagedValue)
    given = other.jsMetaType()
    self.assertIs(type(given), QJSManagedValue)

  def test_prototype(self) -> None:
    """What 'prototype' answers."""
    one, other = self.one, self.other
    #  QJSManagedValue QJSManagedValue::prototype() const
    given = one.prototype()
    self.assertIs(type(given), QJSManagedValue)
    given = other.prototype()
    self.assertIs(type(given), QJSManagedValue)
