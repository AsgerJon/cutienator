"""
QSpanData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qdrawhelper_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QSpanData to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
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
  from typing import Never, Optional

  from . import QRasterBuffer, QRasterPaintEngine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRasterBuffer = WAIT['QRasterBuffer']
  QRasterPaintEngine = WAIT['QRasterPaintEngine']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSpanData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSpanData: a plain Python object standing in front of
  one C++ QSpanData.

  C++ hands a QSpanData around as a copy, so every C++ QSpanData behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSpanData that has a ritual and that Python can call
  so far, 1 name in all: 'init'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QSpanData that Python can read are
  attributes, 22 in all: 'rasterBuffer', 'blend', 'unclipped_blend',
  'bitmapBlit', 'alphamapBlit', 'alphaRGBBlit', 'fillRect', 'm11', 'm12',
  'm13', 'm21', 'm22', 'm23', 'm33', 'dx', 'dy', 'clip', 'txop',
  'fast_matrix', 'bilinear', 'tempImage', 'solidColor'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSpanData::~QSpanData()': the destructor: Python removes its C++
    QSpanData by it, and has no other use for it.
  - Qt's 'writes the data member ProcessSpans QSpanData::blend': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member ProcessSpans QSpanData::unclipped_blend': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member BitmapBlitFunc QSpanData::bitmapBlit': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member AlphamapBlitFunc QSpanData::alphamapBlit': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member AlphaRGBBlitFunc QSpanData::alphaRGBBlit': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member RectFillFunc QSpanData::fillRect': a data
    member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 8 functions Qt declares: 3 leans on 'qBlendTexture(int,
  QT_FT_Span_ const*, void*)', which Qt's source does not mark for use from
  outside Qt and has no code for that could be taken; 1 Qt's library has no
  name for it, and its code in Qt's source does not compile apart from its
  file.

  What to expect
  --------------

  - The C++ QSpanData is created at the first use, not by 'QSpanData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSpanData back gives a copy the ritual made for
    Python, in a new cute QSpanData.
  - Each name of Qt's QSpanData that has no cute function yet,
    'adjustSpanMethods', 'initTexture', 'setup', 'setupMatrix', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QSpanData, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Type(CuteNum):
    """The enum 'QSpanData::Type' of Qt, with the 6 names Qt gives in it."""

    NULL = Kee[int](0)
    Solid = Kee[int](1)
    LinearGradient = Kee[int](2)
    RadialGradient = Kee[int](3)
    ConicalGradient = Kee[int](4)
    Texture = Kee[int](5)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSpanData'

  #  Qt's '~QSpanData()'. Naming it makes this a value class: Python owns
  #  every C++ QSpanData behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QSpanDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSpanData, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  rasterBuffer = Field()
  blend = Field()
  unclipped_blend = Field()
  bitmapBlit = Field()
  alphamapBlit = Field()
  alphaRGBBlit = Field()
  fillRect = Field()
  m11 = Field()
  m12 = Field()
  m13 = Field()
  m21 = Field()
  m22 = Field()
  m23 = Field()
  m33 = Field()
  dx = Field()
  dy = Field()
  clip = Field()
  txop = Field()
  fast_matrix = Field()
  bilinear = Field()
  tempImage = Field()
  solidColor = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rasterBuffer.GET
  def _getRasterBuffer(self) -> Optional[QRasterBuffer]:
    """
    Reads Qt's data member 'QRasterBuffer * QSpanData::rasterBuffer'.
    """
    #  reads the data member QRasterBuffer * QSpanData::rasterBuffer
    address = self.uglySide.call('ritual_get_9QSpanData12rasterBuffer')
    from . import QRasterBuffer
    return QRasterBuffer._cuteAt(address)

  @blend.GET
  def _getBlend(self) -> Optional[int]:
    """
    Reads Qt's data member 'ProcessSpans QSpanData::blend'.
    """
    #  reads the data member ProcessSpans QSpanData::blend
    return self.uglySide.call('ritual_get_9QSpanData5blend')

  @unclipped_blend.GET
  def _getUnclipped_blend(self) -> Optional[int]:
    """
    Reads Qt's data member 'ProcessSpans QSpanData::unclipped_blend'.
    """
    #  reads the data member ProcessSpans QSpanData::unclipped_blend
    return self.uglySide.call('ritual_get_9QSpanData15unclipped_blend')

  @bitmapBlit.GET
  def _getBitmapBlit(self) -> Optional[int]:
    """
    Reads Qt's data member 'BitmapBlitFunc QSpanData::bitmapBlit'.
    """
    #  reads the data member BitmapBlitFunc QSpanData::bitmapBlit
    return self.uglySide.call('ritual_get_9QSpanData10bitmapBlit')

  @alphamapBlit.GET
  def _getAlphamapBlit(self) -> Optional[int]:
    """
    Reads Qt's data member 'AlphamapBlitFunc QSpanData::alphamapBlit'.
    """
    #  reads the data member AlphamapBlitFunc QSpanData::alphamapBlit
    return self.uglySide.call('ritual_get_9QSpanData12alphamapBlit')

  @alphaRGBBlit.GET
  def _getAlphaRGBBlit(self) -> Optional[int]:
    """
    Reads Qt's data member 'AlphaRGBBlitFunc QSpanData::alphaRGBBlit'.
    """
    #  reads the data member AlphaRGBBlitFunc QSpanData::alphaRGBBlit
    return self.uglySide.call('ritual_get_9QSpanData12alphaRGBBlit')

  @fillRect.GET
  def _getFillRect(self) -> Optional[int]:
    """
    Reads Qt's data member 'RectFillFunc QSpanData::fillRect'.
    """
    #  reads the data member RectFillFunc QSpanData::fillRect
    return self.uglySide.call('ritual_get_9QSpanData8fillRect')

  @m11.GET
  def _getM11(self) -> float:
    """
    Reads Qt's data member 'qreal QSpanData::m11'.
    """
    #  reads the data member qreal QSpanData::m11
    return self.uglySide.call('ritual_get_9QSpanData3m11')

  @m12.GET
  def _getM12(self) -> float:
    """
    Reads Qt's data member 'qreal QSpanData::m12'.
    """
    #  reads the data member qreal QSpanData::m12
    return self.uglySide.call('ritual_get_9QSpanData3m12')

  @m13.GET
  def _getM13(self) -> float:
    """
    Reads Qt's data member 'qreal QSpanData::m13'.
    """
    #  reads the data member qreal QSpanData::m13
    return self.uglySide.call('ritual_get_9QSpanData3m13')

  @m21.GET
  def _getM21(self) -> float:
    """
    Reads Qt's data member 'qreal QSpanData::m21'.
    """
    #  reads the data member qreal QSpanData::m21
    return self.uglySide.call('ritual_get_9QSpanData3m21')

  @m22.GET
  def _getM22(self) -> float:
    """
    Reads Qt's data member 'qreal QSpanData::m22'.
    """
    #  reads the data member qreal QSpanData::m22
    return self.uglySide.call('ritual_get_9QSpanData3m22')

  @m23.GET
  def _getM23(self) -> float:
    """
    Reads Qt's data member 'qreal QSpanData::m23'.
    """
    #  reads the data member qreal QSpanData::m23
    return self.uglySide.call('ritual_get_9QSpanData3m23')

  @m33.GET
  def _getM33(self) -> float:
    """
    Reads Qt's data member 'qreal QSpanData::m33'.
    """
    #  reads the data member qreal QSpanData::m33
    return self.uglySide.call('ritual_get_9QSpanData3m33')

  @dx.GET
  def _getDx(self) -> float:
    """
    Reads Qt's data member 'qreal QSpanData::dx'.
    """
    #  reads the data member qreal QSpanData::dx
    return self.uglySide.call('ritual_get_9QSpanData2dx')

  @dy.GET
  def _getDy(self) -> float:
    """
    Reads Qt's data member 'qreal QSpanData::dy'.
    """
    #  reads the data member qreal QSpanData::dy
    return self.uglySide.call('ritual_get_9QSpanData2dy')

  @clip.GET
  def _getClip(self) -> Optional[QClipData]:
    """
    Reads Qt's data member 'const QClipData * QSpanData::clip'.
    """
    #  reads the data member const QClipData * QSpanData::clip
    address = self.uglySide.call('ritual_get_9QSpanData4clip')
    from . import QClipData
    return QClipData._cuteAt(address)

  @txop.GET
  def _getTxop(self) -> int:
    """
    Reads Qt's data member 'int QSpanData::txop'.
    """
    #  reads the data member int QSpanData::txop
    return self.uglySide.call('ritual_get_9QSpanData4txop')

  @fast_matrix.GET
  def _getFast_matrix(self) -> int:
    """
    Reads Qt's data member 'uint QSpanData::fast_matrix'.
    """
    #  reads the data member uint QSpanData::fast_matrix
    return self.uglySide.call('ritual_get_9QSpanData11fast_matrix')

  @bilinear.GET
  def _getBilinear(self) -> bool:
    """
    Reads Qt's data member 'bool QSpanData::bilinear'.
    """
    #  reads the data member bool QSpanData::bilinear
    return self.uglySide.call('ritual_get_9QSpanData8bilinear')

  @tempImage.GET
  def _getTempImage(self) -> Optional[QImage]:
    """
    Reads Qt's data member 'QImage * QSpanData::tempImage'.
    """
    #  reads the data member QImage * QSpanData::tempImage
    address = self.uglySide.call('ritual_get_9QSpanData9tempImage')
    from . import QImage
    return QImage._cuteAt(address)

  @solidColor.GET
  def _getSolidColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QSpanData::solidColor' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSpanData. It keeps this object alive while it is held.
    """
    #  reads the data member QColor QSpanData::solidColor
    address = self.uglySide.call('ritual_get_9QSpanData10solidColor')
    from . import QColor
    return QColor._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rasterBuffer.SET
  def _setRasterBuffer(self, value: QRasterBuffer) -> None:
    """
    Writes Qt's data member 'QRasterBuffer * QSpanData::rasterBuffer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QRasterBuffer
    if not isinstance(value, (QRasterBuffer, NoneType)):
      raise TypeException('rasterBuffer', value, QRasterBuffer, NoneType)
    #  writes the data member QRasterBuffer * QSpanData::rasterBuffer
    self.uglySide.call(
        'ritual_set_9QSpanData12rasterBuffer', self._addressOf(value),
    )

  @m11.SET
  def _setM11(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSpanData::m11'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m11', value, int, float)
    #  writes the data member qreal QSpanData::m11
    self.uglySide.call('ritual_set_9QSpanData3m11', value)

  @m12.SET
  def _setM12(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSpanData::m12'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m12', value, int, float)
    #  writes the data member qreal QSpanData::m12
    self.uglySide.call('ritual_set_9QSpanData3m12', value)

  @m13.SET
  def _setM13(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSpanData::m13'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m13', value, int, float)
    #  writes the data member qreal QSpanData::m13
    self.uglySide.call('ritual_set_9QSpanData3m13', value)

  @m21.SET
  def _setM21(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSpanData::m21'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m21', value, int, float)
    #  writes the data member qreal QSpanData::m21
    self.uglySide.call('ritual_set_9QSpanData3m21', value)

  @m22.SET
  def _setM22(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSpanData::m22'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m22', value, int, float)
    #  writes the data member qreal QSpanData::m22
    self.uglySide.call('ritual_set_9QSpanData3m22', value)

  @m23.SET
  def _setM23(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSpanData::m23'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m23', value, int, float)
    #  writes the data member qreal QSpanData::m23
    self.uglySide.call('ritual_set_9QSpanData3m23', value)

  @m33.SET
  def _setM33(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSpanData::m33'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m33', value, int, float)
    #  writes the data member qreal QSpanData::m33
    self.uglySide.call('ritual_set_9QSpanData3m33', value)

  @dx.SET
  def _setDx(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSpanData::dx'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('dx', value, int, float)
    #  writes the data member qreal QSpanData::dx
    self.uglySide.call('ritual_set_9QSpanData2dx', value)

  @dy.SET
  def _setDy(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSpanData::dy'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('dy', value, int, float)
    #  writes the data member qreal QSpanData::dy
    self.uglySide.call('ritual_set_9QSpanData2dy', value)

  @clip.SET
  def _setClip(self, value: QClipData) -> None:
    """
    Writes Qt's data member 'const QClipData * QSpanData::clip'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QClipData
    if not isinstance(value, (QClipData, NoneType)):
      raise TypeException('clip', value, QClipData, NoneType)
    #  writes the data member const QClipData * QSpanData::clip
    self.uglySide.call('ritual_set_9QSpanData4clip', self._addressOf(value))

  @txop.SET
  def _setTxop(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSpanData::txop'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('txop', value, int)
    #  writes the data member int QSpanData::txop
    self.uglySide.call('ritual_set_9QSpanData4txop', value)

  @fast_matrix.SET
  def _setFast_matrix(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSpanData::fast_matrix'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('fast_matrix', value, int)
    #  writes the data member uint QSpanData::fast_matrix
    self.uglySide.call('ritual_set_9QSpanData11fast_matrix', value)

  @bilinear.SET
  def _setBilinear(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSpanData::bilinear'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('bilinear', value, bool)
    #  writes the data member bool QSpanData::bilinear
    self.uglySide.call('ritual_set_9QSpanData8bilinear', value)

  @tempImage.SET
  def _setTempImage(self, value: QImage) -> None:
    """
    Writes Qt's data member 'QImage * QSpanData::tempImage'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QImage
    if not isinstance(value, (QImage, NoneType)):
      raise TypeException('tempImage', value, QImage, NoneType)
    #  writes the data member QImage * QSpanData::tempImage
    self.uglySide.call(
        'ritual_set_9QSpanData9tempImage', self._addressOf(value),
    )

  @solidColor.SET
  def _setSolidColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QSpanData::solidColor'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QColor
    if not isinstance(value, QColor):
      raise TypeException('solidColor', value, QColor)
    #  writes the data member QColor QSpanData::solidColor
    self.uglySide.call(
        'ritual_set_9QSpanData10solidColor', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSpanData:
    """
    Gives a new QSpanData made by Qt's copy constructor: a C++ QSpanData of
    its own, which Python owns, holding what this one holds.
    """
    return QSpanData(self)

  def __deepcopy__(self, memo: dict) -> QSpanData:
    """As '__copy__': C++ copies a QSpanData whole."""
    return QSpanData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSpanData::QSpanData()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qspandata.html#QSpanData
    """
    #  QSpanData::QSpanData()
    self._noteCreation(QSpanData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN9QSpanDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSpanData) -> None:
    """
    Notes what was given, for Qt's 'QSpanData::QSpanData(const QSpanData
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qspandata.html#QSpanData

    Parameters
    ----------

    other : QSpanData
      Passed on as a value: Qt reads the C++ QSpanData, which stays Python's
      own.
    """
    #  QSpanData::QSpanData(const QSpanData &other)
    self._noteCreation(QSpanData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN9QSpanDataC1ERKS_', self._valueOf(other),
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

  @overload(QRasterBuffer, QRasterPaintEngine)
  @overload(QRasterBuffer, NoneType)
  @overload(NoneType, QRasterPaintEngine)
  @overload(NoneType, NoneType)
  def init(
      self,
      rb: Optional[QRasterBuffer],
      pe: Optional[QRasterPaintEngine],
  ) -> None:
    """
    Calls Qt's 'void QSpanData::init(QRasterBuffer *rb, const
    QRasterPaintEngine *pe)'.

    Qt's own words: https://doc.qt.io/qt-6/qspandata.html#init

    Parameters
    ----------

    rb : Optional[QRasterBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pe : Optional[QRasterPaintEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSpanData::init(QRasterBuffer *rb, const QRasterPaintEngine *pe)
    self.uglySide.call(
        'ritual_ZN9QSpanData4initEP13QRasterBufferPK18QRasterPaintEngine',
        self._addressOf(rb), self._addressOf(pe),
    )

  @staticmethod
  def adjustSpanMethods(*__, **_) -> Never:
    """
    Qt's 'void QSpanData::adjustSpanMethods()': leans on 'qBlendTexture(int,
    QT_FT_Span_ const*, void*)', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSpanData.adjustSpanMethods' has no cute function yet. Qt's 'void "
        "QSpanData::adjustSpanMethods()': leans on 'qBlendTexture(int, "
        "QT_FT_Span_ const*, void*)', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def initTexture(*__, **_) -> Never:
    """
    Qt's 'void QSpanData::initTexture(const QImage *image, int alpha,
    QTextureData::Type a2, const QRect &sourceRect)': leans on
    'qBlendTexture(int, QT_FT_Span_ const*, void*)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSpanData.initTexture' has no cute function yet. Qt's 'void "
        "QSpanData::initTexture(const QImage *image, int alpha, "
        "QTextureData::Type a2, const QRect &sourceRect)': leans on "
        "'qBlendTexture(int, QT_FT_Span_ const*, void*)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def setup(*__, **_) -> Never:
    """
    Qt's 'void QSpanData::setup(const QBrush &brush, int alpha,
    QPainter::CompositionMode compositionMode, bool isCosmetic)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'qt_gradient_cache'.
    """
    raise NotImplementedError(
        "'QSpanData.setup' has no cute function yet. Qt's 'void "
        "QSpanData::setup(const QBrush &brush, int alpha, "
        "QPainter::CompositionMode compositionMode, bool isCosmetic)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'qt_gradient_cache'.")

  @staticmethod
  def setupMatrix(*__, **_) -> Never:
    """
    Qt's 'void QSpanData::setupMatrix(const QTransform &matrix, int
    bilinear)': leans on 'qBlendTexture(int, QT_FT_Span_ const*, void*)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QSpanData.setupMatrix' has no cute function yet. Qt's 'void "
        "QSpanData::setupMatrix(const QTransform &matrix, int bilinear)': "
        "leans on 'qBlendTexture(int, QT_FT_Span_ const*, void*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")
