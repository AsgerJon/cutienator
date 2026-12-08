"""
FontFile binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qfreetypefontdatabase_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means FontFile to be private: it declares the class in a header it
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


class FontFile(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's FontFile: a plain Python object standing in front of
  one C++ FontFile.

  C++ hands a FontFile around as a copy, so every C++ FontFile behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's FontFile yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's FontFile that Python can read are
  attributes, 4 in all: 'fileName', 'indexValue', 'instanceIndex', 'data';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'FontFile::~FontFile()': the destructor: Python removes its C++
    FontFile by it, and has no other use for it.

  What to expect
  --------------

  - The C++ FontFile is created at the first use, not by 'FontFile(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a FontFile back gives a copy the ritual made for
    Python, in a new cute FontFile.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'FontFile'

  #  Qt's '~FontFile()'. Naming it makes this a value class: Python owns
  #  every C++ FontFile behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8FontFileD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's FontFile, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  fileName = Field()
  indexValue = Field()
  instanceIndex = Field()
  data = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fileName.GET
  def _getFileName(self) -> str:
    """
    Reads Qt's data member 'QString FontFile::fileName'.
    """
    #  reads the data member QString FontFile::fileName
    return self.uglySide.call('ritual_get_8FontFile8fileName')

  @indexValue.GET
  def _getIndexValue(self) -> int:
    """
    Reads Qt's data member 'int FontFile::indexValue'.
    """
    #  reads the data member int FontFile::indexValue
    return self.uglySide.call('ritual_get_8FontFile10indexValue')

  @instanceIndex.GET
  def _getInstanceIndex(self) -> int:
    """
    Reads Qt's data member 'int FontFile::instanceIndex'.
    """
    #  reads the data member int FontFile::instanceIndex
    return self.uglySide.call('ritual_get_8FontFile13instanceIndex')

  @data.GET
  def _getData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray FontFile::data'.
    """
    #  reads the data member const QByteArray FontFile::data
    address = self.uglySide.call('ritual_get_8FontFile4data')
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fileName.SET
  def _setFileName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString FontFile::fileName'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('fileName', value, str)
    #  writes the data member QString FontFile::fileName
    self.uglySide.call('ritual_set_8FontFile8fileName', value)

  @indexValue.SET
  def _setIndexValue(self, value: int) -> None:
    """
    Writes Qt's data member 'int FontFile::indexValue'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('indexValue', value, int)
    #  writes the data member int FontFile::indexValue
    self.uglySide.call('ritual_set_8FontFile10indexValue', value)

  @instanceIndex.SET
  def _setInstanceIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int FontFile::instanceIndex'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('instanceIndex', value, int)
    #  writes the data member int FontFile::instanceIndex
    self.uglySide.call('ritual_set_8FontFile13instanceIndex', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> FontFile:
    """
    Gives a new FontFile made by Qt's copy constructor: a C++ FontFile of its
    own, which Python owns, holding what this one holds.
    """
    return FontFile(self)

  def __deepcopy__(self, memo: dict) -> FontFile:
    """As '__copy__': C++ copies a FontFile whole."""
    return FontFile(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'FontFile::FontFile()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/fontfile.html#FontFile
    """
    #  FontFile::FontFile()
    self._noteCreation(FontFile, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8FontFileC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: FontFile) -> None:
    """
    Notes what was given, for Qt's 'FontFile::FontFile(const FontFile
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/fontfile.html#FontFile

    Parameters
    ----------

    other : FontFile
      Passed on as a value: Qt reads the C++ FontFile, which stays Python's
      own.
    """
    #  FontFile::FontFile(const FontFile &other)
    self._noteCreation(FontFile, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8FontFileC1ERKS_', self._valueOf(other),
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
