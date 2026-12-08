"""
QtUniqueHandleTraits::FILEHandleTraits binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/quniquehandle_types_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QtUniqueHandleTraits::FILEHandleTraits to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class FILEHandleTraits(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtUniqueHandleTraits::FILEHandleTraits: a plain
  Python object standing in front of one C++
  QtUniqueHandleTraits::FILEHandleTraits.

  C++ hands a QtUniqueHandleTraits::FILEHandleTraits around as a copy, so
  every C++ QtUniqueHandleTraits::FILEHandleTraits behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtUniqueHandleTraits::FILEHandleTraits that has a
  ritual and that Python can call so far, 2 names in all: 'invalidValue',
  'close'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtUniqueHandleTraits::FILEHandleTraits::~FILEHandleTraits()': the
    destructor: Python removes its C++ QtUniqueHandleTraits::FILEHandleTraits
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QtUniqueHandleTraits::FILEHandleTraits is created at the first
    use, not by 'QtUniqueHandleTraits::FILEHandleTraits(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtUniqueHandleTraits::FILEHandleTraits back gives a
    copy the ritual made for Python, in a new cute
    QtUniqueHandleTraits::FILEHandleTraits.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def invalidValue() -> Optional[int]:
    """
    Calls Qt's 'Type QtUniqueHandleTraits::FILEHandleTraits::invalidValue()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtuniquehandletraits-filehandletraits.html

    Returns
    -------

    Optional[int]
      The address Qt gave back, a
      'QtUniqueHandleTraits::FILEHandleTraits::Type', as a number; None when
      Qt gave back no address.
    """
    #  Type QtUniqueHandleTraits::FILEHandleTraits::invalidValue()
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN20QtUniqueHandleTraits16FILEHandleTraits12invalidValueEv',
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def close(handle: Optional[int]) -> bool:
    """
    Calls Qt's 'bool QtUniqueHandleTraits::FILEHandleTraits::close(Type
    handle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtuniquehandletraits-filehandletraits.html#close

    Parameters
    ----------

    handle : Optional[int]
      The address of a 'FILE', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  bool QtUniqueHandleTraits::FILEHandleTraits::close(Type handle)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN20QtUniqueHandleTraits16FILEHandleTraits5closeEP8_IO_FILE',
        handle,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtUniqueHandleTraits::FILEHandleTraits'

  #  Qt's '~QtUniqueHandleTraits::FILEHandleTraits()'. Naming it makes this a
  #  value class: Python owns every C++
  #  QtUniqueHandleTraits::FILEHandleTraits behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN20QtUniqueHandleTraits16FILEHandleTraitsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> FILEHandleTraits:
    """
    Gives a new QtUniqueHandleTraits::FILEHandleTraits made by Qt's copy
    constructor: a C++ QtUniqueHandleTraits::FILEHandleTraits of its own,
    which Python owns, holding what this one holds.
    """
    return FILEHandleTraits(self)

  def __deepcopy__(self, memo: dict) -> FILEHandleTraits:
    """As '__copy__': C++ copies a QtUniqueHandleTraits::FILEHandleTraits whole."""
    return FILEHandleTraits(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtUniqueHandleTraits::FILEHandleTraits::FILEHandleTraits()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtuniquehandletraits-filehandletraits.html
    """
    #  QtUniqueHandleTraits::FILEHandleTraits::FILEHandleTraits()
    self._noteCreation(FILEHandleTraits, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN20QtUniqueHandleTraits16FILEHandleTraitsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: FILEHandleTraits) -> None:
    """
    Notes what was given, for Qt's
    'QtUniqueHandleTraits::FILEHandleTraits::FILEHandleTraits(const
    QtUniqueHandleTraits::FILEHandleTraits &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtuniquehandletraits-filehandletraits.html

    Parameters
    ----------

    other : FILEHandleTraits
      Passed on as a value: Qt reads the C++
      QtUniqueHandleTraits::FILEHandleTraits, which stays Python's own.
    """
    #  QtUniqueHandleTraits::FILEHandleTraits::FILEHandleTraits(const
    #      QtUniqueHandleTraits::FILEHandleTraits &other)
    self._noteCreation(FILEHandleTraits, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN20QtUniqueHandleTraits16FILEHandleTraitsC1ERKS0_',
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
