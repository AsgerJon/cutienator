"""
HPack::HuffmanDecoder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/huffman_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means HPack::HuffmanDecoder to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import HPack

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class HuffmanDecoder(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's HPack::HuffmanDecoder: a plain Python object standing
  in front of one C++ HPack::HuffmanDecoder.

  C++ hands a HPack::HuffmanDecoder around as a copy, so every C++
  HPack::HuffmanDecoder behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's HPack::HuffmanDecoder that has a ritual and that
  Python can call so far, 4 names in all: 'decodeStream', 'addTable',
  'tableEntry', 'setTableEntry'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's HPack::HuffmanDecoder that Python can
  read are attributes, 1 in all: 'minCodeLength'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'HPack::HuffmanDecoder::~HuffmanDecoder()': the destructor: Python
    removes its C++ HPack::HuffmanDecoder by it, and has no other use for it.

  What to expect
  --------------

  - The C++ HPack::HuffmanDecoder is created at the first use, not by
    'HPack::HuffmanDecoder(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a HPack::HuffmanDecoder back gives a copy the ritual
    made for Python, in a new cute HPack::HuffmanDecoder.
  """

  #  The enums Qt writes inside HPack::HuffmanDecoder, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class BitConstants(CuteNum, scoped=True):
    """
    The enum 'HPack::HuffmanDecoder::BitConstants' of Qt, with the 2 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    rootPrefix = Kee[int](9)
    childPrefix = Kee[int](6)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'HPack::HuffmanDecoder'

  #  Qt's '~HPack::HuffmanDecoder()'. Naming it makes this a value class:
  #  Python owns every C++ HPack::HuffmanDecoder behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN5HPack14HuffmanDecoderD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's HPack::HuffmanDecoder, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  minCodeLength = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @minCodeLength.GET
  def _getMinCodeLength(self) -> int:
    """
    Reads Qt's data member 'quint32 HPack::HuffmanDecoder::minCodeLength'.
    """
    #  reads the data member quint32 HPack::HuffmanDecoder::minCodeLength
    return self.uglySide.call(
        'ritual_get_5HPack14HuffmanDecoder13minCodeLength',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @minCodeLength.SET
  def _setMinCodeLength(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 HPack::HuffmanDecoder::minCodeLength'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('minCodeLength', value, int)
    #  writes the data member quint32 HPack::HuffmanDecoder::minCodeLength
    self.uglySide.call(
        'ritual_set_5HPack14HuffmanDecoder13minCodeLength', value,
    )

  @overload(WAIT['HPack.PrefixTable'], int, WAIT['HPack.PrefixTableEntry'])
  def setTableEntry(
      self,
      table: HPack.PrefixTable,
      index: int,
      entry: HPack.PrefixTableEntry,
  ) -> None:
    """
    Calls Qt's 'void HPack::HuffmanDecoder::setTableEntry(PrefixTable table,
    quint32 index, PrefixTableEntry entry)'.

    Qt's own words:
    https://doc.qt.io/qt-6/hpack-huffmandecoder.html#setTableEntry

    Parameters
    ----------

    table : HPack.PrefixTable
      Passed on as a value: Qt reads the C++ HPack::PrefixTable, which stays
      Python's own.

    index : int
      Passed on as it is.

    entry : HPack.PrefixTableEntry
      Passed on as a value: Qt reads the C++ HPack::PrefixTableEntry, which
      stays Python's own.
    """
    #  void HPack::HuffmanDecoder::setTableEntry(PrefixTable table, quint32
    #      index, PrefixTableEntry entry)
    self.uglySide.call(
        'ritual_ZN5HPack14HuffmanDecoder13setTableEntryENS_11PrefixTableEjN'
        'S_16PrefixTableEntryE',
        self._valueOf(table), index, self._valueOf(entry),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> HuffmanDecoder:
    """
    Gives a new HPack::HuffmanDecoder made by Qt's copy constructor: a C++
    HPack::HuffmanDecoder of its own, which Python owns, holding what this
    one holds.
    """
    return HuffmanDecoder(self)

  def __deepcopy__(self, memo: dict) -> HuffmanDecoder:
    """As '__copy__': C++ copies a HPack::HuffmanDecoder whole."""
    return HuffmanDecoder(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'HPack::HuffmanDecoder::HuffmanDecoder()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/hpack-huffmandecoder.html#HuffmanDecoder
    """
    #  HPack::HuffmanDecoder::HuffmanDecoder()
    self._noteCreation(HuffmanDecoder, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN5HPack14HuffmanDecoderC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: HuffmanDecoder) -> None:
    """
    Notes what was given, for Qt's
    'HPack::HuffmanDecoder::HuffmanDecoder(const HPack::HuffmanDecoder
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/hpack-huffmandecoder.html#HuffmanDecoder

    Parameters
    ----------

    other : HuffmanDecoder
      Passed on as a value: Qt reads the C++ HPack::HuffmanDecoder, which
      stays Python's own.
    """
    #  HPack::HuffmanDecoder::HuffmanDecoder(const HPack::HuffmanDecoder
    #      &other)
    self._noteCreation(HuffmanDecoder, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN5HPack14HuffmanDecoderC1ERKS0_',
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

  @overload(WAIT['HPack.BitIStream'], QByteArray)
  def decodeStream(
      self,
      inputStream: HPack.BitIStream,
      outputBuffer: QByteArray,
  ) -> bool:
    """
    Calls Qt's 'bool HPack::HuffmanDecoder::decodeStream(BitIStream
    &inputStream, QByteArray &outputBuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/hpack-huffmandecoder.html#decodeStream

    Parameters
    ----------

    inputStream : HPack.BitIStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    outputBuffer : QByteArray
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool HPack::HuffmanDecoder::decodeStream(BitIStream &inputStream,
    #      QByteArray &outputBuffer)
    return self.uglySide.call(
        'ritual_ZN5HPack14HuffmanDecoder12decodeStreamERNS_10BitIStreamER10'
        'QByteArray',
        self._addressOf(inputStream), self._addressOf(outputBuffer),
    )

  @overload(int, int)
  def addTable(self, prefixLength: int, indexLength: int) -> int:
    """
    Calls Qt's 'quint32 HPack::HuffmanDecoder::addTable(quint32 prefixLength,
    quint32 indexLength)'.

    Qt's own words: https://doc.qt.io/qt-6/hpack-huffmandecoder.html#addTable

    Parameters
    ----------

    prefixLength : int
      Passed on as it is.

    indexLength : int
      Passed on as it is.
    """
    #  quint32 HPack::HuffmanDecoder::addTable(quint32 prefixLength, quint32
    #      indexLength)
    return self.uglySide.call(
        'ritual_ZN5HPack14HuffmanDecoder8addTableEjj',
        prefixLength, indexLength,
    )

  @overload(WAIT['HPack.PrefixTable'], int)
  def tableEntry(
      self,
      table: HPack.PrefixTable,
      index: int,
  ) -> HPack.PrefixTableEntry:
    """
    Calls Qt's 'PrefixTableEntry
    HPack::HuffmanDecoder::tableEntry(PrefixTable table, quint32 index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/hpack-huffmandecoder.html#tableEntry

    Parameters
    ----------

    table : HPack.PrefixTable
      Passed on as a value: Qt reads the C++ HPack::PrefixTable, which stays
      Python's own.

    index : int
      Passed on as it is.

    Returns
    -------

    HPack.PrefixTableEntry
      A new cute HPack::PrefixTableEntry around the copy Qt gave back. Python
      owns it.
    """
    #  PrefixTableEntry HPack::HuffmanDecoder::tableEntry(PrefixTable table,
    #      quint32 index)
    address = self.uglySide.call(
        'ritual_ZN5HPack14HuffmanDecoder10tableEntryENS_11PrefixTableEj',
        self._valueOf(table), index,
    )
    return HPack.PrefixTableEntry._cuteOwning(address)
