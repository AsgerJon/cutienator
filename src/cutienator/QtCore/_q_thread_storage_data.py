"""
QThreadStorageData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qthreadstorage.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QThreadStorageData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QThreadStorageData: a plain Python object standing in
  front of one C++ QThreadStorageData.

  C++ hands a QThreadStorageData around as a copy, so every C++
  QThreadStorageData behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QThreadStorageData that has a ritual and that Python
  can call so far, 2 names in all: 'get', 'set'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QThreadStorageData that
  Python can read are attributes, 1 in all: 'id'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QThreadStorageData::~QThreadStorageData()': the destructor: Python
    removes its C++ QThreadStorageData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QThreadStorageData is created by 'QThreadStorageData(...)' at
    once where it is handed a cute object, a list, a map or memory, which Qt
    reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QThreadStorageData back gives a copy the ritual made
    for Python, in a new cute QThreadStorageData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QThreadStorageData'

  #  Qt's '~QThreadStorageData()'. Naming it makes this a value class: Python
  #  owns every C++ QThreadStorageData behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QThreadStorageDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QThreadStorageData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  id = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.GET
  def _getId(self) -> int:
    """
    Reads Qt's data member 'int QThreadStorageData::id'.
    """
    #  reads the data member int QThreadStorageData::id
    return self.uglySide.call('ritual_get_18QThreadStorageData2id')

  def get(self) -> Optional[int]:
    """
    Calls Qt's 'void **QThreadStorageData::get() const'.

    Qt's own words: https://doc.qt.io/qt-6/qthreadstoragedata.html#get

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void **', as a number; None when Qt gave
      back no address.
    """
    #  void **QThreadStorageData::get() const
    return self.uglySide.call('ritual_ZNK18QThreadStorageData3getEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.SET
  def _setId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QThreadStorageData::id'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('id', value, int)
    #  writes the data member int QThreadStorageData::id
    self.uglySide.call('ritual_set_18QThreadStorageData2id', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QThreadStorageData:
    """
    Gives a new QThreadStorageData made by Qt's copy constructor: a C++
    QThreadStorageData of its own, which Python owns, holding what this one
    holds.
    """
    return QThreadStorageData(self)

  def __deepcopy__(self, memo: dict) -> QThreadStorageData:
    """As '__copy__': C++ copies a QThreadStorageData whole."""
    return QThreadStorageData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QThreadStorageData) -> None:
    """
    Calls Qt's 'QThreadStorageData::QThreadStorageData(const
    QThreadStorageData &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qthreadstoragedata.html#QThreadStorageData

    Parameters
    ----------

    other : QThreadStorageData
      Passed on as a value: Qt reads the C++ QThreadStorageData, which stays
      Python's own.
    """
    #  QThreadStorageData::QThreadStorageData(const QThreadStorageData
    #      &other)
    self._noteCreation(QThreadStorageData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QThreadStorageDataC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

  @overload(int)
  @overload(NoneType)
  def __init__(self, func: Optional[int]) -> None:
    """
    Notes what was given, for Qt's
    'QThreadStorageData::QThreadStorageData(void (*)(void *) func)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qthreadstoragedata.html#QThreadStorageData

    Parameters
    ----------

    func : Optional[int]
      The address of a 'void (*)(void *)', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.
    """
    #  QThreadStorageData::QThreadStorageData(void (*)(void *) func)
    self._noteCreation(QThreadStorageData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QThreadStorageDataC1EPFvPvE',
        self._anAddress(func),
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

  @overload(object)
  def set(self, p: object) -> Optional[int]:
    """
    Calls Qt's 'void **QThreadStorageData::set(void *p)'.

    Qt's own words: https://doc.qt.io/qt-6/qthreadstoragedata.html#set

    Parameters
    ----------

    p : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void **', as a number; None when Qt gave
      back no address.
    """
    #  void **QThreadStorageData::set(void *p)
    p = self._memoryOf(p, None, True)
    return self.uglySide.call('ritual_ZN18QThreadStorageData3setEPv', p[0])
