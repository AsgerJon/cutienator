"""
HPack::PrefixTableEntry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/huffman_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means HPack::PrefixTableEntry to be private: it declares the class in a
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


class PrefixTableEntry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's HPack::PrefixTableEntry: a plain Python object
  standing in front of one C++ HPack::PrefixTableEntry.

  C++ hands a HPack::PrefixTableEntry around as a copy, so every C++
  HPack::PrefixTableEntry behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's HPack::PrefixTableEntry yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  HPack::PrefixTableEntry that Python can read are attributes, 3 in all:
  'bitLength', 'nextTable', 'byteValue'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'HPack::PrefixTableEntry::~PrefixTableEntry()': the destructor:
    Python removes its C++ HPack::PrefixTableEntry by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ HPack::PrefixTableEntry is created at the first use, not by
    'HPack::PrefixTableEntry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a HPack::PrefixTableEntry back gives a copy the ritual
    made for Python, in a new cute HPack::PrefixTableEntry.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'HPack::PrefixTableEntry'

  #  Qt's '~HPack::PrefixTableEntry()'. Naming it makes this a value class:
  #  Python owns every C++ HPack::PrefixTableEntry behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN5HPack16PrefixTableEntryD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's HPack::PrefixTableEntry, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  bitLength = Field()
  nextTable = Field()
  byteValue = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @bitLength.GET
  def _getBitLength(self) -> int:
    """
    Reads Qt's data member 'quint32 HPack::PrefixTableEntry::bitLength'.
    """
    #  reads the data member quint32 HPack::PrefixTableEntry::bitLength
    return self.uglySide.call(
        'ritual_get_5HPack16PrefixTableEntry9bitLength',
    )

  @nextTable.GET
  def _getNextTable(self) -> int:
    """
    Reads Qt's data member 'quint32 HPack::PrefixTableEntry::nextTable'.
    """
    #  reads the data member quint32 HPack::PrefixTableEntry::nextTable
    return self.uglySide.call(
        'ritual_get_5HPack16PrefixTableEntry9nextTable',
    )

  @byteValue.GET
  def _getByteValue(self) -> int:
    """
    Reads Qt's data member 'quint32 HPack::PrefixTableEntry::byteValue'.
    """
    #  reads the data member quint32 HPack::PrefixTableEntry::byteValue
    return self.uglySide.call(
        'ritual_get_5HPack16PrefixTableEntry9byteValue',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @bitLength.SET
  def _setBitLength(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 HPack::PrefixTableEntry::bitLength'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bitLength', value, int)
    #  writes the data member quint32 HPack::PrefixTableEntry::bitLength
    self.uglySide.call(
        'ritual_set_5HPack16PrefixTableEntry9bitLength', value,
    )

  @nextTable.SET
  def _setNextTable(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 HPack::PrefixTableEntry::nextTable'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nextTable', value, int)
    #  writes the data member quint32 HPack::PrefixTableEntry::nextTable
    self.uglySide.call(
        'ritual_set_5HPack16PrefixTableEntry9nextTable', value,
    )

  @byteValue.SET
  def _setByteValue(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 HPack::PrefixTableEntry::byteValue'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('byteValue', value, int)
    #  writes the data member quint32 HPack::PrefixTableEntry::byteValue
    self.uglySide.call(
        'ritual_set_5HPack16PrefixTableEntry9byteValue', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> PrefixTableEntry:
    """
    Gives a new HPack::PrefixTableEntry made by Qt's copy constructor: a C++
    HPack::PrefixTableEntry of its own, which Python owns, holding what this
    one holds.
    """
    return PrefixTableEntry(self)

  def __deepcopy__(self, memo: dict) -> PrefixTableEntry:
    """As '__copy__': C++ copies a HPack::PrefixTableEntry whole."""
    return PrefixTableEntry(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'HPack::PrefixTableEntry::PrefixTableEntry()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/hpack-prefixtableentry.html#PrefixTableEntry
    """
    #  HPack::PrefixTableEntry::PrefixTableEntry()
    self._noteCreation(PrefixTableEntry, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN5HPack16PrefixTableEntryC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: PrefixTableEntry) -> None:
    """
    Notes what was given, for Qt's
    'HPack::PrefixTableEntry::PrefixTableEntry(const HPack::PrefixTableEntry
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/hpack-prefixtableentry.html#PrefixTableEntry

    Parameters
    ----------

    other : PrefixTableEntry
      Passed on as a value: Qt reads the C++ HPack::PrefixTableEntry, which
      stays Python's own.
    """
    #  HPack::PrefixTableEntry::PrefixTableEntry(const
    #      HPack::PrefixTableEntry &other)
    self._noteCreation(PrefixTableEntry, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN5HPack16PrefixTableEntryC1ERKS0_',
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
