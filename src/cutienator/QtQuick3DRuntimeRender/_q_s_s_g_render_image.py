"""
QSSGRenderImage binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderimage_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderImage to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteFlags, CuteNum
from ..occult import Rituals
from . import QSSGRenderGraphObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRenderImage(QSSGRenderGraphObject):
  """
  The cute side of Qt's QSSGRenderImage: a plain Python object standing in
  front of one C++ QSSGRenderImage.

  It is built on the cute 'QSSGRenderGraphObject', as Qt's QSSGRenderImage is
  built on Qt's QSSGRenderGraphObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSSGRenderImage that has a ritual and that Python
  can call so far, 3 names in all: 'clearDirty', 'calculateTextureTransform',
  'isImageTransformIdentity'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QSSGRenderImage that Python can read
  are attributes, 17 in all: 'm_parent', 'm_imagePath', 'm_qsgTexture',
  'm_rawTextureData', 'm_extensionsSource', 'm_flags', 'm_scale', 'm_pivot',
  'm_position', 'm_rotation', 'm_flipU', 'm_flipV', 'm_indexUV',
  'm_mappingMode', 'm_format', 'm_generateMipmaps', 'm_textureTransform'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderImage::~QSSGRenderImage()': the destructor: Python never
    removes a C++ QSSGRenderImage.
  - Qt's 'reads the data member QSSGRenderTextureCoordOp
    QSSGRenderImage::m_horizontalTilingMode': gives the enum
    'QSSGRenderTextureCoordOp', whose class cannot be named here.
  - Qt's 'reads the data member QSSGRenderTextureCoordOp
    QSSGRenderImage::m_verticalTilingMode': gives the enum
    'QSSGRenderTextureCoordOp', whose class cannot be named here.
  - Qt's 'reads the data member QSSGRenderTextureCoordOp
    QSSGRenderImage::m_depthTilingMode': gives the enum
    'QSSGRenderTextureCoordOp', whose class cannot be named here.
  - Qt's 'reads the data member QSSGRenderTextureFilterOp
    QSSGRenderImage::m_magFilterType': gives the enum
    'QSSGRenderTextureFilterOp', whose class cannot be named here.
  - Qt's 'reads the data member QSSGRenderTextureFilterOp
    QSSGRenderImage::m_minFilterType': gives the enum
    'QSSGRenderTextureFilterOp', whose class cannot be named here.
  - Qt's 'reads the data member QSSGRenderTextureFilterOp
    QSSGRenderImage::m_mipFilterType': gives the enum
    'QSSGRenderTextureFilterOp', whose class cannot be named here.

  What has no ritual
  ------------------

  2 of the 7 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QSSGRenderImage is created at the first use, not by
    'QSSGRenderImage(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderImage.
  """

  #  The enums Qt writes inside QSSGRenderImage, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Flag(CuteFlags, scoped=True):
    """
    The flags enum 'QSSGRenderImage::Flag' of Qt, with the 2 names Qt gives
    in it. Qt names the type of its combinations 'QSSGRenderImage::Flags'.
    C++ keeps these names inside the enum, so the class that holds the enum
    does not have them.
    """

    Dirty = 0x1
    TransformDirty = 0x2

  Flags = Flag

  class MappingModes(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderImage::MappingModes' of Qt, with the 3 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Normal = Kee[int](0)
    Environment = Kee[int](1)
    LightProbe = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderImage'

  #  What C++ makes a QSSGRenderImage of, unasked, where a QSSGRenderImage is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QSSGRenderImage is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QSSGRenderGraphObject.Type',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderImage, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_parent = Field()
  m_imagePath = Field()
  m_qsgTexture = Field()
  m_rawTextureData = Field()
  m_extensionsSource = Field()
  m_flags = Field()
  m_scale = Field()
  m_pivot = Field()
  m_position = Field()
  m_rotation = Field()
  m_flipU = Field()
  m_flipV = Field()
  m_indexUV = Field()
  m_mappingMode = Field()
  m_format = Field()
  m_generateMipmaps = Field()
  m_textureTransform = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_parent.GET
  def _getM_parent(self) -> Optional[QSSGRenderGraphObject]:
    """
    Reads Qt's data member 'QSSGRenderGraphObject *
    QSSGRenderImage::m_parent'.
    """
    #  reads the data member QSSGRenderGraphObject *
    #      QSSGRenderImage::m_parent
    address = self.uglySide.call('ritual_get_15QSSGRenderImage8m_parent')
    return QSSGRenderGraphObject._cuteAt(address)

  @m_imagePath.GET
  def _getM_imagePath(self) -> QSSGRenderPath:
    """
    Reads Qt's data member 'QSSGRenderPath QSSGRenderImage::m_imagePath' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderImage. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSSGRenderPath QSSGRenderImage::m_imagePath
    address = self.uglySide.call('ritual_get_15QSSGRenderImage11m_imagePath')
    from . import QSSGRenderPath
    return QSSGRenderPath._cuteInside(address, self)

  @m_qsgTexture.GET
  def _getM_qsgTexture(self) -> Optional[QSGTexture]:
    """
    Reads Qt's data member 'QSGTexture * QSSGRenderImage::m_qsgTexture'.
    """
    #  reads the data member QSGTexture * QSSGRenderImage::m_qsgTexture
    address = self.uglySide.call(
        'ritual_get_15QSSGRenderImage12m_qsgTexture',
    )
    from ..QtQuick import QSGTexture
    return QSGTexture._cuteAt(address)

  @m_rawTextureData.GET
  def _getM_rawTextureData(self) -> Optional[QSSGRenderTextureData]:
    """
    Reads Qt's data member 'QSSGRenderTextureData *
    QSSGRenderImage::m_rawTextureData'.
    """
    #  reads the data member QSSGRenderTextureData *
    #      QSSGRenderImage::m_rawTextureData
    address = self.uglySide.call(
        'ritual_get_15QSSGRenderImage16m_rawTextureData',
    )
    from . import QSSGRenderTextureData
    return QSSGRenderTextureData._cuteAt(address)

  @m_extensionsSource.GET
  def _getM_extensionsSource(self) -> Optional[QSSGRenderExtension]:
    """
    Reads Qt's data member 'QSSGRenderExtension *
    QSSGRenderImage::m_extensionsSource'.
    """
    #  reads the data member QSSGRenderExtension *
    #      QSSGRenderImage::m_extensionsSource
    address = self.uglySide.call(
        'ritual_get_15QSSGRenderImage18m_extensionsSource',
    )
    from . import QSSGRenderExtension
    return QSSGRenderExtension._cuteAt(address)

  @m_flags.GET
  def _getM_flags(self) -> Flags:
    """
    Reads Qt's data member 'QSSGRenderImage::Flags QSSGRenderImage::m_flags'.
    """
    #  reads the data member Flags QSSGRenderImage::m_flags
    return QSSGRenderImage.Flags(self.uglySide.call(
        'ritual_get_15QSSGRenderImage7m_flags',
    ))

  @m_scale.GET
  def _getM_scale(self) -> QVector2D:
    """
    Reads Qt's data member 'QVector2D QSSGRenderImage::m_scale' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGRenderImage. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector2D QSSGRenderImage::m_scale
    address = self.uglySide.call('ritual_get_15QSSGRenderImage7m_scale')
    from ..QtGui import QVector2D
    return QVector2D._cuteInside(address, self)

  @m_pivot.GET
  def _getM_pivot(self) -> QVector2D:
    """
    Reads Qt's data member 'QVector2D QSSGRenderImage::m_pivot' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGRenderImage. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector2D QSSGRenderImage::m_pivot
    address = self.uglySide.call('ritual_get_15QSSGRenderImage7m_pivot')
    from ..QtGui import QVector2D
    return QVector2D._cuteInside(address, self)

  @m_position.GET
  def _getM_position(self) -> QVector2D:
    """
    Reads Qt's data member 'QVector2D QSSGRenderImage::m_position' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGRenderImage. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector2D QSSGRenderImage::m_position
    address = self.uglySide.call('ritual_get_15QSSGRenderImage10m_position')
    from ..QtGui import QVector2D
    return QVector2D._cuteInside(address, self)

  @m_rotation.GET
  def _getM_rotation(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderImage::m_rotation'.
    """
    #  reads the data member float QSSGRenderImage::m_rotation
    return self.uglySide.call('ritual_get_15QSSGRenderImage10m_rotation')

  @m_flipU.GET
  def _getM_flipU(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderImage::m_flipU'.
    """
    #  reads the data member bool QSSGRenderImage::m_flipU
    return self.uglySide.call('ritual_get_15QSSGRenderImage7m_flipU')

  @m_flipV.GET
  def _getM_flipV(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderImage::m_flipV'.
    """
    #  reads the data member bool QSSGRenderImage::m_flipV
    return self.uglySide.call('ritual_get_15QSSGRenderImage7m_flipV')

  @m_indexUV.GET
  def _getM_indexUV(self) -> int:
    """
    Reads Qt's data member 'int QSSGRenderImage::m_indexUV'.
    """
    #  reads the data member int QSSGRenderImage::m_indexUV
    return self.uglySide.call('ritual_get_15QSSGRenderImage9m_indexUV')

  @m_mappingMode.GET
  def _getM_mappingMode(self) -> MappingModes:
    """
    Reads Qt's data member 'QSSGRenderImage::MappingModes
    QSSGRenderImage::m_mappingMode'.
    """
    #  reads the data member MappingModes QSSGRenderImage::m_mappingMode
    return QSSGRenderImage.MappingModes(self.uglySide.call(
        'ritual_get_15QSSGRenderImage13m_mappingMode',
    ))

  @m_format.GET
  def _getM_format(self) -> QSSGRenderTextureFormat:
    """
    Reads Qt's data member 'QSSGRenderTextureFormat
    QSSGRenderImage::m_format' in place: what it gives stands for the member
    itself, and a change made through it changes this QSSGRenderImage. It
    keeps this object alive while it is held.
    """
    #  reads the data member QSSGRenderTextureFormat
    #      QSSGRenderImage::m_format
    address = self.uglySide.call('ritual_get_15QSSGRenderImage8m_format')
    from ..QtQuick3DUtils import QSSGRenderTextureFormat
    return QSSGRenderTextureFormat._cuteInside(address, self)

  @m_generateMipmaps.GET
  def _getM_generateMipmaps(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderImage::m_generateMipmaps'.
    """
    #  reads the data member bool QSSGRenderImage::m_generateMipmaps
    return self.uglySide.call(
        'ritual_get_15QSSGRenderImage17m_generateMipmaps',
    )

  @m_textureTransform.GET
  def _getM_textureTransform(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4 QSSGRenderImage::m_textureTransform'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderImage. It keeps this object alive while
    it is held.
    """
    #  reads the data member QMatrix4x4 QSSGRenderImage::m_textureTransform
    address = self.uglySide.call(
        'ritual_get_15QSSGRenderImage18m_textureTransform',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  def isImageTransformIdentity(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderImage::isImageTransformIdentity() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderimage.html#isImageTransformIdentity
    """
    #  bool QSSGRenderImage::isImageTransformIdentity() const
    return self.uglySide.call(
        'ritual_ZNK15QSSGRenderImage24isImageTransformIdentityEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_parent.SET
  def _setM_parent(self, value: QSSGRenderGraphObject) -> None:
    """
    Writes Qt's data member 'QSSGRenderGraphObject *
    QSSGRenderImage::m_parent'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, (QSSGRenderGraphObject, NoneType)):
      raise TypeException('m_parent', value, QSSGRenderGraphObject, NoneType)
    #  writes the data member QSSGRenderGraphObject *
    #      QSSGRenderImage::m_parent
    self.uglySide.call(
        'ritual_set_15QSSGRenderImage8m_parent', self._addressOf(value),
    )

  @m_imagePath.SET
  def _setM_imagePath(self, value: QSSGRenderPath) -> None:
    """
    Writes Qt's data member 'QSSGRenderPath QSSGRenderImage::m_imagePath'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRenderPath
    if not isinstance(value, QSSGRenderPath):
      raise TypeException('m_imagePath', value, QSSGRenderPath)
    #  writes the data member QSSGRenderPath QSSGRenderImage::m_imagePath
    self.uglySide.call(
        'ritual_set_15QSSGRenderImage11m_imagePath', self._valueOf(value),
    )

  @m_qsgTexture.SET
  def _setM_qsgTexture(self, value: QSGTexture) -> None:
    """
    Writes Qt's data member 'QSGTexture * QSSGRenderImage::m_qsgTexture'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QSGTexture
    if not isinstance(value, (QSGTexture, NoneType)):
      raise TypeException('m_qsgTexture', value, QSGTexture, NoneType)
    #  writes the data member QSGTexture * QSSGRenderImage::m_qsgTexture
    self.uglySide.call(
        'ritual_set_15QSSGRenderImage12m_qsgTexture', self._addressOf(value),
    )

  @m_rawTextureData.SET
  def _setM_rawTextureData(self, value: QSSGRenderTextureData) -> None:
    """
    Writes Qt's data member 'QSSGRenderTextureData *
    QSSGRenderImage::m_rawTextureData'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRenderTextureData
    if not isinstance(value, (QSSGRenderTextureData, NoneType)):
      raise TypeException(
          'm_rawTextureData', value, QSSGRenderTextureData, NoneType)
    #  writes the data member QSSGRenderTextureData *
    #      QSSGRenderImage::m_rawTextureData
    self.uglySide.call(
        'ritual_set_15QSSGRenderImage16m_rawTextureData',
        self._addressOf(value),
    )

  @m_extensionsSource.SET
  def _setM_extensionsSource(self, value: QSSGRenderExtension) -> None:
    """
    Writes Qt's data member 'QSSGRenderExtension *
    QSSGRenderImage::m_extensionsSource'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSSGRenderExtension
    if not isinstance(value, (QSSGRenderExtension, NoneType)):
      raise TypeException(
          'm_extensionsSource', value, QSSGRenderExtension, NoneType)
    #  writes the data member QSSGRenderExtension *
    #      QSSGRenderImage::m_extensionsSource
    self.uglySide.call(
        'ritual_set_15QSSGRenderImage18m_extensionsSource',
        self._addressOf(value),
    )

  @m_flags.SET
  def _setM_flags(self, value: Flags) -> None:
    """
    Writes Qt's data member 'QSSGRenderImage::Flags
    QSSGRenderImage::m_flags'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderImage.Flags):
      raise TypeException('m_flags', value, QSSGRenderImage.Flags)
    #  writes the data member Flags QSSGRenderImage::m_flags
    self.uglySide.call('ritual_set_15QSSGRenderImage7m_flags', value.value)

  @m_scale.SET
  def _setM_scale(self, value: QVector2D) -> None:
    """
    Writes Qt's data member 'QVector2D QSSGRenderImage::m_scale'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector2D
    if not isinstance(value, QVector2D):
      raise TypeException('m_scale', value, QVector2D)
    #  writes the data member QVector2D QSSGRenderImage::m_scale
    self.uglySide.call(
        'ritual_set_15QSSGRenderImage7m_scale', self._valueOf(value),
    )

  @m_pivot.SET
  def _setM_pivot(self, value: QVector2D) -> None:
    """
    Writes Qt's data member 'QVector2D QSSGRenderImage::m_pivot'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector2D
    if not isinstance(value, QVector2D):
      raise TypeException('m_pivot', value, QVector2D)
    #  writes the data member QVector2D QSSGRenderImage::m_pivot
    self.uglySide.call(
        'ritual_set_15QSSGRenderImage7m_pivot', self._valueOf(value),
    )

  @m_position.SET
  def _setM_position(self, value: QVector2D) -> None:
    """
    Writes Qt's data member 'QVector2D QSSGRenderImage::m_position'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector2D
    if not isinstance(value, QVector2D):
      raise TypeException('m_position', value, QVector2D)
    #  writes the data member QVector2D QSSGRenderImage::m_position
    self.uglySide.call(
        'ritual_set_15QSSGRenderImage10m_position', self._valueOf(value),
    )

  @m_rotation.SET
  def _setM_rotation(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderImage::m_rotation'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_rotation', value, int, float)
    #  writes the data member float QSSGRenderImage::m_rotation
    self.uglySide.call('ritual_set_15QSSGRenderImage10m_rotation', value)

  @m_flipU.SET
  def _setM_flipU(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderImage::m_flipU'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_flipU', value, bool)
    #  writes the data member bool QSSGRenderImage::m_flipU
    self.uglySide.call('ritual_set_15QSSGRenderImage7m_flipU', value)

  @m_flipV.SET
  def _setM_flipV(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderImage::m_flipV'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_flipV', value, bool)
    #  writes the data member bool QSSGRenderImage::m_flipV
    self.uglySide.call('ritual_set_15QSSGRenderImage7m_flipV', value)

  @m_indexUV.SET
  def _setM_indexUV(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRenderImage::m_indexUV'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_indexUV', value, int)
    #  writes the data member int QSSGRenderImage::m_indexUV
    self.uglySide.call('ritual_set_15QSSGRenderImage9m_indexUV', value)

  @m_mappingMode.SET
  def _setM_mappingMode(self, value: MappingModes) -> None:
    """
    Writes Qt's data member 'QSSGRenderImage::MappingModes
    QSSGRenderImage::m_mappingMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderImage.MappingModes):
      raise TypeException(
          'm_mappingMode', value, QSSGRenderImage.MappingModes)
    #  writes the data member MappingModes QSSGRenderImage::m_mappingMode
    self.uglySide.call(
        'ritual_set_15QSSGRenderImage13m_mappingMode', value.value,
    )

  @m_format.SET
  def _setM_format(self, value: QSSGRenderTextureFormat) -> None:
    """
    Writes Qt's data member 'QSSGRenderTextureFormat
    QSSGRenderImage::m_format'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from ..QtQuick3DUtils import QSSGRenderTextureFormat
    if not isinstance(value, QSSGRenderTextureFormat):
      raise TypeException('m_format', value, QSSGRenderTextureFormat)
    #  writes the data member QSSGRenderTextureFormat
    #      QSSGRenderImage::m_format
    self.uglySide.call(
        'ritual_set_15QSSGRenderImage8m_format', self._valueOf(value),
    )

  @m_generateMipmaps.SET
  def _setM_generateMipmaps(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderImage::m_generateMipmaps'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_generateMipmaps', value, bool)
    #  writes the data member bool QSSGRenderImage::m_generateMipmaps
    self.uglySide.call(
        'ritual_set_15QSSGRenderImage17m_generateMipmaps', value,
    )

  @m_textureTransform.SET
  def _setM_textureTransform(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4 QSSGRenderImage::m_textureTransform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('m_textureTransform', value, QMatrix4x4)
    #  writes the data member QMatrix4x4 QSSGRenderImage::m_textureTransform
    self.uglySide.call(
        'ritual_set_15QSSGRenderImage18m_textureTransform',
        self._valueOf(value),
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
  @overload(QSSGRenderGraphObject.Type)
  def __init__(
      self,
      type: QSSGRenderGraphObject.Type = QSSGRenderGraphObject.Type.Image2D,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderImage::QSSGRenderImage(QSSGRenderGraphObject::Type type)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderimage.html#QSSGRenderImage

    Parameters
    ----------

    type : QSSGRenderGraphObject.Type
      Passed on as its number. May be left out, as in Qt: it is then
      QSSGRenderGraphObject.Type.Image2D.
    """
    #  QSSGRenderImage::QSSGRenderImage(QSSGRenderGraphObject::Type type)
    self._noteCreation(QSSGRenderImage, lambda: Rituals.call(
        'ritual_ZN15QSSGRenderImageC1EN21QSSGRenderGraphObject4TypeE',
        type.value,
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

  def clearDirty(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderImage::clearDirty()'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderimage.html#clearDirty
    """
    #  bool QSSGRenderImage::clearDirty()
    return self.uglySide.call('ritual_ZN15QSSGRenderImage10clearDirtyEv')

  def calculateTextureTransform(self) -> None:
    """
    Calls Qt's 'void QSSGRenderImage::calculateTextureTransform()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderimage.html#calculateTextureTransform
    """
    #  void QSSGRenderImage::calculateTextureTransform()
    self.uglySide.call(
        'ritual_ZN15QSSGRenderImage25calculateTextureTransformEv',
    )
