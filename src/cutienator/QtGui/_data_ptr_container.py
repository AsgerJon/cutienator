"""
DataPtrContainer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qpainter_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means DataPtrContainer to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class DataPtrContainer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DataPtrContainer: a plain Python object standing in
  front of one C++ DataPtrContainer.

  C++ hands a DataPtrContainer around as a copy, so every C++
  DataPtrContainer behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's DataPtrContainer yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's DataPtrContainer that Python
  can read are attributes, 1 in all: 'ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DataPtrContainer::~DataPtrContainer()': the destructor: Python
    removes its C++ DataPtrContainer by it, and has no other use for it.
  - Qt's 'writes the data member void * DataPtrContainer::ptr': a data member
    of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ DataPtrContainer is created at the first use, not by
    'DataPtrContainer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a DataPtrContainer back gives a copy the ritual made
    for Python, in a new cute DataPtrContainer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DataPtrContainer'

  #  Qt's '~DataPtrContainer()'. Naming it makes this a value class: Python
  #  owns every C++ DataPtrContainer behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16DataPtrContainerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DataPtrContainer, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ptr.GET
  def _getPtr(self) -> Optional[int]:
    """
    Reads Qt's data member 'void * DataPtrContainer::ptr'.
    """
    #  reads the data member void * DataPtrContainer::ptr
    return self.uglySide.call('ritual_get_16DataPtrContainer3ptr')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> DataPtrContainer:
    """
    Gives a new DataPtrContainer made by Qt's copy constructor: a C++
    DataPtrContainer of its own, which Python owns, holding what this one
    holds.
    """
    return DataPtrContainer(self)

  def __deepcopy__(self, memo: dict) -> DataPtrContainer:
    """As '__copy__': C++ copies a DataPtrContainer whole."""
    return DataPtrContainer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DataPtrContainer::DataPtrContainer()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/dataptrcontainer.html#DataPtrContainer
    """
    #  DataPtrContainer::DataPtrContainer()
    self._noteCreation(DataPtrContainer, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16DataPtrContainerC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: DataPtrContainer) -> None:
    """
    Notes what was given, for Qt's 'DataPtrContainer::DataPtrContainer(const
    DataPtrContainer &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/dataptrcontainer.html#DataPtrContainer

    Parameters
    ----------

    other : DataPtrContainer
      Passed on as a value: Qt reads the C++ DataPtrContainer, which stays
      Python's own.
    """
    #  DataPtrContainer::DataPtrContainer(const DataPtrContainer &other)
    self._noteCreation(DataPtrContainer, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16DataPtrContainerC1ERKS_', self._valueOf(other),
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
