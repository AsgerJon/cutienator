"""
QPixelLayout binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qpixellayout_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QPixelLayout to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QPixelLayout(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPixelLayout: a plain Python object standing in front
  of one C++ QPixelLayout.

  C++ hands a QPixelLayout around as a copy, so every C++ QPixelLayout behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QPixelLayout yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QPixelLayout that Python can
  read are attributes, 10 in all: 'hasAlphaChannel', 'premultiplied', 'bpp',
  'rbSwap', 'convertToARGB32PM', 'convertToRGBA64PM', 'fetchToARGB32PM',
  'fetchToRGBA64PM', 'storeFromARGB32PM', 'storeFromRGB32'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPixelLayout::~QPixelLayout()': the destructor: Python removes its
    C++ QPixelLayout by it, and has no other use for it.
  - Qt's 'writes the data member RbSwapFunc QPixelLayout::rbSwap': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member ConvertFunc
    QPixelLayout::convertToARGB32PM': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member ConvertTo64Func
    QPixelLayout::convertToRGBA64PM': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member FetchAndConvertPixelsFunc
    QPixelLayout::fetchToARGB32PM': a data member of a type Python has no way
    to hand over yet.
  - Qt's 'writes the data member FetchAndConvertPixelsFunc64
    QPixelLayout::fetchToRGBA64PM': a data member of a type Python has no way
    to hand over yet.
  - Qt's 'writes the data member ConvertAndStorePixelsFunc
    QPixelLayout::storeFromARGB32PM': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member ConvertAndStorePixelsFunc
    QPixelLayout::storeFromRGB32': a data member of a type Python has no way
    to hand over yet.

  What to expect
  --------------

  - The C++ QPixelLayout is created at the first use, not by
    'QPixelLayout(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPixelLayout back gives a copy the ritual made for
    Python, in a new cute QPixelLayout.
  """

  #  The enums Qt writes inside QPixelLayout, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class BPP(CuteNum):
    """
    The enum 'QPixelLayout::BPP' of Qt, with the 11 names Qt gives in it.
    """

    BPPNone = Kee[int](0)
    BPP1MSB = Kee[int](1)
    BPP1LSB = Kee[int](2)
    BPP8 = Kee[int](3)
    BPP16 = Kee[int](4)
    BPP24 = Kee[int](5)
    BPP32 = Kee[int](6)
    BPP64 = Kee[int](7)
    BPP16FPx4 = Kee[int](8)
    BPP32FPx4 = Kee[int](9)
    BPPCount = Kee[int](10)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPixelLayout'

  #  Qt's '~QPixelLayout()'. Naming it makes this a value class: Python owns
  #  every C++ QPixelLayout behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QPixelLayoutD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPixelLayout, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  hasAlphaChannel = Field()
  premultiplied = Field()
  bpp = Field()
  rbSwap = Field()
  convertToARGB32PM = Field()
  convertToRGBA64PM = Field()
  fetchToARGB32PM = Field()
  fetchToRGBA64PM = Field()
  storeFromARGB32PM = Field()
  storeFromRGB32 = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @hasAlphaChannel.GET
  def _getHasAlphaChannel(self) -> bool:
    """
    Reads Qt's data member 'bool QPixelLayout::hasAlphaChannel'.
    """
    #  reads the data member bool QPixelLayout::hasAlphaChannel
    return self.uglySide.call('ritual_get_12QPixelLayout15hasAlphaChannel')

  @premultiplied.GET
  def _getPremultiplied(self) -> bool:
    """
    Reads Qt's data member 'bool QPixelLayout::premultiplied'.
    """
    #  reads the data member bool QPixelLayout::premultiplied
    return self.uglySide.call('ritual_get_12QPixelLayout13premultiplied')

  @bpp.GET
  def _getBpp(self) -> BPP:
    """
    Reads Qt's data member 'QPixelLayout::BPP QPixelLayout::bpp'.
    """
    #  reads the data member BPP QPixelLayout::bpp
    return QPixelLayout.BPP(self.uglySide.call(
        'ritual_get_12QPixelLayout3bpp',
    ))

  @rbSwap.GET
  def _getRbSwap(self) -> Optional[int]:
    """
    Reads Qt's data member 'RbSwapFunc QPixelLayout::rbSwap'.
    """
    #  reads the data member RbSwapFunc QPixelLayout::rbSwap
    return self.uglySide.call('ritual_get_12QPixelLayout6rbSwap')

  @convertToARGB32PM.GET
  def _getConvertToARGB32PM(self) -> Optional[int]:
    """
    Reads Qt's data member 'ConvertFunc QPixelLayout::convertToARGB32PM'.
    """
    #  reads the data member ConvertFunc QPixelLayout::convertToARGB32PM
    return self.uglySide.call('ritual_get_12QPixelLayout17convertToARGB32PM')

  @convertToRGBA64PM.GET
  def _getConvertToRGBA64PM(self) -> Optional[int]:
    """
    Reads Qt's data member 'ConvertTo64Func QPixelLayout::convertToRGBA64PM'.
    """
    #  reads the data member ConvertTo64Func QPixelLayout::convertToRGBA64PM
    return self.uglySide.call('ritual_get_12QPixelLayout17convertToRGBA64PM')

  @fetchToARGB32PM.GET
  def _getFetchToARGB32PM(self) -> Optional[int]:
    """
    Reads Qt's data member 'FetchAndConvertPixelsFunc
    QPixelLayout::fetchToARGB32PM'.
    """
    #  reads the data member FetchAndConvertPixelsFunc
    #      QPixelLayout::fetchToARGB32PM
    return self.uglySide.call('ritual_get_12QPixelLayout15fetchToARGB32PM')

  @fetchToRGBA64PM.GET
  def _getFetchToRGBA64PM(self) -> Optional[int]:
    """
    Reads Qt's data member 'FetchAndConvertPixelsFunc64
    QPixelLayout::fetchToRGBA64PM'.
    """
    #  reads the data member FetchAndConvertPixelsFunc64
    #      QPixelLayout::fetchToRGBA64PM
    return self.uglySide.call('ritual_get_12QPixelLayout15fetchToRGBA64PM')

  @storeFromARGB32PM.GET
  def _getStoreFromARGB32PM(self) -> Optional[int]:
    """
    Reads Qt's data member 'ConvertAndStorePixelsFunc
    QPixelLayout::storeFromARGB32PM'.
    """
    #  reads the data member ConvertAndStorePixelsFunc
    #      QPixelLayout::storeFromARGB32PM
    return self.uglySide.call('ritual_get_12QPixelLayout17storeFromARGB32PM')

  @storeFromRGB32.GET
  def _getStoreFromRGB32(self) -> Optional[int]:
    """
    Reads Qt's data member 'ConvertAndStorePixelsFunc
    QPixelLayout::storeFromRGB32'.
    """
    #  reads the data member ConvertAndStorePixelsFunc
    #      QPixelLayout::storeFromRGB32
    return self.uglySide.call('ritual_get_12QPixelLayout14storeFromRGB32')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @hasAlphaChannel.SET
  def _setHasAlphaChannel(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPixelLayout::hasAlphaChannel'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasAlphaChannel', value, bool)
    #  writes the data member bool QPixelLayout::hasAlphaChannel
    self.uglySide.call('ritual_set_12QPixelLayout15hasAlphaChannel', value)

  @premultiplied.SET
  def _setPremultiplied(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPixelLayout::premultiplied'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('premultiplied', value, bool)
    #  writes the data member bool QPixelLayout::premultiplied
    self.uglySide.call('ritual_set_12QPixelLayout13premultiplied', value)

  @bpp.SET
  def _setBpp(self, value: BPP) -> None:
    """
    Writes Qt's data member 'QPixelLayout::BPP QPixelLayout::bpp'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QPixelLayout.BPP):
      raise TypeException('bpp', value, QPixelLayout.BPP)
    #  writes the data member BPP QPixelLayout::bpp
    self.uglySide.call('ritual_set_12QPixelLayout3bpp', value.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPixelLayout:
    """
    Gives a new QPixelLayout made by Qt's copy constructor: a C++
    QPixelLayout of its own, which Python owns, holding what this one holds.
    """
    return QPixelLayout(self)

  def __deepcopy__(self, memo: dict) -> QPixelLayout:
    """As '__copy__': C++ copies a QPixelLayout whole."""
    return QPixelLayout(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QPixelLayout::QPixelLayout()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpixellayout.html#QPixelLayout
    """
    #  QPixelLayout::QPixelLayout()
    self._noteCreation(QPixelLayout, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QPixelLayoutC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPixelLayout) -> None:
    """
    Notes what was given, for Qt's 'QPixelLayout::QPixelLayout(const
    QPixelLayout &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpixellayout.html#QPixelLayout

    Parameters
    ----------

    other : QPixelLayout
      Passed on as a value: Qt reads the C++ QPixelLayout, which stays
      Python's own.
    """
    #  QPixelLayout::QPixelLayout(const QPixelLayout &other)
    self._noteCreation(QPixelLayout, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QPixelLayoutC1ERKS_', self._valueOf(other),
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
