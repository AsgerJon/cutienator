"""
QV4::Heap::DataViewOffsetStruct binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4dataview_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::Heap::DataViewOffsetStruct to be private: it declares the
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


class DataViewOffsetStruct(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Heap::DataViewOffsetStruct: a plain Python
  object standing in front of one C++ QV4::Heap::DataViewOffsetStruct.

  C++ hands a QV4::Heap::DataViewOffsetStruct around as a copy, so every C++
  QV4::Heap::DataViewOffsetStruct behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QV4::Heap::DataViewOffsetStruct yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::Heap::DataViewOffsetStruct that Python can read are attributes, 2 in
  all: 'byteLength', 'byteOffset'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Heap::DataViewOffsetStruct::~DataViewOffsetStruct()': the
    destructor: Python removes its C++ QV4::Heap::DataViewOffsetStruct by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::Heap::DataViewOffsetStruct is created at the first use, not
    by 'QV4::Heap::DataViewOffsetStruct(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Heap::DataViewOffsetStruct back gives a copy the
    ritual made for Python, in a new cute QV4::Heap::DataViewOffsetStruct.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::DataViewOffsetStruct'

  #  Qt's '~QV4::Heap::DataViewOffsetStruct()'. Naming it makes this a value
  #  class: Python owns every C++ QV4::Heap::DataViewOffsetStruct behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV44Heap20DataViewOffsetStructD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::DataViewOffsetStruct, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  byteLength = Field()
  byteOffset = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @byteLength.GET
  def _getByteLength(self) -> int:
    """
    Reads Qt's data member 'uint
    QV4::Heap::DataViewOffsetStruct::byteLength'.
    """
    #  reads the data member uint QV4::Heap::DataViewOffsetStruct::byteLength
    return self._callAs(
        'QV4::Heap::DataViewOffsetStruct',
        'ritual_get_3QV44Heap20DataViewOffsetStruct10byteLength',
    )

  @byteOffset.GET
  def _getByteOffset(self) -> int:
    """
    Reads Qt's data member 'uint
    QV4::Heap::DataViewOffsetStruct::byteOffset'.
    """
    #  reads the data member uint QV4::Heap::DataViewOffsetStruct::byteOffset
    return self._callAs(
        'QV4::Heap::DataViewOffsetStruct',
        'ritual_get_3QV44Heap20DataViewOffsetStruct10byteOffset',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @byteLength.SET
  def _setByteLength(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QV4::Heap::DataViewOffsetStruct::byteLength'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('byteLength', value, int)
    #  writes the data member uint
    #      QV4::Heap::DataViewOffsetStruct::byteLength
    self._callAs(
        'QV4::Heap::DataViewOffsetStruct',
        'ritual_set_3QV44Heap20DataViewOffsetStruct10byteLength',
        value,
    )

  @byteOffset.SET
  def _setByteOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QV4::Heap::DataViewOffsetStruct::byteOffset'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('byteOffset', value, int)
    #  writes the data member uint
    #      QV4::Heap::DataViewOffsetStruct::byteOffset
    self._callAs(
        'QV4::Heap::DataViewOffsetStruct',
        'ritual_set_3QV44Heap20DataViewOffsetStruct10byteOffset',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> DataViewOffsetStruct:
    """
    Gives a new QV4::Heap::DataViewOffsetStruct made by Qt's copy
    constructor: a C++ QV4::Heap::DataViewOffsetStruct of its own, which
    Python owns, holding what this one holds.
    """
    return DataViewOffsetStruct(self)

  def __deepcopy__(self, memo: dict) -> DataViewOffsetStruct:
    """As '__copy__': C++ copies a QV4::Heap::DataViewOffsetStruct whole."""
    return DataViewOffsetStruct(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::DataViewOffsetStruct::DataViewOffsetStruct()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-dataviewoffsetstruct.html
    """
    #  QV4::Heap::DataViewOffsetStruct::DataViewOffsetStruct()
    self._noteCreation(DataViewOffsetStruct, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap20DataViewOffsetStructC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: DataViewOffsetStruct) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::DataViewOffsetStruct::DataViewOffsetStruct(const
    QV4::Heap::DataViewOffsetStruct &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-dataviewoffsetstruct.html

    Parameters
    ----------

    other : DataViewOffsetStruct
      Passed on as a value: Qt reads the C++ QV4::Heap::DataViewOffsetStruct,
      which stays Python's own.
    """
    #  QV4::Heap::DataViewOffsetStruct::DataViewOffsetStruct(const
    #      QV4::Heap::DataViewOffsetStruct &other)
    self._noteCreation(DataViewOffsetStruct, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap20DataViewOffsetStructC1ERKS1_',
        self._valueOf(other, 'QV4::Heap::DataViewOffsetStruct'),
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
