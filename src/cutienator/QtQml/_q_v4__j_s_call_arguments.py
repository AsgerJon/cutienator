"""
QV4::JSCallArguments binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4jscall_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QV4::JSCallArguments to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class JSCallArguments(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::JSCallArguments: a plain Python object standing
  in front of one C++ QV4::JSCallArguments.

  C++ hands a QV4::JSCallArguments around as a copy, so every C++
  QV4::JSCallArguments behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QV4::JSCallArguments that has a ritual and that
  Python can call so far, 1 name in all: 'callData'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::JSCallArguments that Python can read are attributes, 3 in all:
  'thisObject', 'args', 'argc'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::JSCallArguments::~JSCallArguments()': the destructor: Python
    removes its C++ QV4::JSCallArguments by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::JSCallArguments is created at the first use, not by
    'QV4::JSCallArguments(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::JSCallArguments back gives a copy the ritual
    made for Python, in a new cute QV4::JSCallArguments.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::JSCallArguments'

  #  What C++ makes a QV4::JSCallArguments of, unasked, where a
  #  QV4::JSCallArguments is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QV4::JSCallArguments is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QV4.Scope',)

  #  Qt's '~QV4::JSCallArguments()'. Naming it makes this a value class:
  #  Python owns every C++ QV4::JSCallArguments behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV415JSCallArgumentsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::JSCallArguments, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  thisObject = Field()
  args = Field()
  argc = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @thisObject.GET
  def _getThisObject(self) -> Optional[QV4.Value]:
    """
    Reads Qt's data member 'QV4::Value * QV4::JSCallArguments::thisObject'.
    """
    #  reads the data member Value * QV4::JSCallArguments::thisObject
    address = self.uglySide.call(
        'ritual_get_3QV415JSCallArguments10thisObject',
    )
    return QV4.Value._cuteAt(address)

  @args.GET
  def _getArgs(self) -> Optional[QV4.Value]:
    """
    Reads Qt's data member 'QV4::Value * QV4::JSCallArguments::args'.
    """
    #  reads the data member Value * QV4::JSCallArguments::args
    address = self.uglySide.call('ritual_get_3QV415JSCallArguments4args')
    return QV4.Value._cuteAt(address)

  @argc.GET
  def _getArgc(self) -> int:
    """
    Reads Qt's data member 'int QV4::JSCallArguments::argc'.
    """
    #  reads the data member const int QV4::JSCallArguments::argc
    return self.uglySide.call('ritual_get_3QV415JSCallArguments4argc')

  @overload(WAIT['QV4.Scope'])
  @overload(WAIT['QV4.Scope'], WAIT['QV4.FunctionObject'])
  @overload(WAIT['QV4.Scope'], NoneType)
  def callData(
      self,
      scope: QV4.Scope,
      f: Optional[QV4.FunctionObject] = None,
  ) -> Optional[QV4.CallData]:
    """
    Calls Qt's 'CallData *QV4::JSCallArguments::callData(const Scope &scope,
    const FunctionObject *f) const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-jscallarguments.html#callData

    Parameters
    ----------

    scope : QV4.Scope
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    f : Optional[QV4.FunctionObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QV4.CallData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  CallData *QV4::JSCallArguments::callData(const Scope &scope, const
    #      FunctionObject *f) const
    address = self.uglySide.call(
        'ritual_ZNK3QV415JSCallArguments8callDataERKNS_5ScopeEPKNS_14Functi'
        'onObjectE',
        self._addressOf(scope), self._addressOf(f),
    )
    return QV4.CallData._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @thisObject.SET
  def _setThisObject(self, value: QV4.Value) -> None:
    """
    Writes Qt's data member 'QV4::Value * QV4::JSCallArguments::thisObject'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Value, NoneType)):
      raise TypeException('thisObject', value, QV4.Value, NoneType)
    #  writes the data member Value * QV4::JSCallArguments::thisObject
    self.uglySide.call(
        'ritual_set_3QV415JSCallArguments10thisObject',
        self._addressOf(value),
    )

  @args.SET
  def _setArgs(self, value: QV4.Value) -> None:
    """
    Writes Qt's data member 'QV4::Value * QV4::JSCallArguments::args'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Value, NoneType)):
      raise TypeException('args', value, QV4.Value, NoneType)
    #  writes the data member Value * QV4::JSCallArguments::args
    self.uglySide.call(
        'ritual_set_3QV415JSCallArguments4args', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> JSCallArguments:
    """
    Gives a new QV4::JSCallArguments made by Qt's copy constructor: a C++
    QV4::JSCallArguments of its own, which Python owns, holding what this one
    holds.
    """
    return JSCallArguments(self)

  def __deepcopy__(self, memo: dict) -> JSCallArguments:
    """As '__copy__': C++ copies a QV4::JSCallArguments whole."""
    return JSCallArguments(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['QV4.Scope'])
  @overload(WAIT['QV4.Scope'], int)
  def __init__(self, scope: QV4.Scope, argc: int = 0) -> None:
    """
    Notes what was given, for Qt's
    'QV4::JSCallArguments::JSCallArguments(const Scope &scope, int argc)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-jscallarguments.html#JSCallArguments

    Parameters
    ----------

    scope : QV4.Scope
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    argc : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QV4::JSCallArguments::JSCallArguments(const Scope &scope, int argc)
    self._noteCreation(JSCallArguments, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV415JSCallArgumentsC1ERKNS_5ScopeEi',
        self._addressOf(scope), argc,
    ))

  @overload(THIS)
  def __init__(self, other: JSCallArguments) -> None:
    """
    Notes what was given, for Qt's
    'QV4::JSCallArguments::JSCallArguments(const QV4::JSCallArguments
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-jscallarguments.html#JSCallArguments

    Parameters
    ----------

    other : JSCallArguments
      Passed on as a value: Qt reads the C++ QV4::JSCallArguments, which
      stays Python's own.
    """
    #  QV4::JSCallArguments::JSCallArguments(const QV4::JSCallArguments
    #      &other)
    self._noteCreation(JSCallArguments, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV415JSCallArgumentsC1ERKS0_',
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
