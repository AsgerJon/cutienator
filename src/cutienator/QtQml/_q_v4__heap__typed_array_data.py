"""
QV4::Heap::TypedArrayData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4typedarray_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::Heap::TypedArrayData to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class TypedArrayData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Heap::TypedArrayData: a plain Python object
  standing in front of one C++ QV4::Heap::TypedArrayData.

  C++ hands a QV4::Heap::TypedArrayData around as a copy, so every C++
  QV4::Heap::TypedArrayData behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::Heap::TypedArrayData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::Heap::TypedArrayData that Python can read are attributes, 4 in all:
  'type', 'byteLength', 'byteOffset', 'arrayType'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Heap::TypedArrayData::~TypedArrayData()': the destructor:
    Python removes its C++ QV4::Heap::TypedArrayData by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QV4::Heap::TypedArrayData is created at the first use, not by
    'QV4::Heap::TypedArrayData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Heap::TypedArrayData back gives a copy the
    ritual made for Python, in a new cute QV4::Heap::TypedArrayData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::TypedArrayData'

  #  Qt's '~QV4::Heap::TypedArrayData()'. Naming it makes this a value class:
  #  Python owns every C++ QV4::Heap::TypedArrayData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV44Heap14TypedArrayDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::TypedArrayData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  type = Field()
  byteLength = Field()
  byteOffset = Field()
  arrayType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.GET
  def _getType(self) -> Optional[QV4.TypedArrayOperations]:
    """
    Reads Qt's data member 'const QV4::TypedArrayOperations *
    QV4::Heap::TypedArrayData::type'.
    """
    #  reads the data member const TypedArrayOperations *
    #      QV4::Heap::TypedArrayData::type
    address = self._callAs(
        'QV4::Heap::TypedArrayData',
        'ritual_get_3QV44Heap14TypedArrayData4type',
    )
    return QV4.TypedArrayOperations._cuteAt(address)

  @byteLength.GET
  def _getByteLength(self) -> int:
    """
    Reads Qt's data member 'uint QV4::Heap::TypedArrayData::byteLength'.
    """
    #  reads the data member uint QV4::Heap::TypedArrayData::byteLength
    return self._callAs(
        'QV4::Heap::TypedArrayData',
        'ritual_get_3QV44Heap14TypedArrayData10byteLength',
    )

  @byteOffset.GET
  def _getByteOffset(self) -> int:
    """
    Reads Qt's data member 'uint QV4::Heap::TypedArrayData::byteOffset'.
    """
    #  reads the data member uint QV4::Heap::TypedArrayData::byteOffset
    return self._callAs(
        'QV4::Heap::TypedArrayData',
        'ritual_get_3QV44Heap14TypedArrayData10byteOffset',
    )

  @arrayType.GET
  def _getArrayType(self) -> int:
    """
    Reads Qt's data member 'uint QV4::Heap::TypedArrayData::arrayType'.
    """
    #  reads the data member uint QV4::Heap::TypedArrayData::arrayType
    return self._callAs(
        'QV4::Heap::TypedArrayData',
        'ritual_get_3QV44Heap14TypedArrayData9arrayType',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.SET
  def _setType(self, value: QV4.TypedArrayOperations) -> None:
    """
    Writes Qt's data member 'const QV4::TypedArrayOperations *
    QV4::Heap::TypedArrayData::type'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.TypedArrayOperations, NoneType)):
      raise TypeException('type', value, QV4.TypedArrayOperations, NoneType)
    #  writes the data member const TypedArrayOperations *
    #      QV4::Heap::TypedArrayData::type
    self._callAs(
        'QV4::Heap::TypedArrayData',
        'ritual_set_3QV44Heap14TypedArrayData4type',
        self._addressOf(value),
    )

  @byteLength.SET
  def _setByteLength(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QV4::Heap::TypedArrayData::byteLength'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('byteLength', value, int)
    #  writes the data member uint QV4::Heap::TypedArrayData::byteLength
    self._callAs(
        'QV4::Heap::TypedArrayData',
        'ritual_set_3QV44Heap14TypedArrayData10byteLength',
        value,
    )

  @byteOffset.SET
  def _setByteOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QV4::Heap::TypedArrayData::byteOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('byteOffset', value, int)
    #  writes the data member uint QV4::Heap::TypedArrayData::byteOffset
    self._callAs(
        'QV4::Heap::TypedArrayData',
        'ritual_set_3QV44Heap14TypedArrayData10byteOffset',
        value,
    )

  @arrayType.SET
  def _setArrayType(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QV4::Heap::TypedArrayData::arrayType'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('arrayType', value, int)
    #  writes the data member uint QV4::Heap::TypedArrayData::arrayType
    self._callAs(
        'QV4::Heap::TypedArrayData',
        'ritual_set_3QV44Heap14TypedArrayData9arrayType',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> TypedArrayData:
    """
    Gives a new QV4::Heap::TypedArrayData made by Qt's copy constructor: a
    C++ QV4::Heap::TypedArrayData of its own, which Python owns, holding what
    this one holds.
    """
    return TypedArrayData(self)

  def __deepcopy__(self, memo: dict) -> TypedArrayData:
    """As '__copy__': C++ copies a QV4::Heap::TypedArrayData whole."""
    return TypedArrayData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::TypedArrayData::TypedArrayData()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-typedarraydata.html#TypedArrayData
    """
    #  QV4::Heap::TypedArrayData::TypedArrayData()
    self._noteCreation(TypedArrayData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap14TypedArrayDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: TypedArrayData) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::TypedArrayData::TypedArrayData(const
    QV4::Heap::TypedArrayData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-typedarraydata.html#TypedArrayData

    Parameters
    ----------

    other : TypedArrayData
      Passed on as a value: Qt reads the C++ QV4::Heap::TypedArrayData, which
      stays Python's own.
    """
    #  QV4::Heap::TypedArrayData::TypedArrayData(const
    #      QV4::Heap::TypedArrayData &other)
    self._noteCreation(TypedArrayData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap14TypedArrayDataC1ERKS1_',
        self._valueOf(other, 'QV4::Heap::TypedArrayData'),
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
