"""
Qt3DCore::AlignedAllocator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qresourcemanager_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DCore::AlignedAllocator to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class AlignedAllocator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DCore::AlignedAllocator: a plain Python object
  standing in front of one C++ Qt3DCore::AlignedAllocator.

  C++ hands a Qt3DCore::AlignedAllocator around as a copy, so every C++
  Qt3DCore::AlignedAllocator behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's Qt3DCore::AlignedAllocator that has a ritual and
  that Python can call so far, 2 names in all: 'allocate', 'release'. It can
  be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::AlignedAllocator::~AlignedAllocator()': the destructor:
    Python removes its C++ Qt3DCore::AlignedAllocator by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ Qt3DCore::AlignedAllocator is created at the first use, not by
    'Qt3DCore::AlignedAllocator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DCore::AlignedAllocator back gives a copy the
    ritual made for Python, in a new cute Qt3DCore::AlignedAllocator.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int)
  def allocate(size: int) -> Optional[int]:
    """
    Calls Qt's 'void *Qt3DCore::AlignedAllocator::allocate(uint size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-alignedallocator.html#allocate

    Parameters
    ----------

    size : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *Qt3DCore::AlignedAllocator::allocate(uint size)
    return Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore16AlignedAllocator8allocateEj', size,
    )

  @staticmethod
  @overload(object)
  def release(p: object) -> None:
    """
    Calls Qt's 'void Qt3DCore::AlignedAllocator::release(void *p)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-alignedallocator.html#release

    Parameters
    ----------

    p : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void Qt3DCore::AlignedAllocator::release(void *p)
    p = CuteMixin._memoryOf(p, None, True)
    Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore16AlignedAllocator7releaseEPv', p[0],
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::AlignedAllocator'

  #  Qt's '~Qt3DCore::AlignedAllocator()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DCore::AlignedAllocator behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8Qt3DCore16AlignedAllocatorD1Ev'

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

  def __copy__(self) -> AlignedAllocator:
    """
    Gives a new Qt3DCore::AlignedAllocator made by Qt's copy constructor: a
    C++ Qt3DCore::AlignedAllocator of its own, which Python owns, holding
    what this one holds.
    """
    return AlignedAllocator(self)

  def __deepcopy__(self, memo: dict) -> AlignedAllocator:
    """As '__copy__': C++ copies a Qt3DCore::AlignedAllocator whole."""
    return AlignedAllocator(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::AlignedAllocator::AlignedAllocator()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-alignedallocator.html#AlignedAllocator
    """
    #  Qt3DCore::AlignedAllocator::AlignedAllocator()
    self._noteCreation(AlignedAllocator, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore16AlignedAllocatorC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: AlignedAllocator) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::AlignedAllocator::AlignedAllocator(const
    Qt3DCore::AlignedAllocator &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-alignedallocator.html#AlignedAllocator

    Parameters
    ----------

    other : AlignedAllocator
      Passed on as a value: Qt reads the C++ Qt3DCore::AlignedAllocator,
      which stays Python's own.
    """
    #  Qt3DCore::AlignedAllocator::AlignedAllocator(const
    #      Qt3DCore::AlignedAllocator &other)
    self._noteCreation(AlignedAllocator, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore16AlignedAllocatorC1ERKS0_',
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
