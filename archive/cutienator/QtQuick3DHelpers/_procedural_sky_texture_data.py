"""
ProceduralSkyTextureData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DHelpers/6.12.0/QtQuick3DHelpers/private/proceduralskytexturedata_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means ProceduralSkyTextureData to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QMetaObject
  from ..QtGui import QColor
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QColor = WAIT['QColor']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ProceduralSkyTextureData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's ProceduralSkyTextureData: a plain Python object
  standing in front of one C++ ProceduralSkyTextureData.

  What exists
  -----------

  Every function of Qt's ProceduralSkyTextureData that has a ritual and that
  Python can call so far, 53 names in all: 'metaObject', 'tr', 'skyTopColor',
  'skyHorizonColor', 'skyCurve', 'skyEnergy', 'groundBottomColor',
  'groundHorizonColor', 'groundCurve', 'groundEnergy', 'sunColor',
  'sunLatitude', 'sunLongitude', 'sunAngleMin', 'sunAngleMax', 'sunCurve',
  'sunEnergy', 'textureQuality', 'setSkyTopColor', 'setSkyHorizonColor',
  'setSkyCurve', 'setSkyEnergy', 'setGroundBottomColor',
  'setGroundHorizonColor', 'setGroundCurve', 'setGroundEnergy',
  'setSunColor', 'setSunLatitude', 'setSunLongitude', 'setSunAngleMin',
  'setSunAngleMax', 'setSunCurve', 'setSunEnergy', 'setTextureQuality',
  'generateRGBA16FTexture', 'skyTopColorChanged', 'skyHorizonColorChanged',
  'skyCurveChanged', 'skyEnergyChanged', 'groundBottomColorChanged',
  'groundHorizonColorChanged', 'groundCurveChanged', 'groundEnergyChanged',
  'sunColorChanged', 'sunLatitudeChanged', 'sunLongitudeChanged',
  'sunAngleMinChanged', 'sunAngleMaxChanged', 'sunCurveChanged',
  'sunEnergyChanged', 'textureQualityChanged', 'generateSkyTexture',
  'scheduleTextureUpdate'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's ProceduralSkyTextureData that Python
  can read are attributes, 16 in all: 'm_skyTopColor', 'm_skyHorizonColor',
  'm_skyCurve', 'm_skyEnergy', 'm_groundBottomColor', 'm_groundHorizonColor',
  'm_groundCurve', 'm_groundEnergy', 'm_sunColor', 'm_sunLatitude',
  'm_sunLongitude', 'm_sunAngleMin', 'm_sunAngleMax', 'm_sunCurve',
  'm_sunEnergy', 'm_textureQuality'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *ProceduralSkyTextureData::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int ProceduralSkyTextureData::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'ProceduralSkyTextureData::~ProceduralSkyTextureData()': the
    destructor: Python never removes a C++ ProceduralSkyTextureData.

  What has no ritual
  ------------------

  2 of the 59 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ ProceduralSkyTextureData is created at the first use, not by
    'ProceduralSkyTextureData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ ProceduralSkyTextureData.
  - Qt tells when it has removed the C++ ProceduralSkyTextureData. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside ProceduralSkyTextureData, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class SkyTextureQuality(CuteNum, scoped=True):
    """
    The enum 'ProceduralSkyTextureData::SkyTextureQuality' of Qt, with the 4
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    SkyTextureQualityLow = Kee[int](0)
    SkyTextureQualityMedium = Kee[int](1)
    SkyTextureQualityHigh = Kee[int](2)
    SkyTextureQualityVeryHigh = Kee[int](3)

  #  The classes Qt writes inside ProceduralSkyTextureData, each a class in
  #  here as in C++.

  class LinearColor(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's ProceduralSkyTextureData::LinearColor: a plain
    Python object standing in front of one C++
    ProceduralSkyTextureData::LinearColor.

    C++ hands a ProceduralSkyTextureData::LinearColor around as a copy, so
    every C++ ProceduralSkyTextureData::LinearColor behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's ProceduralSkyTextureData::LinearColor that has a
    ritual and that Python can call so far, 5 names in all: 'interpolate',
    'blend', 'toRGBE9995', 'toRGBA8', 'toRGBE8'. It can be made from Python,
    in 3 ways; see '__init__'. The data members of Qt's
    ProceduralSkyTextureData::LinearColor that Python can read are
    attributes, 4 in all: 'r', 'g', 'b', 'a'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'ProceduralSkyTextureData::LinearColor::~LinearColor()': the
      destructor: Python removes its C++
      ProceduralSkyTextureData::LinearColor by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ ProceduralSkyTextureData::LinearColor is created at the first
      use, not by 'ProceduralSkyTextureData::LinearColor(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a ProceduralSkyTextureData::LinearColor back gives a
      copy the ritual made for Python, in a new cute
      ProceduralSkyTextureData::LinearColor.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QColor = WAIT['QColor']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'ProceduralSkyTextureData::LinearColor'

    #  What C++ makes a ProceduralSkyTextureData::LinearColor of, unasked,
    #  where a ProceduralSkyTextureData::LinearColor is taken: the one
    #  argument of each constructor Qt does not declare 'explicit'. A call
    #  given one of these where a ProceduralSkyTextureData::LinearColor is
    #  taken makes one of it; see 'CuteSpace'.
    __implicit_from__ = ('QColor',)

    #  Qt's '~ProceduralSkyTextureData::LinearColor()'. Naming it makes this
    #  a value class: Python owns every C++
    #  ProceduralSkyTextureData::LinearColor behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN24ProceduralSkyTextureData11LinearColorD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's ProceduralSkyTextureData::LinearColor, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    r = Field()
    g = Field()
    b = Field()
    a = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @r.GET
    def _getR(self) -> float:
      """
      Reads Qt's data member 'float
      ProceduralSkyTextureData::LinearColor::r'.
      """
      #  reads the data member float ProceduralSkyTextureData::LinearColor::r
      return self.uglySide.call(
          'ritual_get_24ProceduralSkyTextureData11LinearColor1r',
      )

    @g.GET
    def _getG(self) -> float:
      """
      Reads Qt's data member 'float
      ProceduralSkyTextureData::LinearColor::g'.
      """
      #  reads the data member float ProceduralSkyTextureData::LinearColor::g
      return self.uglySide.call(
          'ritual_get_24ProceduralSkyTextureData11LinearColor1g',
      )

    @b.GET
    def _getB(self) -> float:
      """
      Reads Qt's data member 'float
      ProceduralSkyTextureData::LinearColor::b'.
      """
      #  reads the data member float ProceduralSkyTextureData::LinearColor::b
      return self.uglySide.call(
          'ritual_get_24ProceduralSkyTextureData11LinearColor1b',
      )

    @a.GET
    def _getA(self) -> float:
      """
      Reads Qt's data member 'float
      ProceduralSkyTextureData::LinearColor::a'.
      """
      #  reads the data member float ProceduralSkyTextureData::LinearColor::a
      return self.uglySide.call(
          'ritual_get_24ProceduralSkyTextureData11LinearColor1a',
      )

    @overload(THIS, float)
    def interpolate(
        self,
        color: ProceduralSkyTextureData.LinearColor,
        value: float,
    ) -> ProceduralSkyTextureData.LinearColor:
      """
      Calls Qt's 'LinearColor
      ProceduralSkyTextureData::LinearColor::interpolate(const LinearColor
      &color, float value) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/proceduralskytexturedata-linearcolor.html

      Parameters
      ----------

      color : ProceduralSkyTextureData.LinearColor
        Passed on as a value: Qt reads the C++
        ProceduralSkyTextureData::LinearColor, which stays Python's own.

      value : float
        Passed on as it is.

      Returns
      -------

      ProceduralSkyTextureData.LinearColor
        A new cute ProceduralSkyTextureData::LinearColor around the copy Qt
        gave back. Python owns it.
      """
      #  LinearColor ProceduralSkyTextureData::LinearColor::interpolate(const
      #      LinearColor &color, float value) const
      address = self.uglySide.call(
          'ritual_ZNK24ProceduralSkyTextureData11LinearColor11interpolateER'
          'KS0_f',
          self._valueOf(color), value,
      )
      return ProceduralSkyTextureData.LinearColor._cuteOwning(address)

    @overload(THIS)
    def blend(
        self,
        color: ProceduralSkyTextureData.LinearColor,
    ) -> ProceduralSkyTextureData.LinearColor:
      """
      Calls Qt's 'LinearColor
      ProceduralSkyTextureData::LinearColor::blend(const LinearColor &color)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/proceduralskytexturedata-linearcolor.html#blend

      Parameters
      ----------

      color : ProceduralSkyTextureData.LinearColor
        Passed on as a value: Qt reads the C++
        ProceduralSkyTextureData::LinearColor, which stays Python's own.

      Returns
      -------

      ProceduralSkyTextureData.LinearColor
        A new cute ProceduralSkyTextureData::LinearColor around the copy Qt
        gave back. Python owns it.
      """
      #  LinearColor ProceduralSkyTextureData::LinearColor::blend(const
      #      LinearColor &color) const
      address = self.uglySide.call(
          'ritual_ZNK24ProceduralSkyTextureData11LinearColor5blendERKS0_',
          self._valueOf(color),
      )
      return ProceduralSkyTextureData.LinearColor._cuteOwning(address)

    def toRGBE9995(self) -> int:
      """
      Calls Qt's 'quint32 ProceduralSkyTextureData::LinearColor::toRGBE9995()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/proceduralskytexturedata-linearcolor.html
      """
      #  quint32 ProceduralSkyTextureData::LinearColor::toRGBE9995() const
      return self.uglySide.call(
          'ritual_ZNK24ProceduralSkyTextureData11LinearColor10toRGBE9995Ev',
      )

    def toRGBA8(self) -> int:
      """
      Calls Qt's 'quint32 ProceduralSkyTextureData::LinearColor::toRGBA8()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/proceduralskytexturedata-linearcolor.html
      """
      #  quint32 ProceduralSkyTextureData::LinearColor::toRGBA8() const
      return self.uglySide.call(
          'ritual_ZNK24ProceduralSkyTextureData11LinearColor7toRGBA8Ev',
      )

    def toRGBE8(self) -> int:
      """
      Calls Qt's 'quint32 ProceduralSkyTextureData::LinearColor::toRGBE8()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/proceduralskytexturedata-linearcolor.html
      """
      #  quint32 ProceduralSkyTextureData::LinearColor::toRGBE8() const
      return self.uglySide.call(
          'ritual_ZNK24ProceduralSkyTextureData11LinearColor7toRGBE8Ev',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @r.SET
    def _setR(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      ProceduralSkyTextureData::LinearColor::r'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('r', value, int, float)
      #  writes the data member float
      #      ProceduralSkyTextureData::LinearColor::r
      self.uglySide.call(
          'ritual_set_24ProceduralSkyTextureData11LinearColor1r', value,
      )

    @g.SET
    def _setG(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      ProceduralSkyTextureData::LinearColor::g'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('g', value, int, float)
      #  writes the data member float
      #      ProceduralSkyTextureData::LinearColor::g
      self.uglySide.call(
          'ritual_set_24ProceduralSkyTextureData11LinearColor1g', value,
      )

    @b.SET
    def _setB(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      ProceduralSkyTextureData::LinearColor::b'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('b', value, int, float)
      #  writes the data member float
      #      ProceduralSkyTextureData::LinearColor::b
      self.uglySide.call(
          'ritual_set_24ProceduralSkyTextureData11LinearColor1b', value,
      )

    @a.SET
    def _setA(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      ProceduralSkyTextureData::LinearColor::a'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('a', value, int, float)
      #  writes the data member float
      #      ProceduralSkyTextureData::LinearColor::a
      self.uglySide.call(
          'ritual_set_24ProceduralSkyTextureData11LinearColor1a', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> LinearColor:
      """
      Gives a new ProceduralSkyTextureData::LinearColor made by Qt's copy
      constructor: a C++ ProceduralSkyTextureData::LinearColor of its own,
      which Python owns, holding what this one holds.
      """
      return ProceduralSkyTextureData.LinearColor(self)

    def __deepcopy__(self, memo: dict) -> LinearColor:
      """As '__copy__': C++ copies a ProceduralSkyTextureData::LinearColor whole."""
      return ProceduralSkyTextureData.LinearColor(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QColor)
    def __init__(self, color: QColor) -> None:
      """
      Notes what was given, for Qt's
      'ProceduralSkyTextureData::LinearColor::LinearColor(const QColor
      &color)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/proceduralskytexturedata-linearcolor.html

      Parameters
      ----------

      color : QColor
        Passed on as a value: Qt reads the C++ QColor, which stays Python's
        own.
      """
      #  ProceduralSkyTextureData::LinearColor::LinearColor(const QColor
      #      &color)
      self._noteCreation(
          ProceduralSkyTextureData.LinearColor, lambda: Rituals.callFrom(
              'QtQuick3DHelpers',
              'ritual_ZN24ProceduralSkyTextureData11LinearColorC1ERK6QColor',
              self._valueOf(color),
          ))

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'ProceduralSkyTextureData::LinearColor::LinearColor()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/proceduralskytexturedata-linearcolor.html
      """
      #  ProceduralSkyTextureData::LinearColor::LinearColor()
      self._noteCreation(
          ProceduralSkyTextureData.LinearColor, lambda: Rituals.callFrom(
              'QtQuick3DHelpers',
              'ritual_ZN24ProceduralSkyTextureData11LinearColorC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: ProceduralSkyTextureData.LinearColor) -> None:
      """
      Notes what was given, for Qt's
      'ProceduralSkyTextureData::LinearColor::LinearColor(const
      ProceduralSkyTextureData::LinearColor &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/proceduralskytexturedata-linearcolor.html

      Parameters
      ----------

      other : ProceduralSkyTextureData.LinearColor
        Passed on as a value: Qt reads the C++
        ProceduralSkyTextureData::LinearColor, which stays Python's own.
      """
      #  ProceduralSkyTextureData::LinearColor::LinearColor(const
      #      ProceduralSkyTextureData::LinearColor &other)
      self._noteCreation(
          ProceduralSkyTextureData.LinearColor, lambda: Rituals.callFrom(
              'QtQuick3DHelpers',
              'ritual_ZN24ProceduralSkyTextureData11LinearColorC1ERKS0_',
              self._valueOf(other),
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
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString ProceduralSkyTextureData::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/proceduralskytexturedata.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString ProceduralSkyTextureData::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtQuick3DHelpers', 'ritual_ZN24ProceduralSkyTextureData2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ProceduralSkyTextureData'
  #  The signals Qt declares in ProceduralSkyTextureData, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'skyTopColorChanged', 'skyHorizonColorChanged', 'skyCurveChanged',
      'skyEnergyChanged', 'groundBottomColorChanged',
      'groundHorizonColorChanged', 'groundCurveChanged',
      'groundEnergyChanged', 'sunColorChanged', 'sunLatitudeChanged',
      'sunLongitudeChanged', 'sunAngleMinChanged', 'sunAngleMaxChanged',
      'sunCurveChanged', 'sunEnergyChanged', 'textureQualityChanged',
  )

  #  A C++ ProceduralSkyTextureData Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_ProceduralSkyTextureData'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ProceduralSkyTextureData, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_skyTopColor = Field()
  m_skyHorizonColor = Field()
  m_skyCurve = Field()
  m_skyEnergy = Field()
  m_groundBottomColor = Field()
  m_groundHorizonColor = Field()
  m_groundCurve = Field()
  m_groundEnergy = Field()
  m_sunColor = Field()
  m_sunLatitude = Field()
  m_sunLongitude = Field()
  m_sunAngleMin = Field()
  m_sunAngleMax = Field()
  m_sunCurve = Field()
  m_sunEnergy = Field()
  m_textureQuality = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_skyTopColor.GET
  def _getM_skyTopColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor ProceduralSkyTextureData::m_skyTopColor'
    in place: what it gives stands for the member itself, and a change made
    through it changes this ProceduralSkyTextureData. It keeps this object
    alive while it is held.
    """
    #  reads the data member QColor ProceduralSkyTextureData::m_skyTopColor
    address = self.uglySide.call(
        'ritual_get_24ProceduralSkyTextureData13m_skyTopColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_skyHorizonColor.GET
  def _getM_skyHorizonColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    ProceduralSkyTextureData::m_skyHorizonColor' in place: what it gives
    stands for the member itself, and a change made through it changes this
    ProceduralSkyTextureData. It keeps this object alive while it is held.
    """
    #  reads the data member QColor
    #      ProceduralSkyTextureData::m_skyHorizonColor
    address = self.uglySide.call(
        'ritual_get_24ProceduralSkyTextureData17m_skyHorizonColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_skyCurve.GET
  def _getM_skyCurve(self) -> float:
    """
    Reads Qt's data member 'float ProceduralSkyTextureData::m_skyCurve'.
    """
    #  reads the data member float ProceduralSkyTextureData::m_skyCurve
    return self.uglySide.call(
        'ritual_get_24ProceduralSkyTextureData10m_skyCurve',
    )

  @m_skyEnergy.GET
  def _getM_skyEnergy(self) -> float:
    """
    Reads Qt's data member 'float ProceduralSkyTextureData::m_skyEnergy'.
    """
    #  reads the data member float ProceduralSkyTextureData::m_skyEnergy
    return self.uglySide.call(
        'ritual_get_24ProceduralSkyTextureData11m_skyEnergy',
    )

  @m_groundBottomColor.GET
  def _getM_groundBottomColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    ProceduralSkyTextureData::m_groundBottomColor' in place: what it gives
    stands for the member itself, and a change made through it changes this
    ProceduralSkyTextureData. It keeps this object alive while it is held.
    """
    #  reads the data member QColor
    #      ProceduralSkyTextureData::m_groundBottomColor
    address = self.uglySide.call(
        'ritual_get_24ProceduralSkyTextureData19m_groundBottomColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_groundHorizonColor.GET
  def _getM_groundHorizonColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    ProceduralSkyTextureData::m_groundHorizonColor' in place: what it gives
    stands for the member itself, and a change made through it changes this
    ProceduralSkyTextureData. It keeps this object alive while it is held.
    """
    #  reads the data member QColor
    #      ProceduralSkyTextureData::m_groundHorizonColor
    address = self.uglySide.call(
        'ritual_get_24ProceduralSkyTextureData20m_groundHorizonColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_groundCurve.GET
  def _getM_groundCurve(self) -> float:
    """
    Reads Qt's data member 'float ProceduralSkyTextureData::m_groundCurve'.
    """
    #  reads the data member float ProceduralSkyTextureData::m_groundCurve
    return self.uglySide.call(
        'ritual_get_24ProceduralSkyTextureData13m_groundCurve',
    )

  @m_groundEnergy.GET
  def _getM_groundEnergy(self) -> float:
    """
    Reads Qt's data member 'float ProceduralSkyTextureData::m_groundEnergy'.
    """
    #  reads the data member float ProceduralSkyTextureData::m_groundEnergy
    return self.uglySide.call(
        'ritual_get_24ProceduralSkyTextureData14m_groundEnergy',
    )

  @m_sunColor.GET
  def _getM_sunColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor ProceduralSkyTextureData::m_sunColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this ProceduralSkyTextureData. It keeps this object
    alive while it is held.
    """
    #  reads the data member QColor ProceduralSkyTextureData::m_sunColor
    address = self.uglySide.call(
        'ritual_get_24ProceduralSkyTextureData10m_sunColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_sunLatitude.GET
  def _getM_sunLatitude(self) -> float:
    """
    Reads Qt's data member 'float ProceduralSkyTextureData::m_sunLatitude'.
    """
    #  reads the data member float ProceduralSkyTextureData::m_sunLatitude
    return self.uglySide.call(
        'ritual_get_24ProceduralSkyTextureData13m_sunLatitude',
    )

  @m_sunLongitude.GET
  def _getM_sunLongitude(self) -> float:
    """
    Reads Qt's data member 'float ProceduralSkyTextureData::m_sunLongitude'.
    """
    #  reads the data member float ProceduralSkyTextureData::m_sunLongitude
    return self.uglySide.call(
        'ritual_get_24ProceduralSkyTextureData14m_sunLongitude',
    )

  @m_sunAngleMin.GET
  def _getM_sunAngleMin(self) -> float:
    """
    Reads Qt's data member 'float ProceduralSkyTextureData::m_sunAngleMin'.
    """
    #  reads the data member float ProceduralSkyTextureData::m_sunAngleMin
    return self.uglySide.call(
        'ritual_get_24ProceduralSkyTextureData13m_sunAngleMin',
    )

  @m_sunAngleMax.GET
  def _getM_sunAngleMax(self) -> float:
    """
    Reads Qt's data member 'float ProceduralSkyTextureData::m_sunAngleMax'.
    """
    #  reads the data member float ProceduralSkyTextureData::m_sunAngleMax
    return self.uglySide.call(
        'ritual_get_24ProceduralSkyTextureData13m_sunAngleMax',
    )

  @m_sunCurve.GET
  def _getM_sunCurve(self) -> float:
    """
    Reads Qt's data member 'float ProceduralSkyTextureData::m_sunCurve'.
    """
    #  reads the data member float ProceduralSkyTextureData::m_sunCurve
    return self.uglySide.call(
        'ritual_get_24ProceduralSkyTextureData10m_sunCurve',
    )

  @m_sunEnergy.GET
  def _getM_sunEnergy(self) -> float:
    """
    Reads Qt's data member 'float ProceduralSkyTextureData::m_sunEnergy'.
    """
    #  reads the data member float ProceduralSkyTextureData::m_sunEnergy
    return self.uglySide.call(
        'ritual_get_24ProceduralSkyTextureData11m_sunEnergy',
    )

  @m_textureQuality.GET
  def _getM_textureQuality(self) -> SkyTextureQuality:
    """
    Reads Qt's data member 'ProceduralSkyTextureData::SkyTextureQuality
    ProceduralSkyTextureData::m_textureQuality'.
    """
    #  reads the data member SkyTextureQuality
    #      ProceduralSkyTextureData::m_textureQuality
    return ProceduralSkyTextureData.SkyTextureQuality(self.uglySide.call(
        'ritual_get_24ProceduralSkyTextureData16m_textureQuality',
    ))

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *ProceduralSkyTextureData::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *ProceduralSkyTextureData::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK24ProceduralSkyTextureData10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def skyTopColor(self) -> QColor:
    """
    Calls Qt's 'QColor ProceduralSkyTextureData::skyTopColor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#skyTopColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor ProceduralSkyTextureData::skyTopColor() const
    address = self.uglySide.call(
        'ritual_ZNK24ProceduralSkyTextureData11skyTopColorEv',
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def skyHorizonColor(self) -> QColor:
    """
    Calls Qt's 'QColor ProceduralSkyTextureData::skyHorizonColor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#skyHorizonColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor ProceduralSkyTextureData::skyHorizonColor() const
    address = self.uglySide.call(
        'ritual_ZNK24ProceduralSkyTextureData15skyHorizonColorEv',
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def skyCurve(self) -> float:
    """
    Calls Qt's 'float ProceduralSkyTextureData::skyCurve() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#skyCurve
    """
    #  float ProceduralSkyTextureData::skyCurve() const
    return self.uglySide.call(
        'ritual_ZNK24ProceduralSkyTextureData8skyCurveEv',
    )

  def skyEnergy(self) -> float:
    """
    Calls Qt's 'float ProceduralSkyTextureData::skyEnergy() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#skyEnergy
    """
    #  float ProceduralSkyTextureData::skyEnergy() const
    return self.uglySide.call(
        'ritual_ZNK24ProceduralSkyTextureData9skyEnergyEv',
    )

  def groundBottomColor(self) -> QColor:
    """
    Calls Qt's 'QColor ProceduralSkyTextureData::groundBottomColor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#groundBottomColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor ProceduralSkyTextureData::groundBottomColor() const
    address = self.uglySide.call(
        'ritual_ZNK24ProceduralSkyTextureData17groundBottomColorEv',
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def groundHorizonColor(self) -> QColor:
    """
    Calls Qt's 'QColor ProceduralSkyTextureData::groundHorizonColor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#groundHorizonColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor ProceduralSkyTextureData::groundHorizonColor() const
    address = self.uglySide.call(
        'ritual_ZNK24ProceduralSkyTextureData18groundHorizonColorEv',
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def groundCurve(self) -> float:
    """
    Calls Qt's 'float ProceduralSkyTextureData::groundCurve() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#groundCurve
    """
    #  float ProceduralSkyTextureData::groundCurve() const
    return self.uglySide.call(
        'ritual_ZNK24ProceduralSkyTextureData11groundCurveEv',
    )

  def groundEnergy(self) -> float:
    """
    Calls Qt's 'float ProceduralSkyTextureData::groundEnergy() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#groundEnergy
    """
    #  float ProceduralSkyTextureData::groundEnergy() const
    return self.uglySide.call(
        'ritual_ZNK24ProceduralSkyTextureData12groundEnergyEv',
    )

  def sunColor(self) -> QColor:
    """
    Calls Qt's 'QColor ProceduralSkyTextureData::sunColor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#sunColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor ProceduralSkyTextureData::sunColor() const
    address = self.uglySide.call(
        'ritual_ZNK24ProceduralSkyTextureData8sunColorEv',
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def sunLatitude(self) -> float:
    """
    Calls Qt's 'float ProceduralSkyTextureData::sunLatitude() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#sunLatitude
    """
    #  float ProceduralSkyTextureData::sunLatitude() const
    return self.uglySide.call(
        'ritual_ZNK24ProceduralSkyTextureData11sunLatitudeEv',
    )

  def sunLongitude(self) -> float:
    """
    Calls Qt's 'float ProceduralSkyTextureData::sunLongitude() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#sunLongitude
    """
    #  float ProceduralSkyTextureData::sunLongitude() const
    return self.uglySide.call(
        'ritual_ZNK24ProceduralSkyTextureData12sunLongitudeEv',
    )

  def sunAngleMin(self) -> float:
    """
    Calls Qt's 'float ProceduralSkyTextureData::sunAngleMin() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#sunAngleMin
    """
    #  float ProceduralSkyTextureData::sunAngleMin() const
    return self.uglySide.call(
        'ritual_ZNK24ProceduralSkyTextureData11sunAngleMinEv',
    )

  def sunAngleMax(self) -> float:
    """
    Calls Qt's 'float ProceduralSkyTextureData::sunAngleMax() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#sunAngleMax
    """
    #  float ProceduralSkyTextureData::sunAngleMax() const
    return self.uglySide.call(
        'ritual_ZNK24ProceduralSkyTextureData11sunAngleMaxEv',
    )

  def sunCurve(self) -> float:
    """
    Calls Qt's 'float ProceduralSkyTextureData::sunCurve() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#sunCurve
    """
    #  float ProceduralSkyTextureData::sunCurve() const
    return self.uglySide.call(
        'ritual_ZNK24ProceduralSkyTextureData8sunCurveEv',
    )

  def sunEnergy(self) -> float:
    """
    Calls Qt's 'float ProceduralSkyTextureData::sunEnergy() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#sunEnergy
    """
    #  float ProceduralSkyTextureData::sunEnergy() const
    return self.uglySide.call(
        'ritual_ZNK24ProceduralSkyTextureData9sunEnergyEv',
    )

  def textureQuality(self) -> SkyTextureQuality:
    """
    Calls Qt's 'SkyTextureQuality ProceduralSkyTextureData::textureQuality()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#textureQuality

    Returns
    -------

    SkyTextureQuality
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'SkyTextureQuality(number)' gives.
    """
    #  SkyTextureQuality ProceduralSkyTextureData::textureQuality() const
    return ProceduralSkyTextureData.SkyTextureQuality(self.uglySide.call(
        'ritual_ZNK24ProceduralSkyTextureData14textureQualityEv',
    ))

  @overload(int, int, QByteArray, bool)
  def generateSkyTexture(
      self,
      width: int,
      height: int,
      imageData: QByteArray,
      isRGBE: bool,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray ProceduralSkyTextureData::generateSkyTexture(int
    width, int height, QByteArray &imageData, bool isRGBE) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#generateSkyTexture

    Parameters
    ----------

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    imageData : QByteArray
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    isRGBE : bool
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray ProceduralSkyTextureData::generateSkyTexture(int width, int
    #      height, QByteArray &imageData, bool isRGBE) const
    address = self.uglySide.call(
        'ritual_ZNK24ProceduralSkyTextureData18generateSkyTextureEiiR10QByt'
        'eArrayb',
        width, height, self._addressOf(imageData), isRGBE,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_skyTopColor.SET
  def _setM_skyTopColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor ProceduralSkyTextureData::m_skyTopColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_skyTopColor', value, QColor)
    #  writes the data member QColor ProceduralSkyTextureData::m_skyTopColor
    self.uglySide.call(
        'ritual_set_24ProceduralSkyTextureData13m_skyTopColor',
        self._valueOf(value),
    )

  @m_skyHorizonColor.SET
  def _setM_skyHorizonColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    ProceduralSkyTextureData::m_skyHorizonColor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_skyHorizonColor', value, QColor)
    #  writes the data member QColor
    #      ProceduralSkyTextureData::m_skyHorizonColor
    self.uglySide.call(
        'ritual_set_24ProceduralSkyTextureData17m_skyHorizonColor',
        self._valueOf(value),
    )

  @m_skyCurve.SET
  def _setM_skyCurve(self, value: float) -> None:
    """
    Writes Qt's data member 'float ProceduralSkyTextureData::m_skyCurve'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_skyCurve', value, int, float)
    #  writes the data member float ProceduralSkyTextureData::m_skyCurve
    self.uglySide.call(
        'ritual_set_24ProceduralSkyTextureData10m_skyCurve', value,
    )

  @m_skyEnergy.SET
  def _setM_skyEnergy(self, value: float) -> None:
    """
    Writes Qt's data member 'float ProceduralSkyTextureData::m_skyEnergy'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_skyEnergy', value, int, float)
    #  writes the data member float ProceduralSkyTextureData::m_skyEnergy
    self.uglySide.call(
        'ritual_set_24ProceduralSkyTextureData11m_skyEnergy', value,
    )

  @m_groundBottomColor.SET
  def _setM_groundBottomColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    ProceduralSkyTextureData::m_groundBottomColor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_groundBottomColor', value, QColor)
    #  writes the data member QColor
    #      ProceduralSkyTextureData::m_groundBottomColor
    self.uglySide.call(
        'ritual_set_24ProceduralSkyTextureData19m_groundBottomColor',
        self._valueOf(value),
    )

  @m_groundHorizonColor.SET
  def _setM_groundHorizonColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    ProceduralSkyTextureData::m_groundHorizonColor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_groundHorizonColor', value, QColor)
    #  writes the data member QColor
    #      ProceduralSkyTextureData::m_groundHorizonColor
    self.uglySide.call(
        'ritual_set_24ProceduralSkyTextureData20m_groundHorizonColor',
        self._valueOf(value),
    )

  @m_groundCurve.SET
  def _setM_groundCurve(self, value: float) -> None:
    """
    Writes Qt's data member 'float ProceduralSkyTextureData::m_groundCurve'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_groundCurve', value, int, float)
    #  writes the data member float ProceduralSkyTextureData::m_groundCurve
    self.uglySide.call(
        'ritual_set_24ProceduralSkyTextureData13m_groundCurve', value,
    )

  @m_groundEnergy.SET
  def _setM_groundEnergy(self, value: float) -> None:
    """
    Writes Qt's data member 'float ProceduralSkyTextureData::m_groundEnergy'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_groundEnergy', value, int, float)
    #  writes the data member float ProceduralSkyTextureData::m_groundEnergy
    self.uglySide.call(
        'ritual_set_24ProceduralSkyTextureData14m_groundEnergy', value,
    )

  @m_sunColor.SET
  def _setM_sunColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor ProceduralSkyTextureData::m_sunColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_sunColor', value, QColor)
    #  writes the data member QColor ProceduralSkyTextureData::m_sunColor
    self.uglySide.call(
        'ritual_set_24ProceduralSkyTextureData10m_sunColor',
        self._valueOf(value),
    )

  @m_sunLatitude.SET
  def _setM_sunLatitude(self, value: float) -> None:
    """
    Writes Qt's data member 'float ProceduralSkyTextureData::m_sunLatitude'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_sunLatitude', value, int, float)
    #  writes the data member float ProceduralSkyTextureData::m_sunLatitude
    self.uglySide.call(
        'ritual_set_24ProceduralSkyTextureData13m_sunLatitude', value,
    )

  @m_sunLongitude.SET
  def _setM_sunLongitude(self, value: float) -> None:
    """
    Writes Qt's data member 'float ProceduralSkyTextureData::m_sunLongitude'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_sunLongitude', value, int, float)
    #  writes the data member float ProceduralSkyTextureData::m_sunLongitude
    self.uglySide.call(
        'ritual_set_24ProceduralSkyTextureData14m_sunLongitude', value,
    )

  @m_sunAngleMin.SET
  def _setM_sunAngleMin(self, value: float) -> None:
    """
    Writes Qt's data member 'float ProceduralSkyTextureData::m_sunAngleMin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_sunAngleMin', value, int, float)
    #  writes the data member float ProceduralSkyTextureData::m_sunAngleMin
    self.uglySide.call(
        'ritual_set_24ProceduralSkyTextureData13m_sunAngleMin', value,
    )

  @m_sunAngleMax.SET
  def _setM_sunAngleMax(self, value: float) -> None:
    """
    Writes Qt's data member 'float ProceduralSkyTextureData::m_sunAngleMax'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_sunAngleMax', value, int, float)
    #  writes the data member float ProceduralSkyTextureData::m_sunAngleMax
    self.uglySide.call(
        'ritual_set_24ProceduralSkyTextureData13m_sunAngleMax', value,
    )

  @m_sunCurve.SET
  def _setM_sunCurve(self, value: float) -> None:
    """
    Writes Qt's data member 'float ProceduralSkyTextureData::m_sunCurve'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_sunCurve', value, int, float)
    #  writes the data member float ProceduralSkyTextureData::m_sunCurve
    self.uglySide.call(
        'ritual_set_24ProceduralSkyTextureData10m_sunCurve', value,
    )

  @m_sunEnergy.SET
  def _setM_sunEnergy(self, value: float) -> None:
    """
    Writes Qt's data member 'float ProceduralSkyTextureData::m_sunEnergy'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_sunEnergy', value, int, float)
    #  writes the data member float ProceduralSkyTextureData::m_sunEnergy
    self.uglySide.call(
        'ritual_set_24ProceduralSkyTextureData11m_sunEnergy', value,
    )

  @m_textureQuality.SET
  def _setM_textureQuality(self, value: SkyTextureQuality) -> None:
    """
    Writes Qt's data member 'ProceduralSkyTextureData::SkyTextureQuality
    ProceduralSkyTextureData::m_textureQuality'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, ProceduralSkyTextureData.SkyTextureQuality):
      raise TypeException(
          'm_textureQuality', value, ProceduralSkyTextureData.SkyTextureQuality)
    #  writes the data member SkyTextureQuality
    #      ProceduralSkyTextureData::m_textureQuality
    self.uglySide.call(
        'ritual_set_24ProceduralSkyTextureData16m_textureQuality',
        value.value,
    )

  @overload(QColor)
  def setSkyTopColor(self, skyTopColor: QColor) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::setSkyTopColor(QColor
    skyTopColor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#setSkyTopColor

    Parameters
    ----------

    skyTopColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void ProceduralSkyTextureData::setSkyTopColor(QColor skyTopColor)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData14setSkyTopColorE6QColor',
        self._valueOf(skyTopColor),
    )

  @overload(QColor)
  def setSkyHorizonColor(self, skyHorizonColor: QColor) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::setSkyHorizonColor(QColor
    skyHorizonColor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#setSkyHorizonColor

    Parameters
    ----------

    skyHorizonColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void ProceduralSkyTextureData::setSkyHorizonColor(QColor
    #      skyHorizonColor)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData18setSkyHorizonColorE6QColor',
        self._valueOf(skyHorizonColor),
    )

  @overload(float)
  def setSkyCurve(self, skyCurve: float) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::setSkyCurve(float skyCurve)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#setSkyCurve

    Parameters
    ----------

    skyCurve : float
      Passed on as it is.
    """
    #  void ProceduralSkyTextureData::setSkyCurve(float skyCurve)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData11setSkyCurveEf', skyCurve,
    )

  @overload(float)
  def setSkyEnergy(self, skyEnergy: float) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::setSkyEnergy(float
    skyEnergy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#setSkyEnergy

    Parameters
    ----------

    skyEnergy : float
      Passed on as it is.
    """
    #  void ProceduralSkyTextureData::setSkyEnergy(float skyEnergy)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData12setSkyEnergyEf', skyEnergy,
    )

  @overload(QColor)
  def setGroundBottomColor(self, groundBottomColor: QColor) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::setGroundBottomColor(QColor
    groundBottomColor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#setGroundBottomColor

    Parameters
    ----------

    groundBottomColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void ProceduralSkyTextureData::setGroundBottomColor(QColor
    #      groundBottomColor)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData20setGroundBottomColorE6QColor',
        self._valueOf(groundBottomColor),
    )

  @overload(QColor)
  def setGroundHorizonColor(self, groundHorizonColor: QColor) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::setGroundHorizonColor(QColor
    groundHorizonColor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html

    Parameters
    ----------

    groundHorizonColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void ProceduralSkyTextureData::setGroundHorizonColor(QColor
    #      groundHorizonColor)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData21setGroundHorizonColorE6QColor',
        self._valueOf(groundHorizonColor),
    )

  @overload(float)
  def setGroundCurve(self, groundCurve: float) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::setGroundCurve(float
    groundCurve)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#setGroundCurve

    Parameters
    ----------

    groundCurve : float
      Passed on as it is.
    """
    #  void ProceduralSkyTextureData::setGroundCurve(float groundCurve)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData14setGroundCurveEf', groundCurve,
    )

  @overload(float)
  def setGroundEnergy(self, groundEnergy: float) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::setGroundEnergy(float
    groundEnergy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#setGroundEnergy

    Parameters
    ----------

    groundEnergy : float
      Passed on as it is.
    """
    #  void ProceduralSkyTextureData::setGroundEnergy(float groundEnergy)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData15setGroundEnergyEf',
        groundEnergy,
    )

  @overload(QColor)
  def setSunColor(self, sunColor: QColor) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::setSunColor(QColor sunColor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#setSunColor

    Parameters
    ----------

    sunColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void ProceduralSkyTextureData::setSunColor(QColor sunColor)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData11setSunColorE6QColor',
        self._valueOf(sunColor),
    )

  @overload(float)
  def setSunLatitude(self, sunLatitude: float) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::setSunLatitude(float
    sunLatitude)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#setSunLatitude

    Parameters
    ----------

    sunLatitude : float
      Passed on as it is.
    """
    #  void ProceduralSkyTextureData::setSunLatitude(float sunLatitude)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData14setSunLatitudeEf', sunLatitude,
    )

  @overload(float)
  def setSunLongitude(self, sunLongitude: float) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::setSunLongitude(float
    sunLongitude)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#setSunLongitude

    Parameters
    ----------

    sunLongitude : float
      Passed on as it is.
    """
    #  void ProceduralSkyTextureData::setSunLongitude(float sunLongitude)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData15setSunLongitudeEf',
        sunLongitude,
    )

  @overload(float)
  def setSunAngleMin(self, sunAngleMin: float) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::setSunAngleMin(float
    sunAngleMin)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#setSunAngleMin

    Parameters
    ----------

    sunAngleMin : float
      Passed on as it is.
    """
    #  void ProceduralSkyTextureData::setSunAngleMin(float sunAngleMin)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData14setSunAngleMinEf', sunAngleMin,
    )

  @overload(float)
  def setSunAngleMax(self, sunAngleMax: float) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::setSunAngleMax(float
    sunAngleMax)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#setSunAngleMax

    Parameters
    ----------

    sunAngleMax : float
      Passed on as it is.
    """
    #  void ProceduralSkyTextureData::setSunAngleMax(float sunAngleMax)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData14setSunAngleMaxEf', sunAngleMax,
    )

  @overload(float)
  def setSunCurve(self, sunCurve: float) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::setSunCurve(float sunCurve)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#setSunCurve

    Parameters
    ----------

    sunCurve : float
      Passed on as it is.
    """
    #  void ProceduralSkyTextureData::setSunCurve(float sunCurve)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData11setSunCurveEf', sunCurve,
    )

  @overload(float)
  def setSunEnergy(self, sunEnergy: float) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::setSunEnergy(float
    sunEnergy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#setSunEnergy

    Parameters
    ----------

    sunEnergy : float
      Passed on as it is.
    """
    #  void ProceduralSkyTextureData::setSunEnergy(float sunEnergy)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData12setSunEnergyEf', sunEnergy,
    )

  @overload(SkyTextureQuality)
  def setTextureQuality(self, textureQuality: SkyTextureQuality) -> None:
    """
    Calls Qt's 'void
    ProceduralSkyTextureData::setTextureQuality(SkyTextureQuality
    textureQuality)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#setTextureQuality

    Parameters
    ----------

    textureQuality : SkyTextureQuality
      Passed on as its number.
    """
    #  void ProceduralSkyTextureData::setTextureQuality(SkyTextureQuality
    #      textureQuality)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData17setTextureQualityENS_17SkyTex'
        'tureQualityE',
        textureQuality.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'ProceduralSkyTextureData::ProceduralSkyTextureData()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html
    """
    #  ProceduralSkyTextureData::ProceduralSkyTextureData()
    self._noteCreation(ProceduralSkyTextureData, lambda: Rituals.callFrom(
        'QtQuick3DHelpers', 'ritual_ZN24ProceduralSkyTextureDataC1Ev',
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

  def generateRGBA16FTexture(self) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::generateRGBA16FTexture()'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html
    """
    #  void ProceduralSkyTextureData::generateRGBA16FTexture()
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData22generateRGBA16FTextureEv',
    )

  @overload(QColor)
  def skyTopColorChanged(self, skyTopColor: QColor) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::skyTopColorChanged(QColor
    skyTopColor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#skyTopColorChanged

    Parameters
    ----------

    skyTopColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void ProceduralSkyTextureData::skyTopColorChanged(QColor skyTopColor)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData18skyTopColorChangedE6QColor',
        self._valueOf(skyTopColor),
    )

  @overload(QColor)
  def skyHorizonColorChanged(self, skyHorizonColor: QColor) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::skyHorizonColorChanged(QColor
    skyHorizonColor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html

    Parameters
    ----------

    skyHorizonColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void ProceduralSkyTextureData::skyHorizonColorChanged(QColor
    #      skyHorizonColor)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData22skyHorizonColorChangedE6QColo'
        'r',
        self._valueOf(skyHorizonColor),
    )

  @overload(float)
  def skyCurveChanged(self, skyCurve: float) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::skyCurveChanged(float
    skyCurve)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#skyCurveChanged

    Parameters
    ----------

    skyCurve : float
      Passed on as it is.
    """
    #  void ProceduralSkyTextureData::skyCurveChanged(float skyCurve)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData15skyCurveChangedEf', skyCurve,
    )

  @overload(float)
  def skyEnergyChanged(self, skyEnergy: float) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::skyEnergyChanged(float
    skyEnergy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#skyEnergyChanged

    Parameters
    ----------

    skyEnergy : float
      Passed on as it is.
    """
    #  void ProceduralSkyTextureData::skyEnergyChanged(float skyEnergy)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData16skyEnergyChangedEf', skyEnergy,
    )

  @overload(QColor)
  def groundBottomColorChanged(self, groundBottomColor: QColor) -> None:
    """
    Calls Qt's 'void
    ProceduralSkyTextureData::groundBottomColorChanged(QColor
    groundBottomColor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html

    Parameters
    ----------

    groundBottomColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void ProceduralSkyTextureData::groundBottomColorChanged(QColor
    #      groundBottomColor)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData24groundBottomColorChangedE6QCo'
        'lor',
        self._valueOf(groundBottomColor),
    )

  @overload(QColor)
  def groundHorizonColorChanged(self, groundHorizonColor: QColor) -> None:
    """
    Calls Qt's 'void
    ProceduralSkyTextureData::groundHorizonColorChanged(QColor
    groundHorizonColor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html

    Parameters
    ----------

    groundHorizonColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void ProceduralSkyTextureData::groundHorizonColorChanged(QColor
    #      groundHorizonColor)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData25groundHorizonColorChangedE6QC'
        'olor',
        self._valueOf(groundHorizonColor),
    )

  @overload(float)
  def groundCurveChanged(self, groundCurve: float) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::groundCurveChanged(float
    groundCurve)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#groundCurveChanged

    Parameters
    ----------

    groundCurve : float
      Passed on as it is.
    """
    #  void ProceduralSkyTextureData::groundCurveChanged(float groundCurve)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData18groundCurveChangedEf',
        groundCurve,
    )

  @overload(float)
  def groundEnergyChanged(self, groundEnergy: float) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::groundEnergyChanged(float
    groundEnergy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#groundEnergyChanged

    Parameters
    ----------

    groundEnergy : float
      Passed on as it is.
    """
    #  void ProceduralSkyTextureData::groundEnergyChanged(float groundEnergy)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData19groundEnergyChangedEf',
        groundEnergy,
    )

  @overload(QColor)
  def sunColorChanged(self, sunColor: QColor) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::sunColorChanged(QColor
    sunColor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#sunColorChanged

    Parameters
    ----------

    sunColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void ProceduralSkyTextureData::sunColorChanged(QColor sunColor)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData15sunColorChangedE6QColor',
        self._valueOf(sunColor),
    )

  @overload(float)
  def sunLatitudeChanged(self, sunLatitude: float) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::sunLatitudeChanged(float
    sunLatitude)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#sunLatitudeChanged

    Parameters
    ----------

    sunLatitude : float
      Passed on as it is.
    """
    #  void ProceduralSkyTextureData::sunLatitudeChanged(float sunLatitude)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData18sunLatitudeChangedEf',
        sunLatitude,
    )

  @overload(float)
  def sunLongitudeChanged(self, sunLongitude: float) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::sunLongitudeChanged(float
    sunLongitude)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#sunLongitudeChanged

    Parameters
    ----------

    sunLongitude : float
      Passed on as it is.
    """
    #  void ProceduralSkyTextureData::sunLongitudeChanged(float sunLongitude)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData19sunLongitudeChangedEf',
        sunLongitude,
    )

  @overload(float)
  def sunAngleMinChanged(self, sunAngleMin: float) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::sunAngleMinChanged(float
    sunAngleMin)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#sunAngleMinChanged

    Parameters
    ----------

    sunAngleMin : float
      Passed on as it is.
    """
    #  void ProceduralSkyTextureData::sunAngleMinChanged(float sunAngleMin)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData18sunAngleMinChangedEf',
        sunAngleMin,
    )

  @overload(float)
  def sunAngleMaxChanged(self, sunAngleMax: float) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::sunAngleMaxChanged(float
    sunAngleMax)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#sunAngleMaxChanged

    Parameters
    ----------

    sunAngleMax : float
      Passed on as it is.
    """
    #  void ProceduralSkyTextureData::sunAngleMaxChanged(float sunAngleMax)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData18sunAngleMaxChangedEf',
        sunAngleMax,
    )

  @overload(float)
  def sunCurveChanged(self, sunCurve: float) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::sunCurveChanged(float
    sunCurve)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#sunCurveChanged

    Parameters
    ----------

    sunCurve : float
      Passed on as it is.
    """
    #  void ProceduralSkyTextureData::sunCurveChanged(float sunCurve)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData15sunCurveChangedEf', sunCurve,
    )

  @overload(float)
  def sunEnergyChanged(self, sunEnergy: float) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::sunEnergyChanged(float
    sunEnergy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html#sunEnergyChanged

    Parameters
    ----------

    sunEnergy : float
      Passed on as it is.
    """
    #  void ProceduralSkyTextureData::sunEnergyChanged(float sunEnergy)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData16sunEnergyChangedEf', sunEnergy,
    )

  @overload(SkyTextureQuality)
  def textureQualityChanged(self, textureQuality: SkyTextureQuality) -> None:
    """
    Calls Qt's 'void
    ProceduralSkyTextureData::textureQualityChanged(SkyTextureQuality
    textureQuality)'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html

    Parameters
    ----------

    textureQuality : SkyTextureQuality
      Passed on as its number.
    """
    #  void ProceduralSkyTextureData::textureQualityChanged(SkyTextureQuality
    #      textureQuality)
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData21textureQualityChangedENS_17Sk'
        'yTextureQualityE',
        textureQuality.value,
    )

  def scheduleTextureUpdate(self) -> None:
    """
    Calls Qt's 'void ProceduralSkyTextureData::scheduleTextureUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/proceduralskytexturedata.html
    """
    #  void ProceduralSkyTextureData::scheduleTextureUpdate()
    self.uglySide.call(
        'ritual_ZN24ProceduralSkyTextureData21scheduleTextureUpdateEv',
    )
