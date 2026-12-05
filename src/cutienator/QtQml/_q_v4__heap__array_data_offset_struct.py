"""
QV4::Heap::ArrayDataOffsetStruct binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4arraydata_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::Heap::ArrayDataOffsetStruct to be private: it declares the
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


class ArrayDataOffsetStruct(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Heap::ArrayDataOffsetStruct: a plain Python
  object standing in front of one C++ QV4::Heap::ArrayDataOffsetStruct.

  C++ hands a QV4::Heap::ArrayDataOffsetStruct around as a copy, so every C++
  QV4::Heap::ArrayDataOffsetStruct behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QV4::Heap::ArrayDataOffsetStruct yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::Heap::ArrayDataOffsetStruct that Python can read are attributes, 5 in
  all: 'type', 'unused', 'offset', 'attrs', 'sparse'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Heap::ArrayDataOffsetStruct::~ArrayDataOffsetStruct()': the
    destructor: Python removes its C++ QV4::Heap::ArrayDataOffsetStruct by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::Heap::ArrayDataOffsetStruct is created at the first use, not
    by 'QV4::Heap::ArrayDataOffsetStruct(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Heap::ArrayDataOffsetStruct back gives a copy
    the ritual made for Python, in a new cute
    QV4::Heap::ArrayDataOffsetStruct.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::ArrayDataOffsetStruct'

  #  Qt's '~QV4::Heap::ArrayDataOffsetStruct()'. Naming it makes this a value
  #  class: Python owns every C++ QV4::Heap::ArrayDataOffsetStruct behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV44Heap21ArrayDataOffsetStructD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::ArrayDataOffsetStruct, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  type = Field()
  unused = Field()
  offset = Field()
  attrs = Field()
  sparse = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.GET
  def _getType(self) -> int:
    """
    Reads Qt's data member 'ushort QV4::Heap::ArrayDataOffsetStruct::type'.
    """
    #  reads the data member ushort QV4::Heap::ArrayDataOffsetStruct::type
    return self._callAs(
        'QV4::Heap::ArrayDataOffsetStruct',
        'ritual_get_3QV44Heap21ArrayDataOffsetStruct4type',
    )

  @unused.GET
  def _getUnused(self) -> int:
    """
    Reads Qt's data member 'ushort QV4::Heap::ArrayDataOffsetStruct::unused'.
    """
    #  reads the data member ushort QV4::Heap::ArrayDataOffsetStruct::unused
    return self._callAs(
        'QV4::Heap::ArrayDataOffsetStruct',
        'ritual_get_3QV44Heap21ArrayDataOffsetStruct6unused',
    )

  @offset.GET
  def _getOffset(self) -> int:
    """
    Reads Qt's data member 'uint QV4::Heap::ArrayDataOffsetStruct::offset'.
    """
    #  reads the data member uint QV4::Heap::ArrayDataOffsetStruct::offset
    return self._callAs(
        'QV4::Heap::ArrayDataOffsetStruct',
        'ritual_get_3QV44Heap21ArrayDataOffsetStruct6offset',
    )

  @attrs.GET
  def _getAttrs(self) -> Optional[QV4.PropertyAttributes]:
    """
    Reads Qt's data member 'QV4::PropertyAttributes *
    QV4::Heap::ArrayDataOffsetStruct::attrs'.
    """
    #  reads the data member PropertyAttributes *
    #      QV4::Heap::ArrayDataOffsetStruct::attrs
    address = self._callAs(
        'QV4::Heap::ArrayDataOffsetStruct',
        'ritual_get_3QV44Heap21ArrayDataOffsetStruct5attrs',
    )
    return QV4.PropertyAttributes._cuteAt(address)

  @sparse.GET
  def _getSparse(self) -> Optional[QV4.SparseArray]:
    """
    Reads Qt's data member 'QV4::SparseArray *
    QV4::Heap::ArrayDataOffsetStruct::sparse'.
    """
    #  reads the data member SparseArray *
    #      QV4::Heap::ArrayDataOffsetStruct::sparse
    address = self._callAs(
        'QV4::Heap::ArrayDataOffsetStruct',
        'ritual_get_3QV44Heap21ArrayDataOffsetStruct6sparse',
    )
    return QV4.SparseArray._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.SET
  def _setType(self, value: int) -> None:
    """
    Writes Qt's data member 'ushort QV4::Heap::ArrayDataOffsetStruct::type'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('type', value, int)
    #  writes the data member ushort QV4::Heap::ArrayDataOffsetStruct::type
    self._callAs(
        'QV4::Heap::ArrayDataOffsetStruct',
        'ritual_set_3QV44Heap21ArrayDataOffsetStruct4type',
        value,
    )

  @unused.SET
  def _setUnused(self, value: int) -> None:
    """
    Writes Qt's data member 'ushort
    QV4::Heap::ArrayDataOffsetStruct::unused'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('unused', value, int)
    #  writes the data member ushort QV4::Heap::ArrayDataOffsetStruct::unused
    self._callAs(
        'QV4::Heap::ArrayDataOffsetStruct',
        'ritual_set_3QV44Heap21ArrayDataOffsetStruct6unused',
        value,
    )

  @offset.SET
  def _setOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QV4::Heap::ArrayDataOffsetStruct::offset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('offset', value, int)
    #  writes the data member uint QV4::Heap::ArrayDataOffsetStruct::offset
    self._callAs(
        'QV4::Heap::ArrayDataOffsetStruct',
        'ritual_set_3QV44Heap21ArrayDataOffsetStruct6offset',
        value,
    )

  @attrs.SET
  def _setAttrs(self, value: QV4.PropertyAttributes) -> None:
    """
    Writes Qt's data member 'QV4::PropertyAttributes *
    QV4::Heap::ArrayDataOffsetStruct::attrs'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.PropertyAttributes, NoneType)):
      raise TypeException('attrs', value, QV4.PropertyAttributes, NoneType)
    #  writes the data member PropertyAttributes *
    #      QV4::Heap::ArrayDataOffsetStruct::attrs
    self._callAs(
        'QV4::Heap::ArrayDataOffsetStruct',
        'ritual_set_3QV44Heap21ArrayDataOffsetStruct5attrs',
        self._addressOf(value),
    )

  @sparse.SET
  def _setSparse(self, value: QV4.SparseArray) -> None:
    """
    Writes Qt's data member 'QV4::SparseArray *
    QV4::Heap::ArrayDataOffsetStruct::sparse'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.SparseArray, NoneType)):
      raise TypeException('sparse', value, QV4.SparseArray, NoneType)
    #  writes the data member SparseArray *
    #      QV4::Heap::ArrayDataOffsetStruct::sparse
    self._callAs(
        'QV4::Heap::ArrayDataOffsetStruct',
        'ritual_set_3QV44Heap21ArrayDataOffsetStruct6sparse',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ArrayDataOffsetStruct:
    """
    Gives a new QV4::Heap::ArrayDataOffsetStruct made by Qt's copy
    constructor: a C++ QV4::Heap::ArrayDataOffsetStruct of its own, which
    Python owns, holding what this one holds.
    """
    return ArrayDataOffsetStruct(self)

  def __deepcopy__(self, memo: dict) -> ArrayDataOffsetStruct:
    """As '__copy__': C++ copies a QV4::Heap::ArrayDataOffsetStruct whole."""
    return ArrayDataOffsetStruct(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::ArrayDataOffsetStruct::ArrayDataOffsetStruct()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-arraydataoffsetstruct.html
    """
    #  QV4::Heap::ArrayDataOffsetStruct::ArrayDataOffsetStruct()
    self._noteCreation(ArrayDataOffsetStruct, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap21ArrayDataOffsetStructC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ArrayDataOffsetStruct) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Heap::ArrayDataOffsetStruct::ArrayDataOffsetStruct(const
    QV4::Heap::ArrayDataOffsetStruct &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-arraydataoffsetstruct.html

    Parameters
    ----------

    other : ArrayDataOffsetStruct
      Passed on as a value: Qt reads the C++
      QV4::Heap::ArrayDataOffsetStruct, which stays Python's own.
    """
    #  QV4::Heap::ArrayDataOffsetStruct::ArrayDataOffsetStruct(const
    #      QV4::Heap::ArrayDataOffsetStruct &other)
    self._noteCreation(ArrayDataOffsetStruct, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap21ArrayDataOffsetStructC1ERKS1_',
        self._valueOf(other, 'QV4::Heap::ArrayDataOffsetStruct'),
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
