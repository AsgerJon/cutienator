"""
Qt3DRender::QTextureImageDataPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qtextureimagedata_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QTextureImageDataPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtOpenGL import QOpenGLTexture
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextureImageDataPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::QTextureImageDataPrivate: a plain Python
  object standing in front of one C++ Qt3DRender::QTextureImageDataPrivate.

  C++ hands a Qt3DRender::QTextureImageDataPrivate around as a copy, so every
  C++ Qt3DRender::QTextureImageDataPrivate behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QTextureImageDataPrivate that has a
  ritual and that Python can call so far, 7 names in all: 'setData', 'data',
  'get', 'ddsLayerSize', 'ddsFaceSize', 'mipmapLevelSize', 'ktxData'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::QTextureImageDataPrivate that Python can read are attributes,
  15 in all: 'm_width', 'm_height', 'm_depth', 'm_layers', 'm_faces',
  'm_mipLevels', 'm_blockSize', 'm_alignment', 'm_target', 'm_format',
  'm_pixelFormat', 'm_pixelType', 'm_isCompressed', 'm_isKtx', 'm_data'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void Qt3DRender::QTextureImageDataPrivate::setData(const QByteArray
    &data, std::function<QByteArray (QByteArray, int, int, int)>
    dataExtractor, bool isCompressed)': takes a type Python has no way to
    hand over yet.
  - Qt's 'Qt3DRender::QTextureImageDataPrivate::~QTextureImageDataPrivate()':
    the destructor: Python removes its C++
    Qt3DRender::QTextureImageDataPrivate by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 12 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ Qt3DRender::QTextureImageDataPrivate is created at the first use,
    not by 'Qt3DRender::QTextureImageDataPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::QTextureImageDataPrivate back gives a
    copy the ritual made for Python, in a new cute
    Qt3DRender::QTextureImageDataPrivate.
  - Each name of Qt's Qt3DRender::QTextureImageDataPrivate that has no cute
    function yet, 'setCompressedFile', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(WAIT['Qt3DRender.QTextureImageData'])
  @overload(NoneType)
  def get(
      imageData: Optional[Qt3DRender.QTextureImageData],
  ) -> Optional[QTextureImageDataPrivate]:
    """
    Calls Qt's 'QTextureImageDataPrivate
    *Qt3DRender::QTextureImageDataPrivate::get(QTextureImageData
    *imageData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtextureimagedataprivate.html#get

    Parameters
    ----------

    imageData : Optional[Qt3DRender.QTextureImageData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QTextureImageDataPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextureImageDataPrivate
    #      *Qt3DRender::QTextureImageDataPrivate::get(QTextureImageData
    #      *imageData)
    address = Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender24QTextureImageDataPrivate3getEPNS_17QTexture'
        'ImageDataE',
        CuteMixin._addressOf(imageData),
    )
    return QTextureImageDataPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QTextureImageDataPrivate'

  #  Qt's '~Qt3DRender::QTextureImageDataPrivate()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DRender::QTextureImageDataPrivate
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender24QTextureImageDataPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QTextureImageDataPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_width = Field()
  m_height = Field()
  m_depth = Field()
  m_layers = Field()
  m_faces = Field()
  m_mipLevels = Field()
  m_blockSize = Field()
  m_alignment = Field()
  m_target = Field()
  m_format = Field()
  m_pixelFormat = Field()
  m_pixelType = Field()
  m_isCompressed = Field()
  m_isKtx = Field()
  m_data = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_width.GET
  def _getM_width(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QTextureImageDataPrivate::m_width'.
    """
    #  reads the data member int
    #      Qt3DRender::QTextureImageDataPrivate::m_width
    return self.uglySide.call(
        'ritual_get_10Qt3DRender24QTextureImageDataPrivate7m_width',
    )

  @m_height.GET
  def _getM_height(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QTextureImageDataPrivate::m_height'.
    """
    #  reads the data member int
    #      Qt3DRender::QTextureImageDataPrivate::m_height
    return self.uglySide.call(
        'ritual_get_10Qt3DRender24QTextureImageDataPrivate8m_height',
    )

  @m_depth.GET
  def _getM_depth(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QTextureImageDataPrivate::m_depth'.
    """
    #  reads the data member int
    #      Qt3DRender::QTextureImageDataPrivate::m_depth
    return self.uglySide.call(
        'ritual_get_10Qt3DRender24QTextureImageDataPrivate7m_depth',
    )

  @m_layers.GET
  def _getM_layers(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QTextureImageDataPrivate::m_layers'.
    """
    #  reads the data member int
    #      Qt3DRender::QTextureImageDataPrivate::m_layers
    return self.uglySide.call(
        'ritual_get_10Qt3DRender24QTextureImageDataPrivate8m_layers',
    )

  @m_faces.GET
  def _getM_faces(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QTextureImageDataPrivate::m_faces'.
    """
    #  reads the data member int
    #      Qt3DRender::QTextureImageDataPrivate::m_faces
    return self.uglySide.call(
        'ritual_get_10Qt3DRender24QTextureImageDataPrivate7m_faces',
    )

  @m_mipLevels.GET
  def _getM_mipLevels(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QTextureImageDataPrivate::m_mipLevels'.
    """
    #  reads the data member int
    #      Qt3DRender::QTextureImageDataPrivate::m_mipLevels
    return self.uglySide.call(
        'ritual_get_10Qt3DRender24QTextureImageDataPrivate11m_mipLevels',
    )

  @m_blockSize.GET
  def _getM_blockSize(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QTextureImageDataPrivate::m_blockSize'.
    """
    #  reads the data member int
    #      Qt3DRender::QTextureImageDataPrivate::m_blockSize
    return self.uglySide.call(
        'ritual_get_10Qt3DRender24QTextureImageDataPrivate11m_blockSize',
    )

  @m_alignment.GET
  def _getM_alignment(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QTextureImageDataPrivate::m_alignment'.
    """
    #  reads the data member int
    #      Qt3DRender::QTextureImageDataPrivate::m_alignment
    return self.uglySide.call(
        'ritual_get_10Qt3DRender24QTextureImageDataPrivate11m_alignment',
    )

  @m_target.GET
  def _getM_target(self) -> QOpenGLTexture.Target:
    """
    Reads Qt's data member 'QOpenGLTexture::Target
    Qt3DRender::QTextureImageDataPrivate::m_target'.
    """
    #  reads the data member QOpenGLTexture::Target
    #      Qt3DRender::QTextureImageDataPrivate::m_target
    return QOpenGLTexture.Target(self.uglySide.call(
        'ritual_get_10Qt3DRender24QTextureImageDataPrivate8m_target',
    ))

  @m_format.GET
  def _getM_format(self) -> QOpenGLTexture.TextureFormat:
    """
    Reads Qt's data member 'QOpenGLTexture::TextureFormat
    Qt3DRender::QTextureImageDataPrivate::m_format'.
    """
    #  reads the data member QOpenGLTexture::TextureFormat
    #      Qt3DRender::QTextureImageDataPrivate::m_format
    return QOpenGLTexture.TextureFormat(self.uglySide.call(
        'ritual_get_10Qt3DRender24QTextureImageDataPrivate8m_format',
    ))

  @m_pixelFormat.GET
  def _getM_pixelFormat(self) -> QOpenGLTexture.PixelFormat:
    """
    Reads Qt's data member 'QOpenGLTexture::PixelFormat
    Qt3DRender::QTextureImageDataPrivate::m_pixelFormat'.
    """
    #  reads the data member QOpenGLTexture::PixelFormat
    #      Qt3DRender::QTextureImageDataPrivate::m_pixelFormat
    return QOpenGLTexture.PixelFormat(self.uglySide.call(
        'ritual_get_10Qt3DRender24QTextureImageDataPrivate13m_pixelFormat',
    ))

  @m_pixelType.GET
  def _getM_pixelType(self) -> QOpenGLTexture.PixelType:
    """
    Reads Qt's data member 'QOpenGLTexture::PixelType
    Qt3DRender::QTextureImageDataPrivate::m_pixelType'.
    """
    #  reads the data member QOpenGLTexture::PixelType
    #      Qt3DRender::QTextureImageDataPrivate::m_pixelType
    return QOpenGLTexture.PixelType(self.uglySide.call(
        'ritual_get_10Qt3DRender24QTextureImageDataPrivate11m_pixelType',
    ))

  @m_isCompressed.GET
  def _getM_isCompressed(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::QTextureImageDataPrivate::m_isCompressed'.
    """
    #  reads the data member bool
    #      Qt3DRender::QTextureImageDataPrivate::m_isCompressed
    return self.uglySide.call(
        'ritual_get_10Qt3DRender24QTextureImageDataPrivate14m_isCompressed',
    )

  @m_isKtx.GET
  def _getM_isKtx(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::QTextureImageDataPrivate::m_isKtx'.
    """
    #  reads the data member bool
    #      Qt3DRender::QTextureImageDataPrivate::m_isKtx
    return self.uglySide.call(
        'ritual_get_10Qt3DRender24QTextureImageDataPrivate7m_isKtx',
    )

  @m_data.GET
  def _getM_data(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    Qt3DRender::QTextureImageDataPrivate::m_data' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::QTextureImageDataPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QByteArray
    #      Qt3DRender::QTextureImageDataPrivate::m_data
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender24QTextureImageDataPrivate6m_data',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @overload(int, int, int)
  def data(self, layer: int, face: int, mipmapLevel: int) -> QByteArray:
    """
    Calls Qt's 'QByteArray Qt3DRender::QTextureImageDataPrivate::data(int
    layer, int face, int mipmapLevel) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtextureimagedataprivate.html#data

    Parameters
    ----------

    layer : int
      Passed on as it is.

    face : int
      Passed on as it is.

    mipmapLevel : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray Qt3DRender::QTextureImageDataPrivate::data(int layer, int
    #      face, int mipmapLevel) const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender24QTextureImageDataPrivate4dataEiii',
        layer, face, mipmapLevel,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def ddsLayerSize(self) -> int:
    """
    Calls Qt's 'int Qt3DRender::QTextureImageDataPrivate::ddsLayerSize()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtextureimagedataprivate.html
    """
    #  int Qt3DRender::QTextureImageDataPrivate::ddsLayerSize() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender24QTextureImageDataPrivate12ddsLayerSizeEv',
    )

  def ddsFaceSize(self) -> int:
    """
    Calls Qt's 'int Qt3DRender::QTextureImageDataPrivate::ddsFaceSize()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtextureimagedataprivate.html
    """
    #  int Qt3DRender::QTextureImageDataPrivate::ddsFaceSize() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender24QTextureImageDataPrivate11ddsFaceSizeEv',
    )

  @overload(int)
  def mipmapLevelSize(self, level: int) -> int:
    """
    Calls Qt's 'int Qt3DRender::QTextureImageDataPrivate::mipmapLevelSize(int
    level) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtextureimagedataprivate.html

    Parameters
    ----------

    level : int
      Passed on as it is.
    """
    #  int Qt3DRender::QTextureImageDataPrivate::mipmapLevelSize(int level)
    #      const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender24QTextureImageDataPrivate15mipmapLevelSizeE'
        'i',
        level,
    )

  @overload(int, int, int)
  def ktxData(self, layer: int, face: int, mipmapLevel: int) -> QByteArray:
    """
    Calls Qt's 'QByteArray Qt3DRender::QTextureImageDataPrivate::ktxData(int
    layer, int face, int mipmapLevel) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtextureimagedataprivate.html#ktxData

    Parameters
    ----------

    layer : int
      Passed on as it is.

    face : int
      Passed on as it is.

    mipmapLevel : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray Qt3DRender::QTextureImageDataPrivate::ktxData(int layer,
    #      int face, int mipmapLevel) const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender24QTextureImageDataPrivate7ktxDataEiii',
        layer, face, mipmapLevel,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_width.SET
  def _setM_width(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QTextureImageDataPrivate::m_width'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_width', value, int)
    #  writes the data member int
    #      Qt3DRender::QTextureImageDataPrivate::m_width
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QTextureImageDataPrivate7m_width', value,
    )

  @m_height.SET
  def _setM_height(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QTextureImageDataPrivate::m_height'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_height', value, int)
    #  writes the data member int
    #      Qt3DRender::QTextureImageDataPrivate::m_height
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QTextureImageDataPrivate8m_height', value,
    )

  @m_depth.SET
  def _setM_depth(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QTextureImageDataPrivate::m_depth'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_depth', value, int)
    #  writes the data member int
    #      Qt3DRender::QTextureImageDataPrivate::m_depth
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QTextureImageDataPrivate7m_depth', value,
    )

  @m_layers.SET
  def _setM_layers(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QTextureImageDataPrivate::m_layers'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_layers', value, int)
    #  writes the data member int
    #      Qt3DRender::QTextureImageDataPrivate::m_layers
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QTextureImageDataPrivate8m_layers', value,
    )

  @m_faces.SET
  def _setM_faces(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QTextureImageDataPrivate::m_faces'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_faces', value, int)
    #  writes the data member int
    #      Qt3DRender::QTextureImageDataPrivate::m_faces
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QTextureImageDataPrivate7m_faces', value,
    )

  @m_mipLevels.SET
  def _setM_mipLevels(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QTextureImageDataPrivate::m_mipLevels'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mipLevels', value, int)
    #  writes the data member int
    #      Qt3DRender::QTextureImageDataPrivate::m_mipLevels
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QTextureImageDataPrivate11m_mipLevels',
        value,
    )

  @m_blockSize.SET
  def _setM_blockSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QTextureImageDataPrivate::m_blockSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_blockSize', value, int)
    #  writes the data member int
    #      Qt3DRender::QTextureImageDataPrivate::m_blockSize
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QTextureImageDataPrivate11m_blockSize',
        value,
    )

  @m_alignment.SET
  def _setM_alignment(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QTextureImageDataPrivate::m_alignment'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_alignment', value, int)
    #  writes the data member int
    #      Qt3DRender::QTextureImageDataPrivate::m_alignment
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QTextureImageDataPrivate11m_alignment',
        value,
    )

  @m_target.SET
  def _setM_target(self, value: QOpenGLTexture.Target) -> None:
    """
    Writes Qt's data member 'QOpenGLTexture::Target
    Qt3DRender::QTextureImageDataPrivate::m_target'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOpenGLTexture.Target):
      raise TypeException('m_target', value, QOpenGLTexture.Target)
    #  writes the data member QOpenGLTexture::Target
    #      Qt3DRender::QTextureImageDataPrivate::m_target
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QTextureImageDataPrivate8m_target',
        value.value,
    )

  @m_format.SET
  def _setM_format(self, value: QOpenGLTexture.TextureFormat) -> None:
    """
    Writes Qt's data member 'QOpenGLTexture::TextureFormat
    Qt3DRender::QTextureImageDataPrivate::m_format'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOpenGLTexture.TextureFormat):
      raise TypeException('m_format', value, QOpenGLTexture.TextureFormat)
    #  writes the data member QOpenGLTexture::TextureFormat
    #      Qt3DRender::QTextureImageDataPrivate::m_format
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QTextureImageDataPrivate8m_format',
        value.value,
    )

  @m_pixelFormat.SET
  def _setM_pixelFormat(self, value: QOpenGLTexture.PixelFormat) -> None:
    """
    Writes Qt's data member 'QOpenGLTexture::PixelFormat
    Qt3DRender::QTextureImageDataPrivate::m_pixelFormat'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOpenGLTexture.PixelFormat):
      raise TypeException('m_pixelFormat', value, QOpenGLTexture.PixelFormat)
    #  writes the data member QOpenGLTexture::PixelFormat
    #      Qt3DRender::QTextureImageDataPrivate::m_pixelFormat
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QTextureImageDataPrivate13m_pixelFormat',
        value.value,
    )

  @m_pixelType.SET
  def _setM_pixelType(self, value: QOpenGLTexture.PixelType) -> None:
    """
    Writes Qt's data member 'QOpenGLTexture::PixelType
    Qt3DRender::QTextureImageDataPrivate::m_pixelType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOpenGLTexture.PixelType):
      raise TypeException('m_pixelType', value, QOpenGLTexture.PixelType)
    #  writes the data member QOpenGLTexture::PixelType
    #      Qt3DRender::QTextureImageDataPrivate::m_pixelType
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QTextureImageDataPrivate11m_pixelType',
        value.value,
    )

  @m_isCompressed.SET
  def _setM_isCompressed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::QTextureImageDataPrivate::m_isCompressed'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isCompressed', value, bool)
    #  writes the data member bool
    #      Qt3DRender::QTextureImageDataPrivate::m_isCompressed
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QTextureImageDataPrivate14m_isCompressed',
        value,
    )

  @m_isKtx.SET
  def _setM_isKtx(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::QTextureImageDataPrivate::m_isKtx'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isKtx', value, bool)
    #  writes the data member bool
    #      Qt3DRender::QTextureImageDataPrivate::m_isKtx
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QTextureImageDataPrivate7m_isKtx', value,
    )

  @m_data.SET
  def _setM_data(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    Qt3DRender::QTextureImageDataPrivate::m_data'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_data', value, QByteArray)
    #  writes the data member QByteArray
    #      Qt3DRender::QTextureImageDataPrivate::m_data
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QTextureImageDataPrivate6m_data',
        self._valueOf(value),
    )

  @overload(QByteArray, int, bool)
  def setData(
      self,
      data: QByteArray,
      blockSize: int,
      isCompressed: bool,
  ) -> None:
    """
    Calls Qt's 'void Qt3DRender::QTextureImageDataPrivate::setData(const
    QByteArray &data, int blockSize, bool isCompressed)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtextureimagedataprivate.html#setData

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    blockSize : int
      Passed on as it is.

    isCompressed : bool
      Passed on as it is.
    """
    #  void Qt3DRender::QTextureImageDataPrivate::setData(const QByteArray
    #      &data, int blockSize, bool isCompressed)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender24QTextureImageDataPrivate7setDataERK10QByteA'
        'rrayib',
        self._valueOf(data), blockSize, isCompressed,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextureImageDataPrivate:
    """
    Gives a new Qt3DRender::QTextureImageDataPrivate made by Qt's copy
    constructor: a C++ Qt3DRender::QTextureImageDataPrivate of its own, which
    Python owns, holding what this one holds.
    """
    return QTextureImageDataPrivate(self)

  def __deepcopy__(self, memo: dict) -> QTextureImageDataPrivate:
    """As '__copy__': C++ copies a Qt3DRender::QTextureImageDataPrivate whole."""
    return QTextureImageDataPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QTextureImageDataPrivate::QTextureImageDataPrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtextureimagedataprivate.html
    """
    #  Qt3DRender::QTextureImageDataPrivate::QTextureImageDataPrivate()
    self._noteCreation(QTextureImageDataPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender24QTextureImageDataPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTextureImageDataPrivate) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QTextureImageDataPrivate::QTextureImageDataPrivate(const
    Qt3DRender::QTextureImageDataPrivate &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtextureimagedataprivate.html

    Parameters
    ----------

    other : QTextureImageDataPrivate
      Passed on as a value: Qt reads the C++
      Qt3DRender::QTextureImageDataPrivate, which stays Python's own.
    """
    #  Qt3DRender::QTextureImageDataPrivate::QTextureImageDataPrivate(const
    #      Qt3DRender::QTextureImageDataPrivate &other)
    self._noteCreation(QTextureImageDataPrivate, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender24QTextureImageDataPrivateC1ERKS0_',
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

  @staticmethod
  def setCompressedFile(*__, **_) -> Never:
    """
    Qt's 'bool Qt3DRender::QTextureImageDataPrivate::setCompressedFile(const
    QString &source)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'Qt3DRender.QTextureImageDataPrivate.setCompressedFile' has no "
        "cute function yet. Qt's 'bool "
        "Qt3DRender::QTextureImageDataPrivate::setCompressedFile(const "
        "QString &source)': cannot be called and cannot be called through "
        "the meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")
