"""
QV4::PropertyHashData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4internalclass_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::PropertyHashData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class PropertyHashData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::PropertyHashData: a plain Python object standing
  in front of one C++ QV4::PropertyHashData.

  C++ hands a QV4::PropertyHashData around as a copy, so every C++
  QV4::PropertyHashData behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::PropertyHashData yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QV4::PropertyHashData
  that Python can read are attributes, 5 in all: 'refCount', 'alloc', 'size',
  'numBits', 'entries'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::PropertyHashData::~PropertyHashData()': the destructor: Python
    removes its C++ QV4::PropertyHashData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::PropertyHashData is created at the first use, not by
    'QV4::PropertyHashData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::PropertyHashData back gives a copy the ritual
    made for Python, in a new cute QV4::PropertyHashData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::PropertyHashData'

  #  What C++ makes a QV4::PropertyHashData of, unasked, where a
  #  QV4::PropertyHashData is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QV4::PropertyHashData is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QV4::PropertyHashData()'. Naming it makes this a value class:
  #  Python owns every C++ QV4::PropertyHashData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV416PropertyHashDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::PropertyHashData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  refCount = Field()
  alloc = Field()
  size = Field()
  numBits = Field()
  entries = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @refCount.GET
  def _getRefCount(self) -> int:
    """
    Reads Qt's data member 'int QV4::PropertyHashData::refCount'.
    """
    #  reads the data member int QV4::PropertyHashData::refCount
    return self.uglySide.call('ritual_get_3QV416PropertyHashData8refCount')

  @alloc.GET
  def _getAlloc(self) -> int:
    """
    Reads Qt's data member 'int QV4::PropertyHashData::alloc'.
    """
    #  reads the data member int QV4::PropertyHashData::alloc
    return self.uglySide.call('ritual_get_3QV416PropertyHashData5alloc')

  @size.GET
  def _getSize(self) -> int:
    """
    Reads Qt's data member 'int QV4::PropertyHashData::size'.
    """
    #  reads the data member int QV4::PropertyHashData::size
    return self.uglySide.call('ritual_get_3QV416PropertyHashData4size')

  @numBits.GET
  def _getNumBits(self) -> int:
    """
    Reads Qt's data member 'int QV4::PropertyHashData::numBits'.
    """
    #  reads the data member int QV4::PropertyHashData::numBits
    return self.uglySide.call('ritual_get_3QV416PropertyHashData7numBits')

  @entries.GET
  def _getEntries(self) -> Optional[QV4.PropertyHash.Entry]:
    """
    Reads Qt's data member 'QV4::PropertyHash::Entry *
    QV4::PropertyHashData::entries'.
    """
    #  reads the data member PropertyHash::Entry *
    #      QV4::PropertyHashData::entries
    address = self.uglySide.call('ritual_get_3QV416PropertyHashData7entries')
    return QV4.PropertyHash.Entry._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @refCount.SET
  def _setRefCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::PropertyHashData::refCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('refCount', value, int)
    #  writes the data member int QV4::PropertyHashData::refCount
    self.uglySide.call('ritual_set_3QV416PropertyHashData8refCount', value)

  @alloc.SET
  def _setAlloc(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::PropertyHashData::alloc'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('alloc', value, int)
    #  writes the data member int QV4::PropertyHashData::alloc
    self.uglySide.call('ritual_set_3QV416PropertyHashData5alloc', value)

  @size.SET
  def _setSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::PropertyHashData::size'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('size', value, int)
    #  writes the data member int QV4::PropertyHashData::size
    self.uglySide.call('ritual_set_3QV416PropertyHashData4size', value)

  @numBits.SET
  def _setNumBits(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::PropertyHashData::numBits'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('numBits', value, int)
    #  writes the data member int QV4::PropertyHashData::numBits
    self.uglySide.call('ritual_set_3QV416PropertyHashData7numBits', value)

  @entries.SET
  def _setEntries(self, value: QV4.PropertyHash.Entry) -> None:
    """
    Writes Qt's data member 'QV4::PropertyHash::Entry *
    QV4::PropertyHashData::entries'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.PropertyHash.Entry, NoneType)):
      raise TypeException('entries', value, QV4.PropertyHash.Entry, NoneType)
    #  writes the data member PropertyHash::Entry *
    #      QV4::PropertyHashData::entries
    self.uglySide.call(
        'ritual_set_3QV416PropertyHashData7entries', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> PropertyHashData:
    """
    Gives a new QV4::PropertyHashData made by Qt's copy constructor: a C++
    QV4::PropertyHashData of its own, which Python owns, holding what this
    one holds.
    """
    return PropertyHashData(self)

  def __deepcopy__(self, memo: dict) -> PropertyHashData:
    """As '__copy__': C++ copies a QV4::PropertyHashData whole."""
    return PropertyHashData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def __init__(self, numBits: int) -> None:
    """
    Notes what was given, for Qt's
    'QV4::PropertyHashData::PropertyHashData(int numBits)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-propertyhashdata.html#PropertyHashData

    Parameters
    ----------

    numBits : int
      Passed on as it is.
    """
    #  QV4::PropertyHashData::PropertyHashData(int numBits)
    self._noteCreation(PropertyHashData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV416PropertyHashDataC1Ei', numBits,
    ))

  @overload(THIS)
  def __init__(self, other: PropertyHashData) -> None:
    """
    Notes what was given, for Qt's
    'QV4::PropertyHashData::PropertyHashData(const QV4::PropertyHashData
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-propertyhashdata.html#PropertyHashData

    Parameters
    ----------

    other : PropertyHashData
      Passed on as a value: Qt reads the C++ QV4::PropertyHashData, which
      stays Python's own.
    """
    #  QV4::PropertyHashData::PropertyHashData(const QV4::PropertyHashData
    #      &other)
    self._noteCreation(PropertyHashData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV416PropertyHashDataC1ERKS0_',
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
