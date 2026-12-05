"""
CacheEntry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectabstractitemmodelreplica_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means CacheEntry to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import Qt, QHash, QList


class CacheEntry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's CacheEntry: a plain Python object standing in front
  of one C++ CacheEntry.

  C++ hands a CacheEntry around as a copy, so every C++ CacheEntry behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's CacheEntry yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's CacheEntry that Python can read
  are attributes, 2 in all: 'data', 'flags'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'CacheEntry::~CacheEntry()': the destructor: Python removes its C++
    CacheEntry by it, and has no other use for it.

  What to expect
  --------------

  - The C++ CacheEntry is created at the first use, not by 'CacheEntry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a CacheEntry back gives a copy the ritual made for
    Python, in a new cute CacheEntry.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'CacheEntry'

  #  Qt's '~CacheEntry()'. Naming it makes this a value class: Python owns
  #  every C++ CacheEntry behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10CacheEntryD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's CacheEntry, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  data = Field()
  flags = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @data.GET
  def _getData(self) -> QHash[int, QVariant]:
    """
    Reads Qt's data member 'QHash<int, QVariant> CacheEntry::data' in place:
    what it gives stands for the member itself, and a change made through it
    changes this CacheEntry. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<int, QVariant> CacheEntry::data
    address = self.uglySide.call('ritual_get_10CacheEntry4data')
    from ..QtCore import QVariant
    return QHash[int, QVariant]._cuteInside(address, self)

  @flags.GET
  def _getFlags(self) -> Qt.ItemFlags:
    """
    Reads Qt's data member 'Qt::ItemFlags CacheEntry::flags'.
    """
    #  reads the data member Qt::ItemFlags CacheEntry::flags
    return Qt.ItemFlags(self.uglySide.call('ritual_get_10CacheEntry5flags'))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @data.SET
  def _setData(self, value: QHash[int, QVariant]) -> None:
    """
    Writes Qt's data member 'QHash<int, QVariant> CacheEntry::data'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QHash[int, QVariant](value)
    if not isinstance(value, QHash[int, QVariant]):
      raise TypeException('data', value, QHash[int, QVariant])
    #  writes the data member QHash<int, QVariant> CacheEntry::data
    self.uglySide.call('ritual_set_10CacheEntry4data', self._valueOf(value))

  @flags.SET
  def _setFlags(self, value: Qt.ItemFlags) -> None:
    """
    Writes Qt's data member 'Qt::ItemFlags CacheEntry::flags'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.ItemFlags):
      raise TypeException('flags', value, Qt.ItemFlags)
    #  writes the data member Qt::ItemFlags CacheEntry::flags
    self.uglySide.call('ritual_set_10CacheEntry5flags', value.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> CacheEntry:
    """
    Gives a new CacheEntry made by Qt's copy constructor: a C++ CacheEntry of
    its own, which Python owns, holding what this one holds.
    """
    return CacheEntry(self)

  def __deepcopy__(self, memo: dict) -> CacheEntry:
    """As '__copy__': C++ copies a CacheEntry whole."""
    return CacheEntry(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'CacheEntry::CacheEntry()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/cacheentry.html#CacheEntry
    """
    #  CacheEntry::CacheEntry()
    self._noteCreation(CacheEntry, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN10CacheEntryC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: CacheEntry) -> None:
    """
    Notes what was given, for Qt's 'CacheEntry::CacheEntry(const CacheEntry
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/cacheentry.html#CacheEntry

    Parameters
    ----------

    other : CacheEntry
      Passed on as a value: Qt reads the C++ CacheEntry, which stays Python's
      own.
    """
    #  CacheEntry::CacheEntry(const CacheEntry &other)
    self._noteCreation(CacheEntry, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN10CacheEntryC1ERKS_',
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


#  Qt's 'QList<CacheEntry>': the list of CacheEntry, which
#  'QList[CacheEntry]' gives. It is made here, so that there is one as soon
#  as there can be a CacheEntry. Qt has a name of its own for it.
CachedRowEntry = QList.createSpecialization(
    CacheEntry, 'value',
    name='CachedRowEntry',
    make='ritual_list_make_CacheEntry',
    add='ritual_list_add_CacheEntry',
    size='ritual_list_size_CacheEntry',
    at='ritual_list_at_CacheEntry',
    drop='ritual_list_drop_CacheEntry',
)
