"""
QQmlBoundSignalExpression binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlboundsignal_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlBoundSignalExpression to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from . import QQmlJavaScriptExpression

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlBoundSignalExpression(QQmlJavaScriptExpression):
  """
  The cute side of Qt's QQmlBoundSignalExpression: a plain Python object
  standing in front of one C++ QQmlBoundSignalExpression.

  It is built on the cute 'QQmlJavaScriptExpression', as Qt's
  QQmlBoundSignalExpression is built on Qt's QQmlJavaScriptExpression, and
  has everything that class has. Qt's QQmlBoundSignalExpression is built on
  Qt's QQmlRefCounted<QQmlBoundSignalExpression> as well, which is not
  reflected.

  What exists
  -----------

  Every function of Qt's QQmlBoundSignalExpression that has a ritual and that
  Python can call so far, 7 names in all: 'expressionIdentifier',
  'expressionChanged', 'evaluate', 'mustCaptureBindableProperty',
  'expression', 'target', 'expressionFunctionValid'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QQmlBoundSignalExpression that Python can read are
  attributes, 2 in all: 'm_index', 'm_target'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlBoundSignalExpression::QQmlBoundSignalExpression(const QObject
    *target, int index, const QQmlRefPointer<QQmlContextData> &ctxt, QObject
    *scope, const QString &expression, const QString &fileName, quint16 line,
    quint16 column, const QString &handlerName, const QString
    &parameterString)': names 'QQmlRefPointer<QQmlContextData>', which has no
    cute class yet.
  - Qt's 'QQmlBoundSignalExpression::QQmlBoundSignalExpression(const QObject
    *target, int index, const QQmlRefPointer<QQmlContextData> &ctxt, QObject
    *scopeObject, QV4::Function *function, QV4::ExecutionContext *scope)':
    names 'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
  - Qt's 'QQmlBoundSignalExpression::~QQmlBoundSignalExpression()': the
    destructor: Python never removes a C++ QQmlBoundSignalExpression.
  - Qt's 'void QQmlBoundSignalExpression::init(const
    QQmlRefPointer<QQmlContextData> &ctxt, QObject *scope)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.

  What to expect
  --------------

  - The C++ QQmlBoundSignalExpression is created at the first use, not by
    'QQmlBoundSignalExpression(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlBoundSignalExpression.
  - Each name of Qt's QQmlBoundSignalExpression that has no cute function
    yet, '__init__', 'init', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlBoundSignalExpression'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlBoundSignalExpression, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_index = Field()
  m_target = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_index.GET
  def _getM_index(self) -> int:
    """
    Reads Qt's data member 'int QQmlBoundSignalExpression::m_index'.
    """
    #  reads the data member int QQmlBoundSignalExpression::m_index
    return self.uglySide.call(
        'ritual_get_25QQmlBoundSignalExpression7m_index',
    )

  @m_target.GET
  def _getM_target(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'const QObject *
    QQmlBoundSignalExpression::m_target'.
    """
    #  reads the data member const QObject *
    #      QQmlBoundSignalExpression::m_target
    address = self.uglySide.call(
        'ritual_get_25QQmlBoundSignalExpression8m_target',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  def expressionIdentifier(self) -> str:
    """
    Calls Qt's 'QString QQmlBoundSignalExpression::expressionIdentifier()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlboundsignalexpression.html

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlBoundSignalExpression::expressionIdentifier() const
    return self.uglySide.call(
        'ritual_ZNK25QQmlBoundSignalExpression20expressionIdentifierEv',
    )

  def mustCaptureBindableProperty(self) -> bool:
    """
    Calls Qt's 'bool QQmlBoundSignalExpression::mustCaptureBindableProperty()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlboundsignalexpression.html
    """
    #  bool QQmlBoundSignalExpression::mustCaptureBindableProperty() const
    return self.uglySide.call(
        'ritual_ZNK25QQmlBoundSignalExpression27mustCaptureBindableProperty'
        'Ev',
    )

  def expression(self) -> str:
    """
    Calls Qt's 'QString QQmlBoundSignalExpression::expression() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlboundsignalexpression.html#expression

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlBoundSignalExpression::expression() const
    return self.uglySide.call(
        'ritual_ZNK25QQmlBoundSignalExpression10expressionEv',
    )

  def target(self) -> Optional[QObject]:
    """
    Calls Qt's 'const QObject *QQmlBoundSignalExpression::target() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlboundsignalexpression.html#target

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QObject *QQmlBoundSignalExpression::target() const
    address = self.uglySide.call(
        'ritual_ZNK25QQmlBoundSignalExpression6targetEv',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  def expressionFunctionValid(self) -> bool:
    """
    Calls Qt's 'bool QQmlBoundSignalExpression::expressionFunctionValid()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlboundsignalexpression.html
    """
    #  bool QQmlBoundSignalExpression::expressionFunctionValid() const
    return self.uglySide.call(
        'ritual_ZNK25QQmlBoundSignalExpression23expressionFunctionValidEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_index.SET
  def _setM_index(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlBoundSignalExpression::m_index'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_index', value, int)
    #  writes the data member int QQmlBoundSignalExpression::m_index
    self.uglySide.call(
        'ritual_set_25QQmlBoundSignalExpression7m_index', value,
    )

  @m_target.SET
  def _setM_target(self, value: QObject) -> None:
    """
    Writes Qt's data member 'const QObject *
    QQmlBoundSignalExpression::m_target'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('m_target', value, QObject, NoneType)
    #  writes the data member const QObject *
    #      QQmlBoundSignalExpression::m_target
    self.uglySide.call(
        'ritual_set_25QQmlBoundSignalExpression8m_target',
        self._addressOf(value, 'QObject'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    - Qt's 'QQmlBoundSignalExpression::QQmlBoundSignalExpression(const
      QObject *target, int index, const QQmlRefPointer<QQmlContextData>
      &ctxt, QObject *scope, const QString &expression, const QString
      &fileName, quint16 line, quint16 column, const QString &handlerName,
      const QString &parameterString)': names
      'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
    - Qt's 'QQmlBoundSignalExpression::QQmlBoundSignalExpression(const
      QObject *target, int index, const QQmlRefPointer<QQmlContextData>
      &ctxt, QObject *scopeObject, QV4::Function *function,
      QV4::ExecutionContext *scope)': names
      'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlBoundSignalExpression.__init__' has no cute function yet. "
        "Qt's 'QQmlBoundSignalExpression::QQmlBoundSignalExpression(const "
        "QObject *target, int index, const QQmlRefPointer<QQmlContextData> "
        "&ctxt, QObject *scope, const QString &expression, const QString "
        "&fileName, quint16 line, quint16 column, const QString "
        "&handlerName, const QString &parameterString)': names "
        "'QQmlRefPointer<QQmlContextData>', which has no cute class yet. "
        "Qt's 'QQmlBoundSignalExpression::QQmlBoundSignalExpression(const "
        "QObject *target, int index, const QQmlRefPointer<QQmlContextData> "
        "&ctxt, QObject *scopeObject, QV4::Function *function, "
        "QV4::ExecutionContext *scope)': names "
        "'QQmlRefPointer<QQmlContextData>', which has no cute class yet.")

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def expressionChanged(self) -> None:
    """
    Calls Qt's 'void QQmlBoundSignalExpression::expressionChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlboundsignalexpression.html#expressionChanged
    """
    #  void QQmlBoundSignalExpression::expressionChanged()
    self.uglySide.call(
        'ritual_ZN25QQmlBoundSignalExpression17expressionChangedEv',
    )

  @overload(object)
  def evaluate(self, a: object) -> None:
    """
    Calls Qt's 'void QQmlBoundSignalExpression::evaluate(void **a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlboundsignalexpression.html#evaluate

    Parameters
    ----------

    a : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QQmlBoundSignalExpression::evaluate(void **a)
    a = self._memoryOf(a, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZN25QQmlBoundSignalExpression8evaluateEPPv', a[0],
    )

  @staticmethod
  def init(*__, **_) -> Never:
    """
    Qt's 'void QQmlBoundSignalExpression::init(const
    QQmlRefPointer<QQmlContextData> &ctxt, QObject *scope)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlBoundSignalExpression.init' has no cute function yet. Qt's "
        "'void QQmlBoundSignalExpression::init(const "
        "QQmlRefPointer<QQmlContextData> &ctxt, QObject *scope)': names "
        "'QQmlRefPointer<QQmlContextData>', which has no cute class yet.")
