"""
QQuick3DTexture binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dtexture_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuick3DTexture to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QMetaObject, QObject
from ..QtQuick import QQuickItemChangeListener
from . import QQuick3DObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRectF, QUrl
  from ..QtQuick import QQuickGeometryChange, QQuickItem, QQuickWindow
  from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject, QSSGRenderImage
  from . import QQuick3DObjectPrivate, QQuick3DRenderExtension
  from . import QQuick3DTextureData, QQuick3DTextureInternalChange
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuick3DObjectPrivate = WAIT['QQuick3DObjectPrivate']
  QQuick3DRenderExtension = WAIT['QQuick3DRenderExtension']
  QQuick3DTextureData = WAIT['QQuick3DTextureData']
  QQuick3DTextureInternalChange = WAIT['QQuick3DTextureInternalChange']
  QQuickGeometryChange = WAIT['QQuickGeometryChange']
  QQuickItem = WAIT['QQuickItem']
  QQuickWindow = WAIT['QQuickWindow']
  QRectF = WAIT['QRectF']
  QSSGRenderGraphObject = WAIT['QSSGRenderGraphObject']
  QSSGRenderImage = WAIT['QSSGRenderImage']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DTexture(QQuick3DObject, QQuickItemChangeListener):
  """
  The cute side of Qt's QQuick3DTexture: a plain Python object standing in
  front of one C++ QQuick3DTexture.

  It is built on the cute 'QQuick3DObject', as Qt's QQuick3DTexture is built
  on Qt's QQuick3DObject, and has everything that class has. It is built on
  the cute 'QQuickItemChangeListener' as well, as Qt's QQuick3DTexture is
  built on Qt's QQuickItemChangeListener too, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's QQuick3DTexture that has a ritual and that Python
  can call so far, 83 names in all: 'metaObject', 'tr', 'source',
  'sourceItem', 'scaleU', 'scaleV', 'mappingMode', 'horizontalTiling',
  'verticalTiling', 'depthTiling', 'rotationUV', 'positionU', 'positionV',
  'pivotU', 'pivotV', 'flipU', 'flipV', 'indexUV', 'magFilter', 'minFilter',
  'mipFilter', 'textureData', 'generateMipmaps', 'autoOrientation',
  'getRenderImage', 'textureProvider', 'setTextureProvider', 'hasSourceData',
  'setSource', 'setSourceItem', 'setScaleU', 'setScaleV', 'setMappingMode',
  'setHorizontalTiling', 'setVerticalTiling', 'setDepthTiling',
  'setRotationUV', 'setPositionU', 'setPositionV', 'setPivotU', 'setPivotV',
  'setFlipU', 'setFlipV', 'setIndexUV', 'setMagFilter', 'setMinFilter',
  'setMipFilter', 'setTextureData', 'setGenerateMipmaps',
  'setAutoOrientation', 'sourceChanged', 'sourceItemChanged',
  'scaleUChanged', 'scaleVChanged', 'mappingModeChanged',
  'horizontalTilingChanged', 'verticalTilingChanged', 'depthTilingChanged',
  'rotationUVChanged', 'positionUChanged', 'positionVChanged',
  'pivotUChanged', 'pivotVChanged', 'flipUChanged', 'flipVChanged',
  'indexUVChanged', 'magFilterChanged', 'minFilterChanged',
  'mipFilterChanged', 'textureDataChanged', 'generateMipmapsChanged',
  'autoOrientationChanged', 'textureProviderChanged',
  'textureInternalChange', 'updateSpatialNode', 'markAllDirty', 'itemChange',
  'itemGeometryChanged', 'sourceItemDestroyed', 'sourceItemWindowChanged',
  'markDirty', 'trySetSourceParent', 'effectiveFlipV'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's QQuick3DTexture
  that Python can read are attributes, 34 in all: 'm_source', 'm_sourceItem',
  'm_sourceItemReparented', 'm_sourceItemRefed', 'm_layer', 'm_scaleU',
  'm_scaleV', 'm_mappingMode', 'm_tilingModeHorizontal',
  'm_tilingModeVertical', 'm_tilingModeDepth', 'm_rotationUV', 'm_positionU',
  'm_positionV', 'm_pivotU', 'm_pivotV', 'm_flipU', 'm_flipV', 'm_indexUV',
  'm_magFilter', 'm_minFilter', 'm_mipFilter', 'm_dirtyFlags',
  'm_textureProviderConnection', 'm_textureUpdateConnection',
  'm_sceneManagerForLayer', 'm_sceneManagerWindowChangeConnection',
  'm_initializedSourceItem', 'm_initializedSourceItemSize',
  'm_textureDataConnection', 'm_textureData', 'm_generateMipmaps',
  'm_autoOrientation', 'm_renderExtension'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DTexture::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QQuick3DTexture::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DTexture::~QQuick3DTexture()': the destructor: Python never
    removes a C++ QQuick3DTexture.

  What has no ritual
  ------------------

  2 of the 90 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DTexture is created at the first use, not by
    'QQuick3DTexture(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DTexture.
  - Qt tells when it has removed the C++ QQuick3DTexture. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QQuick3DTexture, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class DirtyFlag(CuteFlags, scoped=True):
    """
    The flags enum 'QQuick3DTexture::DirtyFlag' of Qt, with the 8 names Qt
    gives in it. Qt names the type of its combinations
    'QQuick3DTexture::DirtyFlags'. C++ keeps these names inside the enum, so
    the class that holds the enum does not have them.
    """

    TransformDirty = 0x1
    SourceDirty = 0x2
    IndexUVDirty = 0x4
    TextureDataDirty = 0x8
    SamplerDirty = 0x10
    SourceItemDirty = 0x20
    FlipVDirty = 0x40
    ExtensionDirty = 0x80

  DirtyFlags = DirtyFlag

  class Filter(CuteNum):
    """
    The enum 'QQuick3DTexture::Filter' of Qt, with the 3 names Qt gives in
    it.
    """

    NULL = Kee[int](0)
    Nearest = Kee[int](1)
    Linear = Kee[int](2)

  class MappingMode(CuteNum):
    """
    The enum 'QQuick3DTexture::MappingMode' of Qt, with the 3 names Qt gives
    in it.
    """

    UV = Kee[int](0)
    Environment = Kee[int](1)
    LightProbe = Kee[int](2)

  class TilingMode(CuteNum):
    """
    The enum 'QQuick3DTexture::TilingMode' of Qt, with the 3 names Qt gives
    in it.
    """

    ClampToEdge = Kee[int](1)
    MirroredRepeat = Kee[int](2)
    Repeat = Kee[int](3)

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
    Calls Qt's 'QString QQuick3DTexture::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#tr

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
    #  QString QQuick3DTexture::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN15QQuick3DTexture2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DTexture'
  #  The signals Qt declares in QQuick3DTexture, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'sourceChanged', 'sourceItemChanged', 'scaleUChanged', 'scaleVChanged',
      'mappingModeChanged', 'horizontalTilingChanged',
      'verticalTilingChanged', 'depthTilingChanged', 'rotationUVChanged',
      'positionUChanged', 'positionVChanged', 'pivotUChanged',
      'pivotVChanged', 'flipUChanged', 'flipVChanged', 'indexUVChanged',
      'magFilterChanged', 'minFilterChanged', 'mipFilterChanged',
      'textureDataChanged', 'generateMipmapsChanged',
      'autoOrientationChanged', 'textureProviderChanged',
      'textureInternalChange',
  )

  #  Qt's QQuick3DTexture is built on more than one class. The part of a C++
  #  QQuick3DTexture that belongs to a class after the first begins somewhere
  #  inside the object, and the ritual named for that class gives where; see
  #  'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QQuickItemChangeListener':
          'ritual_cast_QQuick3DTexture_QQuickItemChangeListener',
  }

  #  A C++ QQuick3DTexture Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DTexture'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DTexture, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_source = Field()
  m_sourceItem = Field()
  m_sourceItemReparented = Field()
  m_sourceItemRefed = Field()
  m_layer = Field()
  m_scaleU = Field()
  m_scaleV = Field()
  m_mappingMode = Field()
  m_tilingModeHorizontal = Field()
  m_tilingModeVertical = Field()
  m_tilingModeDepth = Field()
  m_rotationUV = Field()
  m_positionU = Field()
  m_positionV = Field()
  m_pivotU = Field()
  m_pivotV = Field()
  m_flipU = Field()
  m_flipV = Field()
  m_indexUV = Field()
  m_magFilter = Field()
  m_minFilter = Field()
  m_mipFilter = Field()
  m_dirtyFlags = Field()
  m_textureProviderConnection = Field()
  m_textureUpdateConnection = Field()
  m_sceneManagerForLayer = Field()
  m_sceneManagerWindowChangeConnection = Field()
  m_initializedSourceItem = Field()
  m_initializedSourceItemSize = Field()
  m_textureDataConnection = Field()
  m_textureData = Field()
  m_generateMipmaps = Field()
  m_autoOrientation = Field()
  m_renderExtension = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.GET
  def _getM_source(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQuick3DTexture::m_source' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuick3DTexture. It keeps this object alive while it is held.
    """
    #  reads the data member QUrl QQuick3DTexture::m_source
    address = self.uglySide.call('ritual_get_15QQuick3DTexture8m_source')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_sourceItem.GET
  def _getM_sourceItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQuick3DTexture::m_sourceItem'.
    """
    #  reads the data member QQuickItem * QQuick3DTexture::m_sourceItem
    address = self.uglySide.call(
        'ritual_get_15QQuick3DTexture12m_sourceItem',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @m_sourceItemReparented.GET
  def _getM_sourceItemReparented(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DTexture::m_sourceItemReparented'.
    """
    #  reads the data member bool QQuick3DTexture::m_sourceItemReparented
    return self.uglySide.call(
        'ritual_get_15QQuick3DTexture22m_sourceItemReparented',
    )

  @m_sourceItemRefed.GET
  def _getM_sourceItemRefed(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DTexture::m_sourceItemRefed'.
    """
    #  reads the data member bool QQuick3DTexture::m_sourceItemRefed
    return self.uglySide.call(
        'ritual_get_15QQuick3DTexture17m_sourceItemRefed',
    )

  @m_layer.GET
  def _getM_layer(self) -> Optional[QSGLayer]:
    """
    Reads Qt's data member 'QSGLayer * QQuick3DTexture::m_layer'.
    """
    #  reads the data member QSGLayer * QQuick3DTexture::m_layer
    address = self.uglySide.call('ritual_get_15QQuick3DTexture7m_layer')
    from ..QtQuick import QSGLayer
    return QSGLayer._cuteAt(address)

  @m_scaleU.GET
  def _getM_scaleU(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DTexture::m_scaleU'.
    """
    #  reads the data member float QQuick3DTexture::m_scaleU
    return self.uglySide.call('ritual_get_15QQuick3DTexture8m_scaleU')

  @m_scaleV.GET
  def _getM_scaleV(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DTexture::m_scaleV'.
    """
    #  reads the data member float QQuick3DTexture::m_scaleV
    return self.uglySide.call('ritual_get_15QQuick3DTexture8m_scaleV')

  @m_mappingMode.GET
  def _getM_mappingMode(self) -> MappingMode:
    """
    Reads Qt's data member 'QQuick3DTexture::MappingMode
    QQuick3DTexture::m_mappingMode'.
    """
    #  reads the data member MappingMode QQuick3DTexture::m_mappingMode
    return QQuick3DTexture.MappingMode(self.uglySide.call(
        'ritual_get_15QQuick3DTexture13m_mappingMode',
    ))

  @m_tilingModeHorizontal.GET
  def _getM_tilingModeHorizontal(self) -> TilingMode:
    """
    Reads Qt's data member 'QQuick3DTexture::TilingMode
    QQuick3DTexture::m_tilingModeHorizontal'.
    """
    #  reads the data member TilingMode
    #      QQuick3DTexture::m_tilingModeHorizontal
    return QQuick3DTexture.TilingMode(self.uglySide.call(
        'ritual_get_15QQuick3DTexture22m_tilingModeHorizontal',
    ))

  @m_tilingModeVertical.GET
  def _getM_tilingModeVertical(self) -> TilingMode:
    """
    Reads Qt's data member 'QQuick3DTexture::TilingMode
    QQuick3DTexture::m_tilingModeVertical'.
    """
    #  reads the data member TilingMode QQuick3DTexture::m_tilingModeVertical
    return QQuick3DTexture.TilingMode(self.uglySide.call(
        'ritual_get_15QQuick3DTexture20m_tilingModeVertical',
    ))

  @m_tilingModeDepth.GET
  def _getM_tilingModeDepth(self) -> TilingMode:
    """
    Reads Qt's data member 'QQuick3DTexture::TilingMode
    QQuick3DTexture::m_tilingModeDepth'.
    """
    #  reads the data member TilingMode QQuick3DTexture::m_tilingModeDepth
    return QQuick3DTexture.TilingMode(self.uglySide.call(
        'ritual_get_15QQuick3DTexture17m_tilingModeDepth',
    ))

  @m_rotationUV.GET
  def _getM_rotationUV(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DTexture::m_rotationUV'.
    """
    #  reads the data member float QQuick3DTexture::m_rotationUV
    return self.uglySide.call('ritual_get_15QQuick3DTexture12m_rotationUV')

  @m_positionU.GET
  def _getM_positionU(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DTexture::m_positionU'.
    """
    #  reads the data member float QQuick3DTexture::m_positionU
    return self.uglySide.call('ritual_get_15QQuick3DTexture11m_positionU')

  @m_positionV.GET
  def _getM_positionV(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DTexture::m_positionV'.
    """
    #  reads the data member float QQuick3DTexture::m_positionV
    return self.uglySide.call('ritual_get_15QQuick3DTexture11m_positionV')

  @m_pivotU.GET
  def _getM_pivotU(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DTexture::m_pivotU'.
    """
    #  reads the data member float QQuick3DTexture::m_pivotU
    return self.uglySide.call('ritual_get_15QQuick3DTexture8m_pivotU')

  @m_pivotV.GET
  def _getM_pivotV(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DTexture::m_pivotV'.
    """
    #  reads the data member float QQuick3DTexture::m_pivotV
    return self.uglySide.call('ritual_get_15QQuick3DTexture8m_pivotV')

  @m_flipU.GET
  def _getM_flipU(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DTexture::m_flipU'.
    """
    #  reads the data member bool QQuick3DTexture::m_flipU
    return self.uglySide.call('ritual_get_15QQuick3DTexture7m_flipU')

  @m_flipV.GET
  def _getM_flipV(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DTexture::m_flipV'.
    """
    #  reads the data member bool QQuick3DTexture::m_flipV
    return self.uglySide.call('ritual_get_15QQuick3DTexture7m_flipV')

  @m_indexUV.GET
  def _getM_indexUV(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DTexture::m_indexUV'.
    """
    #  reads the data member int QQuick3DTexture::m_indexUV
    return self.uglySide.call('ritual_get_15QQuick3DTexture9m_indexUV')

  @m_magFilter.GET
  def _getM_magFilter(self) -> Filter:
    """
    Reads Qt's data member 'QQuick3DTexture::Filter
    QQuick3DTexture::m_magFilter'.
    """
    #  reads the data member Filter QQuick3DTexture::m_magFilter
    return QQuick3DTexture.Filter(self.uglySide.call(
        'ritual_get_15QQuick3DTexture11m_magFilter',
    ))

  @m_minFilter.GET
  def _getM_minFilter(self) -> Filter:
    """
    Reads Qt's data member 'QQuick3DTexture::Filter
    QQuick3DTexture::m_minFilter'.
    """
    #  reads the data member Filter QQuick3DTexture::m_minFilter
    return QQuick3DTexture.Filter(self.uglySide.call(
        'ritual_get_15QQuick3DTexture11m_minFilter',
    ))

  @m_mipFilter.GET
  def _getM_mipFilter(self) -> Filter:
    """
    Reads Qt's data member 'QQuick3DTexture::Filter
    QQuick3DTexture::m_mipFilter'.
    """
    #  reads the data member Filter QQuick3DTexture::m_mipFilter
    return QQuick3DTexture.Filter(self.uglySide.call(
        'ritual_get_15QQuick3DTexture11m_mipFilter',
    ))

  @m_dirtyFlags.GET
  def _getM_dirtyFlags(self) -> DirtyFlags:
    """
    Reads Qt's data member 'QQuick3DTexture::DirtyFlags
    QQuick3DTexture::m_dirtyFlags'.
    """
    #  reads the data member DirtyFlags QQuick3DTexture::m_dirtyFlags
    return QQuick3DTexture.DirtyFlags(self.uglySide.call(
        'ritual_get_15QQuick3DTexture12m_dirtyFlags',
    ))

  @m_textureProviderConnection.GET
  def _getM_textureProviderConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    QQuick3DTexture::m_textureProviderConnection' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DTexture. It keeps this object alive while it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      QQuick3DTexture::m_textureProviderConnection
    address = self.uglySide.call(
        'ritual_get_15QQuick3DTexture27m_textureProviderConnection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  @m_textureUpdateConnection.GET
  def _getM_textureUpdateConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    QQuick3DTexture::m_textureUpdateConnection' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DTexture. It keeps this object alive while it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      QQuick3DTexture::m_textureUpdateConnection
    address = self.uglySide.call(
        'ritual_get_15QQuick3DTexture25m_textureUpdateConnection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  @m_sceneManagerForLayer.GET
  def _getM_sceneManagerForLayer(self) -> Optional[QQuick3DSceneManager]:
    """
    Reads Qt's data member 'QQuick3DSceneManager *
    QQuick3DTexture::m_sceneManagerForLayer'.
    """
    #  reads the data member QQuick3DSceneManager *
    #      QQuick3DTexture::m_sceneManagerForLayer
    address = self.uglySide.call(
        'ritual_get_15QQuick3DTexture22m_sceneManagerForLayer',
    )
    from . import QQuick3DSceneManager
    return QQuick3DSceneManager._cuteAt(address)

  @m_sceneManagerWindowChangeConnection.GET
  def _getM_sceneManagerWindowChangeConnection(
      self,
  ) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    QQuick3DTexture::m_sceneManagerWindowChangeConnection' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuick3DTexture. It keeps this object alive while it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      QQuick3DTexture::m_sceneManagerWindowChangeConnection
    address = self.uglySide.call(
        'ritual_get_15QQuick3DTexture36m_sceneManagerWindowChangeConnection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  @m_initializedSourceItem.GET
  def _getM_initializedSourceItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuick3DTexture::m_initializedSourceItem'.
    """
    #  reads the data member QQuickItem *
    #      QQuick3DTexture::m_initializedSourceItem
    address = self.uglySide.call(
        'ritual_get_15QQuick3DTexture23m_initializedSourceItem',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @m_initializedSourceItemSize.GET
  def _getM_initializedSourceItemSize(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF
    QQuick3DTexture::m_initializedSourceItemSize' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DTexture. It keeps this object alive while it is held.
    """
    #  reads the data member QSizeF
    #      QQuick3DTexture::m_initializedSourceItemSize
    address = self.uglySide.call(
        'ritual_get_15QQuick3DTexture27m_initializedSourceItemSize',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  @m_textureDataConnection.GET
  def _getM_textureDataConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    QQuick3DTexture::m_textureDataConnection' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuick3DTexture. It keeps this object alive while it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      QQuick3DTexture::m_textureDataConnection
    address = self.uglySide.call(
        'ritual_get_15QQuick3DTexture23m_textureDataConnection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  @m_textureData.GET
  def _getM_textureData(self) -> Optional[QQuick3DTextureData]:
    """
    Reads Qt's data member 'QQuick3DTextureData *
    QQuick3DTexture::m_textureData'.
    """
    #  reads the data member QQuick3DTextureData *
    #      QQuick3DTexture::m_textureData
    address = self.uglySide.call(
        'ritual_get_15QQuick3DTexture13m_textureData',
    )
    from . import QQuick3DTextureData
    return QQuick3DTextureData._cuteAt(address)

  @m_generateMipmaps.GET
  def _getM_generateMipmaps(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DTexture::m_generateMipmaps'.
    """
    #  reads the data member bool QQuick3DTexture::m_generateMipmaps
    return self.uglySide.call(
        'ritual_get_15QQuick3DTexture17m_generateMipmaps',
    )

  @m_autoOrientation.GET
  def _getM_autoOrientation(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DTexture::m_autoOrientation'.
    """
    #  reads the data member bool QQuick3DTexture::m_autoOrientation
    return self.uglySide.call(
        'ritual_get_15QQuick3DTexture17m_autoOrientation',
    )

  @m_renderExtension.GET
  def _getM_renderExtension(self) -> Optional[QQuick3DRenderExtension]:
    """
    Reads Qt's data member 'QQuick3DRenderExtension *
    QQuick3DTexture::m_renderExtension'.
    """
    #  reads the data member QQuick3DRenderExtension *
    #      QQuick3DTexture::m_renderExtension
    address = self.uglySide.call(
        'ritual_get_15QQuick3DTexture17m_renderExtension',
    )
    from . import QQuick3DRenderExtension
    return QQuick3DRenderExtension._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DTexture::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DTexture::metaObject() const
    address = self.uglySide.call('ritual_ZNK15QQuick3DTexture10metaObjectEv')
    return QMetaObject._cuteAt(address)

  def source(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQuick3DTexture::source() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#source

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQuick3DTexture::source() const
    address = self.uglySide.call('ritual_ZNK15QQuick3DTexture6sourceEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def sourceItem(self) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QQuick3DTexture::sourceItem() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#sourceItem

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuick3DTexture::sourceItem() const
    address = self.uglySide.call('ritual_ZNK15QQuick3DTexture10sourceItemEv')
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  def scaleU(self) -> float:
    """
    Calls Qt's 'float QQuick3DTexture::scaleU() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#scaleU
    """
    #  float QQuick3DTexture::scaleU() const
    return self.uglySide.call('ritual_ZNK15QQuick3DTexture6scaleUEv')

  def scaleV(self) -> float:
    """
    Calls Qt's 'float QQuick3DTexture::scaleV() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#scaleV
    """
    #  float QQuick3DTexture::scaleV() const
    return self.uglySide.call('ritual_ZNK15QQuick3DTexture6scaleVEv')

  def mappingMode(self) -> MappingMode:
    """
    Calls Qt's 'MappingMode QQuick3DTexture::mappingMode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#mappingMode

    Returns
    -------

    MappingMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'MappingMode(number)'
      gives.
    """
    #  MappingMode QQuick3DTexture::mappingMode() const
    return QQuick3DTexture.MappingMode(self.uglySide.call(
        'ritual_ZNK15QQuick3DTexture11mappingModeEv',
    ))

  def horizontalTiling(self) -> TilingMode:
    """
    Calls Qt's 'TilingMode QQuick3DTexture::horizontalTiling() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#horizontalTiling

    Returns
    -------

    TilingMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'TilingMode(number)'
      gives.
    """
    #  TilingMode QQuick3DTexture::horizontalTiling() const
    return QQuick3DTexture.TilingMode(self.uglySide.call(
        'ritual_ZNK15QQuick3DTexture16horizontalTilingEv',
    ))

  def verticalTiling(self) -> TilingMode:
    """
    Calls Qt's 'TilingMode QQuick3DTexture::verticalTiling() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#verticalTiling

    Returns
    -------

    TilingMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'TilingMode(number)'
      gives.
    """
    #  TilingMode QQuick3DTexture::verticalTiling() const
    return QQuick3DTexture.TilingMode(self.uglySide.call(
        'ritual_ZNK15QQuick3DTexture14verticalTilingEv',
    ))

  def depthTiling(self) -> TilingMode:
    """
    Calls Qt's 'TilingMode QQuick3DTexture::depthTiling() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#depthTiling

    Returns
    -------

    TilingMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'TilingMode(number)'
      gives.
    """
    #  TilingMode QQuick3DTexture::depthTiling() const
    return QQuick3DTexture.TilingMode(self.uglySide.call(
        'ritual_ZNK15QQuick3DTexture11depthTilingEv',
    ))

  def rotationUV(self) -> float:
    """
    Calls Qt's 'float QQuick3DTexture::rotationUV() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#rotationUV
    """
    #  float QQuick3DTexture::rotationUV() const
    return self.uglySide.call('ritual_ZNK15QQuick3DTexture10rotationUVEv')

  def positionU(self) -> float:
    """
    Calls Qt's 'float QQuick3DTexture::positionU() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#positionU
    """
    #  float QQuick3DTexture::positionU() const
    return self.uglySide.call('ritual_ZNK15QQuick3DTexture9positionUEv')

  def positionV(self) -> float:
    """
    Calls Qt's 'float QQuick3DTexture::positionV() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#positionV
    """
    #  float QQuick3DTexture::positionV() const
    return self.uglySide.call('ritual_ZNK15QQuick3DTexture9positionVEv')

  def pivotU(self) -> float:
    """
    Calls Qt's 'float QQuick3DTexture::pivotU() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#pivotU
    """
    #  float QQuick3DTexture::pivotU() const
    return self.uglySide.call('ritual_ZNK15QQuick3DTexture6pivotUEv')

  def pivotV(self) -> float:
    """
    Calls Qt's 'float QQuick3DTexture::pivotV() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#pivotV
    """
    #  float QQuick3DTexture::pivotV() const
    return self.uglySide.call('ritual_ZNK15QQuick3DTexture6pivotVEv')

  def flipU(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DTexture::flipU() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#flipU
    """
    #  bool QQuick3DTexture::flipU() const
    return self.uglySide.call('ritual_ZNK15QQuick3DTexture5flipUEv')

  def flipV(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DTexture::flipV() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#flipV
    """
    #  bool QQuick3DTexture::flipV() const
    return self.uglySide.call('ritual_ZNK15QQuick3DTexture5flipVEv')

  def indexUV(self) -> int:
    """
    Calls Qt's 'int QQuick3DTexture::indexUV() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#indexUV
    """
    #  int QQuick3DTexture::indexUV() const
    return self.uglySide.call('ritual_ZNK15QQuick3DTexture7indexUVEv')

  def magFilter(self) -> Filter:
    """
    Calls Qt's 'Filter QQuick3DTexture::magFilter() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#magFilter

    Returns
    -------

    Filter
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Filter(number)' gives.
    """
    #  Filter QQuick3DTexture::magFilter() const
    return QQuick3DTexture.Filter(self.uglySide.call(
        'ritual_ZNK15QQuick3DTexture9magFilterEv',
    ))

  def minFilter(self) -> Filter:
    """
    Calls Qt's 'Filter QQuick3DTexture::minFilter() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#minFilter

    Returns
    -------

    Filter
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Filter(number)' gives.
    """
    #  Filter QQuick3DTexture::minFilter() const
    return QQuick3DTexture.Filter(self.uglySide.call(
        'ritual_ZNK15QQuick3DTexture9minFilterEv',
    ))

  def mipFilter(self) -> Filter:
    """
    Calls Qt's 'Filter QQuick3DTexture::mipFilter() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#mipFilter

    Returns
    -------

    Filter
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Filter(number)' gives.
    """
    #  Filter QQuick3DTexture::mipFilter() const
    return QQuick3DTexture.Filter(self.uglySide.call(
        'ritual_ZNK15QQuick3DTexture9mipFilterEv',
    ))

  def textureData(self) -> Optional[QQuick3DTextureData]:
    """
    Calls Qt's 'QQuick3DTextureData *QQuick3DTexture::textureData() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#textureData

    Returns
    -------

    Optional[QQuick3DTextureData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DTextureData *QQuick3DTexture::textureData() const
    address = self.uglySide.call(
        'ritual_ZNK15QQuick3DTexture11textureDataEv',
    )
    from . import QQuick3DTextureData
    return QQuick3DTextureData._cuteAt(address)

  def generateMipmaps(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DTexture::generateMipmaps() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#generateMipmaps
    """
    #  bool QQuick3DTexture::generateMipmaps() const
    return self.uglySide.call(
        'ritual_ZNK15QQuick3DTexture15generateMipmapsEv',
    )

  def autoOrientation(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DTexture::autoOrientation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#autoOrientation
    """
    #  bool QQuick3DTexture::autoOrientation() const
    return self.uglySide.call(
        'ritual_ZNK15QQuick3DTexture15autoOrientationEv',
    )

  def textureProvider(self) -> Optional[QQuick3DRenderExtension]:
    """
    Calls Qt's 'QQuick3DRenderExtension *QQuick3DTexture::textureProvider()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#textureProvider

    Returns
    -------

    Optional[QQuick3DRenderExtension]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DRenderExtension *QQuick3DTexture::textureProvider() const
    address = self.uglySide.call(
        'ritual_ZNK15QQuick3DTexture15textureProviderEv',
    )
    from . import QQuick3DRenderExtension
    return QQuick3DRenderExtension._cuteAt(address)

  def hasSourceData(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DTexture::hasSourceData() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#hasSourceData
    """
    #  bool QQuick3DTexture::hasSourceData() const
    return self.uglySide.call('ritual_ZNK15QQuick3DTexture13hasSourceDataEv')

  @overload(QSSGRenderImage)
  def effectiveFlipV(self, imageNode: QSSGRenderImage) -> bool:
    """
    Calls Qt's 'bool QQuick3DTexture::effectiveFlipV(const QSSGRenderImage
    &imageNode) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#effectiveFlipV

    Parameters
    ----------

    imageNode : QSSGRenderImage
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QQuick3DTexture::effectiveFlipV(const QSSGRenderImage &imageNode)
    #      const
    return self.uglySide.call(
        'ritual_ZNK15QQuick3DTexture14effectiveFlipVERK15QSSGRenderImage',
        self._addressOf(imageNode),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.SET
  def _setM_source(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQuick3DTexture::m_source'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_source', value, QUrl)
    #  writes the data member QUrl QQuick3DTexture::m_source
    self.uglySide.call(
        'ritual_set_15QQuick3DTexture8m_source', self._valueOf(value),
    )

  @m_sourceItem.SET
  def _setM_sourceItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem * QQuick3DTexture::m_sourceItem'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('m_sourceItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQuick3DTexture::m_sourceItem
    self.uglySide.call(
        'ritual_set_15QQuick3DTexture12m_sourceItem', self._addressOf(value),
    )

  @m_sourceItemReparented.SET
  def _setM_sourceItemReparented(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DTexture::m_sourceItemReparented'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_sourceItemReparented', value, bool)
    #  writes the data member bool QQuick3DTexture::m_sourceItemReparented
    self.uglySide.call(
        'ritual_set_15QQuick3DTexture22m_sourceItemReparented', value,
    )

  @m_sourceItemRefed.SET
  def _setM_sourceItemRefed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DTexture::m_sourceItemRefed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_sourceItemRefed', value, bool)
    #  writes the data member bool QQuick3DTexture::m_sourceItemRefed
    self.uglySide.call(
        'ritual_set_15QQuick3DTexture17m_sourceItemRefed', value,
    )

  @m_layer.SET
  def _setM_layer(self, value: QSGLayer) -> None:
    """
    Writes Qt's data member 'QSGLayer * QQuick3DTexture::m_layer'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QSGLayer
    if not isinstance(value, (QSGLayer, NoneType)):
      raise TypeException('m_layer', value, QSGLayer, NoneType)
    #  writes the data member QSGLayer * QQuick3DTexture::m_layer
    self.uglySide.call(
        'ritual_set_15QQuick3DTexture7m_layer', self._addressOf(value),
    )

  @m_scaleU.SET
  def _setM_scaleU(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DTexture::m_scaleU'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_scaleU', value, int, float)
    #  writes the data member float QQuick3DTexture::m_scaleU
    self.uglySide.call('ritual_set_15QQuick3DTexture8m_scaleU', value)

  @m_scaleV.SET
  def _setM_scaleV(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DTexture::m_scaleV'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_scaleV', value, int, float)
    #  writes the data member float QQuick3DTexture::m_scaleV
    self.uglySide.call('ritual_set_15QQuick3DTexture8m_scaleV', value)

  @m_mappingMode.SET
  def _setM_mappingMode(self, value: MappingMode) -> None:
    """
    Writes Qt's data member 'QQuick3DTexture::MappingMode
    QQuick3DTexture::m_mappingMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DTexture.MappingMode):
      raise TypeException(
          'm_mappingMode', value, QQuick3DTexture.MappingMode)
    #  writes the data member MappingMode QQuick3DTexture::m_mappingMode
    self.uglySide.call(
        'ritual_set_15QQuick3DTexture13m_mappingMode', value.value,
    )

  @m_tilingModeHorizontal.SET
  def _setM_tilingModeHorizontal(self, value: TilingMode) -> None:
    """
    Writes Qt's data member 'QQuick3DTexture::TilingMode
    QQuick3DTexture::m_tilingModeHorizontal'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DTexture.TilingMode):
      raise TypeException(
          'm_tilingModeHorizontal', value, QQuick3DTexture.TilingMode)
    #  writes the data member TilingMode
    #      QQuick3DTexture::m_tilingModeHorizontal
    self.uglySide.call(
        'ritual_set_15QQuick3DTexture22m_tilingModeHorizontal', value.value,
    )

  @m_tilingModeVertical.SET
  def _setM_tilingModeVertical(self, value: TilingMode) -> None:
    """
    Writes Qt's data member 'QQuick3DTexture::TilingMode
    QQuick3DTexture::m_tilingModeVertical'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DTexture.TilingMode):
      raise TypeException(
          'm_tilingModeVertical', value, QQuick3DTexture.TilingMode)
    #  writes the data member TilingMode
    #      QQuick3DTexture::m_tilingModeVertical
    self.uglySide.call(
        'ritual_set_15QQuick3DTexture20m_tilingModeVertical', value.value,
    )

  @m_tilingModeDepth.SET
  def _setM_tilingModeDepth(self, value: TilingMode) -> None:
    """
    Writes Qt's data member 'QQuick3DTexture::TilingMode
    QQuick3DTexture::m_tilingModeDepth'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DTexture.TilingMode):
      raise TypeException(
          'm_tilingModeDepth', value, QQuick3DTexture.TilingMode)
    #  writes the data member TilingMode QQuick3DTexture::m_tilingModeDepth
    self.uglySide.call(
        'ritual_set_15QQuick3DTexture17m_tilingModeDepth', value.value,
    )

  @m_rotationUV.SET
  def _setM_rotationUV(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DTexture::m_rotationUV'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_rotationUV', value, int, float)
    #  writes the data member float QQuick3DTexture::m_rotationUV
    self.uglySide.call('ritual_set_15QQuick3DTexture12m_rotationUV', value)

  @m_positionU.SET
  def _setM_positionU(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DTexture::m_positionU'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_positionU', value, int, float)
    #  writes the data member float QQuick3DTexture::m_positionU
    self.uglySide.call('ritual_set_15QQuick3DTexture11m_positionU', value)

  @m_positionV.SET
  def _setM_positionV(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DTexture::m_positionV'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_positionV', value, int, float)
    #  writes the data member float QQuick3DTexture::m_positionV
    self.uglySide.call('ritual_set_15QQuick3DTexture11m_positionV', value)

  @m_pivotU.SET
  def _setM_pivotU(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DTexture::m_pivotU'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_pivotU', value, int, float)
    #  writes the data member float QQuick3DTexture::m_pivotU
    self.uglySide.call('ritual_set_15QQuick3DTexture8m_pivotU', value)

  @m_pivotV.SET
  def _setM_pivotV(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DTexture::m_pivotV'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_pivotV', value, int, float)
    #  writes the data member float QQuick3DTexture::m_pivotV
    self.uglySide.call('ritual_set_15QQuick3DTexture8m_pivotV', value)

  @m_flipU.SET
  def _setM_flipU(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DTexture::m_flipU'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_flipU', value, bool)
    #  writes the data member bool QQuick3DTexture::m_flipU
    self.uglySide.call('ritual_set_15QQuick3DTexture7m_flipU', value)

  @m_flipV.SET
  def _setM_flipV(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DTexture::m_flipV'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_flipV', value, bool)
    #  writes the data member bool QQuick3DTexture::m_flipV
    self.uglySide.call('ritual_set_15QQuick3DTexture7m_flipV', value)

  @m_indexUV.SET
  def _setM_indexUV(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DTexture::m_indexUV'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_indexUV', value, int)
    #  writes the data member int QQuick3DTexture::m_indexUV
    self.uglySide.call('ritual_set_15QQuick3DTexture9m_indexUV', value)

  @m_magFilter.SET
  def _setM_magFilter(self, value: Filter) -> None:
    """
    Writes Qt's data member 'QQuick3DTexture::Filter
    QQuick3DTexture::m_magFilter'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DTexture.Filter):
      raise TypeException('m_magFilter', value, QQuick3DTexture.Filter)
    #  writes the data member Filter QQuick3DTexture::m_magFilter
    self.uglySide.call(
        'ritual_set_15QQuick3DTexture11m_magFilter', value.value,
    )

  @m_minFilter.SET
  def _setM_minFilter(self, value: Filter) -> None:
    """
    Writes Qt's data member 'QQuick3DTexture::Filter
    QQuick3DTexture::m_minFilter'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DTexture.Filter):
      raise TypeException('m_minFilter', value, QQuick3DTexture.Filter)
    #  writes the data member Filter QQuick3DTexture::m_minFilter
    self.uglySide.call(
        'ritual_set_15QQuick3DTexture11m_minFilter', value.value,
    )

  @m_mipFilter.SET
  def _setM_mipFilter(self, value: Filter) -> None:
    """
    Writes Qt's data member 'QQuick3DTexture::Filter
    QQuick3DTexture::m_mipFilter'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DTexture.Filter):
      raise TypeException('m_mipFilter', value, QQuick3DTexture.Filter)
    #  writes the data member Filter QQuick3DTexture::m_mipFilter
    self.uglySide.call(
        'ritual_set_15QQuick3DTexture11m_mipFilter', value.value,
    )

  @m_dirtyFlags.SET
  def _setM_dirtyFlags(self, value: DirtyFlags) -> None:
    """
    Writes Qt's data member 'QQuick3DTexture::DirtyFlags
    QQuick3DTexture::m_dirtyFlags'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DTexture.DirtyFlags):
      raise TypeException('m_dirtyFlags', value, QQuick3DTexture.DirtyFlags)
    #  writes the data member DirtyFlags QQuick3DTexture::m_dirtyFlags
    self.uglySide.call(
        'ritual_set_15QQuick3DTexture12m_dirtyFlags', value.value,
    )

  @m_textureProviderConnection.SET
  def _setM_textureProviderConnection(
      self,
      value: QMetaObject.Connection,
  ) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    QQuick3DTexture::m_textureProviderConnection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'm_textureProviderConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      QQuick3DTexture::m_textureProviderConnection
    self.uglySide.call(
        'ritual_set_15QQuick3DTexture27m_textureProviderConnection',
        self._valueOf(value),
    )

  @m_textureUpdateConnection.SET
  def _setM_textureUpdateConnection(
      self,
      value: QMetaObject.Connection,
  ) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    QQuick3DTexture::m_textureUpdateConnection'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'm_textureUpdateConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      QQuick3DTexture::m_textureUpdateConnection
    self.uglySide.call(
        'ritual_set_15QQuick3DTexture25m_textureUpdateConnection',
        self._valueOf(value),
    )

  @m_sceneManagerForLayer.SET
  def _setM_sceneManagerForLayer(self, value: QQuick3DSceneManager) -> None:
    """
    Writes Qt's data member 'QQuick3DSceneManager *
    QQuick3DTexture::m_sceneManagerForLayer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuick3DSceneManager
    if not isinstance(value, (QQuick3DSceneManager, NoneType)):
      raise TypeException(
          'm_sceneManagerForLayer', value, QQuick3DSceneManager, NoneType)
    #  writes the data member QQuick3DSceneManager *
    #      QQuick3DTexture::m_sceneManagerForLayer
    self.uglySide.call(
        'ritual_set_15QQuick3DTexture22m_sceneManagerForLayer',
        self._addressOf(value),
    )

  @m_sceneManagerWindowChangeConnection.SET
  def _setM_sceneManagerWindowChangeConnection(
      self,
      value: QMetaObject.Connection,
  ) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    QQuick3DTexture::m_sceneManagerWindowChangeConnection'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'm_sceneManagerWindowChangeConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      QQuick3DTexture::m_sceneManagerWindowChangeConnection
    self.uglySide.call(
        'ritual_set_15QQuick3DTexture36m_sceneManagerWindowChangeConnection',
        self._valueOf(value),
    )

  @m_initializedSourceItem.SET
  def _setM_initializedSourceItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuick3DTexture::m_initializedSourceItem'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException(
          'm_initializedSourceItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuick3DTexture::m_initializedSourceItem
    self.uglySide.call(
        'ritual_set_15QQuick3DTexture23m_initializedSourceItem',
        self._addressOf(value),
    )

  @m_initializedSourceItemSize.SET
  def _setM_initializedSourceItemSize(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF
    QQuick3DTexture::m_initializedSourceItemSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('m_initializedSourceItemSize', value, QSizeF)
    #  writes the data member QSizeF
    #      QQuick3DTexture::m_initializedSourceItemSize
    self.uglySide.call(
        'ritual_set_15QQuick3DTexture27m_initializedSourceItemSize',
        self._valueOf(value),
    )

  @m_textureDataConnection.SET
  def _setM_textureDataConnection(
      self,
      value: QMetaObject.Connection,
  ) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    QQuick3DTexture::m_textureDataConnection'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'm_textureDataConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      QQuick3DTexture::m_textureDataConnection
    self.uglySide.call(
        'ritual_set_15QQuick3DTexture23m_textureDataConnection',
        self._valueOf(value),
    )

  @m_textureData.SET
  def _setM_textureData(self, value: QQuick3DTextureData) -> None:
    """
    Writes Qt's data member 'QQuick3DTextureData *
    QQuick3DTexture::m_textureData'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuick3DTextureData
    if not isinstance(value, (QQuick3DTextureData, NoneType)):
      raise TypeException(
          'm_textureData', value, QQuick3DTextureData, NoneType)
    #  writes the data member QQuick3DTextureData *
    #      QQuick3DTexture::m_textureData
    self.uglySide.call(
        'ritual_set_15QQuick3DTexture13m_textureData',
        self._addressOf(value),
    )

  @m_generateMipmaps.SET
  def _setM_generateMipmaps(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DTexture::m_generateMipmaps'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_generateMipmaps', value, bool)
    #  writes the data member bool QQuick3DTexture::m_generateMipmaps
    self.uglySide.call(
        'ritual_set_15QQuick3DTexture17m_generateMipmaps', value,
    )

  @m_autoOrientation.SET
  def _setM_autoOrientation(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DTexture::m_autoOrientation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_autoOrientation', value, bool)
    #  writes the data member bool QQuick3DTexture::m_autoOrientation
    self.uglySide.call(
        'ritual_set_15QQuick3DTexture17m_autoOrientation', value,
    )

  @m_renderExtension.SET
  def _setM_renderExtension(self, value: QQuick3DRenderExtension) -> None:
    """
    Writes Qt's data member 'QQuick3DRenderExtension *
    QQuick3DTexture::m_renderExtension'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuick3DRenderExtension
    if not isinstance(value, (QQuick3DRenderExtension, NoneType)):
      raise TypeException(
          'm_renderExtension', value, QQuick3DRenderExtension, NoneType)
    #  writes the data member QQuick3DRenderExtension *
    #      QQuick3DTexture::m_renderExtension
    self.uglySide.call(
        'ritual_set_15QQuick3DTexture17m_renderExtension',
        self._addressOf(value),
    )

  @overload(QQuick3DRenderExtension)
  @overload(NoneType)
  def setTextureProvider(
      self,
      newRenderTexture: Optional[QQuick3DRenderExtension],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DTexture::setTextureProvider(QQuick3DRenderExtension
    *newRenderTexture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#setTextureProvider

    Parameters
    ----------

    newRenderTexture : Optional[QQuick3DRenderExtension]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DTexture::setTextureProvider(QQuick3DRenderExtension
    #      *newRenderTexture)
    self.uglySide.call(
        'ritual_ZN15QQuick3DTexture18setTextureProviderEP23QQuick3DRenderEx'
        'tension',
        self._addressOf(newRenderTexture),
    )

  @overload(QUrl)
  def setSource(self, source: QUrl) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::setSource(const QUrl &source)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#setSource

    Parameters
    ----------

    source : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QQuick3DTexture::setSource(const QUrl &source)
    self.uglySide.call(
        'ritual_ZN15QQuick3DTexture9setSourceERK4QUrl',
        self._valueOf(source),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def setSourceItem(self, sourceItem: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::setSourceItem(QQuickItem *sourceItem)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#setSourceItem

    Parameters
    ----------

    sourceItem : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DTexture::setSourceItem(QQuickItem *sourceItem)
    self.uglySide.call(
        'ritual_ZN15QQuick3DTexture13setSourceItemEP10QQuickItem',
        self._addressOf(sourceItem),
    )

  @overload(float)
  def setScaleU(self, scaleU: float) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::setScaleU(float scaleU)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#setScaleU

    Parameters
    ----------

    scaleU : float
      Passed on as it is.
    """
    #  void QQuick3DTexture::setScaleU(float scaleU)
    self.uglySide.call('ritual_ZN15QQuick3DTexture9setScaleUEf', scaleU)

  @overload(float)
  def setScaleV(self, scaleV: float) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::setScaleV(float scaleV)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#setScaleV

    Parameters
    ----------

    scaleV : float
      Passed on as it is.
    """
    #  void QQuick3DTexture::setScaleV(float scaleV)
    self.uglySide.call('ritual_ZN15QQuick3DTexture9setScaleVEf', scaleV)

  @overload(MappingMode)
  def setMappingMode(self, mappingMode: MappingMode) -> None:
    """
    Calls Qt's 'void
    QQuick3DTexture::setMappingMode(QQuick3DTexture::MappingMode
    mappingMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#setMappingMode

    Parameters
    ----------

    mappingMode : MappingMode
      Passed on as its number.
    """
    #  void QQuick3DTexture::setMappingMode(QQuick3DTexture::MappingMode
    #      mappingMode)
    self.uglySide.call(
        'ritual_ZN15QQuick3DTexture14setMappingModeENS_11MappingModeE',
        mappingMode.value,
    )

  @overload(TilingMode)
  def setHorizontalTiling(self, tilingModeHorizontal: TilingMode) -> None:
    """
    Calls Qt's 'void
    QQuick3DTexture::setHorizontalTiling(QQuick3DTexture::TilingMode
    tilingModeHorizontal)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#setHorizontalTiling

    Parameters
    ----------

    tilingModeHorizontal : TilingMode
      Passed on as its number.
    """
    #  void QQuick3DTexture::setHorizontalTiling(QQuick3DTexture::TilingMode
    #      tilingModeHorizontal)
    self.uglySide.call(
        'ritual_ZN15QQuick3DTexture19setHorizontalTilingENS_10TilingModeE',
        tilingModeHorizontal.value,
    )

  @overload(TilingMode)
  def setVerticalTiling(self, tilingModeVertical: TilingMode) -> None:
    """
    Calls Qt's 'void
    QQuick3DTexture::setVerticalTiling(QQuick3DTexture::TilingMode
    tilingModeVertical)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#setVerticalTiling

    Parameters
    ----------

    tilingModeVertical : TilingMode
      Passed on as its number.
    """
    #  void QQuick3DTexture::setVerticalTiling(QQuick3DTexture::TilingMode
    #      tilingModeVertical)
    self.uglySide.call(
        'ritual_ZN15QQuick3DTexture17setVerticalTilingENS_10TilingModeE',
        tilingModeVertical.value,
    )

  @overload(TilingMode)
  def setDepthTiling(self, tilingModeDepth: TilingMode) -> None:
    """
    Calls Qt's 'void
    QQuick3DTexture::setDepthTiling(QQuick3DTexture::TilingMode
    tilingModeDepth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#setDepthTiling

    Parameters
    ----------

    tilingModeDepth : TilingMode
      Passed on as its number.
    """
    #  void QQuick3DTexture::setDepthTiling(QQuick3DTexture::TilingMode
    #      tilingModeDepth)
    self.uglySide.call(
        'ritual_ZN15QQuick3DTexture14setDepthTilingENS_10TilingModeE',
        tilingModeDepth.value,
    )

  @overload(float)
  def setRotationUV(self, rotationUV: float) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::setRotationUV(float rotationUV)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#setRotationUV

    Parameters
    ----------

    rotationUV : float
      Passed on as it is.
    """
    #  void QQuick3DTexture::setRotationUV(float rotationUV)
    self.uglySide.call(
        'ritual_ZN15QQuick3DTexture13setRotationUVEf', rotationUV,
    )

  @overload(float)
  def setPositionU(self, positionU: float) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::setPositionU(float positionU)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#setPositionU

    Parameters
    ----------

    positionU : float
      Passed on as it is.
    """
    #  void QQuick3DTexture::setPositionU(float positionU)
    self.uglySide.call(
        'ritual_ZN15QQuick3DTexture12setPositionUEf', positionU,
    )

  @overload(float)
  def setPositionV(self, positionV: float) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::setPositionV(float positionV)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#setPositionV

    Parameters
    ----------

    positionV : float
      Passed on as it is.
    """
    #  void QQuick3DTexture::setPositionV(float positionV)
    self.uglySide.call(
        'ritual_ZN15QQuick3DTexture12setPositionVEf', positionV,
    )

  @overload(float)
  def setPivotU(self, pivotU: float) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::setPivotU(float pivotU)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#setPivotU

    Parameters
    ----------

    pivotU : float
      Passed on as it is.
    """
    #  void QQuick3DTexture::setPivotU(float pivotU)
    self.uglySide.call('ritual_ZN15QQuick3DTexture9setPivotUEf', pivotU)

  @overload(float)
  def setPivotV(self, pivotV: float) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::setPivotV(float pivotV)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#setPivotV

    Parameters
    ----------

    pivotV : float
      Passed on as it is.
    """
    #  void QQuick3DTexture::setPivotV(float pivotV)
    self.uglySide.call('ritual_ZN15QQuick3DTexture9setPivotVEf', pivotV)

  @overload(bool)
  def setFlipU(self, flipU: bool) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::setFlipU(bool flipU)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#setFlipU

    Parameters
    ----------

    flipU : bool
      Passed on as it is.
    """
    #  void QQuick3DTexture::setFlipU(bool flipU)
    self.uglySide.call('ritual_ZN15QQuick3DTexture8setFlipUEb', flipU)

  @overload(bool)
  def setFlipV(self, flipV: bool) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::setFlipV(bool flipV)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#setFlipV

    Parameters
    ----------

    flipV : bool
      Passed on as it is.
    """
    #  void QQuick3DTexture::setFlipV(bool flipV)
    self.uglySide.call('ritual_ZN15QQuick3DTexture8setFlipVEb', flipV)

  @overload(int)
  def setIndexUV(self, indexUV: int) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::setIndexUV(int indexUV)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#setIndexUV

    Parameters
    ----------

    indexUV : int
      Passed on as it is.
    """
    #  void QQuick3DTexture::setIndexUV(int indexUV)
    self.uglySide.call('ritual_ZN15QQuick3DTexture10setIndexUVEi', indexUV)

  @overload(Filter)
  def setMagFilter(self, magFilter: Filter) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::setMagFilter(QQuick3DTexture::Filter
    magFilter)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#setMagFilter

    Parameters
    ----------

    magFilter : Filter
      Passed on as its number.
    """
    #  void QQuick3DTexture::setMagFilter(QQuick3DTexture::Filter magFilter)
    self.uglySide.call(
        'ritual_ZN15QQuick3DTexture12setMagFilterENS_6FilterE',
        magFilter.value,
    )

  @overload(Filter)
  def setMinFilter(self, minFilter: Filter) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::setMinFilter(QQuick3DTexture::Filter
    minFilter)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#setMinFilter

    Parameters
    ----------

    minFilter : Filter
      Passed on as its number.
    """
    #  void QQuick3DTexture::setMinFilter(QQuick3DTexture::Filter minFilter)
    self.uglySide.call(
        'ritual_ZN15QQuick3DTexture12setMinFilterENS_6FilterE',
        minFilter.value,
    )

  @overload(Filter)
  def setMipFilter(self, mipFilter: Filter) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::setMipFilter(QQuick3DTexture::Filter
    mipFilter)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#setMipFilter

    Parameters
    ----------

    mipFilter : Filter
      Passed on as its number.
    """
    #  void QQuick3DTexture::setMipFilter(QQuick3DTexture::Filter mipFilter)
    self.uglySide.call(
        'ritual_ZN15QQuick3DTexture12setMipFilterENS_6FilterE',
        mipFilter.value,
    )

  @overload(QQuick3DTextureData)
  @overload(NoneType)
  def setTextureData(
      self,
      textureData: Optional[QQuick3DTextureData],
  ) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::setTextureData(QQuick3DTextureData
    *textureData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#setTextureData

    Parameters
    ----------

    textureData : Optional[QQuick3DTextureData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DTexture::setTextureData(QQuick3DTextureData *textureData)
    self.uglySide.call(
        'ritual_ZN15QQuick3DTexture14setTextureDataEP19QQuick3DTextureData',
        self._addressOf(textureData),
    )

  @overload(bool)
  def setGenerateMipmaps(self, generateMipmaps: bool) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::setGenerateMipmaps(bool
    generateMipmaps)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#setGenerateMipmaps

    Parameters
    ----------

    generateMipmaps : bool
      Passed on as it is.
    """
    #  void QQuick3DTexture::setGenerateMipmaps(bool generateMipmaps)
    self.uglySide.call(
        'ritual_ZN15QQuick3DTexture18setGenerateMipmapsEb', generateMipmaps,
    )

  @overload(bool)
  def setAutoOrientation(self, autoOrientation: bool) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::setAutoOrientation(bool
    autoOrientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#setAutoOrientation

    Parameters
    ----------

    autoOrientation : bool
      Passed on as it is.
    """
    #  void QQuick3DTexture::setAutoOrientation(bool autoOrientation)
    self.uglySide.call(
        'ritual_ZN15QQuick3DTexture18setAutoOrientationEb', autoOrientation,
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
  @overload(QQuick3DObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuick3DObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DTexture::QQuick3DTexture(QQuick3DObject *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#QQuick3DTexture

    Parameters
    ----------

    parent : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DTexture::QQuick3DTexture(QQuick3DObject *parent)
    self._noteCreation(QQuick3DTexture, lambda: Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN15QQuick3DTextureC1EP14QQuick3DObject',
        self._addressOf(parent),
    ))

  @overload(QQuick3DObjectPrivate)
  @overload(QQuick3DObjectPrivate, QQuick3DObject)
  @overload(QQuick3DObjectPrivate, NoneType)
  def __init__(
      self,
      dd: QQuick3DObjectPrivate,
      parent: Optional[QQuick3DObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DTexture::QQuick3DTexture(QQuick3DObjectPrivate &dd,
    QQuick3DObject *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#QQuick3DTexture

    Parameters
    ----------

    dd : QQuick3DObjectPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DTexture::QQuick3DTexture(QQuick3DObjectPrivate &dd,
    #      QQuick3DObject *parent)
    self._noteCreation(QQuick3DTexture, lambda: Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN15QQuick3DTextureC1ER21QQuick3DObjectPrivateP14QQuick3DOb'
        'ject',
        self._addressOf(dd), self._addressOf(parent),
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

  def getRenderImage(self) -> Optional[QSSGRenderImage]:
    """
    Calls Qt's 'QSSGRenderImage *QQuick3DTexture::getRenderImage()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#getRenderImage

    Returns
    -------

    Optional[QSSGRenderImage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGRenderImage *QQuick3DTexture::getRenderImage()
    address = self.uglySide.call(
        'ritual_ZN15QQuick3DTexture14getRenderImageEv',
    )
    from ..QtQuick3DRuntimeRender import QSSGRenderImage
    return QSSGRenderImage._cuteAt(address)

  def sourceChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::sourceChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#sourceChanged
    """
    #  void QQuick3DTexture::sourceChanged()
    self.uglySide.call('ritual_ZN15QQuick3DTexture13sourceChangedEv')

  def sourceItemChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::sourceItemChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#sourceItemChanged
    """
    #  void QQuick3DTexture::sourceItemChanged()
    self.uglySide.call('ritual_ZN15QQuick3DTexture17sourceItemChangedEv')

  def scaleUChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::scaleUChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#scaleUChanged
    """
    #  void QQuick3DTexture::scaleUChanged()
    self.uglySide.call('ritual_ZN15QQuick3DTexture13scaleUChangedEv')

  def scaleVChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::scaleVChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#scaleVChanged
    """
    #  void QQuick3DTexture::scaleVChanged()
    self.uglySide.call('ritual_ZN15QQuick3DTexture13scaleVChangedEv')

  def mappingModeChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::mappingModeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#mappingModeChanged
    """
    #  void QQuick3DTexture::mappingModeChanged()
    self.uglySide.call('ritual_ZN15QQuick3DTexture18mappingModeChangedEv')

  def horizontalTilingChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::horizontalTilingChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#horizontalTilingChanged
    """
    #  void QQuick3DTexture::horizontalTilingChanged()
    self.uglySide.call(
        'ritual_ZN15QQuick3DTexture23horizontalTilingChangedEv',
    )

  def verticalTilingChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::verticalTilingChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#verticalTilingChanged
    """
    #  void QQuick3DTexture::verticalTilingChanged()
    self.uglySide.call('ritual_ZN15QQuick3DTexture21verticalTilingChangedEv')

  def depthTilingChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::depthTilingChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#depthTilingChanged
    """
    #  void QQuick3DTexture::depthTilingChanged()
    self.uglySide.call('ritual_ZN15QQuick3DTexture18depthTilingChangedEv')

  def rotationUVChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::rotationUVChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#rotationUVChanged
    """
    #  void QQuick3DTexture::rotationUVChanged()
    self.uglySide.call('ritual_ZN15QQuick3DTexture17rotationUVChangedEv')

  def positionUChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::positionUChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#positionUChanged
    """
    #  void QQuick3DTexture::positionUChanged()
    self.uglySide.call('ritual_ZN15QQuick3DTexture16positionUChangedEv')

  def positionVChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::positionVChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#positionVChanged
    """
    #  void QQuick3DTexture::positionVChanged()
    self.uglySide.call('ritual_ZN15QQuick3DTexture16positionVChangedEv')

  def pivotUChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::pivotUChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#pivotUChanged
    """
    #  void QQuick3DTexture::pivotUChanged()
    self.uglySide.call('ritual_ZN15QQuick3DTexture13pivotUChangedEv')

  def pivotVChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::pivotVChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#pivotVChanged
    """
    #  void QQuick3DTexture::pivotVChanged()
    self.uglySide.call('ritual_ZN15QQuick3DTexture13pivotVChangedEv')

  def flipUChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::flipUChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#flipUChanged
    """
    #  void QQuick3DTexture::flipUChanged()
    self.uglySide.call('ritual_ZN15QQuick3DTexture12flipUChangedEv')

  def flipVChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::flipVChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#flipVChanged
    """
    #  void QQuick3DTexture::flipVChanged()
    self.uglySide.call('ritual_ZN15QQuick3DTexture12flipVChangedEv')

  def indexUVChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::indexUVChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#indexUVChanged
    """
    #  void QQuick3DTexture::indexUVChanged()
    self.uglySide.call('ritual_ZN15QQuick3DTexture14indexUVChangedEv')

  def magFilterChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::magFilterChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#magFilterChanged
    """
    #  void QQuick3DTexture::magFilterChanged()
    self.uglySide.call('ritual_ZN15QQuick3DTexture16magFilterChangedEv')

  def minFilterChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::minFilterChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#minFilterChanged
    """
    #  void QQuick3DTexture::minFilterChanged()
    self.uglySide.call('ritual_ZN15QQuick3DTexture16minFilterChangedEv')

  def mipFilterChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::mipFilterChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#mipFilterChanged
    """
    #  void QQuick3DTexture::mipFilterChanged()
    self.uglySide.call('ritual_ZN15QQuick3DTexture16mipFilterChangedEv')

  def textureDataChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::textureDataChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#textureDataChanged
    """
    #  void QQuick3DTexture::textureDataChanged()
    self.uglySide.call('ritual_ZN15QQuick3DTexture18textureDataChangedEv')

  def generateMipmapsChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::generateMipmapsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#generateMipmapsChanged
    """
    #  void QQuick3DTexture::generateMipmapsChanged()
    self.uglySide.call(
        'ritual_ZN15QQuick3DTexture22generateMipmapsChangedEv',
    )

  def autoOrientationChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::autoOrientationChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#autoOrientationChanged
    """
    #  void QQuick3DTexture::autoOrientationChanged()
    self.uglySide.call(
        'ritual_ZN15QQuick3DTexture22autoOrientationChangedEv',
    )

  def textureProviderChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::textureProviderChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#textureProviderChanged
    """
    #  void QQuick3DTexture::textureProviderChanged()
    self.uglySide.call(
        'ritual_ZN15QQuick3DTexture22textureProviderChangedEv',
    )

  @overload(QQuick3DTextureInternalChange)
  def textureInternalChange(self, a0: QQuick3DTextureInternalChange) -> None:
    """
    Calls Qt's 'void
    QQuick3DTexture::textureInternalChange(QQuick3DTextureInternalChange a0,
    QPrivateSignal a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#textureInternalChange

    Parameters
    ----------

    a0 : QQuick3DTextureInternalChange
      Passed on as a value: Qt reads the C++ QQuick3DTextureInternalChange,
      which stays Python's own.
    """
    #  void QQuick3DTexture::textureInternalChange(
    #      QQuick3DTextureInternalChange a0, QPrivateSignal a1)
    self.uglySide.call(
        'ritual_ZN15QQuick3DTexture21textureInternalChangeE29QQuick3DTextur'
        'eInternalChangeNS_14QPrivateSignalE',
        self._valueOf(a0),
    )

  @overload(QSSGRenderGraphObject)
  @overload(NoneType)
  def updateSpatialNode(
      self,
      node: Optional[QSSGRenderGraphObject],
  ) -> Optional[QSSGRenderGraphObject]:
    """
    Calls Qt's 'QSSGRenderGraphObject
    *QQuick3DTexture::updateSpatialNode(QSSGRenderGraphObject *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#updateSpatialNode

    Parameters
    ----------

    node : Optional[QSSGRenderGraphObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSSGRenderGraphObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGRenderGraphObject
    #      *QQuick3DTexture::updateSpatialNode(QSSGRenderGraphObject *node)
    ritual = (
        'ritual_ZN15QQuick3DTexture17updateSpatialNodeEP21QSSGRenderGraphOb'
        'ject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QQuick3DTexture17updateSpatialNodeEP21QSSGRenderG'
          'raphObject')
    address = self.uglySide.call(ritual, self._addressOf(node))
    from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
    return QSSGRenderGraphObject._cuteAt(address)

  def markAllDirty(self) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::markAllDirty()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#markAllDirty
    """
    #  void QQuick3DTexture::markAllDirty()
    ritual = 'ritual_ZN15QQuick3DTexture12markAllDirtyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QQuick3DTexture12markAllDirtyEv'
    self.uglySide.call(ritual)

  @overload(QQuick3DObject.ItemChange, QQuick3DObject.ItemChangeData)
  def itemChange(
      self,
      change: QQuick3DObject.ItemChange,
      value: QQuick3DObject.ItemChangeData,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::itemChange(ItemChange change, const
    ItemChangeData &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#itemChange

    Parameters
    ----------

    change : QQuick3DObject.ItemChange
      Passed on as its number.

    value : QQuick3DObject.ItemChangeData
      Passed on as a value: Qt reads the C++ QQuick3DObject::ItemChangeData,
      which stays Python's own.
    """
    #  void QQuick3DTexture::itemChange(ItemChange change, const
    #      ItemChangeData &value)
    ritual = (
        'ritual_ZN15QQuick3DTexture10itemChangeEN14QQuick3DObject10ItemChan'
        'geERKNS0_14ItemChangeDataE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QQuick3DTexture10itemChangeEN14QQuick3DObject10It'
          'emChangeERKNS0_14ItemChangeDataE')
    self.uglySide.call(ritual, change.value, self._valueOf(value))

  @overload(QQuickItem, QQuickGeometryChange, QRectF)
  @overload(NoneType, QQuickGeometryChange, QRectF)
  def itemGeometryChanged(
      self,
      item: Optional[QQuickItem],
      change: QQuickGeometryChange,
      geometry: QRectF,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::itemGeometryChanged(QQuickItem *item,
    QQuickGeometryChange change, const QRectF &geometry)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#itemGeometryChanged

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    change : QQuickGeometryChange
      Passed on as a value: Qt reads the C++ QQuickGeometryChange, which
      stays Python's own.

    geometry : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuick3DTexture::itemGeometryChanged(QQuickItem *item,
    #      QQuickGeometryChange change, const QRectF &geometry)
    ritual = (
        'ritual_ZN15QQuick3DTexture19itemGeometryChangedEP10QQuickItem20QQu'
        'ickGeometryChangeRK6QRectF')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QQuick3DTexture19itemGeometryChangedEP10QQuickIte'
          'm20QQuickGeometryChangeRK6QRectF')
    self.uglySide.call(
        ritual,
        self._addressOf(item), self._valueOf(change),
        self._valueOf(geometry),
    )

  @overload(QObject)
  @overload(NoneType)
  def sourceItemDestroyed(self, item: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::sourceItemDestroyed(QObject *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#sourceItemDestroyed

    Parameters
    ----------

    item : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DTexture::sourceItemDestroyed(QObject *item)
    self.uglySide.call(
        'ritual_ZN15QQuick3DTexture19sourceItemDestroyedEP7QObject',
        self._addressOf(item, 'QObject'),
    )

  @overload(QQuickWindow)
  @overload(NoneType)
  def sourceItemWindowChanged(self, window: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::sourceItemWindowChanged(QQuickWindow
    *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#sourceItemWindowChanged

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DTexture::sourceItemWindowChanged(QQuickWindow *window)
    self.uglySide.call(
        'ritual_ZN15QQuick3DTexture23sourceItemWindowChangedEP12QQuickWindo'
        'w',
        self._addressOf(window),
    )

  @overload(DirtyFlag)
  @overload(DirtyFlag, bool)
  def markDirty(
      self,
      type: DirtyFlag,
      requestSecondaryUpdate: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::markDirty(DirtyFlag type, bool
    requestSecondaryUpdate)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dtexture.html#markDirty

    Parameters
    ----------

    type : DirtyFlag
      Passed on as its number.

    requestSecondaryUpdate : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuick3DTexture::markDirty(DirtyFlag type, bool
    #      requestSecondaryUpdate)
    self.uglySide.call(
        'ritual_ZN15QQuick3DTexture9markDirtyENS_9DirtyFlagEb',
        type.value, requestSecondaryUpdate,
    )

  def trySetSourceParent(self) -> None:
    """
    Calls Qt's 'void QQuick3DTexture::trySetSourceParent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexture.html#trySetSourceParent
    """
    #  void QQuick3DTexture::trySetSourceParent()
    self.uglySide.call('ritual_ZN15QQuick3DTexture18trySetSourceParentEv')


#  Qt's 'QList<QQuick3DTexture *>': the list of QQuick3DTexture, which
#  'QList[QQuick3DTexture]' gives. It is made here, so that there is one as
#  soon as there can be a QQuick3DTexture.
QList.createSpecialization(
    QQuick3DTexture, 'address',
    make='ritual_list_make_QQuick3DTexture_ptr',
    add='ritual_list_add_QQuick3DTexture_ptr',
    size='ritual_list_size_QQuick3DTexture_ptr',
    at='ritual_list_at_QQuick3DTexture_ptr',
    drop='ritual_list_drop_QQuick3DTexture_ptr',
)
