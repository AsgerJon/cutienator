"""
QRhiTexture binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiTexture in 'rhi/qrhi.h',
#  a folder of headers ClassGenerator writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteFlags, CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QSize
from . import QRhiResource

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Tuple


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
  'readViewFormat', 'setReadViewFormat', 'writeViewFormat',
  'setWriteViewFormat', 'create', 'createFrom', 'nativeTexture' and
  'setNativeLayout'; the enumerating classes 'Flag' and 'Format'; and
  the two structs Qt writes inside the class, 'NativeTexture' and
  'ViewFormat', each a class in here with Qt's data members as
  attributes. Every function Qt's QRhiTexture has is here.

  What to expect
  --------------

  - 'nativeTexture' gives what the texture is to the graphics API under
    Qt's rendering layer, for a library that draws with that API itself,
    and 'createFrom' takes the like for a texture such a library made.
    Qt removes no texture it did not make.
  - 'readViewFormat' and 'writeViewFormat' give a copy: changing it
    changes nothing in the texture until it is handed to
    'setReadViewFormat' or 'setWriteViewFormat'.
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

  #  The structs Qt writes inside QRhiTexture, each a class in here as in
  #  C++.

  class NativeTexture(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiTexture::NativeTexture: what a texture is to
    the graphics API under Qt's rendering layer (OpenGL, Vulkan, Direct3D,
    Metal): the number that API knows the texture by, and the layout (or
    state) the texture is in there. 'QRhiTexture.nativeTexture' gives one,
    for a library that draws with that API itself, and
    'QRhiTexture.createFrom' takes one, for a texture such a library made.

    A struct of C++ with data members alone, which a program makes,
    'QRhiTexture.NativeTexture()', and whose attributes it then sets. C++
    hands one around as a copy, so every C++ object behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    The data members of Qt's struct are attributes, 2 in all, named here with
    what each holds in one just made: 'object' (0), 'layout' (0); see the
    section 'NAMESPACE'. It can be made from Python, in 2 ways; see
    '__init__'.

    What to expect
    --------------

    - Each attribute is read and written in the C++ object at once. Anything
      but a whole number is refused with 'TypeException', and never reaches
      C++; a whole number the member cannot hold, as one below 0 for
      'object', is refused with 'OverflowError'.
    - 'object' is what the graphics API in use knows the texture by, a whole
      number from 0 to 2**64 - 1: the name of the texture with OpenGL (a
      'GLuint'), a 'VkImage' with Vulkan, and with Direct3D and Metal the
      address of the texture object of that API. The struct does not say
      which; 'QRhi.backend()' does.
    - 'layout' is the layout of the image with Vulkan (a 'VkImageLayout'),
      and the state of the resource with Direct3D 12; the other graphics APIs
      have no use for it.
    - Qt writes no '==' for the struct: two cute objects are equal where they
      are one object, as Python has it.
    - What a texture gives is a copy: changing it changes nothing in the
      texture.
    - The texture the numbers name stays whose it was: neither Qt nor Python
      removes it when the NativeTexture goes.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRhiTexture::NativeTexture'

    #  The destructor the compiler writes for the struct. Naming it makes
    #  this a value class: Python owns every C++ object behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = 'ritual_cute_rhi_native_texture_drop'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRhiTexture::NativeTexture, each read and
    #  written by rituals of its own.
    object = Field()
    layout = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @object.GET
    def _getObject(self) -> int:
      """
      Reads Qt's data member 'quint64 QRhiTexture::NativeTexture::object'.
      """
      #  reads the data member quint64 QRhiTexture::NativeTexture::object
      return self.uglySide.call('ritual_cute_rhi_native_texture_object')

    @layout.GET
    def _getLayout(self) -> int:
      """
      Reads Qt's data member 'int QRhiTexture::NativeTexture::layout'.
      """
      #  reads the data member int QRhiTexture::NativeTexture::layout
      return self.uglySide.call('ritual_cute_rhi_native_texture_layout')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @object.SET
    def _setObject(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QRhiTexture::NativeTexture::object'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('object', value, int)
      #  writes the data member quint64 QRhiTexture::NativeTexture::object
      self.uglySide.call(
          'ritual_cute_rhi_native_texture_set_object', value,
      )

    @layout.SET
    def _setLayout(self, value: int) -> None:
      """
      Writes Qt's data member 'int QRhiTexture::NativeTexture::layout'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('layout', value, int)
      #  writes the data member int QRhiTexture::NativeTexture::layout
      self.uglySide.call(
          'ritual_cute_rhi_native_texture_set_layout', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> NativeTexture:
      """
      Gives a new NativeTexture made by C++'s copy constructor: a C++ object
      of its own, which Python owns, holding what this one holds.
      """
      return QRhiTexture.NativeTexture(self)

    def __deepcopy__(self, memo: dict) -> NativeTexture:
      """As '__copy__': C++ copies a NativeTexture whole."""
      return QRhiTexture.NativeTexture(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QRhiTexture::NativeTexture::NativeTexture()', which is called at the
      first use: every data member is zero then, as the docstring of the
      class has it.
      """
      #  QRhiTexture::NativeTexture::NativeTexture()
      self._noteCreation(
          QRhiTexture.NativeTexture, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_rhi_native_texture_new',
          ))

    @overload(THIS)
    def __init__(self, other: NativeTexture) -> None:
      """
      Calls Qt's 'QRhiTexture::NativeTexture::NativeTexture(const
      QRhiTexture::NativeTexture &other)' at once, as C++ does: Qt reads what
      it is handed as it is now.

      Parameters
      ----------

      other : NativeTexture
        Passed on as a value: Qt reads the C++ object, which stays Python's
        own.
      """
      #  QRhiTexture::NativeTexture::NativeTexture(const
      #      QRhiTexture::NativeTexture &other)
      self._noteCreation(
          QRhiTexture.NativeTexture, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_rhi_native_texture_copy',
              self._valueOf(other),
          ))
      self._getUglySide()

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

  class ViewFormat(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiTexture::ViewFormat: the format a texture is
    read in by a shader, or written in when it is drawn into, where that is
    to differ from the format the texture has, and whether it is taken as
    sRGB. 'QRhiTexture.setReadViewFormat' and 'setWriteViewFormat' take one,
    'readViewFormat' and 'writeViewFormat' give one.

    A struct of C++ with data members alone, which a program makes,
    'QRhiTexture.ViewFormat()', and whose attributes it then sets. C++ hands
    one around as a copy, so every C++ object behind a cute one is Python's
    own: it is removed, by the ritual named in '__delete_ritual__', when the
    cute object goes.

    What exists
    -----------

    The data members of Qt's struct are attributes, 2 in all, named here with
    what each holds in one just made: 'format' ('Format.UnknownFormat'),
    'srgb' (False); see the section 'NAMESPACE'. It can be made from Python,
    in 2 ways; see '__init__'.

    What to expect
    --------------

    - Each attribute is read and written in the C++ object at once. Anything
      but what the member holds is refused with 'TypeException', and never
      reaches C++: a number is no 'Format'.
    - The enumerating class is that of the class it is written in,
      'QRhiTexture.Format'.
    - One whose 'format' is 'Format.UnknownFormat', as one just made and as a
      texture holds until it is told otherwise, stands for the format the
      texture has.
    - Qt offers this for reading or writing a texture with or without the
      conversion of sRGB, as a texture of an sRGB format another library made
      that is to be drawn into as plain 'Format.RGBA8'; another change of
      format may or may not work.
    - Qt writes no '==' for the struct: two cute objects are equal where they
      are one object, as Python has it.
    - A texture keeps a copy of what 'setReadViewFormat' and
      'setWriteViewFormat' hand it, and 'readViewFormat' and
      'writeViewFormat' give a copy: changing a ViewFormat changes nothing in
      a texture.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRhiTexture::ViewFormat'

    #  The destructor the compiler writes for the struct. Naming it makes
    #  this a value class: Python owns every C++ object behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = 'ritual_cute_rhi_view_format_drop'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRhiTexture::ViewFormat, each read and
    #  written by rituals of its own.
    format = Field()
    srgb = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @format.GET
    def _getFormat(self) -> Format:
      """
      Reads Qt's data member 'QRhiTexture::Format
      QRhiTexture::ViewFormat::format'.
      """
      #  reads the data member QRhiTexture::Format
      #      QRhiTexture::ViewFormat::format
      return QRhiTexture.Format(self.uglySide.call(
          'ritual_cute_rhi_view_format_format',
      ))

    @srgb.GET
    def _getSrgb(self) -> bool:
      """
      Reads Qt's data member 'bool QRhiTexture::ViewFormat::srgb'.
      """
      #  reads the data member bool QRhiTexture::ViewFormat::srgb
      return self.uglySide.call('ritual_cute_rhi_view_format_srgb')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @format.SET
    def _setFormat(self, value: Format) -> None:
      """
      Writes Qt's data member 'QRhiTexture::Format
      QRhiTexture::ViewFormat::format'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      if not isinstance(value, QRhiTexture.Format):
        raise TypeException('format', value, QRhiTexture.Format)
      #  writes the data member QRhiTexture::Format
      #      QRhiTexture::ViewFormat::format
      self.uglySide.call(
          'ritual_cute_rhi_view_format_set_format',
          self._namedNumber('format', value),
      )

    @srgb.SET
    def _setSrgb(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QRhiTexture::ViewFormat::srgb'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('srgb', value, bool)
      #  writes the data member bool QRhiTexture::ViewFormat::srgb
      self.uglySide.call(
          'ritual_cute_rhi_view_format_set_srgb', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ViewFormat:
      """
      Gives a new ViewFormat made by C++'s copy constructor: a C++ object of
      its own, which Python owns, holding what this one holds.
      """
      return QRhiTexture.ViewFormat(self)

    def __deepcopy__(self, memo: dict) -> ViewFormat:
      """As '__copy__': C++ copies a ViewFormat whole."""
      return QRhiTexture.ViewFormat(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QRhiTexture::ViewFormat::ViewFormat()',
      which is called at the first use: every data member is zero then, as
      the docstring of the class has it.
      """
      #  QRhiTexture::ViewFormat::ViewFormat()
      self._noteCreation(
          QRhiTexture.ViewFormat, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_rhi_view_format_new',
          ))

    @overload(THIS)
    def __init__(self, other: ViewFormat) -> None:
      """
      Calls Qt's 'QRhiTexture::ViewFormat::ViewFormat(const
      QRhiTexture::ViewFormat &other)' at once, as C++ does: Qt reads what it
      is handed as it is now.

      Parameters
      ----------

      other : ViewFormat
        Passed on as a value: Qt reads the C++ object, which stays Python's
        own.
      """
      #  QRhiTexture::ViewFormat::ViewFormat(const QRhiTexture::ViewFormat
      #      &other)
      self._noteCreation(
          QRhiTexture.ViewFormat, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_rhi_view_format_copy',
              self._valueOf(other),
          ))
      self._getUglySide()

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
  #  Whether Qt's Null backend took the texture by 'createFrom', and has no
  #  picture of it; see '_checkMade'.
  __lacks_picture__: bool = False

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

  def readViewFormat(self) -> ViewFormat:
    """
    Calls Qt's 'ViewFormat QRhiTexture::readViewFormat() const': the
    format a shader reads the texture in. One whose 'format' is
    'Format.UnknownFormat', as a texture holds until it is told
    otherwise, stands for the format the texture has.

    Returns
    -------

    ViewFormat
      A new cute ViewFormat around the copy Qt gave back. Python owns
      it; changing it changes nothing in the texture.
    """
    #  ViewFormat QRhiTexture::readViewFormat() const
    address = self.uglySide.call(
        'ritual_cute_rhi_texture_read_view_format')
    return QRhiTexture.ViewFormat._cuteOwning(address)

  def writeViewFormat(self) -> ViewFormat:
    """
    Calls Qt's 'ViewFormat QRhiTexture::writeViewFormat() const': the
    format the texture is written in when it is drawn into. One whose
    'format' is 'Format.UnknownFormat', as a texture holds until it is
    told otherwise, stands for the format the texture has.

    Returns
    -------

    ViewFormat
      A new cute ViewFormat around the copy Qt gave back. Python owns
      it; changing it changes nothing in the texture.
    """
    #  ViewFormat QRhiTexture::writeViewFormat() const
    address = self.uglySide.call(
        'ritual_cute_rhi_texture_write_view_format')
    return QRhiTexture.ViewFormat._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Format)
  def setFormat(self, fmt: Format) -> None:
    """Calls Qt's 'void QRhiTexture::setFormat(Format fmt)'."""
    #  void QRhiTexture::setFormat(Format fmt)
    self.uglySide.call(
        'ritual_cute_rhi_texture_set_format', self._namedNumber('fmt', fmt))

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
    self.uglySide.call(
        'ritual_cute_rhi_texture_set_flags', self._namedNumber('f', f))

  @overload(int)
  def setSampleCount(self, s: int) -> None:
    """Calls Qt's 'void QRhiTexture::setSampleCount(int s)'."""
    #  void QRhiTexture::setSampleCount(int s)
    self.uglySide.call('ritual_cute_rhi_texture_set_sample_count', s)

  @overload(ViewFormat)
  def setReadViewFormat(self, fmt: ViewFormat) -> None:
    """
    Calls Qt's 'void QRhiTexture::setReadViewFormat(const ViewFormat
    &fmt)': the format a shader reads the texture in, where that is to
    differ from the format the texture has. Qt takes it into account at
    'create()', and only where
    'QRhi.isFeatureSupported(QRhi.Feature.TextureViewFormat)' holds.

    Parameters
    ----------

    fmt : ViewFormat
      Passed on as a value: the texture keeps a copy of the C++ object,
      which stays Python's own.
    """
    #  void QRhiTexture::setReadViewFormat(const ViewFormat &fmt)
    self.uglySide.call(
        'ritual_cute_rhi_texture_set_read_view_format',
        self._valueOf(fmt))

  @overload(ViewFormat)
  def setWriteViewFormat(self, fmt: ViewFormat) -> None:
    """
    Calls Qt's 'void QRhiTexture::setWriteViewFormat(const ViewFormat
    &fmt)': the format the texture is written in when it is drawn into,
    where that is to differ from the format the texture has. Qt takes it
    into account at 'create()', and only where
    'QRhi.isFeatureSupported(QRhi.Feature.TextureViewFormat)' holds.

    Parameters
    ----------

    fmt : ViewFormat
      Passed on as a value: the texture keeps a copy of the C++ object,
      which stays Python's own.
    """
    #  void QRhiTexture::setWriteViewFormat(const ViewFormat &fmt)
    self.uglySide.call(
        'ritual_cute_rhi_texture_set_write_view_format',
        self._valueOf(fmt))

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

  def _getMeasures(self) -> Tuple[Any, ...]:
    """Gives what the texture is made of; see 'QRhiResource'."""
    size = self.pixelSize()
    return (self.format().value, self.flags().value, size.width(),
            size.height(), self.depth(), self.arraySize())

  def _checkMade(self) -> None:
    """
    As in every resource, and refuses one that has no picture.

    Raises
    ------

    ValueError
      'createFrom' had Qt's Null backend take the texture, which draws
      nothing and makes no picture of it, and does not look before it writes
      into one or reads it.
    """
    super()._checkMade()
    if self.__lacks_picture__:
      info = """Qt's Null backend has no picture of a QRhiTexture that
      'createFrom' made, to write into or to read: 'create()' makes one."""
      raise ValueError(' '.join(info.split()))

  def _checkPlaces(self, *places: Tuple[int, int]) -> None:
    """
    Looks whether this texture has each pair of a layer, a face of a cube or
    a slice of a 3D texture, and a mip level: a batch writes and reads there
    without a look.

    Raises
    ------

    IndexError
      It has not.
    """
    flags, Flag = self.flags(), QRhiTexture.Flag
    layers = levels = 1
    if Flag.ThreeDimensional in flags:
      layers = max(1, self.depth())
    elif Flag.CubeMap in flags:
      layers = 6
    elif Flag.TextureArray in flags:
      layers = self.arraySize()
    if Flag.MipMapped in flags:
      from . import QRhi
      levels = QRhi.mipLevelsForSize(self.pixelSize())
    for layer, level in places:
      if not (0 <= layer < layers and 0 <= level < levels):
        infoSpec = """This QRhiTexture has layers from 0 to %d and levels
        from 0 to %d, and no level %d of a layer %d."""
        info = infoSpec % (layers - 1, levels - 1, level, layer)
        raise IndexError(' '.join(info.split()))

  def _checkMakeable(self) -> None:
    """
    Refuses a texture Qt's Null backend ends the program with, as it makes
    one or as a batch writes into it, and every other makes none of.

    Raises
    ------

    ValueError
      The format is 'Format.UnknownFormat', or the texture is a
      'TextureArray' of no layers, or a 'OneDimensional' one of more than
      one row: Qt makes one row, and goes by the height as it writes there.
    """
    if self.format() is QRhiTexture.Format.UnknownFormat:
      info = """The format of this QRhiTexture is 'Format.UnknownFormat', of
      which Qt makes no texture: 'setFormat' takes another."""
      raise ValueError(' '.join(info.split()))
    isArray = QRhiTexture.Flag.TextureArray in self.flags()
    if isArray and self.arraySize() < 1:
      infoSpec = """This QRhiTexture is a 'TextureArray' of %d layers, and Qt
      makes one of 1 or more: 'setArraySize' says how many, or
      'QRhi.newTextureArray', which takes the number."""
      raise ValueError(' '.join((infoSpec % self.arraySize()).split()))
    rows = self.pixelSize().height()
    if QRhiTexture.Flag.OneDimensional in self.flags() and rows > 1:
      infoSpec = """This QRhiTexture is 'OneDimensional', and Qt makes one
      row of it, not the %d its 'pixelSize()' says: the height of such a one
      is 0."""
      raise ValueError(' '.join((infoSpec % rows).split()))

  def create(self) -> bool:
    """
    Calls Qt's 'bool QRhiTexture::create()': makes what the texture has
    on the graphics card, of the format, size and flags it has now.

    Returns
    -------

    bool
      Whether Qt made it.

    Raises
    ------

    ValueError
      The format is 'Format.UnknownFormat', or the texture is a
      'TextureArray' of no layers, as
      'QRhi.newTexture(format, size, 1, QRhiTexture.Flag.TextureArray)' has
      none before 'setArraySize'. Or it is a 'OneDimensional' one whose
      height is more than 1.
    """
    self._checkMakeable()
    self.__lacks_picture__ = False
    #  bool QRhiTexture::create()
    return self._noteMade(self.uglySide.call(
        'ritual_cute_rhi_texture_create'))

  @overload(NativeTexture)
  def createFrom(self, src: NativeTexture) -> bool:
    """
    Calls Qt's 'bool QRhiTexture::createFrom(NativeTexture src)': as
    'create()', save that Qt makes nothing on the graphics card and uses
    the texture 'src' names, which another library made with the same
    graphics API, on the same device or in a context that shares with
    Qt's. The format, the size, the sample count and the flags of this
    QRhiTexture must be those of that texture: Qt does not read them
    from it.

    Parameters
    ----------

    src : NativeTexture
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own. The texture it names stays whose it was: Qt does not remove
      it with this QRhiTexture. Qt does not check that the number names
      a texture.

    Returns
    -------

    bool
      Whether Qt took the texture.

    Raises
    ------

    ValueError
      As of 'create()'.
    """
    self._checkMakeable()
    #  bool QRhiTexture::createFrom(NativeTexture src)
    made = self._noteMade(self.uglySide.call(
        'ritual_cute_rhi_texture_create_from', self._valueOf(src)))
    rhi = self.rhi()
    self.__lacks_picture__ = rhi.backend() is rhi.Implementation.Null
    return made

  def nativeTexture(self) -> NativeTexture:
    """
    Calls Qt's 'NativeTexture QRhiTexture::nativeTexture()': what the
    texture is to the graphics API under Qt's rendering layer, for a
    library that draws with that API itself.

    Returns
    -------

    NativeTexture
      A new cute NativeTexture around the copy Qt gave back. Python owns
      it. Its 'object' is 0 where the backend hands nothing out, as the
      Null backend.
    """
    #  NativeTexture QRhiTexture::nativeTexture()
    address = self.uglySide.call('ritual_cute_rhi_texture_native_texture')
    return QRhiTexture.NativeTexture._cuteOwning(address)
