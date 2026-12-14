"""
QRhiTexture binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiTexture in 'rhi/qrhi.h',
#  a folder of headers ClassGenerator writes no class file for.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteFlags, CuteNum
from ..QtCore import QSize
from . import QRhiResource


class QRhiTexture(QRhiResource):
  """
  The cute side of Qt's QRhiTexture: a texture of Qt's rendering layer.

  It is built on the cute 'QRhiResource', as Qt's QRhiTexture is built on
  Qt's QRhiResource, and has everything that class has.

  An eldritch class: a program cannot make one. Qt makes them, by
  'QRhi.newTexture(...)', and hands them out, as 'QSGTexture.rhiTexture()'.
  A class of a program built on QSGTexture gives one back from its own
  'rhiTexture'. Python never removes the C++ object by itself; see
  'QRhiResource'.

  What exists
  -----------

  'format', 'setFormat', 'pixelSize', 'setPixelSize', 'depth', 'setDepth',
  'arraySize', 'setArraySize', 'arrayRangeStart', 'arrayRangeLength',
  'setArrayRange', 'flags', 'setFlags', 'sampleCount', 'setSampleCount',
  'create' and 'setNativeLayout', and the enums 'Flag' and 'Format'.

  What is left out, and why
  -------------------------

  - Qt's 'nativeTexture' and 'createFrom': each gives or takes a
    'QRhiTexture::NativeTexture', a struct written inside the class,
    which has no cute form yet.
  - Qt's 'readViewFormat', 'setReadViewFormat', 'writeViewFormat' and
    'setWriteViewFormat': each gives or takes a
    'QRhiTexture::ViewFormat', a struct written inside the class, which
    has no cute form yet.
  """

  class Flag(CuteFlags, number='unsigned int'):
    """
    The flags enum 'QRhiTexture::Flag' of Qt, with the 14 names Qt gives
    in it. Qt names the type of its combinations 'QRhiTexture::Flags'.
    """

    RenderTarget = 0x1
    CubeMap = 0x4
    MipMapped = 0x8
    sRGB = 0x10
    UsedAsTransferSource = 0x20
    UsedWithGenerateMips = 0x40
    UsedWithLoadStore = 0x80
    UsedAsCompressedAtlas = 0x100
    ExternalOES = 0x200
    ThreeDimensional = 0x400
    TextureRectangleGL = 0x800
    TextureArray = 0x1000
    OneDimensional = 0x2000
    UsedAsShadingRateMap = 0x4000

  Flags = Flag

  class Format(CuteNum):
    """
    The enum 'QRhiTexture::Format' of Qt, with the 50 names Qt gives in
    it.
    """

    UnknownFormat = Kee[int](0)
    RGBA8 = Kee[int](1)
    BGRA8 = Kee[int](2)
    R8 = Kee[int](3)
    RG8 = Kee[int](4)
    R16 = Kee[int](5)
    RG16 = Kee[int](6)
    RED_OR_ALPHA8 = Kee[int](7)
    RGBA16F = Kee[int](8)
    RGBA32F = Kee[int](9)
    R16F = Kee[int](10)
    R32F = Kee[int](11)
    RGB10A2 = Kee[int](12)
    R8SI = Kee[int](13)
    R32SI = Kee[int](14)
    RG32SI = Kee[int](15)
    RGBA32SI = Kee[int](16)
    R8UI = Kee[int](17)
    R32UI = Kee[int](18)
    RG32UI = Kee[int](19)
    RGBA32UI = Kee[int](20)
    D16 = Kee[int](21)
    D24 = Kee[int](22)
    D24S8 = Kee[int](23)
    D32F = Kee[int](24)
    D32FS8 = Kee[int](25)
    BC1 = Kee[int](26)
    BC2 = Kee[int](27)
    BC3 = Kee[int](28)
    BC4 = Kee[int](29)
    BC5 = Kee[int](30)
    BC6H = Kee[int](31)
    BC7 = Kee[int](32)
    ETC2_RGB8 = Kee[int](33)
    ETC2_RGB8A1 = Kee[int](34)
    ETC2_RGBA8 = Kee[int](35)
    ASTC_4x4 = Kee[int](36)
    ASTC_5x4 = Kee[int](37)
    ASTC_5x5 = Kee[int](38)
    ASTC_6x5 = Kee[int](39)
    ASTC_6x6 = Kee[int](40)
    ASTC_8x5 = Kee[int](41)
    ASTC_8x6 = Kee[int](42)
    ASTC_8x8 = Kee[int](43)
    ASTC_10x5 = Kee[int](44)
    ASTC_10x6 = Kee[int](45)
    ASTC_10x8 = Kee[int](46)
    ASTC_10x10 = Kee[int](47)
    ASTC_12x10 = Kee[int](48)
    ASTC_12x12 = Kee[int](49)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiTexture'

  #  A program may use a QRhiTexture and may not make one: Qt's QRhi alone
  #  makes them. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def format(self) -> Format:
    """Calls Qt's 'Format QRhiTexture::format() const'."""
    #  Format QRhiTexture::format() const
    return QRhiTexture.Format(self.uglySide.call(
        'ritual_cute_rhi_texture_format',
    ))

  def pixelSize(self) -> QSize:
    """
    Calls Qt's 'QSize QRhiTexture::pixelSize() const'.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QRhiTexture::pixelSize() const
    address = self.uglySide.call('ritual_cute_rhi_texture_pixel_size')
    return QSize._cuteOwning(address)

  def depth(self) -> int:
    """Calls Qt's 'int QRhiTexture::depth() const'."""
    #  int QRhiTexture::depth() const
    return self.uglySide.call('ritual_cute_rhi_texture_depth')

  def arraySize(self) -> int:
    """Calls Qt's 'int QRhiTexture::arraySize() const'."""
    #  int QRhiTexture::arraySize() const
    return self.uglySide.call('ritual_cute_rhi_texture_array_size')

  def arrayRangeStart(self) -> int:
    """Calls Qt's 'int QRhiTexture::arrayRangeStart() const'."""
    #  int QRhiTexture::arrayRangeStart() const
    return self.uglySide.call('ritual_cute_rhi_texture_array_range_start')

  def arrayRangeLength(self) -> int:
    """Calls Qt's 'int QRhiTexture::arrayRangeLength() const'."""
    #  int QRhiTexture::arrayRangeLength() const
    return self.uglySide.call('ritual_cute_rhi_texture_array_range_length')

  def flags(self) -> Flags:
    """
    Calls Qt's 'Flags QRhiTexture::flags() const'.

    Returns
    -------

    Flags
      The value standing for the combination Qt gave back.
    """
    #  Flags QRhiTexture::flags() const
    return QRhiTexture.Flags(self.uglySide.call(
        'ritual_cute_rhi_texture_flags',
    ))

  def sampleCount(self) -> int:
    """Calls Qt's 'int QRhiTexture::sampleCount() const'."""
    #  int QRhiTexture::sampleCount() const
    return self.uglySide.call('ritual_cute_rhi_texture_sample_count')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Format)
  def setFormat(self, fmt: Format) -> None:
    """Calls Qt's 'void QRhiTexture::setFormat(Format fmt)'."""
    #  void QRhiTexture::setFormat(Format fmt)
    self.uglySide.call('ritual_cute_rhi_texture_set_format', fmt.value)

  @overload(QSize)
  def setPixelSize(self, sz: QSize) -> None:
    """
    Calls Qt's 'void QRhiTexture::setPixelSize(const QSize &sz)'.

    Parameters
    ----------

    sz : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's
      own.
    """
    #  void QRhiTexture::setPixelSize(const QSize &sz)
    self.uglySide.call(
        'ritual_cute_rhi_texture_set_pixel_size', self._valueOf(sz))

  @overload(int)
  def setDepth(self, depth: int) -> None:
    """Calls Qt's 'void QRhiTexture::setDepth(int depth)'."""
    #  void QRhiTexture::setDepth(int depth)
    self.uglySide.call('ritual_cute_rhi_texture_set_depth', depth)

  @overload(int)
  def setArraySize(self, arraySize: int) -> None:
    """Calls Qt's 'void QRhiTexture::setArraySize(int arraySize)'."""
    #  void QRhiTexture::setArraySize(int arraySize)
    self.uglySide.call('ritual_cute_rhi_texture_set_array_size', arraySize)

  @overload(int, int)
  def setArrayRange(self, startIndex: int, count: int) -> None:
    """Calls Qt's 'void QRhiTexture::setArrayRange(int startIndex, int
    count)'."""
    #  void QRhiTexture::setArrayRange(int startIndex, int count)
    self.uglySide.call(
        'ritual_cute_rhi_texture_set_array_range', startIndex, count)

  @overload(Flags)
  def setFlags(self, f: Flags) -> None:
    """Calls Qt's 'void QRhiTexture::setFlags(Flags f)'."""
    #  void QRhiTexture::setFlags(Flags f)
    self.uglySide.call('ritual_cute_rhi_texture_set_flags', f.value)

  @overload(int)
  def setSampleCount(self, s: int) -> None:
    """Calls Qt's 'void QRhiTexture::setSampleCount(int s)'."""
    #  void QRhiTexture::setSampleCount(int s)
    self.uglySide.call('ritual_cute_rhi_texture_set_sample_count', s)

  @overload(int)
  def setNativeLayout(self, layout: int) -> None:
    """Calls Qt's 'void QRhiTexture::setNativeLayout(int layout)'."""
    #  void QRhiTexture::setNativeLayout(int layout)
    self.uglySide.call('ritual_cute_rhi_texture_set_native_layout', layout)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  def create(self) -> bool:
    """
    Calls Qt's 'bool QRhiTexture::create()': makes what the texture has
    on the graphics card, of the format, size and flags it has now.

    Returns
    -------

    bool
      Whether Qt made it.
    """
    #  bool QRhiTexture::create()
    return self.uglySide.call('ritual_cute_rhi_texture_create')
