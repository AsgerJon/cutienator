"""
QQmlJSAotFunction binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljscompiler_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlJSAotFunction to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QStringList


class QQmlJSAotFunction(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJSAotFunction: a plain Python object standing in
  front of one C++ QQmlJSAotFunction.

  C++ hands a QQmlJSAotFunction around as a copy, so every C++
  QQmlJSAotFunction behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlJSAotFunction yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QQmlJSAotFunction that
  Python can read are attributes, 4 in all: 'includes', 'code', 'signature',
  'numArguments'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJSAotFunction::~QQmlJSAotFunction()': the destructor: Python
    removes its C++ QQmlJSAotFunction by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQmlJSAotFunction is created at the first use, not by
    'QQmlJSAotFunction(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlJSAotFunction back gives a copy the ritual made
    for Python, in a new cute QQmlJSAotFunction.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJSAotFunction'

  #  Qt's '~QQmlJSAotFunction()'. Naming it makes this a value class: Python
  #  owns every C++ QQmlJSAotFunction behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QQmlJSAotFunctionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJSAotFunction, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  includes = Field()
  code = Field()
  signature = Field()
  numArguments = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @includes.GET
  def _getIncludes(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QQmlJSAotFunction::includes' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlJSAotFunction. It keeps this object alive
    while it is held.
    """
    #  reads the data member QStringList QQmlJSAotFunction::includes
    address = self.uglySide.call('ritual_get_17QQmlJSAotFunction8includes')
    return QStringList._cuteInside(address, self)

  @code.GET
  def _getCode(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJSAotFunction::code'.
    """
    #  reads the data member QString QQmlJSAotFunction::code
    return self.uglySide.call('ritual_get_17QQmlJSAotFunction4code')

  @signature.GET
  def _getSignature(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJSAotFunction::signature'.
    """
    #  reads the data member QString QQmlJSAotFunction::signature
    return self.uglySide.call('ritual_get_17QQmlJSAotFunction9signature')

  @numArguments.GET
  def _getNumArguments(self) -> int:
    """
    Reads Qt's data member 'int QQmlJSAotFunction::numArguments'.
    """
    #  reads the data member int QQmlJSAotFunction::numArguments
    return self.uglySide.call('ritual_get_17QQmlJSAotFunction12numArguments')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @includes.SET
  def _setIncludes(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QQmlJSAotFunction::includes'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('includes', value, QStringList)
    #  writes the data member QStringList QQmlJSAotFunction::includes
    self.uglySide.call(
        'ritual_set_17QQmlJSAotFunction8includes', self._valueOf(value),
    )

  @code.SET
  def _setCode(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJSAotFunction::code'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('code', value, str)
    #  writes the data member QString QQmlJSAotFunction::code
    self.uglySide.call('ritual_set_17QQmlJSAotFunction4code', value)

  @signature.SET
  def _setSignature(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJSAotFunction::signature'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('signature', value, str)
    #  writes the data member QString QQmlJSAotFunction::signature
    self.uglySide.call('ritual_set_17QQmlJSAotFunction9signature', value)

  @numArguments.SET
  def _setNumArguments(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlJSAotFunction::numArguments'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('numArguments', value, int)
    #  writes the data member int QQmlJSAotFunction::numArguments
    self.uglySide.call('ritual_set_17QQmlJSAotFunction12numArguments', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlJSAotFunction:
    """
    Gives a new QQmlJSAotFunction made by Qt's copy constructor: a C++
    QQmlJSAotFunction of its own, which Python owns, holding what this one
    holds.
    """
    return QQmlJSAotFunction(self)

  def __deepcopy__(self, memo: dict) -> QQmlJSAotFunction:
    """As '__copy__': C++ copies a QQmlJSAotFunction whole."""
    return QQmlJSAotFunction(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlJSAotFunction::QQmlJSAotFunction()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsaotfunction.html#QQmlJSAotFunction
    """
    #  QQmlJSAotFunction::QQmlJSAotFunction()
    self._noteCreation(QQmlJSAotFunction, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN17QQmlJSAotFunctionC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlJSAotFunction) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJSAotFunction::QQmlJSAotFunction(const QQmlJSAotFunction &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsaotfunction.html#QQmlJSAotFunction

    Parameters
    ----------

    other : QQmlJSAotFunction
      Passed on as a value: Qt reads the C++ QQmlJSAotFunction, which stays
      Python's own.
    """
    #  QQmlJSAotFunction::QQmlJSAotFunction(const QQmlJSAotFunction &other)
    self._noteCreation(QQmlJSAotFunction, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN17QQmlJSAotFunctionC1ERKS_',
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
