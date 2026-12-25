"""
TestQJSEngine asks each function of QJSEngine what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication, QObject, QStringList
from cutienator.QtCore import QVariant
from cutienator.QtQml import QJSEngine, QJSValue

from tests.charon_test import CharonTest


class TestQJSEngine(CharonTest):
  """The functions of QJSEngine."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QJSEngine()
    self.other = QJSEngine()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QJSEngine::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QJSEngine.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QJSEngine.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QJSEngine.tr('Hello World'), 'Hello World')
    self.assertAnswer(QJSEngine.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_object_ownership(self) -> None:
    """What 'objectOwnership' answers."""
    #  ObjectOwnership QJSEngine::objectOwnership(QObject *a0)
    a0 = QObject()
    self.assertAnswer(
        QJSEngine.objectOwnership(a0),
        QJSEngine.ObjectOwnership.CppOwnership)
    a02 = QObject()
    self.assertAnswer(
        QJSEngine.objectOwnership(a02),
        QJSEngine.ObjectOwnership.CppOwnership)

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QJSEngine::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_global_object(self) -> None:
    """What 'globalObject' answers."""
    one, other = self.one, self.other
    #  QJSValue QJSEngine::globalObject() const
    given = one.globalObject()
    self.assertIs(type(given), QJSValue)
    self.assertAnswer(given.isUndefined(), False)
    self.assertAnswer(given.isObject(), True)
    self.assertAnswer(given.toString(), '[object Object]')
    self.assertAnswer(given.toBool(), True)
    given = other.globalObject()
    self.assertIs(type(given), QJSValue)
    self.assertAnswer(given.isUndefined(), False)
    self.assertAnswer(given.isObject(), True)
    self.assertAnswer(given.toString(), '[object Object]')
    self.assertAnswer(given.toBool(), True)

  def test_is_interrupted(self) -> None:
    """What 'isInterrupted' answers."""
    one, other = self.one, self.other
    #  bool QJSEngine::isInterrupted() const
    self.assertAnswer(one.isInterrupted(), False)
    self.assertAnswer(other.isInterrupted(), False)

  def test_has_error(self) -> None:
    """What 'hasError' answers."""
    one, other = self.one, self.other
    #  bool QJSEngine::hasError() const
    self.assertAnswer(one.hasError(), False)
    self.assertAnswer(other.hasError(), False)

  def test_ui_language(self) -> None:
    """What 'uiLanguage' answers."""
    one, other = self.one, self.other
    #  QString QJSEngine::uiLanguage() const
    self.assertAnswer(one.uiLanguage(), '')
    self.assertAnswer(other.uiLanguage(), '')

  def test_set_interrupted(self) -> None:
    """What 'setInterrupted' answers."""
    one, other = self.one, self.other
    #  void QJSEngine::setInterrupted(bool interrupted)
    one.setInterrupted(True)
    self.assertAnswer(one.isInterrupted(), True)
    other.setInterrupted(False)

  def test_set_ui_language(self) -> None:
    """What 'setUiLanguage' answers."""
    one, other = self.one, self.other
    #  void QJSEngine::setUiLanguage(const QString &language)
    one.setUiLanguage('Hello World')
    self.assertAnswer(one.uiLanguage(), 'Hello World')
    other.setUiLanguage('abcdefgh')
    self.assertAnswer(other.uiLanguage(), 'abcdefgh')

  def test_made(self) -> None:
    """What a new QJSEngine answers."""
    #  QJSEngine::QJSEngine()
    made = QJSEngine()
    #  QJSEngine::QJSEngine(QObject *parent)
    parent3 = QObject()
    made = QJSEngine(parent3)
    parent4 = QObject()
    made = QJSEngine(parent4)

  def test_evaluate(self) -> None:
    """What 'evaluate' answers."""
    one, other = self.one, self.other
    #  QJSValue QJSEngine::evaluate(const QString &program, const QString
    #      &fileName, int lineNumber, QStringList *exceptionStackTrace)
    exceptionStackTrace = QStringList(
        ['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op'])
    given = one.evaluate('Hello World', 'abcdefgh', 2, exceptionStackTrace)
    self.assertIs(type(given), QJSValue)
    self.assertAnswer(given.isUndefined(), False)
    self.assertAnswer(given.isObject(), True)
    self.assertAnswer(given.isError(), True)
    self.assertAnswer(given.toString(), "SyntaxError: Expected token `;'")
    self.assertAnswer(given.toBool(), True)
    self.assertAnswer(given.errorType(), QJSValue.ErrorType.SyntaxError)
    self.assertAnswer(
        exceptionStackTrace, QStringList([':2:7:file:abcdefgh']))
    exceptionStackTrace = QStringList(
        ['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e'])
    given = other.evaluate('abcdefgh', 'x=1; y=2', 3, exceptionStackTrace)
    self.assertIs(type(given), QJSValue)
    self.assertAnswer(given.isUndefined(), False)
    self.assertAnswer(given.isObject(), True)
    self.assertAnswer(given.isError(), True)
    self.assertAnswer(
        given.toString(), 'ReferenceError: abcdefgh is not defined')
    self.assertAnswer(given.toBool(), True)
    self.assertAnswer(given.errorType(), QJSValue.ErrorType.ReferenceError)
    self.assertAnswer(
        exceptionStackTrace, QStringList(['%entry:3:-1:file:x=1; y=2']))
    given = one.evaluate('Hello World')
    self.assertIs(type(given), QJSValue)
    self.assertAnswer(given.isUndefined(), False)
    self.assertAnswer(given.isObject(), True)
    self.assertAnswer(given.isError(), True)
    self.assertAnswer(given.toString(), "SyntaxError: Expected token `;'")
    self.assertAnswer(given.toBool(), True)
    self.assertAnswer(given.errorType(), QJSValue.ErrorType.SyntaxError)
    given = one.evaluate('Hello World', 'abcdefgh')
    self.assertIs(type(given), QJSValue)
    self.assertAnswer(given.isUndefined(), False)
    self.assertAnswer(given.isObject(), True)
    self.assertAnswer(given.isError(), True)
    self.assertAnswer(given.toString(), "SyntaxError: Expected token `;'")
    self.assertAnswer(given.toBool(), True)
    self.assertAnswer(given.errorType(), QJSValue.ErrorType.SyntaxError)
    given = one.evaluate('Hello World', 'abcdefgh', 2)
    self.assertIs(type(given), QJSValue)
    self.assertAnswer(given.isUndefined(), False)
    self.assertAnswer(given.isObject(), True)
    self.assertAnswer(given.isError(), True)
    self.assertAnswer(given.toString(), "SyntaxError: Expected token `;'")
    self.assertAnswer(given.toBool(), True)
    self.assertAnswer(given.errorType(), QJSValue.ErrorType.SyntaxError)

  def test_register_module(self) -> None:
    """What 'registerModule' answers."""
    one, other = self.one, self.other
    #  bool QJSEngine::registerModule(const QString &moduleName, const
    #      QJSValue &value)
    self.assertAnswer(
        one.registerModule(
            'Hello World', QJSValue(QJSValue.SpecialValue.UndefinedValue)),
        True)
    self.assertAnswer(other.registerModule('abcdefgh', QJSValue()), True)
    self.assertAnswer(
        one.registerModule(
            'x=1; y=2', QJSValue(QJSValue.SpecialValue.UndefinedValue)),
        True)
    self.assertAnswer(other.registerModule('Hello World', QJSValue()), True)

  def test_new_object(self) -> None:
    """What 'newObject' answers."""
    one, other = self.one, self.other
    #  QJSValue QJSEngine::newObject()
    given = one.newObject()
    self.assertIs(type(given), QJSValue)
    self.assertAnswer(given.isUndefined(), False)
    self.assertAnswer(given.isObject(), True)
    self.assertAnswer(given.toString(), '[object Object]')
    self.assertAnswer(given.toBool(), True)
    given = other.newObject()
    self.assertIs(type(given), QJSValue)
    self.assertAnswer(given.isUndefined(), False)
    self.assertAnswer(given.isObject(), True)
    self.assertAnswer(given.toString(), '[object Object]')
    self.assertAnswer(given.toBool(), True)

  def test_new_symbol(self) -> None:
    """What 'newSymbol' answers."""
    one, other = self.one, self.other
    #  QJSValue QJSEngine::newSymbol(const QString &name)
    given = one.newSymbol('Hello World')
    self.assertIs(type(given), QJSValue)
    self.assertAnswer(given.isUndefined(), False)
    self.assertAnswer(given.toString(), 'Symbol(Hello World)')
    self.assertAnswer(given.toNumber(), 0.0)
    self.assertAnswer(given.toBool(), True)
    self.assertAnswer(given.toVariant(), QVariant('Symbol(Hello World)'))
    given = other.newSymbol('abcdefgh')
    self.assertIs(type(given), QJSValue)
    self.assertAnswer(given.isUndefined(), False)
    self.assertAnswer(given.toString(), 'Symbol(abcdefgh)')
    self.assertAnswer(given.toNumber(), 0.0)
    self.assertAnswer(given.toBool(), True)
    self.assertAnswer(given.toVariant(), QVariant('Symbol(abcdefgh)'))

  def test_new_array(self) -> None:
    """What 'newArray' answers."""
    one, other = self.one, self.other
    #  QJSValue QJSEngine::newArray(uint length)
    given = one.newArray(2)
    self.assertIs(type(given), QJSValue)
    self.assertAnswer(given.isUndefined(), False)
    self.assertAnswer(given.isObject(), True)
    self.assertAnswer(given.isArray(), True)
    self.assertAnswer(given.toString(), ',')
    self.assertAnswer(given.toBool(), True)
    given = other.newArray(3)
    self.assertIs(type(given), QJSValue)
    self.assertAnswer(given.isUndefined(), False)
    self.assertAnswer(given.isObject(), True)
    self.assertAnswer(given.isArray(), True)
    self.assertAnswer(given.toString(), ',,')
    self.assertAnswer(given.toBool(), True)
    given = one.newArray()
    self.assertIs(type(given), QJSValue)
    self.assertAnswer(given.isUndefined(), False)
    self.assertAnswer(given.isObject(), True)
    self.assertAnswer(given.isArray(), True)
    self.assertAnswer(given.toString(), '')
    self.assertAnswer(given.toNumber(), 0.0)
    self.assertAnswer(given.toBool(), True)

  def test_new_qobject(self) -> None:
    """What 'newQObject' answers."""
    one, other = self.one, self.other
    #  QJSValue QJSEngine::newQObject(QObject *object)
    object = QObject()
    given = one.newQObject(object)
    self.assertIs(type(given), QJSValue)
    self.assertAnswer(given.isUndefined(), False)
    self.assertAnswer(given.isQObject(), True)
    self.assertAnswer(given.isObject(), True)
    self.assertAnswer(given.toBool(), True)
    object2 = QObject()
    given = other.newQObject(object2)
    self.assertIs(type(given), QJSValue)
    self.assertAnswer(given.isUndefined(), False)
    self.assertAnswer(given.isQObject(), True)
    self.assertAnswer(given.isObject(), True)
    self.assertAnswer(given.toBool(), True)

  def test_new_error_object(self) -> None:
    """What 'newErrorObject' answers."""
    one, other = self.one, self.other
    #  QJSValue QJSEngine::newErrorObject(QJSValue::ErrorType errorType,
    #      const QString &message)
    given = one.newErrorObject(
        QJSValue.ErrorType.GenericError, 'Hello World')
    self.assertIs(type(given), QJSValue)
    self.assertAnswer(given.isUndefined(), False)
    self.assertAnswer(given.isObject(), True)
    self.assertAnswer(given.isError(), True)
    self.assertAnswer(given.toString(), 'Error: Hello World')
    self.assertAnswer(given.toBool(), True)
    self.assertAnswer(given.errorType(), QJSValue.ErrorType.GenericError)
    given = other.newErrorObject(QJSValue.ErrorType.URIError, 'abcdefgh')
    self.assertIs(type(given), QJSValue)
    self.assertAnswer(given.isUndefined(), False)
    self.assertAnswer(given.isObject(), True)
    self.assertAnswer(given.isError(), True)
    self.assertAnswer(given.toString(), 'URIError: abcdefgh')
    self.assertAnswer(given.toBool(), True)
    self.assertAnswer(given.errorType(), QJSValue.ErrorType.URIError)
    given = one.newErrorObject(QJSValue.ErrorType.GenericError)
    self.assertIs(type(given), QJSValue)
    self.assertAnswer(given.isUndefined(), False)
    self.assertAnswer(given.isObject(), True)
    self.assertAnswer(given.isError(), True)
    self.assertAnswer(given.toString(), 'Error')
    self.assertAnswer(given.toBool(), True)
    self.assertAnswer(given.errorType(), QJSValue.ErrorType.GenericError)

  def test_collect_garbage(self) -> None:
    """What 'collectGarbage' answers."""
    one, other = self.one, self.other
    #  void QJSEngine::collectGarbage()
    one.collectGarbage()
    other.collectGarbage()

  def test_install_extensions(self) -> None:
    """What 'installExtensions' answers."""
    one, other = self.one, self.other
    #  void QJSEngine::installExtensions(Extensions extensions, const
    #      QJSValue &object)
    one.installExtensions(
        QJSEngine.Extensions.TranslationExtension,
        QJSValue(QJSValue.SpecialValue.UndefinedValue))
    self.assertEqual(len(one.children()), 1)
    other.installExtensions(QJSEngine.Extensions.AllExtensions, QJSValue())
    self.assertEqual(len(other.children()), 1)
    one.installExtensions(QJSEngine.Extensions.TranslationExtension)

  def test_throw_error(self) -> None:
    """What 'throwError' answers."""
    one, other = self.one, self.other
    #  void QJSEngine::throwError(const QString &message)
    one.throwError('Hello World')
    self.assertAnswer(one.hasError(), True)
    other.throwError('abcdefgh')
    self.assertAnswer(other.hasError(), True)
    #  void QJSEngine::throwError(QJSValue::ErrorType errorType, const
    #      QString &message)
    one.throwError(QJSValue.ErrorType.GenericError, 'Hello World')
    other.throwError(QJSValue.ErrorType.URIError, 'abcdefgh')
    one.throwError(QJSValue.ErrorType.GenericError)
    #  void QJSEngine::throwError(const QJSValue &error)
    one.throwError(QJSValue(QJSValue.SpecialValue.UndefinedValue))
    other.throwError(QJSValue())

  def test_catch_error(self) -> None:
    """What 'catchError' answers."""
    one, other = self.one, self.other
    #  QJSValue QJSEngine::catchError()
    given = one.catchError()
    self.assertIs(type(given), QJSValue)
    given = other.catchError()
    self.assertIs(type(given), QJSValue)

  def test_ui_language_changed(self) -> None:
    """What 'uiLanguageChanged' answers."""
    one, other = self.one, self.other
    #  void QJSEngine::uiLanguageChanged()
    self.assertEmits(one.uiLanguageChanged, (), ())
    self.assertEmits(other.uiLanguageChanged, (), ())
