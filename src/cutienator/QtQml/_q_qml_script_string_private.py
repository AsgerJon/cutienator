"""
QQmlScriptStringPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlscriptstring_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlScriptStringPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QSharedData

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
  from . import QQmlContext, QQmlScriptString
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QQmlContext = WAIT['QQmlContext']
  QQmlScriptString = WAIT['QQmlScriptString']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlScriptStringPrivate(QSharedData):
  """
  The cute side of Qt's QQmlScriptStringPrivate: a plain Python object
  standing in front of one C++ QQmlScriptStringPrivate.

  It is built on the cute 'QSharedData', as Qt's QQmlScriptStringPrivate is
  built on Qt's QSharedData, and has everything that class has.

  C++ hands a QQmlScriptStringPrivate around as a copy, so every C++
  QQmlScriptStringPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlScriptStringPrivate that has a ritual and that
  Python can call so far, 2 names in all: 'get', 'create'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlScriptStringPrivate that Python can read are attributes, 9 in all:
  'context', 'scope', 'script', 'bindingId', 'lineNumber', 'columnNumber',
  'numberValue', 'isStringLiteral', 'isNumberLiteral'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlScriptStringPrivate::~QQmlScriptStringPrivate()': the
    destructor: Python removes its C++ QQmlScriptStringPrivate by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QQmlScriptStringPrivate is created at the first use, not by
    'QQmlScriptStringPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlScriptStringPrivate back gives a copy the ritual
    made for Python, in a new cute QQmlScriptStringPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQmlScriptString)
  def get(script: QQmlScriptString) -> Optional[QQmlScriptStringPrivate]:
    """
    Calls Qt's 'const QQmlScriptStringPrivate
    *QQmlScriptStringPrivate::get(const QQmlScriptString &script)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlscriptstringprivate.html#get

    Parameters
    ----------

    script : QQmlScriptString
      Passed on as a value: Qt reads the C++ QQmlScriptString, which stays
      Python's own.

    Returns
    -------

    Optional[QQmlScriptStringPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QQmlScriptStringPrivate *QQmlScriptStringPrivate::get(const
    #      QQmlScriptString &script)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN23QQmlScriptStringPrivate3getERK16QQmlScriptString',
        CuteMixin._valueOf(script),
    )
    return QQmlScriptStringPrivate._cuteAt(address)

  @staticmethod
  @overload(str, QQmlContext, QObject)
  @overload(str, QQmlContext, NoneType)
  @overload(str, NoneType, QObject)
  @overload(str, NoneType, NoneType)
  def create(
      script: str,
      context: Optional[QQmlContext],
      scope: Optional[QObject],
  ) -> QQmlScriptString:
    """
    Calls Qt's 'QQmlScriptString QQmlScriptStringPrivate::create(const
    QString &script, QQmlContext *context, QObject *scope)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlscriptstringprivate.html#create

    Parameters
    ----------

    script : str
      Passed on as it is: a QString is made of it for the call.

    context : Optional[QQmlContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    scope : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QQmlScriptString
      A new cute QQmlScriptString around the copy Qt gave back. Python owns
      it.
    """
    #  QQmlScriptString QQmlScriptStringPrivate::create(const QString
    #      &script, QQmlContext *context, QObject *scope)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN23QQmlScriptStringPrivate6createERK7QStringP11QQmlContext'
        'P7QObject',
        script, CuteMixin._addressOf(context), CuteMixin._addressOf(scope,
        'QObject'),
    )
    from . import QQmlScriptString
    return QQmlScriptString._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlScriptStringPrivate'

  #  Qt's '~QQmlScriptStringPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlScriptStringPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QQmlScriptStringPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlScriptStringPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  context = Field()
  scope = Field()
  script = Field()
  bindingId = Field()
  lineNumber = Field()
  columnNumber = Field()
  numberValue = Field()
  isStringLiteral = Field()
  isNumberLiteral = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @context.GET
  def _getContext(self) -> Optional[QQmlContext]:
    """
    Reads Qt's data member 'QQmlContext * QQmlScriptStringPrivate::context'.
    """
    #  reads the data member QQmlContext * QQmlScriptStringPrivate::context
    address = self.uglySide.call(
        'ritual_get_23QQmlScriptStringPrivate7context',
    )
    from . import QQmlContext
    return QQmlContext._cuteAt(address)

  @scope.GET
  def _getScope(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QQmlScriptStringPrivate::scope'.
    """
    #  reads the data member QObject * QQmlScriptStringPrivate::scope
    address = self.uglySide.call(
        'ritual_get_23QQmlScriptStringPrivate5scope',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @script.GET
  def _getScript(self) -> str:
    """
    Reads Qt's data member 'QString QQmlScriptStringPrivate::script'.
    """
    #  reads the data member QString QQmlScriptStringPrivate::script
    return self.uglySide.call('ritual_get_23QQmlScriptStringPrivate6script')

  @bindingId.GET
  def _getBindingId(self) -> int:
    """
    Reads Qt's data member 'int QQmlScriptStringPrivate::bindingId'.
    """
    #  reads the data member int QQmlScriptStringPrivate::bindingId
    return self.uglySide.call(
        'ritual_get_23QQmlScriptStringPrivate9bindingId',
    )

  @lineNumber.GET
  def _getLineNumber(self) -> int:
    """
    Reads Qt's data member 'quint16 QQmlScriptStringPrivate::lineNumber'.
    """
    #  reads the data member quint16 QQmlScriptStringPrivate::lineNumber
    return self.uglySide.call(
        'ritual_get_23QQmlScriptStringPrivate10lineNumber',
    )

  @columnNumber.GET
  def _getColumnNumber(self) -> int:
    """
    Reads Qt's data member 'quint16 QQmlScriptStringPrivate::columnNumber'.
    """
    #  reads the data member quint16 QQmlScriptStringPrivate::columnNumber
    return self.uglySide.call(
        'ritual_get_23QQmlScriptStringPrivate12columnNumber',
    )

  @numberValue.GET
  def _getNumberValue(self) -> float:
    """
    Reads Qt's data member 'double QQmlScriptStringPrivate::numberValue'.
    """
    #  reads the data member double QQmlScriptStringPrivate::numberValue
    return self.uglySide.call(
        'ritual_get_23QQmlScriptStringPrivate11numberValue',
    )

  @isStringLiteral.GET
  def _getIsStringLiteral(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlScriptStringPrivate::isStringLiteral'.
    """
    #  reads the data member bool QQmlScriptStringPrivate::isStringLiteral
    return self.uglySide.call(
        'ritual_get_23QQmlScriptStringPrivate15isStringLiteral',
    )

  @isNumberLiteral.GET
  def _getIsNumberLiteral(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlScriptStringPrivate::isNumberLiteral'.
    """
    #  reads the data member bool QQmlScriptStringPrivate::isNumberLiteral
    return self.uglySide.call(
        'ritual_get_23QQmlScriptStringPrivate15isNumberLiteral',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @context.SET
  def _setContext(self, value: QQmlContext) -> None:
    """
    Writes Qt's data member 'QQmlContext * QQmlScriptStringPrivate::context'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlContext
    if not isinstance(value, (QQmlContext, NoneType)):
      raise TypeException('context', value, QQmlContext, NoneType)
    #  writes the data member QQmlContext * QQmlScriptStringPrivate::context
    self.uglySide.call(
        'ritual_set_23QQmlScriptStringPrivate7context',
        self._addressOf(value),
    )

  @scope.SET
  def _setScope(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QQmlScriptStringPrivate::scope'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('scope', value, QObject, NoneType)
    #  writes the data member QObject * QQmlScriptStringPrivate::scope
    self.uglySide.call(
        'ritual_set_23QQmlScriptStringPrivate5scope',
        self._addressOf(value, 'QObject'),
    )

  @script.SET
  def _setScript(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlScriptStringPrivate::script'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('script', value, str)
    #  writes the data member QString QQmlScriptStringPrivate::script
    self.uglySide.call('ritual_set_23QQmlScriptStringPrivate6script', value)

  @bindingId.SET
  def _setBindingId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlScriptStringPrivate::bindingId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bindingId', value, int)
    #  writes the data member int QQmlScriptStringPrivate::bindingId
    self.uglySide.call(
        'ritual_set_23QQmlScriptStringPrivate9bindingId', value,
    )

  @lineNumber.SET
  def _setLineNumber(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QQmlScriptStringPrivate::lineNumber'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lineNumber', value, int)
    #  writes the data member quint16 QQmlScriptStringPrivate::lineNumber
    self.uglySide.call(
        'ritual_set_23QQmlScriptStringPrivate10lineNumber', value,
    )

  @columnNumber.SET
  def _setColumnNumber(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QQmlScriptStringPrivate::columnNumber'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('columnNumber', value, int)
    #  writes the data member quint16 QQmlScriptStringPrivate::columnNumber
    self.uglySide.call(
        'ritual_set_23QQmlScriptStringPrivate12columnNumber', value,
    )

  @numberValue.SET
  def _setNumberValue(self, value: float) -> None:
    """
    Writes Qt's data member 'double QQmlScriptStringPrivate::numberValue'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('numberValue', value, int, float)
    #  writes the data member double QQmlScriptStringPrivate::numberValue
    self.uglySide.call(
        'ritual_set_23QQmlScriptStringPrivate11numberValue', value,
    )

  @isStringLiteral.SET
  def _setIsStringLiteral(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlScriptStringPrivate::isStringLiteral'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isStringLiteral', value, bool)
    #  writes the data member bool QQmlScriptStringPrivate::isStringLiteral
    self.uglySide.call(
        'ritual_set_23QQmlScriptStringPrivate15isStringLiteral', value,
    )

  @isNumberLiteral.SET
  def _setIsNumberLiteral(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlScriptStringPrivate::isNumberLiteral'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isNumberLiteral', value, bool)
    #  writes the data member bool QQmlScriptStringPrivate::isNumberLiteral
    self.uglySide.call(
        'ritual_set_23QQmlScriptStringPrivate15isNumberLiteral', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlScriptStringPrivate:
    """
    Gives a new QQmlScriptStringPrivate made by Qt's copy constructor: a C++
    QQmlScriptStringPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QQmlScriptStringPrivate(self)

  def __deepcopy__(self, memo: dict) -> QQmlScriptStringPrivate:
    """As '__copy__': C++ copies a QQmlScriptStringPrivate whole."""
    return QQmlScriptStringPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlScriptStringPrivate::QQmlScriptStringPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlscriptstringprivate.html
    """
    #  QQmlScriptStringPrivate::QQmlScriptStringPrivate()
    self._noteCreation(QQmlScriptStringPrivate, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN23QQmlScriptStringPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlScriptStringPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QQmlScriptStringPrivate::QQmlScriptStringPrivate(const
    QQmlScriptStringPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlscriptstringprivate.html

    Parameters
    ----------

    other : QQmlScriptStringPrivate
      Passed on as a value: Qt reads the C++ QQmlScriptStringPrivate, which
      stays Python's own.
    """
    #  QQmlScriptStringPrivate::QQmlScriptStringPrivate(const
    #      QQmlScriptStringPrivate &other)
    self._noteCreation(QQmlScriptStringPrivate, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN23QQmlScriptStringPrivateC1ERKS_',
        self._valueOf(other),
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
