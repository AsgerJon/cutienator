"""
QV4::Heap::MapIteratorObjectData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4mapiterator_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Heap::MapIteratorObjectData to be private: it declares the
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
from . import QV4


class MapIteratorObjectData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Heap::MapIteratorObjectData: a plain Python
  object standing in front of one C++ QV4::Heap::MapIteratorObjectData.

  C++ hands a QV4::Heap::MapIteratorObjectData around as a copy, so every C++
  QV4::Heap::MapIteratorObjectData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QV4::Heap::MapIteratorObjectData yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::Heap::MapIteratorObjectData that Python can read are attributes, 2 in
  all: 'iterationKind', 'mapNextIndex'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Heap::MapIteratorObjectData::~MapIteratorObjectData()': the
    destructor: Python removes its C++ QV4::Heap::MapIteratorObjectData by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::Heap::MapIteratorObjectData is created at the first use, not
    by 'QV4::Heap::MapIteratorObjectData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Heap::MapIteratorObjectData back gives a copy
    the ritual made for Python, in a new cute
    QV4::Heap::MapIteratorObjectData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::MapIteratorObjectData'

  #  Qt's '~QV4::Heap::MapIteratorObjectData()'. Naming it makes this a value
  #  class: Python owns every C++ QV4::Heap::MapIteratorObjectData behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV44Heap21MapIteratorObjectDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::MapIteratorObjectData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  iterationKind = Field()
  mapNextIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @iterationKind.GET
  def _getIterationKind(self) -> QV4.IteratorKind:
    """
    Reads Qt's data member 'QV4::IteratorKind
    QV4::Heap::MapIteratorObjectData::iterationKind'.
    """
    #  reads the data member IteratorKind
    #      QV4::Heap::MapIteratorObjectData::iterationKind
    return QV4.IteratorKind(self._callAs(
        'QV4::Heap::MapIteratorObjectData',
        'ritual_get_3QV44Heap21MapIteratorObjectData13iterationKind',
    ))

  @mapNextIndex.GET
  def _getMapNextIndex(self) -> int:
    """
    Reads Qt's data member 'quint32
    QV4::Heap::MapIteratorObjectData::mapNextIndex'.
    """
    #  reads the data member quint32
    #      QV4::Heap::MapIteratorObjectData::mapNextIndex
    return self._callAs(
        'QV4::Heap::MapIteratorObjectData',
        'ritual_get_3QV44Heap21MapIteratorObjectData12mapNextIndex',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @iterationKind.SET
  def _setIterationKind(self, value: QV4.IteratorKind) -> None:
    """
    Writes Qt's data member 'QV4::IteratorKind
    QV4::Heap::MapIteratorObjectData::iterationKind'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.IteratorKind):
      raise TypeException('iterationKind', value, QV4.IteratorKind)
    #  writes the data member IteratorKind
    #      QV4::Heap::MapIteratorObjectData::iterationKind
    self._callAs(
        'QV4::Heap::MapIteratorObjectData',
        'ritual_set_3QV44Heap21MapIteratorObjectData13iterationKind',
        value.value,
    )

  @mapNextIndex.SET
  def _setMapNextIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QV4::Heap::MapIteratorObjectData::mapNextIndex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mapNextIndex', value, int)
    #  writes the data member quint32
    #      QV4::Heap::MapIteratorObjectData::mapNextIndex
    self._callAs(
        'QV4::Heap::MapIteratorObjectData',
        'ritual_set_3QV44Heap21MapIteratorObjectData12mapNextIndex',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> MapIteratorObjectData:
    """
    Gives a new QV4::Heap::MapIteratorObjectData made by Qt's copy
    constructor: a C++ QV4::Heap::MapIteratorObjectData of its own, which
    Python owns, holding what this one holds.
    """
    return MapIteratorObjectData(self)

  def __deepcopy__(self, memo: dict) -> MapIteratorObjectData:
    """As '__copy__': C++ copies a QV4::Heap::MapIteratorObjectData whole."""
    return MapIteratorObjectData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::MapIteratorObjectData::MapIteratorObjectData()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-mapiteratorobjectdata.html
    """
    #  QV4::Heap::MapIteratorObjectData::MapIteratorObjectData()
    self._noteCreation(MapIteratorObjectData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap21MapIteratorObjectDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: MapIteratorObjectData) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::MapIteratorObjectData::MapIteratorObjectData(const
    QV4::Heap::MapIteratorObjectData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-mapiteratorobjectdata.html

    Parameters
    ----------

    other : MapIteratorObjectData
      Passed on as a value: Qt reads the C++
      QV4::Heap::MapIteratorObjectData, which stays Python's own.
    """
    #  QV4::Heap::MapIteratorObjectData::MapIteratorObjectData(const
    #      QV4::Heap::MapIteratorObjectData &other)
    self._noteCreation(MapIteratorObjectData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap21MapIteratorObjectDataC1ERKS1_',
        self._valueOf(other, 'QV4::Heap::MapIteratorObjectData'),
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
