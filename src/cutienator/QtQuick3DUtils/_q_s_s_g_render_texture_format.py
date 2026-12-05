"""
QSSGRenderTextureFormat binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgrenderbasetypes_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderTextureFormat to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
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


class QSSGRenderTextureFormat(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderTextureFormat: a plain Python object
  standing in front of one C++ QSSGRenderTextureFormat.

  C++ hands a QSSGRenderTextureFormat around as a copy, so every C++
  QSSGRenderTextureFormat behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGRenderTextureFormat that has a ritual and that
  Python can call so far, 10 names in all: 'isCompressedTextureFormat',
  'isUncompressedTextureFormat', 'isDepthTextureFormat', 'toString',
  'getSizeofFormat', 'getNumberOfComponent', 'decodeToFloat',
  'encodeToPixel', '__eq__', '__ne__'. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QSSGRenderTextureFormat that
  Python can read are attributes, 1 in all: 'format'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderTextureFormat::~QSSGRenderTextureFormat()': the
    destructor: Python removes its C++ QSSGRenderTextureFormat by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QSSGRenderTextureFormat is created at the first use, not by
    'QSSGRenderTextureFormat(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRenderTextureFormat back gives a copy the ritual
    made for Python, in a new cute QSSGRenderTextureFormat.
  """

  #  The enums Qt writes inside QSSGRenderTextureFormat, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class Format(CuteNum):
    """
    The enum 'QSSGRenderTextureFormat::Format' of Qt, with the 93 names Qt
    gives in it.
    """

    Unknown = Kee[int](0)
    R8 = Kee[int](1)
    R16 = Kee[int](2)
    R16F = Kee[int](3)
    R32I = Kee[int](4)
    R32UI = Kee[int](5)
    R32F = Kee[int](6)
    RG8 = Kee[int](7)
    RGBA8 = Kee[int](8)
    RGB8 = Kee[int](9)
    SRGB8 = Kee[int](10)
    SRGB8A8 = Kee[int](11)
    RGB565 = Kee[int](12)
    RGBA5551 = Kee[int](13)
    Alpha8 = Kee[int](14)
    Luminance8 = Kee[int](15)
    Luminance16 = Kee[int](16)
    LuminanceAlpha8 = Kee[int](17)
    RGBA16F = Kee[int](18)
    RG16F = Kee[int](19)
    RG32F = Kee[int](20)
    RGB32F = Kee[int](21)
    RGBA32F = Kee[int](22)
    R11G11B10 = Kee[int](23)
    RGB9E5 = Kee[int](24)
    RGB10_A2 = Kee[int](25)
    RGB16F = Kee[int](26)
    RGBA32UI = Kee[int](27)
    RGB32UI = Kee[int](28)
    RGBA16UI = Kee[int](29)
    RGB16UI = Kee[int](30)
    RGBA8UI = Kee[int](31)
    RGB8UI = Kee[int](32)
    RGBA32I = Kee[int](33)
    RGB32I = Kee[int](34)
    RGBA16I = Kee[int](35)
    RGB16I = Kee[int](36)
    RGBA8I = Kee[int](37)
    RGB8I = Kee[int](38)
    RGBE8 = Kee[int](39)
    Depth16 = Kee[int](65)
    Depth24 = Kee[int](66)
    Depth32 = Kee[int](67)
    Depth24Stencil8 = Kee[int](68)
    RGBA_DXT1 = Kee[int](129)
    RGB_DXT1 = Kee[int](130)
    RGBA_DXT3 = Kee[int](131)
    RGBA_DXT5 = Kee[int](132)
    R11_EAC_UNorm = Kee[int](133)
    R11_EAC_SNorm = Kee[int](134)
    RG11_EAC_UNorm = Kee[int](135)
    RG11_EAC_SNorm = Kee[int](136)
    RGB8_ETC2 = Kee[int](137)
    SRGB8_ETC2 = Kee[int](138)
    RGB8_PunchThrough_Alpha1_ETC2 = Kee[int](139)
    SRGB8_PunchThrough_Alpha1_ETC2 = Kee[int](140)
    RGBA8_ETC2_EAC = Kee[int](141)
    SRGB8_Alpha8_ETC2_EAC = Kee[int](142)
    RGBA_ASTC_4x4 = Kee[int](143)
    RGBA_ASTC_5x4 = Kee[int](144)
    RGBA_ASTC_5x5 = Kee[int](145)
    RGBA_ASTC_6x5 = Kee[int](146)
    RGBA_ASTC_6x6 = Kee[int](147)
    RGBA_ASTC_8x5 = Kee[int](148)
    RGBA_ASTC_8x6 = Kee[int](149)
    RGBA_ASTC_8x8 = Kee[int](150)
    RGBA_ASTC_10x5 = Kee[int](151)
    RGBA_ASTC_10x6 = Kee[int](152)
    RGBA_ASTC_10x8 = Kee[int](153)
    RGBA_ASTC_10x10 = Kee[int](154)
    RGBA_ASTC_12x10 = Kee[int](155)
    RGBA_ASTC_12x12 = Kee[int](156)
    SRGB8_Alpha8_ASTC_4x4 = Kee[int](157)
    SRGB8_Alpha8_ASTC_5x4 = Kee[int](158)
    SRGB8_Alpha8_ASTC_5x5 = Kee[int](159)
    SRGB8_Alpha8_ASTC_6x5 = Kee[int](160)
    SRGB8_Alpha8_ASTC_6x6 = Kee[int](161)
    SRGB8_Alpha8_ASTC_8x5 = Kee[int](162)
    SRGB8_Alpha8_ASTC_8x6 = Kee[int](163)
    SRGB8_Alpha8_ASTC_8x8 = Kee[int](164)
    SRGB8_Alpha8_ASTC_10x5 = Kee[int](165)
    SRGB8_Alpha8_ASTC_10x6 = Kee[int](166)
    SRGB8_Alpha8_ASTC_10x8 = Kee[int](167)
    SRGB8_Alpha8_ASTC_10x10 = Kee[int](168)
    SRGB8_Alpha8_ASTC_12x10 = Kee[int](169)
    SRGB8_Alpha8_ASTC_12x12 = Kee[int](170)
    BC1 = Kee[int](171)
    BC2 = Kee[int](172)
    BC3 = Kee[int](173)
    BC4 = Kee[int](174)
    BC5 = Kee[int](175)
    BC6H = Kee[int](176)
    BC7 = Kee[int](177)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderTextureFormat'

  #  What C++ makes a QSSGRenderTextureFormat of, unasked, where a
  #  QSSGRenderTextureFormat is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QSSGRenderTextureFormat is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QSSGRenderTextureFormat.Format',)

  #  Qt's '~QSSGRenderTextureFormat()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGRenderTextureFormat behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QSSGRenderTextureFormatD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderTextureFormat, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  format = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @format.GET
  def _getFormat(self) -> Format:
    """
    Reads Qt's data member 'QSSGRenderTextureFormat::Format
    QSSGRenderTextureFormat::format'.
    """
    #  reads the data member Format QSSGRenderTextureFormat::format
    return QSSGRenderTextureFormat.Format(self.uglySide.call(
        'ritual_get_23QSSGRenderTextureFormat6format',
    ))

  def isCompressedTextureFormat(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderTextureFormat::isCompressedTextureFormat()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendertextureformat.html
    """
    #  bool QSSGRenderTextureFormat::isCompressedTextureFormat() const
    return self.uglySide.call(
        'ritual_ZNK23QSSGRenderTextureFormat25isCompressedTextureFormatEv',
    )

  def isUncompressedTextureFormat(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderTextureFormat::isUncompressedTextureFormat()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendertextureformat.html
    """
    #  bool QSSGRenderTextureFormat::isUncompressedTextureFormat() const
    return self.uglySide.call(
        'ritual_ZNK23QSSGRenderTextureFormat27isUncompressedTextureFormatEv',
    )

  def isDepthTextureFormat(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderTextureFormat::isDepthTextureFormat() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendertextureformat.html#isDepthTextureFormat
    """
    #  bool QSSGRenderTextureFormat::isDepthTextureFormat() const
    return self.uglySide.call(
        'ritual_ZNK23QSSGRenderTextureFormat20isDepthTextureFormatEv',
    )

  def toString(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QSSGRenderTextureFormat::toString() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendertextureformat.html#toString

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QSSGRenderTextureFormat::toString() const
    chars = self.uglySide.call(
        'ritual_ZNK23QSSGRenderTextureFormat8toStringEv',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  def getSizeofFormat(self) -> int:
    """
    Calls Qt's 'qint32 QSSGRenderTextureFormat::getSizeofFormat() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendertextureformat.html#getSizeofFormat
    """
    #  qint32 QSSGRenderTextureFormat::getSizeofFormat() const
    return self.uglySide.call(
        'ritual_ZNK23QSSGRenderTextureFormat15getSizeofFormatEv',
    )

  def getNumberOfComponent(self) -> int:
    """
    Calls Qt's 'qint32 QSSGRenderTextureFormat::getNumberOfComponent()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendertextureformat.html#getNumberOfComponent
    """
    #  qint32 QSSGRenderTextureFormat::getNumberOfComponent() const
    return self.uglySide.call(
        'ritual_ZNK23QSSGRenderTextureFormat20getNumberOfComponentEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @format.SET
  def _setFormat(self, value: Format) -> None:
    """
    Writes Qt's data member 'QSSGRenderTextureFormat::Format
    QSSGRenderTextureFormat::format'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderTextureFormat.Format):
      raise TypeException('format', value, QSSGRenderTextureFormat.Format)
    #  writes the data member Format QSSGRenderTextureFormat::format
    self.uglySide.call(
        'ritual_set_23QSSGRenderTextureFormat6format', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRenderTextureFormat:
    """
    Gives a new QSSGRenderTextureFormat made by Qt's copy constructor: a C++
    QSSGRenderTextureFormat of its own, which Python owns, holding what this
    one holds.
    """
    return QSSGRenderTextureFormat(self)

  def __deepcopy__(self, memo: dict) -> QSSGRenderTextureFormat:
    """As '__copy__': C++ copies a QSSGRenderTextureFormat whole."""
    return QSSGRenderTextureFormat(self)

  @overload(THIS)
  def __eq__(self, other: QSSGRenderTextureFormat) -> bool:
    """
    Calls Qt's 'bool QSSGRenderTextureFormat::operator==(const
    QSSGRenderTextureFormat &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendertextureformat.html#operator==

    Parameters
    ----------

    other : QSSGRenderTextureFormat
      Passed on as a value: Qt reads the C++ QSSGRenderTextureFormat, which
      stays Python's own.
    """
    #  bool QSSGRenderTextureFormat::operator==(const QSSGRenderTextureFormat
    #      &other) const
    return self.uglySide.call(
        'ritual_ZNK23QSSGRenderTextureFormateqERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, other: QSSGRenderTextureFormat) -> bool:
    """
    Calls Qt's 'bool QSSGRenderTextureFormat::operator!=(const
    QSSGRenderTextureFormat &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendertextureformat.html#operator!=

    Parameters
    ----------

    other : QSSGRenderTextureFormat
      Passed on as a value: Qt reads the C++ QSSGRenderTextureFormat, which
      stays Python's own.
    """
    #  bool QSSGRenderTextureFormat::operator!=(const QSSGRenderTextureFormat
    #      &other) const
    return self.uglySide.call(
        'ritual_ZNK23QSSGRenderTextureFormatneERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Format)
  def __init__(self, f: Format) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderTextureFormat::QSSGRenderTextureFormat(Format f)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendertextureformat.html

    Parameters
    ----------

    f : Format
      Passed on as its number.
    """
    #  QSSGRenderTextureFormat::QSSGRenderTextureFormat(Format f)
    self._noteCreation(QSSGRenderTextureFormat, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN23QSSGRenderTextureFormatC1ENS_6FormatE',
        f.value,
    ))

  @overload(THIS)
  def __init__(self, other: QSSGRenderTextureFormat) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderTextureFormat::QSSGRenderTextureFormat(const
    QSSGRenderTextureFormat &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendertextureformat.html

    Parameters
    ----------

    other : QSSGRenderTextureFormat
      Passed on as a value: Qt reads the C++ QSSGRenderTextureFormat, which
      stays Python's own.
    """
    #  QSSGRenderTextureFormat::QSSGRenderTextureFormat(const
    #      QSSGRenderTextureFormat &other)
    self._noteCreation(QSSGRenderTextureFormat, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN23QSSGRenderTextureFormatC1ERKS_',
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

  @overload(object, int)
  def decodeToFloat(self, inPtr: object, byteOfs: int) -> float:
    """
    Calls Qt's 'void QSSGRenderTextureFormat::decodeToFloat(void *inPtr,
    qint32 byteOfs, float *outPtr) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendertextureformat.html#decodeToFloat

    Parameters
    ----------

    inPtr : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    byteOfs : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'outPtr', in that order.
    """
    #  void QSSGRenderTextureFormat::decodeToFloat(void *inPtr, qint32
    #      byteOfs, float *outPtr) const
    inPtr = self._memoryOf(inPtr, None, True)
    outPtr = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZNK23QSSGRenderTextureFormat13decodeToFloatEPviPf',
        inPtr[0], byteOfs, ctypes.addressof(outPtr),
    )
    return outPtr.value

  @overload(object, int)
  def encodeToPixel(self, outPtr: object, byteOfs: int) -> float:
    """
    Calls Qt's 'void QSSGRenderTextureFormat::encodeToPixel(float *inPtr,
    void *outPtr, qint32 byteOfs) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendertextureformat.html#encodeToPixel

    Parameters
    ----------

    outPtr : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    byteOfs : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'inPtr', in that order.
    """
    #  void QSSGRenderTextureFormat::encodeToPixel(float *inPtr, void
    #      *outPtr, qint32 byteOfs) const
    outPtr = self._memoryOf(outPtr, None, True)
    inPtr = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZNK23QSSGRenderTextureFormat13encodeToPixelEPfPvi',
        ctypes.addressof(inPtr), outPtr[0], byteOfs,
    )
    return inPtr.value
