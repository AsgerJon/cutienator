"""
HPack::CodeEntry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/huffman_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means HPack::CodeEntry to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class CodeEntry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's HPack::CodeEntry: a plain Python object standing in
  front of one C++ HPack::CodeEntry.

  C++ hands a HPack::CodeEntry around as a copy, so every C++
  HPack::CodeEntry behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's HPack::CodeEntry yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's HPack::CodeEntry that Python
  can read are attributes, 3 in all: 'byteValue', 'huffmanCode', 'bitLength';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'HPack::CodeEntry::~CodeEntry()': the destructor: Python removes its
    C++ HPack::CodeEntry by it, and has no other use for it.

  What to expect
  --------------

  - The C++ HPack::CodeEntry is created at the first use, not by
    'HPack::CodeEntry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a HPack::CodeEntry back gives a copy the ritual made
    for Python, in a new cute HPack::CodeEntry.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'HPack::CodeEntry'

  #  Qt's '~HPack::CodeEntry()'. Naming it makes this a value class: Python
  #  owns every C++ HPack::CodeEntry behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN5HPack9CodeEntryD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's HPack::CodeEntry, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  byteValue = Field()
  huffmanCode = Field()
  bitLength = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @byteValue.GET
  def _getByteValue(self) -> int:
    """
    Reads Qt's data member 'quint32 HPack::CodeEntry::byteValue'.
    """
    #  reads the data member quint32 HPack::CodeEntry::byteValue
    return self.uglySide.call('ritual_get_5HPack9CodeEntry9byteValue')

  @huffmanCode.GET
  def _getHuffmanCode(self) -> int:
    """
    Reads Qt's data member 'quint32 HPack::CodeEntry::huffmanCode'.
    """
    #  reads the data member quint32 HPack::CodeEntry::huffmanCode
    return self.uglySide.call('ritual_get_5HPack9CodeEntry11huffmanCode')

  @bitLength.GET
  def _getBitLength(self) -> int:
    """
    Reads Qt's data member 'quint32 HPack::CodeEntry::bitLength'.
    """
    #  reads the data member quint32 HPack::CodeEntry::bitLength
    return self.uglySide.call('ritual_get_5HPack9CodeEntry9bitLength')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @byteValue.SET
  def _setByteValue(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 HPack::CodeEntry::byteValue'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('byteValue', value, int)
    #  writes the data member quint32 HPack::CodeEntry::byteValue
    self.uglySide.call('ritual_set_5HPack9CodeEntry9byteValue', value)

  @huffmanCode.SET
  def _setHuffmanCode(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 HPack::CodeEntry::huffmanCode'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('huffmanCode', value, int)
    #  writes the data member quint32 HPack::CodeEntry::huffmanCode
    self.uglySide.call('ritual_set_5HPack9CodeEntry11huffmanCode', value)

  @bitLength.SET
  def _setBitLength(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 HPack::CodeEntry::bitLength'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bitLength', value, int)
    #  writes the data member quint32 HPack::CodeEntry::bitLength
    self.uglySide.call('ritual_set_5HPack9CodeEntry9bitLength', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> CodeEntry:
    """
    Gives a new HPack::CodeEntry made by Qt's copy constructor: a C++
    HPack::CodeEntry of its own, which Python owns, holding what this one
    holds.
    """
    return CodeEntry(self)

  def __deepcopy__(self, memo: dict) -> CodeEntry:
    """As '__copy__': C++ copies a HPack::CodeEntry whole."""
    return CodeEntry(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'HPack::CodeEntry::CodeEntry()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/hpack-codeentry.html#CodeEntry
    """
    #  HPack::CodeEntry::CodeEntry()
    self._noteCreation(CodeEntry, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN5HPack9CodeEntryC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: CodeEntry) -> None:
    """
    Notes what was given, for Qt's 'HPack::CodeEntry::CodeEntry(const
    HPack::CodeEntry &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/hpack-codeentry.html#CodeEntry

    Parameters
    ----------

    other : CodeEntry
      Passed on as a value: Qt reads the C++ HPack::CodeEntry, which stays
      Python's own.
    """
    #  HPack::CodeEntry::CodeEntry(const HPack::CodeEntry &other)
    self._noteCreation(CodeEntry, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN5HPack9CodeEntryC1ERKS0_',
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
