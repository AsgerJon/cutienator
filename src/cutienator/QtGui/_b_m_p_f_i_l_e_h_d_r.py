"""
BMP_FILEHDR binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qbmphandler_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means BMP_FILEHDR to be private: it declares the class in a header it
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


class BMP_FILEHDR(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's BMP_FILEHDR: a plain Python object standing in front
  of one C++ BMP_FILEHDR.

  C++ hands a BMP_FILEHDR around as a copy, so every C++ BMP_FILEHDR behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's BMP_FILEHDR yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's BMP_FILEHDR that Python can read
  are attributes, 4 in all: 'bfSize', 'bfReserved1', 'bfReserved2',
  'bfOffBits'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'BMP_FILEHDR::~BMP_FILEHDR()': the destructor: Python removes its
    C++ BMP_FILEHDR by it, and has no other use for it.

  What to expect
  --------------

  - The C++ BMP_FILEHDR is created at the first use, not by
    'BMP_FILEHDR(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a BMP_FILEHDR back gives a copy the ritual made for
    Python, in a new cute BMP_FILEHDR.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'BMP_FILEHDR'

  #  Qt's '~BMP_FILEHDR()'. Naming it makes this a value class: Python owns
  #  every C++ BMP_FILEHDR behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11BMP_FILEHDRD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's BMP_FILEHDR, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  bfSize = Field()
  bfReserved1 = Field()
  bfReserved2 = Field()
  bfOffBits = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @bfSize.GET
  def _getBfSize(self) -> int:
    """
    Reads Qt's data member 'qint32 BMP_FILEHDR::bfSize'.
    """
    #  reads the data member qint32 BMP_FILEHDR::bfSize
    return self.uglySide.call('ritual_get_11BMP_FILEHDR6bfSize')

  @bfReserved1.GET
  def _getBfReserved1(self) -> int:
    """
    Reads Qt's data member 'qint16 BMP_FILEHDR::bfReserved1'.
    """
    #  reads the data member qint16 BMP_FILEHDR::bfReserved1
    return self.uglySide.call('ritual_get_11BMP_FILEHDR11bfReserved1')

  @bfReserved2.GET
  def _getBfReserved2(self) -> int:
    """
    Reads Qt's data member 'qint16 BMP_FILEHDR::bfReserved2'.
    """
    #  reads the data member qint16 BMP_FILEHDR::bfReserved2
    return self.uglySide.call('ritual_get_11BMP_FILEHDR11bfReserved2')

  @bfOffBits.GET
  def _getBfOffBits(self) -> int:
    """
    Reads Qt's data member 'qint32 BMP_FILEHDR::bfOffBits'.
    """
    #  reads the data member qint32 BMP_FILEHDR::bfOffBits
    return self.uglySide.call('ritual_get_11BMP_FILEHDR9bfOffBits')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @bfSize.SET
  def _setBfSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 BMP_FILEHDR::bfSize'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bfSize', value, int)
    #  writes the data member qint32 BMP_FILEHDR::bfSize
    self.uglySide.call('ritual_set_11BMP_FILEHDR6bfSize', value)

  @bfReserved1.SET
  def _setBfReserved1(self, value: int) -> None:
    """
    Writes Qt's data member 'qint16 BMP_FILEHDR::bfReserved1'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bfReserved1', value, int)
    #  writes the data member qint16 BMP_FILEHDR::bfReserved1
    self.uglySide.call('ritual_set_11BMP_FILEHDR11bfReserved1', value)

  @bfReserved2.SET
  def _setBfReserved2(self, value: int) -> None:
    """
    Writes Qt's data member 'qint16 BMP_FILEHDR::bfReserved2'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bfReserved2', value, int)
    #  writes the data member qint16 BMP_FILEHDR::bfReserved2
    self.uglySide.call('ritual_set_11BMP_FILEHDR11bfReserved2', value)

  @bfOffBits.SET
  def _setBfOffBits(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 BMP_FILEHDR::bfOffBits'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bfOffBits', value, int)
    #  writes the data member qint32 BMP_FILEHDR::bfOffBits
    self.uglySide.call('ritual_set_11BMP_FILEHDR9bfOffBits', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> BMP_FILEHDR:
    """
    Gives a new BMP_FILEHDR made by Qt's copy constructor: a C++ BMP_FILEHDR
    of its own, which Python owns, holding what this one holds.
    """
    return BMP_FILEHDR(self)

  def __deepcopy__(self, memo: dict) -> BMP_FILEHDR:
    """As '__copy__': C++ copies a BMP_FILEHDR whole."""
    return BMP_FILEHDR(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'BMP_FILEHDR::BMP_FILEHDR()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/bmp_filehdr.html#BMP_FILEHDR
    """
    #  BMP_FILEHDR::BMP_FILEHDR()
    self._noteCreation(BMP_FILEHDR, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11BMP_FILEHDRC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: BMP_FILEHDR) -> None:
    """
    Notes what was given, for Qt's 'BMP_FILEHDR::BMP_FILEHDR(const
    BMP_FILEHDR &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/bmp_filehdr.html#BMP_FILEHDR

    Parameters
    ----------

    other : BMP_FILEHDR
      Passed on as a value: Qt reads the C++ BMP_FILEHDR, which stays
      Python's own.
    """
    #  BMP_FILEHDR::BMP_FILEHDR(const BMP_FILEHDR &other)
    self._noteCreation(BMP_FILEHDR, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11BMP_FILEHDRC1ERKS_', self._valueOf(other),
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
