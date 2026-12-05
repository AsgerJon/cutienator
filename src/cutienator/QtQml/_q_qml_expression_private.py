"""
QQmlExpressionPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlexpression_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlExpressionPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate
from . import QQmlJavaScriptExpression

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QVariant
  from . import QQmlExpression
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlExpression = WAIT['QQmlExpression']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlExpressionPrivate(QObjectPrivate, QQmlJavaScriptExpression):
  """
  The cute side of Qt's QQmlExpressionPrivate: a plain Python object standing
  in front of one C++ QQmlExpressionPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QQmlExpressionPrivate is
  built on Qt's QObjectPrivate, and has everything that class has. It is
  built on the cute 'QQmlJavaScriptExpression' as well, as Qt's
  QQmlExpressionPrivate is built on Qt's QQmlJavaScriptExpression too, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlExpressionPrivate that has a ritual and that
  Python can call so far, 7 names in all: 'q_func', 'value', 'v4value',
  'mustCaptureBindableProperty', 'get', 'expressionIdentifier',
  'expressionChanged'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QQmlExpressionPrivate that Python can read are
  attributes, 6 in all: 'expressionFunctionValid', 'expression', 'url',
  'line', 'column', 'name'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQmlExpression *QQmlExpressionPrivate::q_func() const': takes
    in Python what 'QQmlExpression *QQmlExpressionPrivate::q_func()' takes.
  - Qt's 'QQmlExpressionPrivate::~QQmlExpressionPrivate()': the destructor:
    Python never removes a C++ QQmlExpressionPrivate.
  - Qt's 'void QQmlExpressionPrivate::init(const
    QQmlRefPointer<QQmlContextData> &a0, const QString &a1, QObject *a2)':
    names 'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
  - Qt's 'void QQmlExpressionPrivate::init(const
    QQmlRefPointer<QQmlContextData> &a0, QV4::Function *runtimeFunction,
    QObject *a2)': names 'QQmlRefPointer<QQmlContextData>', which has no cute
    class yet.

  What has no ritual
  ------------------

  1 of the 14 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QQmlExpressionPrivate is created at the first use, not by
    'QQmlExpressionPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlExpressionPrivate.
  - Each name of Qt's QQmlExpressionPrivate that has no cute function yet,
    '_q_notify', 'init', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQmlExpression)
  @overload(NoneType)
  def get(expr: Optional[QQmlExpression]) -> Optional[QQmlExpressionPrivate]:
    """
    Calls Qt's 'QQmlExpressionPrivate
    *QQmlExpressionPrivate::get(QQmlExpression *expr)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlexpressionprivate.html#get

    Parameters
    ----------

    expr : Optional[QQmlExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQmlExpressionPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlExpressionPrivate *QQmlExpressionPrivate::get(QQmlExpression
    #      *expr)
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN21QQmlExpressionPrivate3getEP14QQmlExpression',
        CuteMixin._addressOf(expr),
    )
    return QQmlExpressionPrivate._cuteAt(address)

  @staticmethod
  @overload(THIS)
  def get(expr: Optional[QQmlExpressionPrivate]) -> Optional[QQmlExpression]:
    """
    Calls Qt's 'QQmlExpression
    *QQmlExpressionPrivate::get(QQmlExpressionPrivate *expr)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlexpressionprivate.html#get

    Parameters
    ----------

    expr : Optional[QQmlExpressionPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQmlExpression]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlExpression *QQmlExpressionPrivate::get(QQmlExpressionPrivate
    #      *expr)
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN21QQmlExpressionPrivate3getEPS_',
        CuteMixin._addressOf(expr),
    )
    from . import QQmlExpression
    return QQmlExpression._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlExpressionPrivate'

  #  Qt's QQmlExpressionPrivate is built on more than one class. The part of
  #  a C++ QQmlExpressionPrivate that belongs to a class after the first
  #  begins somewhere inside the object, and the ritual named for that class
  #  gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QQmlJavaScriptExpression':
          'ritual_cast_QQmlExpressionPrivate_QQmlJavaScriptExpression',
  }

  #  A C++ QQmlExpressionPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlExpressionPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlExpressionPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  expressionFunctionValid = Field()
  expression = Field()
  url = Field()
  line = Field()
  column = Field()
  name = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @expressionFunctionValid.GET
  def _getExpressionFunctionValid(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQmlExpressionPrivate::expressionFunctionValid'.
    """
    #  reads the data member bool
    #      QQmlExpressionPrivate::expressionFunctionValid
    return self.uglySide.call(
        'ritual_get_21QQmlExpressionPrivate23expressionFunctionValid',
    )

  @expression.GET
  def _getExpression(self) -> str:
    """
    Reads Qt's data member 'QString QQmlExpressionPrivate::expression'.
    """
    #  reads the data member QString QQmlExpressionPrivate::expression
    return self.uglySide.call(
        'ritual_get_21QQmlExpressionPrivate10expression',
    )

  @url.GET
  def _getUrl(self) -> str:
    """
    Reads Qt's data member 'QString QQmlExpressionPrivate::url'.
    """
    #  reads the data member QString QQmlExpressionPrivate::url
    return self.uglySide.call('ritual_get_21QQmlExpressionPrivate3url')

  @line.GET
  def _getLine(self) -> int:
    """
    Reads Qt's data member 'quint16 QQmlExpressionPrivate::line'.
    """
    #  reads the data member quint16 QQmlExpressionPrivate::line
    return self.uglySide.call('ritual_get_21QQmlExpressionPrivate4line')

  @column.GET
  def _getColumn(self) -> int:
    """
    Reads Qt's data member 'quint16 QQmlExpressionPrivate::column'.
    """
    #  reads the data member quint16 QQmlExpressionPrivate::column
    return self.uglySide.call('ritual_get_21QQmlExpressionPrivate6column')

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QQmlExpressionPrivate::name'.
    """
    #  reads the data member QString QQmlExpressionPrivate::name
    return self.uglySide.call('ritual_get_21QQmlExpressionPrivate4name')

  def mustCaptureBindableProperty(self) -> bool:
    """
    Calls Qt's 'bool QQmlExpressionPrivate::mustCaptureBindableProperty()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlexpressionprivate.html
    """
    #  bool QQmlExpressionPrivate::mustCaptureBindableProperty() const
    return self.uglySide.call(
        'ritual_ZNK21QQmlExpressionPrivate27mustCaptureBindablePropertyEv',
    )

  def expressionIdentifier(self) -> str:
    """
    Calls Qt's 'QString QQmlExpressionPrivate::expressionIdentifier() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlexpressionprivate.html#expressionIdentifier

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlExpressionPrivate::expressionIdentifier() const
    ritual = 'ritual_ZNK21QQmlExpressionPrivate20expressionIdentifierEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK21QQmlExpressionPrivate20expressionIdentifierEv')
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @expressionFunctionValid.SET
  def _setExpressionFunctionValid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlExpressionPrivate::expressionFunctionValid'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('expressionFunctionValid', value, bool)
    #  writes the data member bool
    #      QQmlExpressionPrivate::expressionFunctionValid
    self.uglySide.call(
        'ritual_set_21QQmlExpressionPrivate23expressionFunctionValid', value,
    )

  @expression.SET
  def _setExpression(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlExpressionPrivate::expression'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('expression', value, str)
    #  writes the data member QString QQmlExpressionPrivate::expression
    self.uglySide.call(
        'ritual_set_21QQmlExpressionPrivate10expression', value,
    )

  @url.SET
  def _setUrl(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlExpressionPrivate::url'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('url', value, str)
    #  writes the data member QString QQmlExpressionPrivate::url
    self.uglySide.call('ritual_set_21QQmlExpressionPrivate3url', value)

  @line.SET
  def _setLine(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QQmlExpressionPrivate::line'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('line', value, int)
    #  writes the data member quint16 QQmlExpressionPrivate::line
    self.uglySide.call('ritual_set_21QQmlExpressionPrivate4line', value)

  @column.SET
  def _setColumn(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QQmlExpressionPrivate::column'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('column', value, int)
    #  writes the data member quint16 QQmlExpressionPrivate::column
    self.uglySide.call('ritual_set_21QQmlExpressionPrivate6column', value)

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlExpressionPrivate::name'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QQmlExpressionPrivate::name
    self.uglySide.call('ritual_set_21QQmlExpressionPrivate4name', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlExpressionPrivate::QQmlExpressionPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlexpressionprivate.html#QQmlExpressionPrivate
    """
    #  QQmlExpressionPrivate::QQmlExpressionPrivate()
    self._noteCreation(QQmlExpressionPrivate, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN21QQmlExpressionPrivateC1Ev',
    ))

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

  def q_func(self) -> Optional[QQmlExpression]:
    """
    Calls Qt's 'QQmlExpression *QQmlExpressionPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlexpressionprivate.html#q_func

    Returns
    -------

    Optional[QQmlExpression]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlExpression *QQmlExpressionPrivate::q_func()
    address = self.uglySide.call('ritual_ZN21QQmlExpressionPrivate6q_funcEv')
    from . import QQmlExpression
    return QQmlExpression._cuteAt(address)

  def value(self) -> Tuple[QVariant, bool]:
    """
    Calls Qt's 'QVariant QQmlExpressionPrivate::value(bool *isUndefined)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlexpressionprivate.html#value

    Returns
    -------

    Tuple[QVariant, bool]
      A new cute QVariant around the copy Qt gave back. Python owns it. Then
      what Qt left in 'isUndefined'.
    """
    #  QVariant QQmlExpressionPrivate::value(bool *isUndefined)
    isUndefined = ctypes.c_bool()
    address = self.uglySide.call(
        'ritual_ZN21QQmlExpressionPrivate5valueEPb',
        ctypes.addressof(isUndefined),
    )
    from ..QtCore import QVariant
    given = QVariant._cuteOwning(address)
    return given, isUndefined.value

  def v4value(self) -> Tuple[int, bool]:
    """
    Calls Qt's 'QV4::ReturnedValue QQmlExpressionPrivate::v4value(bool
    *isUndefined)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlexpressionprivate.html#v4value

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'isUndefined'.
    """
    #  QV4::ReturnedValue QQmlExpressionPrivate::v4value(bool *isUndefined)
    isUndefined = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZN21QQmlExpressionPrivate7v4valueEPb',
        ctypes.addressof(isUndefined),
    )
    return given, isUndefined.value

  def expressionChanged(self) -> None:
    """
    Calls Qt's 'void QQmlExpressionPrivate::expressionChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlexpressionprivate.html#expressionChanged
    """
    #  void QQmlExpressionPrivate::expressionChanged()
    ritual = 'ritual_ZN21QQmlExpressionPrivate17expressionChangedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QQmlExpressionPrivate17expressionChangedEv'
    self.uglySide.call(ritual)

  @staticmethod
  def _q_notify(*__, **_) -> Never:
    """
    Qt's 'void QQmlExpressionPrivate::_q_notify()': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QQmlExpressionPrivate._q_notify' has no cute function yet. Qt's "
        "'void QQmlExpressionPrivate::_q_notify()': cannot be called and "
        "cannot be called through the meta-object and cannot be copied: no "
        "header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def init(*__, **_) -> Never:
    """
    - Qt's 'void QQmlExpressionPrivate::init(const
      QQmlRefPointer<QQmlContextData> &a0, const QString &a1, QObject *a2)':
      names 'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
    - Qt's 'void QQmlExpressionPrivate::init(const
      QQmlRefPointer<QQmlContextData> &a0, QV4::Function *runtimeFunction,
      QObject *a2)': names 'QQmlRefPointer<QQmlContextData>', which has no
      cute class yet.
    """
    raise NotImplementedError(
        "'QQmlExpressionPrivate.init' has no cute function yet. Qt's 'void "
        "QQmlExpressionPrivate::init(const QQmlRefPointer<QQmlContextData> "
        "&a0, const QString &a1, QObject *a2)': names "
        "'QQmlRefPointer<QQmlContextData>', which has no cute class yet. "
        "Qt's 'void QQmlExpressionPrivate::init(const "
        "QQmlRefPointer<QQmlContextData> &a0, QV4::Function "
        "*runtimeFunction, QObject *a2)': names "
        "'QQmlRefPointer<QQmlContextData>', which has no cute class yet.")
