"""
QQmlPrivate::RegisterQmlUnitCacheHook binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/qqmlprivate.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class RegisterQmlUnitCacheHook(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPrivate::RegisterQmlUnitCacheHook: a plain Python
  object standing in front of one C++ QQmlPrivate::RegisterQmlUnitCacheHook.

  C++ hands a QQmlPrivate::RegisterQmlUnitCacheHook around as a copy, so
  every C++ QQmlPrivate::RegisterQmlUnitCacheHook behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlPrivate::RegisterQmlUnitCacheHook yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlPrivate::RegisterQmlUnitCacheHook that Python can read are attributes,
  2 in all: 'structVersion', 'lookupCachedQmlUnit'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QQmlPrivate::RegisterQmlUnitCacheHook::~RegisterQmlUnitCacheHook()': the
    destructor: Python removes its C++ QQmlPrivate::RegisterQmlUnitCacheHook
    by it, and has no other use for it.
  - Qt's 'writes the data member QmlUnitCacheLookupFunction
    QQmlPrivate::RegisterQmlUnitCacheHook::lookupCachedQmlUnit': a data
    member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQmlPrivate::RegisterQmlUnitCacheHook is created at the first
    use, not by 'QQmlPrivate::RegisterQmlUnitCacheHook(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlPrivate::RegisterQmlUnitCacheHook back gives a
    copy the ritual made for Python, in a new cute
    QQmlPrivate::RegisterQmlUnitCacheHook.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPrivate::RegisterQmlUnitCacheHook'

  #  Qt's '~QQmlPrivate::RegisterQmlUnitCacheHook()'. Naming it makes this a
  #  value class: Python owns every C++ QQmlPrivate::RegisterQmlUnitCacheHook
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QQmlPrivate24RegisterQmlUnitCacheHookD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlPrivate::RegisterQmlUnitCacheHook, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  structVersion = Field()
  lookupCachedQmlUnit = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @structVersion.GET
  def _getStructVersion(self) -> int:
    """
    Reads Qt's data member 'int
    QQmlPrivate::RegisterQmlUnitCacheHook::structVersion'.
    """
    #  reads the data member int
    #      QQmlPrivate::RegisterQmlUnitCacheHook::structVersion
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate24RegisterQmlUnitCacheHook13structVersion',
    )

  @lookupCachedQmlUnit.GET
  def _getLookupCachedQmlUnit(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQmlPrivate::QmlUnitCacheLookupFunction
    QQmlPrivate::RegisterQmlUnitCacheHook::lookupCachedQmlUnit'.
    """
    #  reads the data member QmlUnitCacheLookupFunction
    #      QQmlPrivate::RegisterQmlUnitCacheHook::lookupCachedQmlUnit
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate24RegisterQmlUnitCacheHook19lookupCachedQm'
        'lUnit',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @structVersion.SET
  def _setStructVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQmlPrivate::RegisterQmlUnitCacheHook::structVersion'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('structVersion', value, int)
    #  writes the data member int
    #      QQmlPrivate::RegisterQmlUnitCacheHook::structVersion
    self.uglySide.call(
        'ritual_set_11QQmlPrivate24RegisterQmlUnitCacheHook13structVersion',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> RegisterQmlUnitCacheHook:
    """
    Gives a new QQmlPrivate::RegisterQmlUnitCacheHook made by Qt's copy
    constructor: a C++ QQmlPrivate::RegisterQmlUnitCacheHook of its own,
    which Python owns, holding what this one holds.
    """
    return RegisterQmlUnitCacheHook(self)

  def __deepcopy__(self, memo: dict) -> RegisterQmlUnitCacheHook:
    """As '__copy__': C++ copies a QQmlPrivate::RegisterQmlUnitCacheHook whole."""
    return RegisterQmlUnitCacheHook(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::RegisterQmlUnitCacheHook::RegisterQmlUnitCacheHook()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-registerqmlunitcachehook.html
    """
    #  QQmlPrivate::RegisterQmlUnitCacheHook::RegisterQmlUnitCacheHook()
    self._noteCreation(RegisterQmlUnitCacheHook, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlPrivate24RegisterQmlUnitCacheHookC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: RegisterQmlUnitCacheHook) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::RegisterQmlUnitCacheHook::RegisterQmlUnitCacheHook(const
    QQmlPrivate::RegisterQmlUnitCacheHook &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-registerqmlunitcachehook.html

    Parameters
    ----------

    other : RegisterQmlUnitCacheHook
      Passed on as a value: Qt reads the C++
      QQmlPrivate::RegisterQmlUnitCacheHook, which stays Python's own.
    """
    #  QQmlPrivate::RegisterQmlUnitCacheHook::RegisterQmlUnitCacheHook(const
    #      QQmlPrivate::RegisterQmlUnitCacheHook &other)
    self._noteCreation(RegisterQmlUnitCacheHook, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlPrivate24RegisterQmlUnitCacheHookC1ERKS0_',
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
