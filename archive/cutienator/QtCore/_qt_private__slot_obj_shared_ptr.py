"""
QtPrivate::SlotObjSharedPtr binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qobjectdefs_impl.h, Qt 6.12.0. Changes made here are lost, save
#  'get', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from .QtPrivate import QSlotObjectBase
  from typing import Never, Optional


class SlotObjSharedPtr(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::SlotObjSharedPtr: a plain Python object
  standing in front of one C++ QtPrivate::SlotObjSharedPtr.

  C++ hands a QtPrivate::SlotObjSharedPtr around as a copy, so every C++
  QtPrivate::SlotObjSharedPtr behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QtPrivate::SlotObjSharedPtr that has a ritual and
  that Python can call so far, 3 names in all: 'swap', '__bool__', 'get'. It
  can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::SlotObjSharedPtr::SlotObjSharedPtr(std::nullptr_t a0)':
    takes in Python what 'QtPrivate::SlotObjSharedPtr::SlotObjSharedPtr()'
    takes.
  - Qt's 'SlotObjSharedPtr &QtPrivate::SlotObjSharedPtr::operator=(const
    SlotObjSharedPtr &other)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QtPrivate::SlotObjSharedPtr::SlotObjSharedPtr(SlotObjSharedPtr
    &&other)': takes a type Python has no way to hand over yet.
  - Qt's 'SlotObjSharedPtr
    &QtPrivate::SlotObjSharedPtr::operator=(SlotObjSharedPtr &&other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QtPrivate::SlotObjSharedPtr::~SlotObjSharedPtr()': the destructor:
    Python removes its C++ QtPrivate::SlotObjSharedPtr by it, and has no
    other use for it.

  What has no ritual
  ------------------

  2 of the 12 functions Qt declares: 2 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ QtPrivate::SlotObjSharedPtr is created at the first use, not by
    'QtPrivate::SlotObjSharedPtr(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::SlotObjSharedPtr back gives a copy the
    ritual made for Python, in a new cute QtPrivate::SlotObjSharedPtr.
  - Qt's 'get', whose type C++ works out from its body, is written by
    hand, on the hand ritual 'ritual_cute_slot_obj_shared_ptr_get': it
    gives the slot object as a cute QtPrivate::QSlotObjectBase that holds
    a copy of the pointer, or None; see 'get'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::SlotObjSharedPtr'

  #  Qt's '~QtPrivate::SlotObjSharedPtr()'. Naming it makes this a value
  #  class: Python owns every C++ QtPrivate::SlotObjSharedPtr behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate16SlotObjSharedPtrD1Ev'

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

  def __copy__(self) -> SlotObjSharedPtr:
    """
    Gives a new QtPrivate::SlotObjSharedPtr made by Qt's copy constructor: a
    C++ QtPrivate::SlotObjSharedPtr of its own, which Python owns, holding
    what this one holds.
    """
    return SlotObjSharedPtr(self)

  def __deepcopy__(self, memo: dict) -> SlotObjSharedPtr:
    """As '__copy__': C++ copies a QtPrivate::SlotObjSharedPtr whole."""
    return SlotObjSharedPtr(self)

  def __bool__(self) -> bool:
    """
    Calls Qt's 'bool QtPrivate::SlotObjSharedPtr::operator bool() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-slotobjsharedptr.html#operator bool
    """
    #  bool QtPrivate::SlotObjSharedPtr::operator bool() const
    return self.uglySide.call('ritual_ZNK9QtPrivate16SlotObjSharedPtrcvbEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::SlotObjSharedPtr::SlotObjSharedPtr()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-slotobjsharedptr.html#SlotObjSharedPtr
    """
    #  QtPrivate::SlotObjSharedPtr::SlotObjSharedPtr()
    self._noteCreation(SlotObjSharedPtr, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate16SlotObjSharedPtrC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: SlotObjSharedPtr) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::SlotObjSharedPtr::SlotObjSharedPtr(const SlotObjSharedPtr
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-slotobjsharedptr.html#SlotObjSharedPtr

    Parameters
    ----------

    other : SlotObjSharedPtr
      Passed on as a value: Qt reads the C++ QtPrivate::SlotObjSharedPtr,
      which stays Python's own.
    """
    #  QtPrivate::SlotObjSharedPtr::SlotObjSharedPtr(const SlotObjSharedPtr
    #      &other)
    self._noteCreation(SlotObjSharedPtr, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate16SlotObjSharedPtrC1ERKS0_',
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

  @overload(THIS)
  def swap(self, other: SlotObjSharedPtr) -> None:
    """
    Calls Qt's 'void QtPrivate::SlotObjSharedPtr::swap(SlotObjSharedPtr
    &other)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-slotobjsharedptr.html#swap

    Parameters
    ----------

    other : SlotObjSharedPtr
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QtPrivate::SlotObjSharedPtr::swap(SlotObjSharedPtr &other)
    self.uglySide.call(
        'ritual_ZN9QtPrivate16SlotObjSharedPtr4swapERS0_',
        self._addressOf(other),
    )

  def get(self) -> Optional[QSlotObjectBase]:
    """
    Gives the slot object the pointer holds, as Qt's 'auto
    QtPrivate::SlotObjSharedPtr::get() const', whose type C++ works out
    from its body: a 'QtPrivate::QSlotObjectBase *'. Written by hand, on
    the hand ritual 'ritual_cute_slot_obj_shared_ptr_get'. A smart pointer
    of C++ is in Python the object it points at, so the cute object given
    holds a copy of this pointer, made by Qt's copy constructor, which
    counts one more holder of the slot object: the slot object lives as
    long as the cute object, whatever this pointer holds later.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-slotobjsharedptr.html#get

    Returns
    -------

    Optional[QSlotObjectBase]
      A new cute QtPrivate::QSlotObjectBase standing for the slot object,
      which Python never removes. None where the pointer holds none.
    """
    #  auto QtPrivate::SlotObjSharedPtr::get() const
    address = self.uglySide.call('ritual_cute_slot_obj_shared_ptr_get')
    if address is None:
      return None
    #  QtPrivate::SlotObjSharedPtr::SlotObjSharedPtr(const SlotObjSharedPtr
    #      &other)
    holder = SlotObjSharedPtr._cuteOwning(Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate16SlotObjSharedPtrC1ERKS0_',
        self._valueOf(self),
    ))
    from .QtPrivate import QSlotObjectBase
    return QSlotObjectBase._cuteInside(address, holder)
