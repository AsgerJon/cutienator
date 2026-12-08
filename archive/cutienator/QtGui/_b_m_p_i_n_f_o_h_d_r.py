"""
BMP_INFOHDR binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qbmphandler_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means BMP_INFOHDR to be private: it declares the class in a header it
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


class BMP_INFOHDR(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's BMP_INFOHDR: a plain Python object standing in front
  of one C++ BMP_INFOHDR.

  C++ hands a BMP_INFOHDR around as a copy, so every C++ BMP_INFOHDR behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's BMP_INFOHDR yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's BMP_INFOHDR that Python can read
  are attributes, 23 in all: 'biSize', 'biWidth', 'biHeight', 'biPlanes',
  'biBitCount', 'biCompression', 'biSizeImage', 'biXPelsPerMeter',
  'biYPelsPerMeter', 'biClrUsed', 'biClrImportant', 'biRedMask',
  'biGreenMask', 'biBlueMask', 'biAlphaMask', 'biCSType', 'biGammaRed',
  'biGammaGreen', 'biGammaBlue', 'biIntent', 'biProfileData',
  'biProfileSize', 'biReserved'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'BMP_INFOHDR::~BMP_INFOHDR()': the destructor: Python removes its
    C++ BMP_INFOHDR by it, and has no other use for it.

  What to expect
  --------------

  - The C++ BMP_INFOHDR is created at the first use, not by
    'BMP_INFOHDR(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a BMP_INFOHDR back gives a copy the ritual made for
    Python, in a new cute BMP_INFOHDR.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'BMP_INFOHDR'

  #  Qt's '~BMP_INFOHDR()'. Naming it makes this a value class: Python owns
  #  every C++ BMP_INFOHDR behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11BMP_INFOHDRD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's BMP_INFOHDR, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  biSize = Field()
  biWidth = Field()
  biHeight = Field()
  biPlanes = Field()
  biBitCount = Field()
  biCompression = Field()
  biSizeImage = Field()
  biXPelsPerMeter = Field()
  biYPelsPerMeter = Field()
  biClrUsed = Field()
  biClrImportant = Field()
  biRedMask = Field()
  biGreenMask = Field()
  biBlueMask = Field()
  biAlphaMask = Field()
  biCSType = Field()
  biGammaRed = Field()
  biGammaGreen = Field()
  biGammaBlue = Field()
  biIntent = Field()
  biProfileData = Field()
  biProfileSize = Field()
  biReserved = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @biSize.GET
  def _getBiSize(self) -> int:
    """
    Reads Qt's data member 'qint32 BMP_INFOHDR::biSize'.
    """
    #  reads the data member qint32 BMP_INFOHDR::biSize
    return self.uglySide.call('ritual_get_11BMP_INFOHDR6biSize')

  @biWidth.GET
  def _getBiWidth(self) -> int:
    """
    Reads Qt's data member 'qint32 BMP_INFOHDR::biWidth'.
    """
    #  reads the data member qint32 BMP_INFOHDR::biWidth
    return self.uglySide.call('ritual_get_11BMP_INFOHDR7biWidth')

  @biHeight.GET
  def _getBiHeight(self) -> int:
    """
    Reads Qt's data member 'qint32 BMP_INFOHDR::biHeight'.
    """
    #  reads the data member qint32 BMP_INFOHDR::biHeight
    return self.uglySide.call('ritual_get_11BMP_INFOHDR8biHeight')

  @biPlanes.GET
  def _getBiPlanes(self) -> int:
    """
    Reads Qt's data member 'qint16 BMP_INFOHDR::biPlanes'.
    """
    #  reads the data member qint16 BMP_INFOHDR::biPlanes
    return self.uglySide.call('ritual_get_11BMP_INFOHDR8biPlanes')

  @biBitCount.GET
  def _getBiBitCount(self) -> int:
    """
    Reads Qt's data member 'qint16 BMP_INFOHDR::biBitCount'.
    """
    #  reads the data member qint16 BMP_INFOHDR::biBitCount
    return self.uglySide.call('ritual_get_11BMP_INFOHDR10biBitCount')

  @biCompression.GET
  def _getBiCompression(self) -> int:
    """
    Reads Qt's data member 'qint32 BMP_INFOHDR::biCompression'.
    """
    #  reads the data member qint32 BMP_INFOHDR::biCompression
    return self.uglySide.call('ritual_get_11BMP_INFOHDR13biCompression')

  @biSizeImage.GET
  def _getBiSizeImage(self) -> int:
    """
    Reads Qt's data member 'qint32 BMP_INFOHDR::biSizeImage'.
    """
    #  reads the data member qint32 BMP_INFOHDR::biSizeImage
    return self.uglySide.call('ritual_get_11BMP_INFOHDR11biSizeImage')

  @biXPelsPerMeter.GET
  def _getBiXPelsPerMeter(self) -> int:
    """
    Reads Qt's data member 'qint32 BMP_INFOHDR::biXPelsPerMeter'.
    """
    #  reads the data member qint32 BMP_INFOHDR::biXPelsPerMeter
    return self.uglySide.call('ritual_get_11BMP_INFOHDR15biXPelsPerMeter')

  @biYPelsPerMeter.GET
  def _getBiYPelsPerMeter(self) -> int:
    """
    Reads Qt's data member 'qint32 BMP_INFOHDR::biYPelsPerMeter'.
    """
    #  reads the data member qint32 BMP_INFOHDR::biYPelsPerMeter
    return self.uglySide.call('ritual_get_11BMP_INFOHDR15biYPelsPerMeter')

  @biClrUsed.GET
  def _getBiClrUsed(self) -> int:
    """
    Reads Qt's data member 'qint32 BMP_INFOHDR::biClrUsed'.
    """
    #  reads the data member qint32 BMP_INFOHDR::biClrUsed
    return self.uglySide.call('ritual_get_11BMP_INFOHDR9biClrUsed')

  @biClrImportant.GET
  def _getBiClrImportant(self) -> int:
    """
    Reads Qt's data member 'qint32 BMP_INFOHDR::biClrImportant'.
    """
    #  reads the data member qint32 BMP_INFOHDR::biClrImportant
    return self.uglySide.call('ritual_get_11BMP_INFOHDR14biClrImportant')

  @biRedMask.GET
  def _getBiRedMask(self) -> int:
    """
    Reads Qt's data member 'quint32 BMP_INFOHDR::biRedMask'.
    """
    #  reads the data member quint32 BMP_INFOHDR::biRedMask
    return self.uglySide.call('ritual_get_11BMP_INFOHDR9biRedMask')

  @biGreenMask.GET
  def _getBiGreenMask(self) -> int:
    """
    Reads Qt's data member 'quint32 BMP_INFOHDR::biGreenMask'.
    """
    #  reads the data member quint32 BMP_INFOHDR::biGreenMask
    return self.uglySide.call('ritual_get_11BMP_INFOHDR11biGreenMask')

  @biBlueMask.GET
  def _getBiBlueMask(self) -> int:
    """
    Reads Qt's data member 'quint32 BMP_INFOHDR::biBlueMask'.
    """
    #  reads the data member quint32 BMP_INFOHDR::biBlueMask
    return self.uglySide.call('ritual_get_11BMP_INFOHDR10biBlueMask')

  @biAlphaMask.GET
  def _getBiAlphaMask(self) -> int:
    """
    Reads Qt's data member 'quint32 BMP_INFOHDR::biAlphaMask'.
    """
    #  reads the data member quint32 BMP_INFOHDR::biAlphaMask
    return self.uglySide.call('ritual_get_11BMP_INFOHDR11biAlphaMask')

  @biCSType.GET
  def _getBiCSType(self) -> int:
    """
    Reads Qt's data member 'qint32 BMP_INFOHDR::biCSType'.
    """
    #  reads the data member qint32 BMP_INFOHDR::biCSType
    return self.uglySide.call('ritual_get_11BMP_INFOHDR8biCSType')

  @biGammaRed.GET
  def _getBiGammaRed(self) -> int:
    """
    Reads Qt's data member 'qint32 BMP_INFOHDR::biGammaRed'.
    """
    #  reads the data member qint32 BMP_INFOHDR::biGammaRed
    return self.uglySide.call('ritual_get_11BMP_INFOHDR10biGammaRed')

  @biGammaGreen.GET
  def _getBiGammaGreen(self) -> int:
    """
    Reads Qt's data member 'qint32 BMP_INFOHDR::biGammaGreen'.
    """
    #  reads the data member qint32 BMP_INFOHDR::biGammaGreen
    return self.uglySide.call('ritual_get_11BMP_INFOHDR12biGammaGreen')

  @biGammaBlue.GET
  def _getBiGammaBlue(self) -> int:
    """
    Reads Qt's data member 'qint32 BMP_INFOHDR::biGammaBlue'.
    """
    #  reads the data member qint32 BMP_INFOHDR::biGammaBlue
    return self.uglySide.call('ritual_get_11BMP_INFOHDR11biGammaBlue')

  @biIntent.GET
  def _getBiIntent(self) -> int:
    """
    Reads Qt's data member 'qint32 BMP_INFOHDR::biIntent'.
    """
    #  reads the data member qint32 BMP_INFOHDR::biIntent
    return self.uglySide.call('ritual_get_11BMP_INFOHDR8biIntent')

  @biProfileData.GET
  def _getBiProfileData(self) -> int:
    """
    Reads Qt's data member 'qint32 BMP_INFOHDR::biProfileData'.
    """
    #  reads the data member qint32 BMP_INFOHDR::biProfileData
    return self.uglySide.call('ritual_get_11BMP_INFOHDR13biProfileData')

  @biProfileSize.GET
  def _getBiProfileSize(self) -> int:
    """
    Reads Qt's data member 'qint32 BMP_INFOHDR::biProfileSize'.
    """
    #  reads the data member qint32 BMP_INFOHDR::biProfileSize
    return self.uglySide.call('ritual_get_11BMP_INFOHDR13biProfileSize')

  @biReserved.GET
  def _getBiReserved(self) -> int:
    """
    Reads Qt's data member 'qint32 BMP_INFOHDR::biReserved'.
    """
    #  reads the data member qint32 BMP_INFOHDR::biReserved
    return self.uglySide.call('ritual_get_11BMP_INFOHDR10biReserved')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @biSize.SET
  def _setBiSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 BMP_INFOHDR::biSize'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('biSize', value, int)
    #  writes the data member qint32 BMP_INFOHDR::biSize
    self.uglySide.call('ritual_set_11BMP_INFOHDR6biSize', value)

  @biWidth.SET
  def _setBiWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 BMP_INFOHDR::biWidth'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('biWidth', value, int)
    #  writes the data member qint32 BMP_INFOHDR::biWidth
    self.uglySide.call('ritual_set_11BMP_INFOHDR7biWidth', value)

  @biHeight.SET
  def _setBiHeight(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 BMP_INFOHDR::biHeight'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('biHeight', value, int)
    #  writes the data member qint32 BMP_INFOHDR::biHeight
    self.uglySide.call('ritual_set_11BMP_INFOHDR8biHeight', value)

  @biPlanes.SET
  def _setBiPlanes(self, value: int) -> None:
    """
    Writes Qt's data member 'qint16 BMP_INFOHDR::biPlanes'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('biPlanes', value, int)
    #  writes the data member qint16 BMP_INFOHDR::biPlanes
    self.uglySide.call('ritual_set_11BMP_INFOHDR8biPlanes', value)

  @biBitCount.SET
  def _setBiBitCount(self, value: int) -> None:
    """
    Writes Qt's data member 'qint16 BMP_INFOHDR::biBitCount'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('biBitCount', value, int)
    #  writes the data member qint16 BMP_INFOHDR::biBitCount
    self.uglySide.call('ritual_set_11BMP_INFOHDR10biBitCount', value)

  @biCompression.SET
  def _setBiCompression(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 BMP_INFOHDR::biCompression'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('biCompression', value, int)
    #  writes the data member qint32 BMP_INFOHDR::biCompression
    self.uglySide.call('ritual_set_11BMP_INFOHDR13biCompression', value)

  @biSizeImage.SET
  def _setBiSizeImage(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 BMP_INFOHDR::biSizeImage'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('biSizeImage', value, int)
    #  writes the data member qint32 BMP_INFOHDR::biSizeImage
    self.uglySide.call('ritual_set_11BMP_INFOHDR11biSizeImage', value)

  @biXPelsPerMeter.SET
  def _setBiXPelsPerMeter(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 BMP_INFOHDR::biXPelsPerMeter'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('biXPelsPerMeter', value, int)
    #  writes the data member qint32 BMP_INFOHDR::biXPelsPerMeter
    self.uglySide.call('ritual_set_11BMP_INFOHDR15biXPelsPerMeter', value)

  @biYPelsPerMeter.SET
  def _setBiYPelsPerMeter(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 BMP_INFOHDR::biYPelsPerMeter'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('biYPelsPerMeter', value, int)
    #  writes the data member qint32 BMP_INFOHDR::biYPelsPerMeter
    self.uglySide.call('ritual_set_11BMP_INFOHDR15biYPelsPerMeter', value)

  @biClrUsed.SET
  def _setBiClrUsed(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 BMP_INFOHDR::biClrUsed'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('biClrUsed', value, int)
    #  writes the data member qint32 BMP_INFOHDR::biClrUsed
    self.uglySide.call('ritual_set_11BMP_INFOHDR9biClrUsed', value)

  @biClrImportant.SET
  def _setBiClrImportant(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 BMP_INFOHDR::biClrImportant'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('biClrImportant', value, int)
    #  writes the data member qint32 BMP_INFOHDR::biClrImportant
    self.uglySide.call('ritual_set_11BMP_INFOHDR14biClrImportant', value)

  @biRedMask.SET
  def _setBiRedMask(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 BMP_INFOHDR::biRedMask'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('biRedMask', value, int)
    #  writes the data member quint32 BMP_INFOHDR::biRedMask
    self.uglySide.call('ritual_set_11BMP_INFOHDR9biRedMask', value)

  @biGreenMask.SET
  def _setBiGreenMask(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 BMP_INFOHDR::biGreenMask'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('biGreenMask', value, int)
    #  writes the data member quint32 BMP_INFOHDR::biGreenMask
    self.uglySide.call('ritual_set_11BMP_INFOHDR11biGreenMask', value)

  @biBlueMask.SET
  def _setBiBlueMask(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 BMP_INFOHDR::biBlueMask'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('biBlueMask', value, int)
    #  writes the data member quint32 BMP_INFOHDR::biBlueMask
    self.uglySide.call('ritual_set_11BMP_INFOHDR10biBlueMask', value)

  @biAlphaMask.SET
  def _setBiAlphaMask(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 BMP_INFOHDR::biAlphaMask'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('biAlphaMask', value, int)
    #  writes the data member quint32 BMP_INFOHDR::biAlphaMask
    self.uglySide.call('ritual_set_11BMP_INFOHDR11biAlphaMask', value)

  @biCSType.SET
  def _setBiCSType(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 BMP_INFOHDR::biCSType'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('biCSType', value, int)
    #  writes the data member qint32 BMP_INFOHDR::biCSType
    self.uglySide.call('ritual_set_11BMP_INFOHDR8biCSType', value)

  @biGammaRed.SET
  def _setBiGammaRed(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 BMP_INFOHDR::biGammaRed'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('biGammaRed', value, int)
    #  writes the data member qint32 BMP_INFOHDR::biGammaRed
    self.uglySide.call('ritual_set_11BMP_INFOHDR10biGammaRed', value)

  @biGammaGreen.SET
  def _setBiGammaGreen(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 BMP_INFOHDR::biGammaGreen'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('biGammaGreen', value, int)
    #  writes the data member qint32 BMP_INFOHDR::biGammaGreen
    self.uglySide.call('ritual_set_11BMP_INFOHDR12biGammaGreen', value)

  @biGammaBlue.SET
  def _setBiGammaBlue(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 BMP_INFOHDR::biGammaBlue'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('biGammaBlue', value, int)
    #  writes the data member qint32 BMP_INFOHDR::biGammaBlue
    self.uglySide.call('ritual_set_11BMP_INFOHDR11biGammaBlue', value)

  @biIntent.SET
  def _setBiIntent(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 BMP_INFOHDR::biIntent'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('biIntent', value, int)
    #  writes the data member qint32 BMP_INFOHDR::biIntent
    self.uglySide.call('ritual_set_11BMP_INFOHDR8biIntent', value)

  @biProfileData.SET
  def _setBiProfileData(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 BMP_INFOHDR::biProfileData'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('biProfileData', value, int)
    #  writes the data member qint32 BMP_INFOHDR::biProfileData
    self.uglySide.call('ritual_set_11BMP_INFOHDR13biProfileData', value)

  @biProfileSize.SET
  def _setBiProfileSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 BMP_INFOHDR::biProfileSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('biProfileSize', value, int)
    #  writes the data member qint32 BMP_INFOHDR::biProfileSize
    self.uglySide.call('ritual_set_11BMP_INFOHDR13biProfileSize', value)

  @biReserved.SET
  def _setBiReserved(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 BMP_INFOHDR::biReserved'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('biReserved', value, int)
    #  writes the data member qint32 BMP_INFOHDR::biReserved
    self.uglySide.call('ritual_set_11BMP_INFOHDR10biReserved', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> BMP_INFOHDR:
    """
    Gives a new BMP_INFOHDR made by Qt's copy constructor: a C++ BMP_INFOHDR
    of its own, which Python owns, holding what this one holds.
    """
    return BMP_INFOHDR(self)

  def __deepcopy__(self, memo: dict) -> BMP_INFOHDR:
    """As '__copy__': C++ copies a BMP_INFOHDR whole."""
    return BMP_INFOHDR(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'BMP_INFOHDR::BMP_INFOHDR()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/bmp_infohdr.html#BMP_INFOHDR
    """
    #  BMP_INFOHDR::BMP_INFOHDR()
    self._noteCreation(BMP_INFOHDR, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11BMP_INFOHDRC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: BMP_INFOHDR) -> None:
    """
    Notes what was given, for Qt's 'BMP_INFOHDR::BMP_INFOHDR(const
    BMP_INFOHDR &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/bmp_infohdr.html#BMP_INFOHDR

    Parameters
    ----------

    other : BMP_INFOHDR
      Passed on as a value: Qt reads the C++ BMP_INFOHDR, which stays
      Python's own.
    """
    #  BMP_INFOHDR::BMP_INFOHDR(const BMP_INFOHDR &other)
    self._noteCreation(BMP_INFOHDR, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11BMP_INFOHDRC1ERKS_', self._valueOf(other),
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
