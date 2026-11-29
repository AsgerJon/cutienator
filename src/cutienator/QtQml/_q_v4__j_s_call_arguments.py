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

from worktoy.dispatch import overload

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
  Python, in 1 way; see '__init__'.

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

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    self._noteCreation(JSCallArguments, lambda: Rituals.call(
        'ritual_ZN3QV415JSCallArgumentsC1ERKNS_5ScopeEi',
        self._addressOf(scope), argc,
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
