"""
QRgba64 binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qrgba64.h,
#  Qt 6.12.0. Changes made here are lost, save '__index__', '__int__',
#  written by hand on 2026-12-07 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class QRgba64(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRgba64: a plain Python object standing in front of
  one C++ QRgba64.

  C++ hands a QRgba64 around as a copy, so every C++ QRgba64 behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QRgba64 that has a ritual and that Python can call
  so far, 28 names in all: 'fromRgba64', 'fromRgba', 'fromArgb32',
  'isOpaque', 'isTransparent', 'red', 'green', 'blue', 'alpha', 'setRed',
  'setGreen', 'setBlue', 'setAlpha', 'red8', 'green8', 'blue8', 'alpha8',
  'toArgb32', 'toRgb16', 'premultiplied', 'unpremultiplied', 'alphaMask',
  'div_257_floor', 'div_257', 'unpremultiplied_32bit',
  'unpremultiplied_64bit', '__int__', '__index__'. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's QRgba64 that
  Python can read are attributes, 1 in all: 'rgba'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRgba64 &QRgba64::operator=(quint64 _rgba)': assignment: Python
    binds a name and has no operator for it.
  - Qt's 'QRgba64::~QRgba64()': the destructor: Python removes its C++
    QRgba64 by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QRgba64 is created at the first use, not by 'QRgba64(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRgba64 back gives a copy the ritual made for Python,
    in a new cute QRgba64.
  - Qt's 'operator quint64()', which C++ calls by itself wherever a quint64
    is taken, is written by hand: 'int(color)', and every use of a whole
    number in Python, as 'hex(color)', give the color as one number from 0
    to 2**64 - 1, each channel at the bit 'QRgba64.Shifts' names for it.
  """

  #  The enums Qt writes inside QRgba64, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class Shifts(CuteNum):
    """The enum 'QRgba64::Shifts' of Qt, with the 4 names Qt gives in it."""

    RedShift = Kee[int](0)
    GreenShift = Kee[int](16)
    BlueShift = Kee[int](32)
    AlphaShift = Kee[int](48)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int)
  def fromRgba64(c: int) -> QRgba64:
    """
    Calls Qt's 'QRgba64 QRgba64::fromRgba64(quint64 c)'.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#fromRgba64

    Parameters
    ----------

    c : int
      Passed on as it is.

    Returns
    -------

    QRgba64
      A new cute QRgba64 around the copy Qt gave back. Python owns it.
    """
    #  QRgba64 QRgba64::fromRgba64(quint64 c)
    address = Rituals.callFrom('QtGui', 'ritual_ZN7QRgba6410fromRgba64Ey', c)
    return QRgba64._cuteOwning(address)

  @staticmethod
  @overload(int, int, int, int)
  def fromRgba64(red: int, green: int, blue: int, alpha: int) -> QRgba64:
    """
    Calls Qt's 'QRgba64 QRgba64::fromRgba64(quint16 red, quint16 green,
    quint16 blue, quint16 alpha)'.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#fromRgba64

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.

    alpha : int
      Passed on as it is.

    Returns
    -------

    QRgba64
      A new cute QRgba64 around the copy Qt gave back. Python owns it.
    """
    #  QRgba64 QRgba64::fromRgba64(quint16 red, quint16 green, quint16 blue,
    #      quint16 alpha)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN7QRgba6410fromRgba64Etttt',
        red, green, blue, alpha,
    )
    return QRgba64._cuteOwning(address)

  @staticmethod
  @overload(int, int, int, int)
  def fromRgba(red: int, green: int, blue: int, alpha: int) -> QRgba64:
    """
    Calls Qt's 'QRgba64 QRgba64::fromRgba(quint8 red, quint8 green, quint8
    blue, quint8 alpha)'.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#fromRgba

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.

    alpha : int
      Passed on as it is.

    Returns
    -------

    QRgba64
      A new cute QRgba64 around the copy Qt gave back. Python owns it.
    """
    #  QRgba64 QRgba64::fromRgba(quint8 red, quint8 green, quint8 blue,
    #      quint8 alpha)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN7QRgba648fromRgbaEhhhh', red, green, blue, alpha,
    )
    return QRgba64._cuteOwning(address)

  @staticmethod
  @overload(int)
  def fromArgb32(rgb: int) -> QRgba64:
    """
    Calls Qt's 'QRgba64 QRgba64::fromArgb32(uint rgb)'.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#fromArgb32

    Parameters
    ----------

    rgb : int
      Passed on as it is.

    Returns
    -------

    QRgba64
      A new cute QRgba64 around the copy Qt gave back. Python owns it.
    """
    #  QRgba64 QRgba64::fromArgb32(uint rgb)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN7QRgba6410fromArgb32Ej', rgb,
    )
    return QRgba64._cuteOwning(address)

  @staticmethod
  def alphaMask() -> int:
    """
    Calls Qt's 'quint64 QRgba64::alphaMask()'.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#alphaMask
    """
    #  quint64 QRgba64::alphaMask()
    return Rituals.callFrom('QtGui', 'ritual_ZN7QRgba649alphaMaskEv')

  @staticmethod
  @overload(int)
  def div_257_floor(x: int) -> int:
    """
    Calls Qt's 'quint8 QRgba64::div_257_floor(uint x)'.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#div_257_floor

    Parameters
    ----------

    x : int
      Passed on as it is.
    """
    #  quint8 QRgba64::div_257_floor(uint x)
    return Rituals.callFrom('QtGui', 'ritual_ZN7QRgba6413div_257_floorEj', x)

  @staticmethod
  @overload(int)
  def div_257(x: int) -> int:
    """
    Calls Qt's 'quint8 QRgba64::div_257(quint16 x)'.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#div_257

    Parameters
    ----------

    x : int
      Passed on as it is.
    """
    #  quint8 QRgba64::div_257(quint16 x)
    return Rituals.callFrom('QtGui', 'ritual_ZN7QRgba647div_257Et', x)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRgba64'

  #  Qt's '~QRgba64()'. Naming it makes this a value class: Python owns every
  #  C++ QRgba64 behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN7QRgba64D1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRgba64, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  rgba = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rgba.GET
  def _getRgba(self) -> int:
    """
    Reads Qt's data member 'quint64 QRgba64::rgba'.
    """
    #  reads the data member quint64 QRgba64::rgba
    return self.uglySide.call('ritual_get_7QRgba644rgba')

  def isOpaque(self) -> bool:
    """
    Calls Qt's 'bool QRgba64::isOpaque() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#isOpaque
    """
    #  bool QRgba64::isOpaque() const
    return self.uglySide.call('ritual_ZNK7QRgba648isOpaqueEv')

  def isTransparent(self) -> bool:
    """
    Calls Qt's 'bool QRgba64::isTransparent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#isTransparent
    """
    #  bool QRgba64::isTransparent() const
    return self.uglySide.call('ritual_ZNK7QRgba6413isTransparentEv')

  def red(self) -> int:
    """
    Calls Qt's 'quint16 QRgba64::red() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#red
    """
    #  quint16 QRgba64::red() const
    return self.uglySide.call('ritual_ZNK7QRgba643redEv')

  def green(self) -> int:
    """
    Calls Qt's 'quint16 QRgba64::green() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#green
    """
    #  quint16 QRgba64::green() const
    return self.uglySide.call('ritual_ZNK7QRgba645greenEv')

  def blue(self) -> int:
    """
    Calls Qt's 'quint16 QRgba64::blue() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#blue
    """
    #  quint16 QRgba64::blue() const
    return self.uglySide.call('ritual_ZNK7QRgba644blueEv')

  def alpha(self) -> int:
    """
    Calls Qt's 'quint16 QRgba64::alpha() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#alpha
    """
    #  quint16 QRgba64::alpha() const
    return self.uglySide.call('ritual_ZNK7QRgba645alphaEv')

  def red8(self) -> int:
    """
    Calls Qt's 'quint8 QRgba64::red8() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#red8
    """
    #  quint8 QRgba64::red8() const
    return self.uglySide.call('ritual_ZNK7QRgba644red8Ev')

  def green8(self) -> int:
    """
    Calls Qt's 'quint8 QRgba64::green8() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#green8
    """
    #  quint8 QRgba64::green8() const
    return self.uglySide.call('ritual_ZNK7QRgba646green8Ev')

  def blue8(self) -> int:
    """
    Calls Qt's 'quint8 QRgba64::blue8() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#blue8
    """
    #  quint8 QRgba64::blue8() const
    return self.uglySide.call('ritual_ZNK7QRgba645blue8Ev')

  def alpha8(self) -> int:
    """
    Calls Qt's 'quint8 QRgba64::alpha8() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#alpha8
    """
    #  quint8 QRgba64::alpha8() const
    return self.uglySide.call('ritual_ZNK7QRgba646alpha8Ev')

  def toArgb32(self) -> int:
    """
    Calls Qt's 'uint QRgba64::toArgb32() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#toArgb32
    """
    #  uint QRgba64::toArgb32() const
    return self.uglySide.call('ritual_ZNK7QRgba648toArgb32Ev')

  def toRgb16(self) -> int:
    """
    Calls Qt's 'ushort QRgba64::toRgb16() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#toRgb16
    """
    #  ushort QRgba64::toRgb16() const
    return self.uglySide.call('ritual_ZNK7QRgba647toRgb16Ev')

  def premultiplied(self) -> QRgba64:
    """
    Calls Qt's 'QRgba64 QRgba64::premultiplied() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#premultiplied

    Returns
    -------

    QRgba64
      A new cute QRgba64 around the copy Qt gave back. Python owns it.
    """
    #  QRgba64 QRgba64::premultiplied() const
    address = self.uglySide.call('ritual_ZNK7QRgba6413premultipliedEv')
    return QRgba64._cuteOwning(address)

  def unpremultiplied(self) -> QRgba64:
    """
    Calls Qt's 'QRgba64 QRgba64::unpremultiplied() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#unpremultiplied

    Returns
    -------

    QRgba64
      A new cute QRgba64 around the copy Qt gave back. Python owns it.
    """
    #  QRgba64 QRgba64::unpremultiplied() const
    address = self.uglySide.call('ritual_ZNK7QRgba6415unpremultipliedEv')
    return QRgba64._cuteOwning(address)

  def unpremultiplied_32bit(self) -> QRgba64:
    """
    Calls Qt's 'QRgba64 QRgba64::unpremultiplied_32bit() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#unpremultiplied_32bit

    Returns
    -------

    QRgba64
      A new cute QRgba64 around the copy Qt gave back. Python owns it.
    """
    #  QRgba64 QRgba64::unpremultiplied_32bit() const
    address = self.uglySide.call(
        'ritual_ZNK7QRgba6421unpremultiplied_32bitEv',
    )
    return QRgba64._cuteOwning(address)

  def unpremultiplied_64bit(self) -> QRgba64:
    """
    Calls Qt's 'QRgba64 QRgba64::unpremultiplied_64bit() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#unpremultiplied_64bit

    Returns
    -------

    QRgba64
      A new cute QRgba64 around the copy Qt gave back. Python owns it.
    """
    #  QRgba64 QRgba64::unpremultiplied_64bit() const
    address = self.uglySide.call(
        'ritual_ZNK7QRgba6421unpremultiplied_64bitEv',
    )
    return QRgba64._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rgba.SET
  def _setRgba(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64 QRgba64::rgba'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('rgba', value, int)
    #  writes the data member quint64 QRgba64::rgba
    self.uglySide.call('ritual_set_7QRgba644rgba', value)

  @overload(int)
  def setRed(self, _red: int) -> None:
    """
    Calls Qt's 'void QRgba64::setRed(quint16 _red)'.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#setRed

    Parameters
    ----------

    _red : int
      Passed on as it is.
    """
    #  void QRgba64::setRed(quint16 _red)
    self.uglySide.call('ritual_ZN7QRgba646setRedEt', _red)

  @overload(int)
  def setGreen(self, _green: int) -> None:
    """
    Calls Qt's 'void QRgba64::setGreen(quint16 _green)'.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#setGreen

    Parameters
    ----------

    _green : int
      Passed on as it is.
    """
    #  void QRgba64::setGreen(quint16 _green)
    self.uglySide.call('ritual_ZN7QRgba648setGreenEt', _green)

  @overload(int)
  def setBlue(self, _blue: int) -> None:
    """
    Calls Qt's 'void QRgba64::setBlue(quint16 _blue)'.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#setBlue

    Parameters
    ----------

    _blue : int
      Passed on as it is.
    """
    #  void QRgba64::setBlue(quint16 _blue)
    self.uglySide.call('ritual_ZN7QRgba647setBlueEt', _blue)

  @overload(int)
  def setAlpha(self, _alpha: int) -> None:
    """
    Calls Qt's 'void QRgba64::setAlpha(quint16 _alpha)'.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#setAlpha

    Parameters
    ----------

    _alpha : int
      Passed on as it is.
    """
    #  void QRgba64::setAlpha(quint16 _alpha)
    self.uglySide.call('ritual_ZN7QRgba648setAlphaEt', _alpha)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRgba64:
    """
    Gives a new QRgba64 made by Qt's copy constructor: a C++ QRgba64 of its
    own, which Python owns, holding what this one holds.
    """
    return QRgba64(self)

  def __deepcopy__(self, memo: dict) -> QRgba64:
    """As '__copy__': C++ copies a QRgba64 whole."""
    return QRgba64(self)

  def __int__(self) -> int:
    """
    Calls Qt's 'quint64 QRgba64::operator quint64() const', which C++ calls
    by itself wherever a quint64 is taken: 'int(color)' gives the four
    16-bit channels in one number, as 'QRgba64.fromRgba64' takes it.
    Written by hand on 2026-12-07.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#operator-quint64
    """
    #  quint64 QRgba64::operator unsigned long long() const
    return self.uglySide.call('ritual_ZNK7QRgba64cvyEv')

  def __index__(self) -> int:
    """
    As '__int__', Qt's 'quint64 QRgba64::operator quint64() const': a
    QRgba64 is taken wherever Python takes a whole number, as
    'hex(color)'. Written by hand on 2026-12-07.
    """
    #  quint64 QRgba64::operator unsigned long long() const
    return self.uglySide.call('ritual_ZNK7QRgba64cvyEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def __init__(self, c: int) -> None:
    """
    Notes what was given, for Qt's 'QRgba64::QRgba64(quint64 c)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#QRgba64

    Parameters
    ----------

    c : int
      Passed on as it is.
    """
    #  QRgba64::QRgba64(quint64 c)
    self._noteCreation(QRgba64, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN7QRgba64C1Ey', c,
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QRgba64::QRgba64()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#QRgba64
    """
    #  QRgba64::QRgba64()
    self._noteCreation(QRgba64, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN7QRgba64C1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRgba64) -> None:
    """
    Notes what was given, for Qt's 'QRgba64::QRgba64(const QRgba64 &other)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qrgba64.html#QRgba64

    Parameters
    ----------

    other : QRgba64
      Passed on as a value: Qt reads the C++ QRgba64, which stays Python's
      own.
    """
    #  QRgba64::QRgba64(const QRgba64 &other)
    self._noteCreation(QRgba64, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN7QRgba64C1ERKS_', self._valueOf(other),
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
