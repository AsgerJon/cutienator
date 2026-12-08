"""
QV4::Heap::ArgumentsObjectData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4argumentsobject_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Heap::ArgumentsObjectData to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class ArgumentsObjectData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Heap::ArgumentsObjectData: a plain Python object
  standing in front of one C++ QV4::Heap::ArgumentsObjectData.

  C++ hands a QV4::Heap::ArgumentsObjectData around as a copy, so every C++
  QV4::Heap::ArgumentsObjectData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QV4::Heap::ArgumentsObjectData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::Heap::ArgumentsObjectData that Python can read are attributes, 3 in
  all: 'fullyCreated', 'argCount', 'mapped'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Heap::ArgumentsObjectData::~ArgumentsObjectData()': the
    destructor: Python removes its C++ QV4::Heap::ArgumentsObjectData by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::Heap::ArgumentsObjectData is created at the first use, not
    by 'QV4::Heap::ArgumentsObjectData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Heap::ArgumentsObjectData back gives a copy the
    ritual made for Python, in a new cute QV4::Heap::ArgumentsObjectData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::ArgumentsObjectData'

  #  Qt's '~QV4::Heap::ArgumentsObjectData()'. Naming it makes this a value
  #  class: Python owns every C++ QV4::Heap::ArgumentsObjectData behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV44Heap19ArgumentsObjectDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::ArgumentsObjectData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  fullyCreated = Field()
  argCount = Field()
  mapped = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fullyCreated.GET
  def _getFullyCreated(self) -> bool:
    """
    Reads Qt's data member 'bool
    QV4::Heap::ArgumentsObjectData::fullyCreated'.
    """
    #  reads the data member bool
    #      QV4::Heap::ArgumentsObjectData::fullyCreated
    return self._callAs(
        'QV4::Heap::ArgumentsObjectData',
        'ritual_get_3QV44Heap19ArgumentsObjectData12fullyCreated',
    )

  @argCount.GET
  def _getArgCount(self) -> int:
    """
    Reads Qt's data member 'uint QV4::Heap::ArgumentsObjectData::argCount'.
    """
    #  reads the data member uint QV4::Heap::ArgumentsObjectData::argCount
    return self._callAs(
        'QV4::Heap::ArgumentsObjectData',
        'ritual_get_3QV44Heap19ArgumentsObjectData8argCount',
    )

  @mapped.GET
  def _getMapped(self) -> int:
    """
    Reads Qt's data member 'quint64 QV4::Heap::ArgumentsObjectData::mapped'.
    """
    #  reads the data member quint64 QV4::Heap::ArgumentsObjectData::mapped
    return self._callAs(
        'QV4::Heap::ArgumentsObjectData',
        'ritual_get_3QV44Heap19ArgumentsObjectData6mapped',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fullyCreated.SET
  def _setFullyCreated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QV4::Heap::ArgumentsObjectData::fullyCreated'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('fullyCreated', value, bool)
    #  writes the data member bool
    #      QV4::Heap::ArgumentsObjectData::fullyCreated
    self._callAs(
        'QV4::Heap::ArgumentsObjectData',
        'ritual_set_3QV44Heap19ArgumentsObjectData12fullyCreated',
        value,
    )

  @argCount.SET
  def _setArgCount(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QV4::Heap::ArgumentsObjectData::argCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('argCount', value, int)
    #  writes the data member uint QV4::Heap::ArgumentsObjectData::argCount
    self._callAs(
        'QV4::Heap::ArgumentsObjectData',
        'ritual_set_3QV44Heap19ArgumentsObjectData8argCount',
        value,
    )

  @mapped.SET
  def _setMapped(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64 QV4::Heap::ArgumentsObjectData::mapped'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mapped', value, int)
    #  writes the data member quint64 QV4::Heap::ArgumentsObjectData::mapped
    self._callAs(
        'QV4::Heap::ArgumentsObjectData',
        'ritual_set_3QV44Heap19ArgumentsObjectData6mapped',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ArgumentsObjectData:
    """
    Gives a new QV4::Heap::ArgumentsObjectData made by Qt's copy constructor:
    a C++ QV4::Heap::ArgumentsObjectData of its own, which Python owns,
    holding what this one holds.
    """
    return ArgumentsObjectData(self)

  def __deepcopy__(self, memo: dict) -> ArgumentsObjectData:
    """As '__copy__': C++ copies a QV4::Heap::ArgumentsObjectData whole."""
    return ArgumentsObjectData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::ArgumentsObjectData::ArgumentsObjectData()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-argumentsobjectdata.html
    """
    #  QV4::Heap::ArgumentsObjectData::ArgumentsObjectData()
    self._noteCreation(ArgumentsObjectData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap19ArgumentsObjectDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ArgumentsObjectData) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::ArgumentsObjectData::ArgumentsObjectData(const
    QV4::Heap::ArgumentsObjectData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-argumentsobjectdata.html

    Parameters
    ----------

    other : ArgumentsObjectData
      Passed on as a value: Qt reads the C++ QV4::Heap::ArgumentsObjectData,
      which stays Python's own.
    """
    #  QV4::Heap::ArgumentsObjectData::ArgumentsObjectData(const
    #      QV4::Heap::ArgumentsObjectData &other)
    self._noteCreation(ArgumentsObjectData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap19ArgumentsObjectDataC1ERKS1_',
        self._valueOf(other, 'QV4::Heap::ArgumentsObjectData'),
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
