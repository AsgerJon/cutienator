"""
TestQQmlExpression asks each function of QQmlExpression what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication, QObject, QVariant
from cutienator.QtQml import QQmlContext, QQmlEngine, QQmlError
from cutienator.QtQml import QQmlExpression, QQmlScriptString

from tests.charon_test import CharonTest


class TestQQmlExpression(CharonTest):
  """The functions of QQmlExpression."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQmlExpression()
    self.other = QQmlExpression()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QQmlExpression::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QQmlExpression.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QQmlExpression.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QQmlExpression.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QQmlExpression.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QQmlExpression::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_engine(self) -> None:
    """What 'engine' answers."""
    one, other = self.one, self.other
    #  QQmlEngine *QQmlExpression::engine() const
    self.assertIsNone(one.engine())
    self.assertIsNone(other.engine())

  def test_context(self) -> None:
    """What 'context' answers."""
    one, other = self.one, self.other
    #  QQmlContext *QQmlExpression::context() const
    self.assertIsNone(one.context())
    self.assertIsNone(other.context())

  def test_expression(self) -> None:
    """What 'expression' answers."""
    one, other = self.one, self.other
    #  QString QQmlExpression::expression() const
    self.assertAnswer(one.expression(), '')
    self.assertAnswer(other.expression(), '')

  def test_notify_on_value_changed(self) -> None:
    """What 'notifyOnValueChanged' answers."""
    one, other = self.one, self.other
    #  bool QQmlExpression::notifyOnValueChanged() const
    self.assertAnswer(one.notifyOnValueChanged(), False)
    self.assertAnswer(other.notifyOnValueChanged(), False)

  def test_source_file(self) -> None:
    """What 'sourceFile' answers."""
    one, other = self.one, self.other
    #  QString QQmlExpression::sourceFile() const
    self.assertAnswer(one.sourceFile(), '')
    self.assertAnswer(other.sourceFile(), '')

  def test_line_number(self) -> None:
    """What 'lineNumber' answers."""
    one, other = self.one, self.other
    #  int QQmlExpression::lineNumber() const
    self.assertAnswer(one.lineNumber(), -1)
    self.assertAnswer(other.lineNumber(), -1)

  def test_column_number(self) -> None:
    """What 'columnNumber' answers."""
    one, other = self.one, self.other
    #  int QQmlExpression::columnNumber() const
    self.assertAnswer(one.columnNumber(), -1)
    self.assertAnswer(other.columnNumber(), -1)

  def test_scope_object(self) -> None:
    """What 'scopeObject' answers."""
    one, other = self.one, self.other
    #  QObject *QQmlExpression::scopeObject() const
    self.assertIsNone(one.scopeObject())
    self.assertIsNone(other.scopeObject())

  def test_has_error(self) -> None:
    """What 'hasError' answers."""
    one, other = self.one, self.other
    #  bool QQmlExpression::hasError() const
    self.assertAnswer(one.hasError(), False)
    self.assertAnswer(other.hasError(), False)

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  QQmlError QQmlExpression::error() const
    given = one.error()
    self.assertIs(type(given), QQmlError)
    given = other.error()
    self.assertIs(type(given), QQmlError)

  def test_set_expression(self) -> None:
    """What 'setExpression' answers."""
    one, other = self.one, self.other
    #  void QQmlExpression::setExpression(const QString &a0)
    one.setExpression('Hello World')
    self.assertAnswer(one.expression(), 'Hello World')
    other.setExpression('abcdefgh')
    self.assertAnswer(other.expression(), 'abcdefgh')

  def test_set_notify_on_value_changed(self) -> None:
    """What 'setNotifyOnValueChanged' answers."""
    one, other = self.one, self.other
    #  void QQmlExpression::setNotifyOnValueChanged(bool a0)
    one.setNotifyOnValueChanged(True)
    self.assertAnswer(one.notifyOnValueChanged(), True)
    other.setNotifyOnValueChanged(False)

  def test_set_source_location(self) -> None:
    """What 'setSourceLocation' answers."""
    one, other = self.one, self.other
    #  void QQmlExpression::setSourceLocation(const QString &fileName, int
    #      line, int column)
    one.setSourceLocation('Hello World', 2, 3)
    self.assertAnswer(one.sourceFile(), 'Hello World')
    self.assertAnswer(one.lineNumber(), 2)
    self.assertAnswer(one.columnNumber(), 3)
    other.setSourceLocation('abcdefgh', 3, 5)
    self.assertAnswer(other.sourceFile(), 'abcdefgh')
    self.assertAnswer(other.lineNumber(), 3)
    self.assertAnswer(other.columnNumber(), 5)
    one.setSourceLocation('Hello World', 2)
    self.assertAnswer(one.columnNumber(), -1)

  def test_made(self) -> None:
    """What a new QQmlExpression answers."""
    #  QQmlExpression::QQmlExpression()
    made = QQmlExpression()
    #  QQmlExpression::QQmlExpression(QQmlContext *a0, QObject *a1, const
    #      QString &a2, QObject *a3)
    a03 = QQmlContext(QQmlEngine())
    a13 = QObject()
    a3 = QObject()
    made = QQmlExpression(a03, a13, 'Hello World', a3)
    self.assertAnswer(made.expression(), 'Hello World')
    a04 = QQmlContext(QQmlEngine())
    a14 = QObject()
    a32 = QObject()
    made = QQmlExpression(a04, a14, 'abcdefgh', a32)
    self.assertAnswer(made.expression(), 'abcdefgh')
    a05 = QQmlContext(QQmlEngine())
    a15 = QObject()
    made = QQmlExpression(a05, a15, 'Hello World')
    self.assertAnswer(made.expression(), 'Hello World')
    #  QQmlExpression::QQmlExpression(const QQmlScriptString &a0, QQmlContext
    #      *a1, QObject *a2, QObject *a3)
    a16 = QQmlContext(QQmlEngine())
    a2 = QObject()
    a33 = QObject()
    made = QQmlExpression(QQmlScriptString(), a16, a2, a33)
    a17 = QQmlContext(QQmlEngine())
    a22 = QObject()
    a34 = QObject()
    made = QQmlExpression(QQmlScriptString(), a17, a22, a34)
    made = QQmlExpression(QQmlScriptString())
    a18 = QQmlContext(QQmlEngine())
    made = QQmlExpression(QQmlScriptString(), a18)
    a19 = QQmlContext(QQmlEngine())
    a23 = QObject()
    made = QQmlExpression(QQmlScriptString(), a19, a23)

  def test_clear_error(self) -> None:
    """What 'clearError' answers."""
    one, other = self.one, self.other
    #  void QQmlExpression::clearError()
    one.clearError()
    other.clearError()

  def test_evaluate(self) -> None:
    """What 'evaluate' answers."""
    one, other = self.one, self.other
    #  QVariant QQmlExpression::evaluate(bool *valueIsUndefined)
    self.assertAnswer(one.evaluate(), (QVariant(), False))
    self.assertAnswer(other.evaluate(), (QVariant(), False))

  def test_value_changed(self) -> None:
    """What 'valueChanged' answers."""
    one, other = self.one, self.other
    #  void QQmlExpression::valueChanged()
    self.assertEmits(one.valueChanged, (), ())
    self.assertEmits(other.valueChanged, (), ())
