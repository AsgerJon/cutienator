"""
QColor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qcolor.h,
#  Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QDataStream, QLatin1String
  from . import QRgba64
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDataStream = WAIT['QDataStream']
  QLatin1String = WAIT['QLatin1String']
  QRgba64 = WAIT['QRgba64']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QColor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QColor: a plain Python object standing in front of
  one C++ QColor.

  C++ hands a QColor around as a copy, so every C++ QColor behind a cute one
  is Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QColor that has a ritual and that Python can call so
  far, 92 names in all: 'fromString', 'isValid', 'name', 'setNamedColor',
  'colorNames', 'spec', 'alpha', 'setAlpha', 'alphaF', 'setAlphaF', 'red',
  'green', 'blue', 'setRed', 'setGreen', 'setBlue', 'redF', 'greenF',
  'blueF', 'setRedF', 'setGreenF', 'setBlueF', 'getRgb', 'setRgb', 'getRgbF',
  'setRgbF', 'rgba64', 'setRgba64', 'rgba', 'setRgba', 'rgb', 'hue',
  'saturation', 'hsvHue', 'hsvSaturation', 'value', 'hueF', 'saturationF',
  'hsvHueF', 'hsvSaturationF', 'valueF', 'getHsv', 'setHsv', 'getHsvF',
  'setHsvF', 'cyan', 'magenta', 'yellow', 'black', 'cyanF', 'magentaF',
  'yellowF', 'blackF', 'getCmyk', 'setCmyk', 'getCmykF', 'setCmykF',
  'hslHue', 'hslSaturation', 'lightness', 'hslHueF', 'hslSaturationF',
  'lightnessF', 'getHsl', 'setHsl', 'getHslF', 'setHslF', 'toRgb', 'toHsv',
  'toCmyk', 'toHsl', 'toExtendedRgb', 'convertTo', 'fromRgb', 'fromRgba',
  'fromRgbF', 'fromRgba64', 'fromHsv', 'fromHsvF', 'fromCmyk', 'fromCmykF',
  'fromHsl', 'fromHslF', 'lighter', 'darker', '__eq__', '__ne__',
  'isValidColor', 'isValidColorName', 'invalidate', 'isRgbaValid',
  '__rlshift__'. It can be made from Python, in 11 ways; see '__init__'. The
  data members of Qt's QColor that Python can read are attributes, 1 in all:
  'cspec'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QColor::QColor(QStringView name)': takes in Python what
    'QColor::QColor(const QString &name)' takes.
  - Qt's 'QColor &QColor::operator=(Qt::GlobalColor color)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'void QColor::setNamedColor(QStringView name)': takes in Python what
    'void QColor::setNamedColor(const QString &name)' takes.
  - Qt's 'QVariant QColor::operator QVariant() const': an operator Python has
    no name for.
  - Qt's 'bool QColor::isValidColor(QStringView a0)': takes in Python what
    'bool QColor::isValidColor(const QString &name)' takes.
  - Qt's 'QDataStream &operator>>(QDataStream &a0, QColor &a1)': an operator
    between other classes, written inside this one.
  - Qt's 'QColor::~QColor()': the destructor: Python removes its C++ QColor
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QColor is created at the first use, not by 'QColor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QColor back gives a copy the ritual made for Python,
    in a new cute QColor.
  """

  #  The enums Qt writes inside QColor, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class NameFormat(CuteNum):
    """
    The enum 'QColor::NameFormat' of Qt, with the 2 names Qt gives in it.
    """

    HexRgb = Kee[int](0)
    HexArgb = Kee[int](1)

  class Spec(CuteNum):
    """The enum 'QColor::Spec' of Qt, with the 6 names Qt gives in it."""

    Invalid = Kee[int](0)
    Rgb = Kee[int](1)
    Hsv = Kee[int](2)
    Cmyk = Kee[int](3)
    Hsl = Kee[int](4)
    ExtendedRgb = Kee[int](5)

  #  The classes Qt writes inside QColor, each a class in here as in C++.

  class CT(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QColor::CT: a plain Python object standing in front
    of one C++ QColor::CT.

    C++ hands a QColor::CT around as a copy, so every C++ QColor::CT behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QColor::CT yet. It can be made from Python, in 3
    ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QColor::CT::~CT()': the destructor: Python removes its C++
      QColor::CT by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QColor::CT is created at the first use, not by
      'QColor::CT(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QColor::CT back gives a copy the ritual made for
      Python, in a new cute QColor::CT.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QColor::CT'

    #  Qt's '~QColor::CT()'. Naming it makes this a value class: Python owns
    #  every C++ QColor::CT behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN6QColor2CTD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> CT:
      """
      Gives a new QColor::CT made by Qt's copy constructor: a C++ QColor::CT
      of its own, which Python owns, holding what this one holds.
      """
      return QColor.CT(self)

    def __deepcopy__(self, memo: dict) -> CT:
      """As '__copy__': C++ copies a QColor::CT whole."""
      return QColor.CT(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QColor::CT::CT()', which is called at
      the first use.

      Qt's own words: https://doc.qt.io/qt-6/qcolor-ct.html#CT
      """
      #  QColor::CT::CT()
      self._noteCreation(QColor.CT, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN6QColor2CTC1Ev',
      ))

    @overload(int, int, int, int, int)
    def __init__(self, a1: int, a2: int, a3: int, a4: int, a5: int) -> None:
      """
      Notes what was given, for Qt's 'QColor::CT::CT(ushort a1, ushort a2,
      ushort a3, ushort a4, ushort a5)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qcolor-ct.html#CT

      Parameters
      ----------

      a1 : int
        Passed on as it is.

      a2 : int
        Passed on as it is.

      a3 : int
        Passed on as it is.

      a4 : int
        Passed on as it is.

      a5 : int
        Passed on as it is.
      """
      #  QColor::CT::CT(ushort a1, ushort a2, ushort a3, ushort a4, ushort
      #      a5)
      self._noteCreation(QColor.CT, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN6QColor2CTC1Ettttt', a1, a2, a3, a4, a5,
      ))

    @overload(THIS)
    def __init__(self, other: QColor.CT) -> None:
      """
      Notes what was given, for Qt's 'QColor::CT::CT(const QColor::CT
      &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qcolor-ct.html#CT

      Parameters
      ----------

      other : QColor.CT
        Passed on as a value: Qt reads the C++ QColor::CT, which stays
        Python's own.
      """
      #  QColor::CT::CT(const QColor::CT &other)
      self._noteCreation(QColor.CT, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN6QColor2CTC1ERKS0_', self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  def fromString(name: str) -> QColor:
    """
    Calls Qt's 'QColor QColor::fromString(QAnyStringView name)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#fromString

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QColor::fromString(QAnyStringView name)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN6QColor10fromStringE14QAnyStringView', name,
    )
    return QColor._cuteOwning(address)

  @staticmethod
  def colorNames() -> QStringList:
    """
    Calls Qt's 'QStringList QColor::colorNames()'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#colorNames

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QColor::colorNames()
    address = Rituals.callFrom('QtGui', 'ritual_ZN6QColor10colorNamesEv')
    return QStringList._cuteOwning(address)

  @staticmethod
  @overload(int)
  def fromRgb(rgb: int) -> QColor:
    """
    Calls Qt's 'QColor QColor::fromRgb(QRgb rgb)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#fromRgb

    Parameters
    ----------

    rgb : int
      Passed on as it is.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QColor::fromRgb(QRgb rgb)
    address = Rituals.callFrom('QtGui', 'ritual_ZN6QColor7fromRgbEj', rgb)
    return QColor._cuteOwning(address)

  @staticmethod
  @overload(int, int, int)
  @overload(int, int, int, int)
  def fromRgb(r: int, g: int, b: int, a: int = 255) -> QColor:
    """
    Calls Qt's 'QColor QColor::fromRgb(int r, int g, int b, int a)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#fromRgb

    Parameters
    ----------

    r : int
      Passed on as it is.

    g : int
      Passed on as it is.

    b : int
      Passed on as it is.

    a : int
      Passed on as it is. May be left out, as in Qt: it is then 255.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QColor::fromRgb(int r, int g, int b, int a)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN6QColor7fromRgbEiiii', r, g, b, a,
    )
    return QColor._cuteOwning(address)

  @staticmethod
  @overload(int)
  def fromRgba(rgba: int) -> QColor:
    """
    Calls Qt's 'QColor QColor::fromRgba(QRgb rgba)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#fromRgba

    Parameters
    ----------

    rgba : int
      Passed on as it is.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QColor::fromRgba(QRgb rgba)
    address = Rituals.callFrom('QtGui', 'ritual_ZN6QColor8fromRgbaEj', rgba)
    return QColor._cuteOwning(address)

  @staticmethod
  @overload(float, float, float)
  @overload(float, float, float, float)
  def fromRgbF(r: float, g: float, b: float, a: float = 1.0) -> QColor:
    """
    Calls Qt's 'QColor QColor::fromRgbF(float r, float g, float b, float a)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#fromRgbF

    Parameters
    ----------

    r : float
      Passed on as it is.

    g : float
      Passed on as it is.

    b : float
      Passed on as it is.

    a : float
      Passed on as it is. May be left out, as in Qt: it is then 1.0.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QColor::fromRgbF(float r, float g, float b, float a)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN6QColor8fromRgbFEffff', r, g, b, a,
    )
    return QColor._cuteOwning(address)

  @staticmethod
  @overload(int, int, int)
  @overload(int, int, int, int)
  def fromRgba64(r: int, g: int, b: int, a: int = 65535) -> QColor:
    """
    Calls Qt's 'QColor QColor::fromRgba64(ushort r, ushort g, ushort b,
    ushort a)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#fromRgba64

    Parameters
    ----------

    r : int
      Passed on as it is.

    g : int
      Passed on as it is.

    b : int
      Passed on as it is.

    a : int
      Passed on as it is. May be left out, as in Qt: it is then 65535.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QColor::fromRgba64(ushort r, ushort g, ushort b, ushort a)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN6QColor10fromRgba64Etttt', r, g, b, a,
    )
    return QColor._cuteOwning(address)

  @staticmethod
  @overload(QRgba64)
  def fromRgba64(rgba: QRgba64) -> QColor:
    """
    Calls Qt's 'QColor QColor::fromRgba64(QRgba64 rgba)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#fromRgba64

    Parameters
    ----------

    rgba : QRgba64
      Passed on as a value: Qt reads the C++ QRgba64, which stays Python's
      own.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QColor::fromRgba64(QRgba64 rgba)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN6QColor10fromRgba64E7QRgba64',
        CuteMixin._valueOf(rgba),
    )
    return QColor._cuteOwning(address)

  @staticmethod
  @overload(int, int, int)
  @overload(int, int, int, int)
  def fromHsv(h: int, s: int, v: int, a: int = 255) -> QColor:
    """
    Calls Qt's 'QColor QColor::fromHsv(int h, int s, int v, int a)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#fromHsv

    Parameters
    ----------

    h : int
      Passed on as it is.

    s : int
      Passed on as it is.

    v : int
      Passed on as it is.

    a : int
      Passed on as it is. May be left out, as in Qt: it is then 255.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QColor::fromHsv(int h, int s, int v, int a)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN6QColor7fromHsvEiiii', h, s, v, a,
    )
    return QColor._cuteOwning(address)

  @staticmethod
  @overload(float, float, float)
  @overload(float, float, float, float)
  def fromHsvF(h: float, s: float, v: float, a: float = 1.0) -> QColor:
    """
    Calls Qt's 'QColor QColor::fromHsvF(float h, float s, float v, float a)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#fromHsvF

    Parameters
    ----------

    h : float
      Passed on as it is.

    s : float
      Passed on as it is.

    v : float
      Passed on as it is.

    a : float
      Passed on as it is. May be left out, as in Qt: it is then 1.0.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QColor::fromHsvF(float h, float s, float v, float a)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN6QColor8fromHsvFEffff', h, s, v, a,
    )
    return QColor._cuteOwning(address)

  @staticmethod
  @overload(int, int, int, int)
  @overload(int, int, int, int, int)
  def fromCmyk(c: int, m: int, y: int, k: int, a: int = 255) -> QColor:
    """
    Calls Qt's 'QColor QColor::fromCmyk(int c, int m, int y, int k, int a)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#fromCmyk

    Parameters
    ----------

    c : int
      Passed on as it is.

    m : int
      Passed on as it is.

    y : int
      Passed on as it is.

    k : int
      Passed on as it is.

    a : int
      Passed on as it is. May be left out, as in Qt: it is then 255.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QColor::fromCmyk(int c, int m, int y, int k, int a)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN6QColor8fromCmykEiiiii', c, m, y, k, a,
    )
    return QColor._cuteOwning(address)

  @staticmethod
  @overload(float, float, float, float)
  @overload(float, float, float, float, float)
  def fromCmykF(
      c: float,
      m: float,
      y: float,
      k: float,
      a: float = 1.0,
  ) -> QColor:
    """
    Calls Qt's 'QColor QColor::fromCmykF(float c, float m, float y, float k,
    float a)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#fromCmykF

    Parameters
    ----------

    c : float
      Passed on as it is.

    m : float
      Passed on as it is.

    y : float
      Passed on as it is.

    k : float
      Passed on as it is.

    a : float
      Passed on as it is. May be left out, as in Qt: it is then 1.0.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QColor::fromCmykF(float c, float m, float y, float k, float a)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN6QColor9fromCmykFEfffff', c, m, y, k, a,
    )
    return QColor._cuteOwning(address)

  @staticmethod
  @overload(int, int, int)
  @overload(int, int, int, int)
  def fromHsl(h: int, s: int, l: int, a: int = 255) -> QColor:
    """
    Calls Qt's 'QColor QColor::fromHsl(int h, int s, int l, int a)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#fromHsl

    Parameters
    ----------

    h : int
      Passed on as it is.

    s : int
      Passed on as it is.

    l : int
      Passed on as it is.

    a : int
      Passed on as it is. May be left out, as in Qt: it is then 255.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QColor::fromHsl(int h, int s, int l, int a)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN6QColor7fromHslEiiii', h, s, l, a,
    )
    return QColor._cuteOwning(address)

  @staticmethod
  @overload(float, float, float)
  @overload(float, float, float, float)
  def fromHslF(h: float, s: float, l: float, a: float = 1.0) -> QColor:
    """
    Calls Qt's 'QColor QColor::fromHslF(float h, float s, float l, float a)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#fromHslF

    Parameters
    ----------

    h : float
      Passed on as it is.

    s : float
      Passed on as it is.

    l : float
      Passed on as it is.

    a : float
      Passed on as it is. May be left out, as in Qt: it is then 1.0.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QColor::fromHslF(float h, float s, float l, float a)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN6QColor8fromHslFEffff', h, s, l, a,
    )
    return QColor._cuteOwning(address)

  @staticmethod
  @overload(str)
  def isValidColor(name: str) -> bool:
    """
    Calls Qt's 'bool QColor::isValidColor(const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#isValidColor

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QColor::isValidColor(const QString &name)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN6QColor12isValidColorERK7QString', name,
    )

  @staticmethod
  @overload(QLatin1String)
  def isValidColor(name: QLatin1String) -> bool:
    """
    Calls Qt's 'bool QColor::isValidColor(QLatin1StringView a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#isValidColor

    Parameters
    ----------

    name : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.
    """
    #  bool QColor::isValidColor(QLatin1StringView a0)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN6QColor12isValidColorE13QLatin1String',
        CuteMixin._valueOf(name),
    )

  @staticmethod
  @overload(str)
  def isValidColorName(name: str) -> bool:
    """
    Calls Qt's 'bool QColor::isValidColorName(QAnyStringView a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#isValidColorName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QColor::isValidColorName(QAnyStringView a0)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN6QColor16isValidColorNameE14QAnyStringView', name,
    )

  @staticmethod
  @overload(int, int, int)
  @overload(int, int, int, int)
  def isRgbaValid(r: int, g: int, b: int, a: int = 255) -> bool:
    """
    Calls Qt's 'bool QColor::isRgbaValid(int r, int g, int b, int a)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#isRgbaValid

    Parameters
    ----------

    r : int
      Passed on as it is.

    g : int
      Passed on as it is.

    b : int
      Passed on as it is.

    a : int
      Passed on as it is. May be left out, as in Qt: it is then 255.
    """
    #  bool QColor::isRgbaValid(int r, int g, int b, int a)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN6QColor11isRgbaValidEiiii', r, g, b, a,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QColor'

  #  What C++ makes a QColor of, unasked, where a QColor is taken: the one
  #  argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QColor is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = (
      'Qt.GlobalColor', 'int', 'QRgba64', 'str', 'QLatin1String',
      'QColor.Spec',
  )

  #  Qt's '~QColor()'. Naming it makes this a value class: Python owns every
  #  C++ QColor behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN6QColorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QColor, each read and written by rituals of its
  #  own. A member that is a value of a class is read in place: what reading
  #  it gives stands for the member itself, so a change made through it
  #  changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  cspec = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cspec.GET
  def _getCspec(self) -> Spec:
    """
    Reads Qt's data member 'QColor::Spec QColor::cspec'.
    """
    #  reads the data member Spec QColor::cspec
    return QColor.Spec(self.uglySide.call('ritual_get_6QColor5cspec'))

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QColor::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#isValid
    """
    #  bool QColor::isValid() const
    return self.uglySide.call('ritual_ZNK6QColor7isValidEv')

  @overload()
  @overload(NameFormat)
  def name(self, format: NameFormat = NameFormat.HexRgb) -> str:
    """
    Calls Qt's 'QString QColor::name(NameFormat format) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#name

    Parameters
    ----------

    format : NameFormat
      Passed on as its number. May be left out, as in Qt: it is then
      NameFormat.HexRgb.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QColor::name(NameFormat format) const
    return self.uglySide.call(
        'ritual_ZNK6QColor4nameENS_10NameFormatE', format.value,
    )

  def spec(self) -> Spec:
    """
    Calls Qt's 'Spec QColor::spec() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#spec

    Returns
    -------

    Spec
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Spec(number)' gives.
    """
    #  Spec QColor::spec() const
    return QColor.Spec(self.uglySide.call('ritual_ZNK6QColor4specEv'))

  def alpha(self) -> int:
    """
    Calls Qt's 'int QColor::alpha() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#alpha
    """
    #  int QColor::alpha() const
    return self.uglySide.call('ritual_ZNK6QColor5alphaEv')

  def alphaF(self) -> float:
    """
    Calls Qt's 'float QColor::alphaF() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#alphaF
    """
    #  float QColor::alphaF() const
    return self.uglySide.call('ritual_ZNK6QColor6alphaFEv')

  def red(self) -> int:
    """
    Calls Qt's 'int QColor::red() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#red
    """
    #  int QColor::red() const
    return self.uglySide.call('ritual_ZNK6QColor3redEv')

  def green(self) -> int:
    """
    Calls Qt's 'int QColor::green() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#green
    """
    #  int QColor::green() const
    return self.uglySide.call('ritual_ZNK6QColor5greenEv')

  def blue(self) -> int:
    """
    Calls Qt's 'int QColor::blue() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#blue
    """
    #  int QColor::blue() const
    return self.uglySide.call('ritual_ZNK6QColor4blueEv')

  def redF(self) -> float:
    """
    Calls Qt's 'float QColor::redF() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#redF
    """
    #  float QColor::redF() const
    return self.uglySide.call('ritual_ZNK6QColor4redFEv')

  def greenF(self) -> float:
    """
    Calls Qt's 'float QColor::greenF() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#greenF
    """
    #  float QColor::greenF() const
    return self.uglySide.call('ritual_ZNK6QColor6greenFEv')

  def blueF(self) -> float:
    """
    Calls Qt's 'float QColor::blueF() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#blueF
    """
    #  float QColor::blueF() const
    return self.uglySide.call('ritual_ZNK6QColor5blueFEv')

  def rgba64(self) -> QRgba64:
    """
    Calls Qt's 'QRgba64 QColor::rgba64() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#rgba64

    Returns
    -------

    QRgba64
      A new cute QRgba64 around the copy Qt gave back. Python owns it.
    """
    #  QRgba64 QColor::rgba64() const
    address = self.uglySide.call('ritual_ZNK6QColor6rgba64Ev')
    from . import QRgba64
    return QRgba64._cuteOwning(address)

  def rgba(self) -> int:
    """
    Calls Qt's 'QRgb QColor::rgba() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#rgba
    """
    #  QRgb QColor::rgba() const
    return self.uglySide.call('ritual_ZNK6QColor4rgbaEv')

  def rgb(self) -> int:
    """
    Calls Qt's 'QRgb QColor::rgb() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#rgb
    """
    #  QRgb QColor::rgb() const
    return self.uglySide.call('ritual_ZNK6QColor3rgbEv')

  def hue(self) -> int:
    """
    Calls Qt's 'int QColor::hue() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#hue
    """
    #  int QColor::hue() const
    return self.uglySide.call('ritual_ZNK6QColor3hueEv')

  def saturation(self) -> int:
    """
    Calls Qt's 'int QColor::saturation() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#saturation
    """
    #  int QColor::saturation() const
    return self.uglySide.call('ritual_ZNK6QColor10saturationEv')

  def hsvHue(self) -> int:
    """
    Calls Qt's 'int QColor::hsvHue() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#hsvHue
    """
    #  int QColor::hsvHue() const
    return self.uglySide.call('ritual_ZNK6QColor6hsvHueEv')

  def hsvSaturation(self) -> int:
    """
    Calls Qt's 'int QColor::hsvSaturation() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#hsvSaturation
    """
    #  int QColor::hsvSaturation() const
    return self.uglySide.call('ritual_ZNK6QColor13hsvSaturationEv')

  def value(self) -> int:
    """
    Calls Qt's 'int QColor::value() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#value
    """
    #  int QColor::value() const
    return self.uglySide.call('ritual_ZNK6QColor5valueEv')

  def hueF(self) -> float:
    """
    Calls Qt's 'float QColor::hueF() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#hueF
    """
    #  float QColor::hueF() const
    return self.uglySide.call('ritual_ZNK6QColor4hueFEv')

  def saturationF(self) -> float:
    """
    Calls Qt's 'float QColor::saturationF() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#saturationF
    """
    #  float QColor::saturationF() const
    return self.uglySide.call('ritual_ZNK6QColor11saturationFEv')

  def hsvHueF(self) -> float:
    """
    Calls Qt's 'float QColor::hsvHueF() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#hsvHueF
    """
    #  float QColor::hsvHueF() const
    return self.uglySide.call('ritual_ZNK6QColor7hsvHueFEv')

  def hsvSaturationF(self) -> float:
    """
    Calls Qt's 'float QColor::hsvSaturationF() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#hsvSaturationF
    """
    #  float QColor::hsvSaturationF() const
    return self.uglySide.call('ritual_ZNK6QColor14hsvSaturationFEv')

  def valueF(self) -> float:
    """
    Calls Qt's 'float QColor::valueF() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#valueF
    """
    #  float QColor::valueF() const
    return self.uglySide.call('ritual_ZNK6QColor6valueFEv')

  def cyan(self) -> int:
    """
    Calls Qt's 'int QColor::cyan() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#cyan
    """
    #  int QColor::cyan() const
    return self.uglySide.call('ritual_ZNK6QColor4cyanEv')

  def magenta(self) -> int:
    """
    Calls Qt's 'int QColor::magenta() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#magenta
    """
    #  int QColor::magenta() const
    return self.uglySide.call('ritual_ZNK6QColor7magentaEv')

  def yellow(self) -> int:
    """
    Calls Qt's 'int QColor::yellow() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#yellow
    """
    #  int QColor::yellow() const
    return self.uglySide.call('ritual_ZNK6QColor6yellowEv')

  def black(self) -> int:
    """
    Calls Qt's 'int QColor::black() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#black
    """
    #  int QColor::black() const
    return self.uglySide.call('ritual_ZNK6QColor5blackEv')

  def cyanF(self) -> float:
    """
    Calls Qt's 'float QColor::cyanF() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#cyanF
    """
    #  float QColor::cyanF() const
    return self.uglySide.call('ritual_ZNK6QColor5cyanFEv')

  def magentaF(self) -> float:
    """
    Calls Qt's 'float QColor::magentaF() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#magentaF
    """
    #  float QColor::magentaF() const
    return self.uglySide.call('ritual_ZNK6QColor8magentaFEv')

  def yellowF(self) -> float:
    """
    Calls Qt's 'float QColor::yellowF() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#yellowF
    """
    #  float QColor::yellowF() const
    return self.uglySide.call('ritual_ZNK6QColor7yellowFEv')

  def blackF(self) -> float:
    """
    Calls Qt's 'float QColor::blackF() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#blackF
    """
    #  float QColor::blackF() const
    return self.uglySide.call('ritual_ZNK6QColor6blackFEv')

  def hslHue(self) -> int:
    """
    Calls Qt's 'int QColor::hslHue() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#hslHue
    """
    #  int QColor::hslHue() const
    return self.uglySide.call('ritual_ZNK6QColor6hslHueEv')

  def hslSaturation(self) -> int:
    """
    Calls Qt's 'int QColor::hslSaturation() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#hslSaturation
    """
    #  int QColor::hslSaturation() const
    return self.uglySide.call('ritual_ZNK6QColor13hslSaturationEv')

  def lightness(self) -> int:
    """
    Calls Qt's 'int QColor::lightness() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#lightness
    """
    #  int QColor::lightness() const
    return self.uglySide.call('ritual_ZNK6QColor9lightnessEv')

  def hslHueF(self) -> float:
    """
    Calls Qt's 'float QColor::hslHueF() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#hslHueF
    """
    #  float QColor::hslHueF() const
    return self.uglySide.call('ritual_ZNK6QColor7hslHueFEv')

  def hslSaturationF(self) -> float:
    """
    Calls Qt's 'float QColor::hslSaturationF() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#hslSaturationF
    """
    #  float QColor::hslSaturationF() const
    return self.uglySide.call('ritual_ZNK6QColor14hslSaturationFEv')

  def lightnessF(self) -> float:
    """
    Calls Qt's 'float QColor::lightnessF() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#lightnessF
    """
    #  float QColor::lightnessF() const
    return self.uglySide.call('ritual_ZNK6QColor10lightnessFEv')

  def toRgb(self) -> QColor:
    """
    Calls Qt's 'QColor QColor::toRgb() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#toRgb

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QColor::toRgb() const
    address = self.uglySide.call('ritual_ZNK6QColor5toRgbEv')
    return QColor._cuteOwning(address)

  def toHsv(self) -> QColor:
    """
    Calls Qt's 'QColor QColor::toHsv() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#toHsv

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QColor::toHsv() const
    address = self.uglySide.call('ritual_ZNK6QColor5toHsvEv')
    return QColor._cuteOwning(address)

  def toCmyk(self) -> QColor:
    """
    Calls Qt's 'QColor QColor::toCmyk() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#toCmyk

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QColor::toCmyk() const
    address = self.uglySide.call('ritual_ZNK6QColor6toCmykEv')
    return QColor._cuteOwning(address)

  def toHsl(self) -> QColor:
    """
    Calls Qt's 'QColor QColor::toHsl() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#toHsl

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QColor::toHsl() const
    address = self.uglySide.call('ritual_ZNK6QColor5toHslEv')
    return QColor._cuteOwning(address)

  def toExtendedRgb(self) -> QColor:
    """
    Calls Qt's 'QColor QColor::toExtendedRgb() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#toExtendedRgb

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QColor::toExtendedRgb() const
    address = self.uglySide.call('ritual_ZNK6QColor13toExtendedRgbEv')
    return QColor._cuteOwning(address)

  @overload(Spec)
  def convertTo(self, colorSpec: Spec) -> QColor:
    """
    Calls Qt's 'QColor QColor::convertTo(Spec colorSpec) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#convertTo

    Parameters
    ----------

    colorSpec : Spec
      Passed on as its number.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QColor::convertTo(Spec colorSpec) const
    address = self.uglySide.call(
        'ritual_ZNK6QColor9convertToENS_4SpecE', colorSpec.value,
    )
    return QColor._cuteOwning(address)

  @overload()
  @overload(int)
  def lighter(self, f: int = 150) -> QColor:
    """
    Calls Qt's 'QColor QColor::lighter(int f) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#lighter

    Parameters
    ----------

    f : int
      Passed on as it is. May be left out, as in Qt: it is then 150.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QColor::lighter(int f) const
    address = self.uglySide.call('ritual_ZNK6QColor7lighterEi', f)
    return QColor._cuteOwning(address)

  @overload()
  @overload(int)
  def darker(self, f: int = 200) -> QColor:
    """
    Calls Qt's 'QColor QColor::darker(int f) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#darker

    Parameters
    ----------

    f : int
      Passed on as it is. May be left out, as in Qt: it is then 200.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QColor::darker(int f) const
    address = self.uglySide.call('ritual_ZNK6QColor6darkerEi', f)
    return QColor._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cspec.SET
  def _setCspec(self, value: Spec) -> None:
    """
    Writes Qt's data member 'QColor::Spec QColor::cspec'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QColor.Spec):
      raise TypeException('cspec', value, QColor.Spec)
    #  writes the data member Spec QColor::cspec
    self.uglySide.call('ritual_set_6QColor5cspec', value.value)

  @overload(str)
  def setNamedColor(self, name: str) -> None:
    """
    Calls Qt's 'void QColor::setNamedColor(const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#setNamedColor

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QColor::setNamedColor(const QString &name)
    self.uglySide.call('ritual_ZN6QColor13setNamedColorERK7QString', name)

  @overload(QLatin1String)
  def setNamedColor(self, name: QLatin1String) -> None:
    """
    Calls Qt's 'void QColor::setNamedColor(QLatin1StringView name)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#setNamedColor

    Parameters
    ----------

    name : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.
    """
    #  void QColor::setNamedColor(QLatin1StringView name)
    self.uglySide.call(
        'ritual_ZN6QColor13setNamedColorE13QLatin1String',
        self._valueOf(name),
    )

  @overload(int)
  def setAlpha(self, alpha: int) -> None:
    """
    Calls Qt's 'void QColor::setAlpha(int alpha)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#setAlpha

    Parameters
    ----------

    alpha : int
      Passed on as it is.
    """
    #  void QColor::setAlpha(int alpha)
    self.uglySide.call('ritual_ZN6QColor8setAlphaEi', alpha)

  @overload(float)
  def setAlphaF(self, alpha: float) -> None:
    """
    Calls Qt's 'void QColor::setAlphaF(float alpha)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#setAlphaF

    Parameters
    ----------

    alpha : float
      Passed on as it is.
    """
    #  void QColor::setAlphaF(float alpha)
    self.uglySide.call('ritual_ZN6QColor9setAlphaFEf', alpha)

  @overload(int)
  def setRed(self, red: int) -> None:
    """
    Calls Qt's 'void QColor::setRed(int red)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#setRed

    Parameters
    ----------

    red : int
      Passed on as it is.
    """
    #  void QColor::setRed(int red)
    self.uglySide.call('ritual_ZN6QColor6setRedEi', red)

  @overload(int)
  def setGreen(self, green: int) -> None:
    """
    Calls Qt's 'void QColor::setGreen(int green)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#setGreen

    Parameters
    ----------

    green : int
      Passed on as it is.
    """
    #  void QColor::setGreen(int green)
    self.uglySide.call('ritual_ZN6QColor8setGreenEi', green)

  @overload(int)
  def setBlue(self, blue: int) -> None:
    """
    Calls Qt's 'void QColor::setBlue(int blue)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#setBlue

    Parameters
    ----------

    blue : int
      Passed on as it is.
    """
    #  void QColor::setBlue(int blue)
    self.uglySide.call('ritual_ZN6QColor7setBlueEi', blue)

  @overload(float)
  def setRedF(self, red: float) -> None:
    """
    Calls Qt's 'void QColor::setRedF(float red)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#setRedF

    Parameters
    ----------

    red : float
      Passed on as it is.
    """
    #  void QColor::setRedF(float red)
    self.uglySide.call('ritual_ZN6QColor7setRedFEf', red)

  @overload(float)
  def setGreenF(self, green: float) -> None:
    """
    Calls Qt's 'void QColor::setGreenF(float green)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#setGreenF

    Parameters
    ----------

    green : float
      Passed on as it is.
    """
    #  void QColor::setGreenF(float green)
    self.uglySide.call('ritual_ZN6QColor9setGreenFEf', green)

  @overload(float)
  def setBlueF(self, blue: float) -> None:
    """
    Calls Qt's 'void QColor::setBlueF(float blue)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#setBlueF

    Parameters
    ----------

    blue : float
      Passed on as it is.
    """
    #  void QColor::setBlueF(float blue)
    self.uglySide.call('ritual_ZN6QColor8setBlueFEf', blue)

  @overload(int, int, int)
  @overload(int, int, int, int)
  def setRgb(self, r: int, g: int, b: int, a: int = 255) -> None:
    """
    Calls Qt's 'void QColor::setRgb(int r, int g, int b, int a)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#setRgb

    Parameters
    ----------

    r : int
      Passed on as it is.

    g : int
      Passed on as it is.

    b : int
      Passed on as it is.

    a : int
      Passed on as it is. May be left out, as in Qt: it is then 255.
    """
    #  void QColor::setRgb(int r, int g, int b, int a)
    self.uglySide.call('ritual_ZN6QColor6setRgbEiiii', r, g, b, a)

  @overload(int)
  def setRgb(self, rgb: int) -> None:
    """
    Calls Qt's 'void QColor::setRgb(QRgb rgb)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#setRgb

    Parameters
    ----------

    rgb : int
      Passed on as it is.
    """
    #  void QColor::setRgb(QRgb rgb)
    self.uglySide.call('ritual_ZN6QColor6setRgbEj', rgb)

  @overload(float, float, float)
  @overload(float, float, float, float)
  def setRgbF(self, r: float, g: float, b: float, a: float = 1.0) -> None:
    """
    Calls Qt's 'void QColor::setRgbF(float r, float g, float b, float a)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#setRgbF

    Parameters
    ----------

    r : float
      Passed on as it is.

    g : float
      Passed on as it is.

    b : float
      Passed on as it is.

    a : float
      Passed on as it is. May be left out, as in Qt: it is then 1.0.
    """
    #  void QColor::setRgbF(float r, float g, float b, float a)
    self.uglySide.call('ritual_ZN6QColor7setRgbFEffff', r, g, b, a)

  @overload(QRgba64)
  def setRgba64(self, rgba: QRgba64) -> None:
    """
    Calls Qt's 'void QColor::setRgba64(QRgba64 rgba)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#setRgba64

    Parameters
    ----------

    rgba : QRgba64
      Passed on as a value: Qt reads the C++ QRgba64, which stays Python's
      own.
    """
    #  void QColor::setRgba64(QRgba64 rgba)
    self.uglySide.call(
        'ritual_ZN6QColor9setRgba64E7QRgba64', self._valueOf(rgba),
    )

  @overload(int)
  def setRgba(self, rgba: int) -> None:
    """
    Calls Qt's 'void QColor::setRgba(QRgb rgba)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#setRgba

    Parameters
    ----------

    rgba : int
      Passed on as it is.
    """
    #  void QColor::setRgba(QRgb rgba)
    self.uglySide.call('ritual_ZN6QColor7setRgbaEj', rgba)

  @overload(int, int, int)
  @overload(int, int, int, int)
  def setHsv(self, h: int, s: int, v: int, a: int = 255) -> None:
    """
    Calls Qt's 'void QColor::setHsv(int h, int s, int v, int a)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#setHsv

    Parameters
    ----------

    h : int
      Passed on as it is.

    s : int
      Passed on as it is.

    v : int
      Passed on as it is.

    a : int
      Passed on as it is. May be left out, as in Qt: it is then 255.
    """
    #  void QColor::setHsv(int h, int s, int v, int a)
    self.uglySide.call('ritual_ZN6QColor6setHsvEiiii', h, s, v, a)

  @overload(float, float, float)
  @overload(float, float, float, float)
  def setHsvF(self, h: float, s: float, v: float, a: float = 1.0) -> None:
    """
    Calls Qt's 'void QColor::setHsvF(float h, float s, float v, float a)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#setHsvF

    Parameters
    ----------

    h : float
      Passed on as it is.

    s : float
      Passed on as it is.

    v : float
      Passed on as it is.

    a : float
      Passed on as it is. May be left out, as in Qt: it is then 1.0.
    """
    #  void QColor::setHsvF(float h, float s, float v, float a)
    self.uglySide.call('ritual_ZN6QColor7setHsvFEffff', h, s, v, a)

  @overload(int, int, int, int)
  @overload(int, int, int, int, int)
  def setCmyk(self, c: int, m: int, y: int, k: int, a: int = 255) -> None:
    """
    Calls Qt's 'void QColor::setCmyk(int c, int m, int y, int k, int a)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#setCmyk

    Parameters
    ----------

    c : int
      Passed on as it is.

    m : int
      Passed on as it is.

    y : int
      Passed on as it is.

    k : int
      Passed on as it is.

    a : int
      Passed on as it is. May be left out, as in Qt: it is then 255.
    """
    #  void QColor::setCmyk(int c, int m, int y, int k, int a)
    self.uglySide.call('ritual_ZN6QColor7setCmykEiiiii', c, m, y, k, a)

  @overload(float, float, float, float)
  @overload(float, float, float, float, float)
  def setCmykF(
      self,
      c: float,
      m: float,
      y: float,
      k: float,
      a: float = 1.0,
  ) -> None:
    """
    Calls Qt's 'void QColor::setCmykF(float c, float m, float y, float k,
    float a)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#setCmykF

    Parameters
    ----------

    c : float
      Passed on as it is.

    m : float
      Passed on as it is.

    y : float
      Passed on as it is.

    k : float
      Passed on as it is.

    a : float
      Passed on as it is. May be left out, as in Qt: it is then 1.0.
    """
    #  void QColor::setCmykF(float c, float m, float y, float k, float a)
    self.uglySide.call('ritual_ZN6QColor8setCmykFEfffff', c, m, y, k, a)

  @overload(int, int, int)
  @overload(int, int, int, int)
  def setHsl(self, h: int, s: int, l: int, a: int = 255) -> None:
    """
    Calls Qt's 'void QColor::setHsl(int h, int s, int l, int a)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#setHsl

    Parameters
    ----------

    h : int
      Passed on as it is.

    s : int
      Passed on as it is.

    l : int
      Passed on as it is.

    a : int
      Passed on as it is. May be left out, as in Qt: it is then 255.
    """
    #  void QColor::setHsl(int h, int s, int l, int a)
    self.uglySide.call('ritual_ZN6QColor6setHslEiiii', h, s, l, a)

  @overload(float, float, float)
  @overload(float, float, float, float)
  def setHslF(self, h: float, s: float, l: float, a: float = 1.0) -> None:
    """
    Calls Qt's 'void QColor::setHslF(float h, float s, float l, float a)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#setHslF

    Parameters
    ----------

    h : float
      Passed on as it is.

    s : float
      Passed on as it is.

    l : float
      Passed on as it is.

    a : float
      Passed on as it is. May be left out, as in Qt: it is then 1.0.
    """
    #  void QColor::setHslF(float h, float s, float l, float a)
    self.uglySide.call('ritual_ZN6QColor7setHslFEffff', h, s, l, a)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QColor:
    """
    Gives a new QColor made by Qt's copy constructor: a C++ QColor of its
    own, which Python owns, holding what this one holds.
    """
    return QColor(self)

  def __deepcopy__(self, memo: dict) -> QColor:
    """As '__copy__': C++ copies a QColor whole."""
    return QColor(self)

  @overload(THIS)
  def __eq__(self, c: QColor) -> bool:
    """
    Calls Qt's 'bool QColor::operator==(const QColor &c) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#operator==

    Parameters
    ----------

    c : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  bool QColor::operator==(const QColor &c) const
    return self.uglySide.call('ritual_ZNK6QColoreqERKS_', self._valueOf(c))

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, c: QColor) -> bool:
    """
    Calls Qt's 'bool QColor::operator!=(const QColor &c) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#operator!=

    Parameters
    ----------

    c : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  bool QColor::operator!=(const QColor &c) const
    return self.uglySide.call('ritual_ZNK6QColorneERKS_', self._valueOf(c))

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(QDataStream)
  def __rlshift__(self, a0: QDataStream) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &operator<<(QDataStream &a0, const QColor &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#operator<<

    Parameters
    ----------

    a0 : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QDataStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDataStream &operator<<(QDataStream &a0, const QColor &a1)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZlsR11QDataStreamRK6QColor',
        CuteMixin._addressOf(a0), CuteMixin._valueOf(self),
    )
    from ..QtCore import QDataStream
    return QDataStream._cuteAt(address)

  @overload.fallback
  def __rlshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QColor::QColor()', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#QColor
    """
    #  QColor::QColor()
    self._noteCreation(QColor, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN6QColorC1Ev',
    ))

  @overload(Qt.GlobalColor)
  def __init__(self, color: Qt.GlobalColor) -> None:
    """
    Notes what was given, for Qt's 'QColor::QColor(Qt::GlobalColor color)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#QColor

    Parameters
    ----------

    color : Qt.GlobalColor
      Passed on as its number.
    """
    #  QColor::QColor(Qt::GlobalColor color)
    self._noteCreation(QColor, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN6QColorC1EN2Qt11GlobalColorE', color.value,
    ))

  @overload(int, int, int)
  @overload(int, int, int, int)
  def __init__(self, r: int, g: int, b: int, a: int = 255) -> None:
    """
    Notes what was given, for Qt's 'QColor::QColor(int r, int g, int b, int
    a)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#QColor

    Parameters
    ----------

    r : int
      Passed on as it is.

    g : int
      Passed on as it is.

    b : int
      Passed on as it is.

    a : int
      Passed on as it is. May be left out, as in Qt: it is then 255.
    """
    #  QColor::QColor(int r, int g, int b, int a)
    self._noteCreation(QColor, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN6QColorC1Eiiii', r, g, b, a,
    ))

  @overload(int)
  def __init__(self, rgb: int) -> None:
    """
    Notes what was given, for Qt's 'QColor::QColor(QRgb rgb)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#QColor

    Parameters
    ----------

    rgb : int
      Passed on as it is.
    """
    #  QColor::QColor(QRgb rgb)
    self._noteCreation(QColor, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN6QColorC1Ej', rgb,
    ))

  @overload(QRgba64)
  def __init__(self, rgba64: QRgba64) -> None:
    """
    Notes what was given, for Qt's 'QColor::QColor(QRgba64 rgba64)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#QColor

    Parameters
    ----------

    rgba64 : QRgba64
      Passed on as a value: Qt reads the C++ QRgba64, which stays Python's
      own.
    """
    #  QColor::QColor(QRgba64 rgba64)
    self._noteCreation(QColor, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN6QColorC1E7QRgba64', self._valueOf(rgba64),
    ))

  @overload(str)
  def __init__(self, name: str) -> None:
    """
    Notes what was given, for Qt's 'QColor::QColor(const QString &name)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#QColor

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QColor::QColor(const QString &name)
    self._noteCreation(QColor, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN6QColorC1ERK7QString', name,
    ))

  @overload(NoneType)
  def __init__(self, aname: Optional[str]) -> None:
    """
    Notes what was given, for Qt's 'QColor::QColor(const char *aname)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#QColor

    Parameters
    ----------

    aname : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  QColor::QColor(const char *aname)
    self._noteCreation(QColor, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN6QColorC1EPKc', self._bytesOf(aname),
    ))

  @overload(QLatin1String)
  def __init__(self, name: QLatin1String) -> None:
    """
    Notes what was given, for Qt's 'QColor::QColor(QLatin1StringView name)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#QColor

    Parameters
    ----------

    name : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.
    """
    #  QColor::QColor(QLatin1StringView name)
    self._noteCreation(QColor, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN6QColorC1E13QLatin1String', self._valueOf(name),
    ))

  @overload(Spec)
  def __init__(self, spec: Spec) -> None:
    """
    Notes what was given, for Qt's 'QColor::QColor(Spec spec)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#QColor

    Parameters
    ----------

    spec : Spec
      Passed on as its number.
    """
    #  QColor::QColor(Spec spec)
    self._noteCreation(QColor, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN6QColorC1ENS_4SpecE', spec.value,
    ))

  @overload(Spec, int, int, int, int)
  @overload(Spec, int, int, int, int, int)
  def __init__(
      self,
      spec: Spec,
      a1: int,
      a2: int,
      a3: int,
      a4: int,
      a5: int = 0,
  ) -> None:
    """
    Notes what was given, for Qt's 'QColor::QColor(Spec spec, ushort a1,
    ushort a2, ushort a3, ushort a4, ushort a5)', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#QColor

    Parameters
    ----------

    spec : Spec
      Passed on as its number.

    a1 : int
      Passed on as it is.

    a2 : int
      Passed on as it is.

    a3 : int
      Passed on as it is.

    a4 : int
      Passed on as it is.

    a5 : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QColor::QColor(Spec spec, ushort a1, ushort a2, ushort a3, ushort a4,
    #      ushort a5)
    self._noteCreation(QColor, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN6QColorC1ENS_4SpecEttttt',
        spec.value, a1, a2, a3, a4, a5,
    ))

  @overload(THIS)
  def __init__(self, other: QColor) -> None:
    """
    Notes what was given, for Qt's 'QColor::QColor(const QColor &other)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#QColor

    Parameters
    ----------

    other : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  QColor::QColor(const QColor &other)
    self._noteCreation(QColor, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN6QColorC1ERKS_', self._valueOf(other),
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

  def getRgb(self) -> Tuple[int, int, int, int]:
    """
    Calls Qt's 'void QColor::getRgb(int *r, int *g, int *b, int *a) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#getRgb

    Returns
    -------

    Tuple[int, int, int, int]
      What Qt left in 'r', 'g', 'b' and 'a', in that order.
    """
    #  void QColor::getRgb(int *r, int *g, int *b, int *a) const
    r = ctypes.c_int()
    g = ctypes.c_int()
    b = ctypes.c_int()
    a = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZNK6QColor6getRgbEPiS0_S0_S0_',
        ctypes.addressof(r), ctypes.addressof(g), ctypes.addressof(b),
        ctypes.addressof(a),
    )
    return r.value, g.value, b.value, a.value

  def getRgbF(self) -> Tuple[float, float, float, float]:
    """
    Calls Qt's 'void QColor::getRgbF(float *r, float *g, float *b, float *a)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#getRgbF

    Returns
    -------

    Tuple[float, float, float, float]
      What Qt left in 'r', 'g', 'b' and 'a', in that order.
    """
    #  void QColor::getRgbF(float *r, float *g, float *b, float *a) const
    r = ctypes.c_float()
    g = ctypes.c_float()
    b = ctypes.c_float()
    a = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZNK6QColor7getRgbFEPfS0_S0_S0_',
        ctypes.addressof(r), ctypes.addressof(g), ctypes.addressof(b),
        ctypes.addressof(a),
    )
    return r.value, g.value, b.value, a.value

  def getHsv(self) -> Tuple[int, int, int, int]:
    """
    Calls Qt's 'void QColor::getHsv(int *h, int *s, int *v, int *a) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#getHsv

    Returns
    -------

    Tuple[int, int, int, int]
      What Qt left in 'h', 's', 'v' and 'a', in that order.
    """
    #  void QColor::getHsv(int *h, int *s, int *v, int *a) const
    h = ctypes.c_int()
    s = ctypes.c_int()
    v = ctypes.c_int()
    a = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZNK6QColor6getHsvEPiS0_S0_S0_',
        ctypes.addressof(h), ctypes.addressof(s), ctypes.addressof(v),
        ctypes.addressof(a),
    )
    return h.value, s.value, v.value, a.value

  def getHsvF(self) -> Tuple[float, float, float, float]:
    """
    Calls Qt's 'void QColor::getHsvF(float *h, float *s, float *v, float *a)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#getHsvF

    Returns
    -------

    Tuple[float, float, float, float]
      What Qt left in 'h', 's', 'v' and 'a', in that order.
    """
    #  void QColor::getHsvF(float *h, float *s, float *v, float *a) const
    h = ctypes.c_float()
    s = ctypes.c_float()
    v = ctypes.c_float()
    a = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZNK6QColor7getHsvFEPfS0_S0_S0_',
        ctypes.addressof(h), ctypes.addressof(s), ctypes.addressof(v),
        ctypes.addressof(a),
    )
    return h.value, s.value, v.value, a.value

  def getCmyk(self) -> Tuple[int, int, int, int, int]:
    """
    Calls Qt's 'void QColor::getCmyk(int *c, int *m, int *y, int *k, int *a)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#getCmyk

    Returns
    -------

    Tuple[int, int, int, int, int]
      What Qt left in 'c', 'm', 'y', 'k' and 'a', in that order.
    """
    #  void QColor::getCmyk(int *c, int *m, int *y, int *k, int *a) const
    c = ctypes.c_int()
    m = ctypes.c_int()
    y = ctypes.c_int()
    k = ctypes.c_int()
    a = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZNK6QColor7getCmykEPiS0_S0_S0_S0_',
        ctypes.addressof(c), ctypes.addressof(m), ctypes.addressof(y),
        ctypes.addressof(k), ctypes.addressof(a),
    )
    return c.value, m.value, y.value, k.value, a.value

  def getCmykF(self) -> Tuple[float, float, float, float, float]:
    """
    Calls Qt's 'void QColor::getCmykF(float *c, float *m, float *y, float *k,
    float *a) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#getCmykF

    Returns
    -------

    Tuple[float, float, float, float, float]
      What Qt left in 'c', 'm', 'y', 'k' and 'a', in that order.
    """
    #  void QColor::getCmykF(float *c, float *m, float *y, float *k, float
    #      *a) const
    c = ctypes.c_float()
    m = ctypes.c_float()
    y = ctypes.c_float()
    k = ctypes.c_float()
    a = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZNK6QColor8getCmykFEPfS0_S0_S0_S0_',
        ctypes.addressof(c), ctypes.addressof(m), ctypes.addressof(y),
        ctypes.addressof(k), ctypes.addressof(a),
    )
    return c.value, m.value, y.value, k.value, a.value

  def getHsl(self) -> Tuple[int, int, int, int]:
    """
    Calls Qt's 'void QColor::getHsl(int *h, int *s, int *l, int *a) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#getHsl

    Returns
    -------

    Tuple[int, int, int, int]
      What Qt left in 'h', 's', 'l' and 'a', in that order.
    """
    #  void QColor::getHsl(int *h, int *s, int *l, int *a) const
    h = ctypes.c_int()
    s = ctypes.c_int()
    l = ctypes.c_int()
    a = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZNK6QColor6getHslEPiS0_S0_S0_',
        ctypes.addressof(h), ctypes.addressof(s), ctypes.addressof(l),
        ctypes.addressof(a),
    )
    return h.value, s.value, l.value, a.value

  def getHslF(self) -> Tuple[float, float, float, float]:
    """
    Calls Qt's 'void QColor::getHslF(float *h, float *s, float *l, float *a)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#getHslF

    Returns
    -------

    Tuple[float, float, float, float]
      What Qt left in 'h', 's', 'l' and 'a', in that order.
    """
    #  void QColor::getHslF(float *h, float *s, float *l, float *a) const
    h = ctypes.c_float()
    s = ctypes.c_float()
    l = ctypes.c_float()
    a = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZNK6QColor7getHslFEPfS0_S0_S0_',
        ctypes.addressof(h), ctypes.addressof(s), ctypes.addressof(l),
        ctypes.addressof(a),
    )
    return h.value, s.value, l.value, a.value

  def invalidate(self) -> None:
    """
    Calls Qt's 'void QColor::invalidate()'.

    Qt's own words: https://doc.qt.io/qt-6/qcolor.html#invalidate
    """
    #  void QColor::invalidate()
    self.uglySide.call('ritual_ZN6QColor10invalidateEv')


#  Qt's 'QList<QColor>': the list of QColor, which 'QList[QColor]' gives. It
#  is made here, so that there is one as soon as there can be a QColor.
QList.createSpecialization(
    QColor, 'value',
    make='ritual_list_make_QColor',
    add='ritual_list_add_QColor',
    size='ritual_list_size_QColor',
    at='ritual_list_at_QColor',
    drop='ritual_list_drop_QColor',
)
