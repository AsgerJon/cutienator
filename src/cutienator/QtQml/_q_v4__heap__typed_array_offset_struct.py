"""
QV4::Heap::TypedArrayOffsetStruct binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4typedarray_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::Heap::TypedArrayOffsetStruct to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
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


class TypedArrayOffsetStruct(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Heap::TypedArrayOffsetStruct: a plain Python
  object standing in front of one C++ QV4::Heap::TypedArrayOffsetStruct.

  C++ hands a QV4::Heap::TypedArrayOffsetStruct around as a copy, so every
  C++ QV4::Heap::TypedArrayOffsetStruct behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QV4::Heap::TypedArrayOffsetStruct yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::Heap::TypedArrayOffsetStruct that Python can read are attributes, 4 in
  all: 'type', 'byteLength', 'byteOffset', 'arrayType'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Heap::TypedArrayOffsetStruct::~TypedArrayOffsetStruct()': the
    destructor: Python removes its C++ QV4::Heap::TypedArrayOffsetStruct by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::Heap::TypedArrayOffsetStruct is created at the first use,
    not by 'QV4::Heap::TypedArrayOffsetStruct(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Heap::TypedArrayOffsetStruct back gives a copy
    the ritual made for Python, in a new cute
    QV4::Heap::TypedArrayOffsetStruct.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::TypedArrayOffsetStruct'

  #  Qt's '~QV4::Heap::TypedArrayOffsetStruct()'. Naming it makes this a
  #  value class: Python owns every C++ QV4::Heap::TypedArrayOffsetStruct
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV44Heap22TypedArrayOffsetStructD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::TypedArrayOffsetStruct, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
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
    QV4::Heap::TypedArrayOffsetStruct::type'.
    """
    #  reads the data member const TypedArrayOperations *
    #      QV4::Heap::TypedArrayOffsetStruct::type
    address = self._callAs(
        'QV4::Heap::TypedArrayOffsetStruct',
        'ritual_get_3QV44Heap22TypedArrayOffsetStruct4type',
    )
    return QV4.TypedArrayOperations._cuteAt(address)

  @byteLength.GET
  def _getByteLength(self) -> int:
    """
    Reads Qt's data member 'uint
    QV4::Heap::TypedArrayOffsetStruct::byteLength'.
    """
    #  reads the data member uint
    #      QV4::Heap::TypedArrayOffsetStruct::byteLength
    return self._callAs(
        'QV4::Heap::TypedArrayOffsetStruct',
        'ritual_get_3QV44Heap22TypedArrayOffsetStruct10byteLength',
    )

  @byteOffset.GET
  def _getByteOffset(self) -> int:
    """
    Reads Qt's data member 'uint
    QV4::Heap::TypedArrayOffsetStruct::byteOffset'.
    """
    #  reads the data member uint
    #      QV4::Heap::TypedArrayOffsetStruct::byteOffset
    return self._callAs(
        'QV4::Heap::TypedArrayOffsetStruct',
        'ritual_get_3QV44Heap22TypedArrayOffsetStruct10byteOffset',
    )

  @arrayType.GET
  def _getArrayType(self) -> int:
    """
    Reads Qt's data member 'uint
    QV4::Heap::TypedArrayOffsetStruct::arrayType'.
    """
    #  reads the data member uint
    #      QV4::Heap::TypedArrayOffsetStruct::arrayType
    return self._callAs(
        'QV4::Heap::TypedArrayOffsetStruct',
        'ritual_get_3QV44Heap22TypedArrayOffsetStruct9arrayType',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.SET
  def _setType(self, value: QV4.TypedArrayOperations) -> None:
    """
    Writes Qt's data member 'const QV4::TypedArrayOperations *
    QV4::Heap::TypedArrayOffsetStruct::type'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.TypedArrayOperations, NoneType)):
      raise TypeException('type', value, QV4.TypedArrayOperations, NoneType)
    #  writes the data member const TypedArrayOperations *
    #      QV4::Heap::TypedArrayOffsetStruct::type
    self._callAs(
        'QV4::Heap::TypedArrayOffsetStruct',
        'ritual_set_3QV44Heap22TypedArrayOffsetStruct4type',
        self._addressOf(value),
    )

  @byteLength.SET
  def _setByteLength(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QV4::Heap::TypedArrayOffsetStruct::byteLength'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('byteLength', value, int)
    #  writes the data member uint
    #      QV4::Heap::TypedArrayOffsetStruct::byteLength
    self._callAs(
        'QV4::Heap::TypedArrayOffsetStruct',
        'ritual_set_3QV44Heap22TypedArrayOffsetStruct10byteLength',
        value,
    )

  @byteOffset.SET
  def _setByteOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QV4::Heap::TypedArrayOffsetStruct::byteOffset'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('byteOffset', value, int)
    #  writes the data member uint
    #      QV4::Heap::TypedArrayOffsetStruct::byteOffset
    self._callAs(
        'QV4::Heap::TypedArrayOffsetStruct',
        'ritual_set_3QV44Heap22TypedArrayOffsetStruct10byteOffset',
        value,
    )

  @arrayType.SET
  def _setArrayType(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QV4::Heap::TypedArrayOffsetStruct::arrayType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('arrayType', value, int)
    #  writes the data member uint
    #      QV4::Heap::TypedArrayOffsetStruct::arrayType
    self._callAs(
        'QV4::Heap::TypedArrayOffsetStruct',
        'ritual_set_3QV44Heap22TypedArrayOffsetStruct9arrayType',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> TypedArrayOffsetStruct:
    """
    Gives a new QV4::Heap::TypedArrayOffsetStruct made by Qt's copy
    constructor: a C++ QV4::Heap::TypedArrayOffsetStruct of its own, which
    Python owns, holding what this one holds.
    """
    return TypedArrayOffsetStruct(self)

  def __deepcopy__(self, memo: dict) -> TypedArrayOffsetStruct:
    """As '__copy__': C++ copies a QV4::Heap::TypedArrayOffsetStruct whole."""
    return TypedArrayOffsetStruct(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::TypedArrayOffsetStruct::TypedArrayOffsetStruct()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-typedarrayoffsetstruct.html
    """
    #  QV4::Heap::TypedArrayOffsetStruct::TypedArrayOffsetStruct()
    self._noteCreation(TypedArrayOffsetStruct, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap22TypedArrayOffsetStructC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: TypedArrayOffsetStruct) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::TypedArrayOffsetStruct::TypedArrayOffsetStruct(const
    QV4::Heap::TypedArrayOffsetStruct &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-typedarrayoffsetstruct.html

    Parameters
    ----------

    other : TypedArrayOffsetStruct
      Passed on as a value: Qt reads the C++
      QV4::Heap::TypedArrayOffsetStruct, which stays Python's own.
    """
    #  QV4::Heap::TypedArrayOffsetStruct::TypedArrayOffsetStruct(const
    #      QV4::Heap::TypedArrayOffsetStruct &other)
    self._noteCreation(TypedArrayOffsetStruct, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap22TypedArrayOffsetStructC1ERKS1_',
        self._valueOf(other, 'QV4::Heap::TypedArrayOffsetStruct'),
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
