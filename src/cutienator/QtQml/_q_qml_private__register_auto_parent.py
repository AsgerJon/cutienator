"""
QQmlPrivate::RegisterAutoParent binding of the Qt C++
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


class RegisterAutoParent(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPrivate::RegisterAutoParent: a plain Python
  object standing in front of one C++ QQmlPrivate::RegisterAutoParent.

  C++ hands a QQmlPrivate::RegisterAutoParent around as a copy, so every C++
  QQmlPrivate::RegisterAutoParent behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQmlPrivate::RegisterAutoParent yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlPrivate::RegisterAutoParent that Python can read are attributes, 2 in
  all: 'structVersion', 'function'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlPrivate::RegisterAutoParent::~RegisterAutoParent()': the
    destructor: Python removes its C++ QQmlPrivate::RegisterAutoParent by it,
    and has no other use for it.
  - Qt's 'writes the data member AutoParentFunction
    QQmlPrivate::RegisterAutoParent::function': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQmlPrivate::RegisterAutoParent is created at the first use, not
    by 'QQmlPrivate::RegisterAutoParent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlPrivate::RegisterAutoParent back gives a copy the
    ritual made for Python, in a new cute QQmlPrivate::RegisterAutoParent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPrivate::RegisterAutoParent'

  #  Qt's '~QQmlPrivate::RegisterAutoParent()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlPrivate::RegisterAutoParent behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QQmlPrivate18RegisterAutoParentD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlPrivate::RegisterAutoParent, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  structVersion = Field()
  function = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @structVersion.GET
  def _getStructVersion(self) -> int:
    """
    Reads Qt's data member 'int
    QQmlPrivate::RegisterAutoParent::structVersion'.
    """
    #  reads the data member int
    #      QQmlPrivate::RegisterAutoParent::structVersion
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate18RegisterAutoParent13structVersion',
    )

  @function.GET
  def _getFunction(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQmlPrivate::AutoParentFunction
    QQmlPrivate::RegisterAutoParent::function'.
    """
    #  reads the data member AutoParentFunction
    #      QQmlPrivate::RegisterAutoParent::function
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate18RegisterAutoParent8function',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @structVersion.SET
  def _setStructVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQmlPrivate::RegisterAutoParent::structVersion'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('structVersion', value, int)
    #  writes the data member int
    #      QQmlPrivate::RegisterAutoParent::structVersion
    self.uglySide.call(
        'ritual_set_11QQmlPrivate18RegisterAutoParent13structVersion', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> RegisterAutoParent:
    """
    Gives a new QQmlPrivate::RegisterAutoParent made by Qt's copy
    constructor: a C++ QQmlPrivate::RegisterAutoParent of its own, which
    Python owns, holding what this one holds.
    """
    return RegisterAutoParent(self)

  def __deepcopy__(self, memo: dict) -> RegisterAutoParent:
    """As '__copy__': C++ copies a QQmlPrivate::RegisterAutoParent whole."""
    return RegisterAutoParent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::RegisterAutoParent::RegisterAutoParent()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-registerautoparent.html
    """
    #  QQmlPrivate::RegisterAutoParent::RegisterAutoParent()
    self._noteCreation(RegisterAutoParent, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlPrivate18RegisterAutoParentC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: RegisterAutoParent) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::RegisterAutoParent::RegisterAutoParent(const
    QQmlPrivate::RegisterAutoParent &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-registerautoparent.html

    Parameters
    ----------

    other : RegisterAutoParent
      Passed on as a value: Qt reads the C++ QQmlPrivate::RegisterAutoParent,
      which stays Python's own.
    """
    #  QQmlPrivate::RegisterAutoParent::RegisterAutoParent(const
    #      QQmlPrivate::RegisterAutoParent &other)
    self._noteCreation(RegisterAutoParent, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlPrivate18RegisterAutoParentC1ERKS0_',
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
