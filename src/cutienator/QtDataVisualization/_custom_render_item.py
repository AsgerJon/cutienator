"""
CustomRenderItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/customrenderitem_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means CustomRenderItem to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList
from ..QtGui import QImage
from . import AbstractRenderItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtGui import QColor, QVector3D, QVector4D
  from . import Abstract3DRenderer, ObjectHelper, QCustom3DItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  Abstract3DRenderer = WAIT['Abstract3DRenderer']
  QColor = WAIT['QColor']
  QCustom3DItem = WAIT['QtDataVisualization:QCustom3DItem']
  QVector3D = WAIT['QVector3D']
  QVector4D = WAIT['QVector4D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class CustomRenderItem(AbstractRenderItem):
  """
  The cute side of Qt's CustomRenderItem: a plain Python object standing in
  front of one C++ CustomRenderItem.

  It is built on the cute 'AbstractRenderItem', as Qt's CustomRenderItem is
  built on Qt's AbstractRenderItem, and has everything that class has.

  What exists
  -----------

  Every function of Qt's CustomRenderItem that has a ritual and that Python
  can call so far, 76 names in all: 'setTexture', 'texture', 'mesh',
  'setScaling', 'scaling', 'setOrigScaling', 'origScaling', 'setPosition',
  'position', 'setOrigPosition', 'origPosition', 'setPositionAbsolute',
  'isPositionAbsolute', 'setScalingAbsolute', 'isScalingAbsolute',
  'setBlendNeeded', 'isBlendNeeded', 'setVisible', 'isVisible',
  'setItemPointer', 'itemPointer', 'setValid', 'isValid', 'setIndex',
  'index', 'setShadowCasting', 'isShadowCasting', 'setFacingCamera',
  'isFacingCamera', 'setRenderer', 'setLabelItem', 'isLabel',
  'setTextureWidth', 'textureWidth', 'setTextureHeight', 'textureHeight',
  'setTextureDepth', 'textureDepth', 'textureSize', 'setColorTable',
  'colorTable', 'setVolume', 'isVolume', 'setTextureFormat', 'textureFormat',
  'setSliceIndexX', 'setSliceIndexY', 'setSliceIndexZ', 'sliceFractions',
  'sliceIndexX', 'sliceIndexY', 'sliceIndexZ', 'setAlphaMultiplier',
  'alphaMultiplier', 'setPreserveOpacity', 'preserveOpacity',
  'setUseHighDefShader', 'useHighDefShader', 'setMinBounds', 'minBounds',
  'setMaxBounds', 'maxBounds', 'minBoundsNormal', 'maxBoundsNormal',
  'setDrawSlices', 'drawSlices', 'setDrawSliceFrames', 'drawSliceFrames',
  'setSliceFrameColor', 'sliceFrameColor', 'setSliceFrameWidths',
  'sliceFrameWidths', 'setSliceFrameGaps', 'sliceFrameGaps',
  'setSliceFrameThicknesses', 'sliceFrameThicknesses'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's CustomRenderItem
  that Python can read are attributes, 40 in all: 'm_texture', 'm_scaling',
  'm_origScaling', 'm_position', 'm_origPosition', 'm_positionAbsolute',
  'm_scalingAbsolute', 'm_object', 'm_needBlend', 'm_visible', 'm_valid',
  'm_index', 'm_shadowCasting', 'm_isFacingCamera', 'm_item', 'm_renderer',
  'm_labelItem', 'm_textureWidth', 'm_textureHeight', 'm_textureDepth',
  'm_colorTable', 'm_isVolume', 'm_textureFormat', 'm_sliceIndexX',
  'm_sliceIndexY', 'm_sliceIndexZ', 'm_sliceFractions', 'm_alphaMultiplier',
  'm_preserveOpacity', 'm_useHighDefShader', 'm_minBounds', 'm_maxBounds',
  'm_minBoundsNormal', 'm_maxBoundsNormal', 'm_drawSlices',
  'm_drawSliceFrames', 'm_sliceFrameColor', 'm_sliceFrameWidths',
  'm_sliceFrameGaps', 'm_sliceFrameThicknesses'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'CustomRenderItem::~CustomRenderItem()': the destructor: Python
    never removes a C++ CustomRenderItem.

  What has no ritual
  ------------------

  3 of the 82 functions Qt declares: 2 forbidden; 1 leans on 'MeshLoader.

  What to expect
  --------------

  - The C++ CustomRenderItem is created at the first use, not by
    'CustomRenderItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ CustomRenderItem.
  - Each name of Qt's CustomRenderItem that has no cute function yet,
    'setMesh', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'CustomRenderItem'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's CustomRenderItem, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_texture = Field()
  m_scaling = Field()
  m_origScaling = Field()
  m_position = Field()
  m_origPosition = Field()
  m_positionAbsolute = Field()
  m_scalingAbsolute = Field()
  m_object = Field()
  m_needBlend = Field()
  m_visible = Field()
  m_valid = Field()
  m_index = Field()
  m_shadowCasting = Field()
  m_isFacingCamera = Field()
  m_item = Field()
  m_renderer = Field()
  m_labelItem = Field()
  m_textureWidth = Field()
  m_textureHeight = Field()
  m_textureDepth = Field()
  m_colorTable = Field()
  m_isVolume = Field()
  m_textureFormat = Field()
  m_sliceIndexX = Field()
  m_sliceIndexY = Field()
  m_sliceIndexZ = Field()
  m_sliceFractions = Field()
  m_alphaMultiplier = Field()
  m_preserveOpacity = Field()
  m_useHighDefShader = Field()
  m_minBounds = Field()
  m_maxBounds = Field()
  m_minBoundsNormal = Field()
  m_maxBoundsNormal = Field()
  m_drawSlices = Field()
  m_drawSliceFrames = Field()
  m_sliceFrameColor = Field()
  m_sliceFrameWidths = Field()
  m_sliceFrameGaps = Field()
  m_sliceFrameThicknesses = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.GET
  def _getM_texture(self) -> int:
    """
    Reads Qt's data member 'GLuint CustomRenderItem::m_texture'.
    """
    #  reads the data member GLuint CustomRenderItem::m_texture
    return self.uglySide.call('ritual_get_16CustomRenderItem9m_texture')

  @m_scaling.GET
  def _getM_scaling(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D CustomRenderItem::m_scaling' in place:
    what it gives stands for the member itself, and a change made through it
    changes this CustomRenderItem. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D CustomRenderItem::m_scaling
    address = self.uglySide.call('ritual_get_16CustomRenderItem9m_scaling')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_origScaling.GET
  def _getM_origScaling(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D CustomRenderItem::m_origScaling' in
    place: what it gives stands for the member itself, and a change made
    through it changes this CustomRenderItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D CustomRenderItem::m_origScaling
    address = self.uglySide.call(
        'ritual_get_16CustomRenderItem13m_origScaling',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_position.GET
  def _getM_position(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D CustomRenderItem::m_position' in place:
    what it gives stands for the member itself, and a change made through it
    changes this CustomRenderItem. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D CustomRenderItem::m_position
    address = self.uglySide.call('ritual_get_16CustomRenderItem10m_position')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_origPosition.GET
  def _getM_origPosition(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D CustomRenderItem::m_origPosition' in
    place: what it gives stands for the member itself, and a change made
    through it changes this CustomRenderItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D CustomRenderItem::m_origPosition
    address = self.uglySide.call(
        'ritual_get_16CustomRenderItem14m_origPosition',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_positionAbsolute.GET
  def _getM_positionAbsolute(self) -> bool:
    """
    Reads Qt's data member 'bool CustomRenderItem::m_positionAbsolute'.
    """
    #  reads the data member bool CustomRenderItem::m_positionAbsolute
    return self.uglySide.call(
        'ritual_get_16CustomRenderItem18m_positionAbsolute',
    )

  @m_scalingAbsolute.GET
  def _getM_scalingAbsolute(self) -> bool:
    """
    Reads Qt's data member 'bool CustomRenderItem::m_scalingAbsolute'.
    """
    #  reads the data member bool CustomRenderItem::m_scalingAbsolute
    return self.uglySide.call(
        'ritual_get_16CustomRenderItem17m_scalingAbsolute',
    )

  @m_object.GET
  def _getM_object(self) -> Optional[ObjectHelper]:
    """
    Reads Qt's data member 'ObjectHelper * CustomRenderItem::m_object'.
    """
    #  reads the data member ObjectHelper * CustomRenderItem::m_object
    address = self.uglySide.call('ritual_get_16CustomRenderItem8m_object')
    from . import ObjectHelper
    return ObjectHelper._cuteAt(address)

  @m_needBlend.GET
  def _getM_needBlend(self) -> bool:
    """
    Reads Qt's data member 'bool CustomRenderItem::m_needBlend'.
    """
    #  reads the data member bool CustomRenderItem::m_needBlend
    return self.uglySide.call('ritual_get_16CustomRenderItem11m_needBlend')

  @m_visible.GET
  def _getM_visible(self) -> bool:
    """
    Reads Qt's data member 'bool CustomRenderItem::m_visible'.
    """
    #  reads the data member bool CustomRenderItem::m_visible
    return self.uglySide.call('ritual_get_16CustomRenderItem9m_visible')

  @m_valid.GET
  def _getM_valid(self) -> bool:
    """
    Reads Qt's data member 'bool CustomRenderItem::m_valid'.
    """
    #  reads the data member bool CustomRenderItem::m_valid
    return self.uglySide.call('ritual_get_16CustomRenderItem7m_valid')

  @m_index.GET
  def _getM_index(self) -> int:
    """
    Reads Qt's data member 'int CustomRenderItem::m_index'.
    """
    #  reads the data member int CustomRenderItem::m_index
    return self.uglySide.call('ritual_get_16CustomRenderItem7m_index')

  @m_shadowCasting.GET
  def _getM_shadowCasting(self) -> bool:
    """
    Reads Qt's data member 'bool CustomRenderItem::m_shadowCasting'.
    """
    #  reads the data member bool CustomRenderItem::m_shadowCasting
    return self.uglySide.call(
        'ritual_get_16CustomRenderItem15m_shadowCasting',
    )

  @m_isFacingCamera.GET
  def _getM_isFacingCamera(self) -> bool:
    """
    Reads Qt's data member 'bool CustomRenderItem::m_isFacingCamera'.
    """
    #  reads the data member bool CustomRenderItem::m_isFacingCamera
    return self.uglySide.call(
        'ritual_get_16CustomRenderItem16m_isFacingCamera',
    )

  @m_item.GET
  def _getM_item(self) -> Optional[QCustom3DItem]:
    """
    Reads Qt's data member 'QCustom3DItem * CustomRenderItem::m_item'.
    """
    #  reads the data member QCustom3DItem * CustomRenderItem::m_item
    address = self.uglySide.call('ritual_get_16CustomRenderItem6m_item')
    from . import QCustom3DItem
    return QCustom3DItem._cuteAt(address)

  @m_renderer.GET
  def _getM_renderer(self) -> Optional[Abstract3DRenderer]:
    """
    Reads Qt's data member 'Abstract3DRenderer *
    CustomRenderItem::m_renderer'.
    """
    #  reads the data member Abstract3DRenderer *
    #      CustomRenderItem::m_renderer
    address = self.uglySide.call('ritual_get_16CustomRenderItem10m_renderer')
    from . import Abstract3DRenderer
    return Abstract3DRenderer._cuteAt(address)

  @m_labelItem.GET
  def _getM_labelItem(self) -> bool:
    """
    Reads Qt's data member 'bool CustomRenderItem::m_labelItem'.
    """
    #  reads the data member bool CustomRenderItem::m_labelItem
    return self.uglySide.call('ritual_get_16CustomRenderItem11m_labelItem')

  @m_textureWidth.GET
  def _getM_textureWidth(self) -> int:
    """
    Reads Qt's data member 'int CustomRenderItem::m_textureWidth'.
    """
    #  reads the data member int CustomRenderItem::m_textureWidth
    return self.uglySide.call(
        'ritual_get_16CustomRenderItem14m_textureWidth',
    )

  @m_textureHeight.GET
  def _getM_textureHeight(self) -> int:
    """
    Reads Qt's data member 'int CustomRenderItem::m_textureHeight'.
    """
    #  reads the data member int CustomRenderItem::m_textureHeight
    return self.uglySide.call(
        'ritual_get_16CustomRenderItem15m_textureHeight',
    )

  @m_textureDepth.GET
  def _getM_textureDepth(self) -> int:
    """
    Reads Qt's data member 'int CustomRenderItem::m_textureDepth'.
    """
    #  reads the data member int CustomRenderItem::m_textureDepth
    return self.uglySide.call(
        'ritual_get_16CustomRenderItem14m_textureDepth',
    )

  @m_colorTable.GET
  def _getM_colorTable(self) -> QList[QVector4D]:
    """
    Reads Qt's data member 'QList<QVector4D> CustomRenderItem::m_colorTable'
    in place: what it gives stands for the member itself, and a change made
    through it changes this CustomRenderItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QVector4D> CustomRenderItem::m_colorTable
    address = self.uglySide.call(
        'ritual_get_16CustomRenderItem12m_colorTable',
    )
    from ..QtGui import QVector4D
    return QList[QVector4D]._cuteInside(address, self)

  @m_isVolume.GET
  def _getM_isVolume(self) -> bool:
    """
    Reads Qt's data member 'bool CustomRenderItem::m_isVolume'.
    """
    #  reads the data member bool CustomRenderItem::m_isVolume
    return self.uglySide.call('ritual_get_16CustomRenderItem10m_isVolume')

  @m_textureFormat.GET
  def _getM_textureFormat(self) -> QImage.Format:
    """
    Reads Qt's data member 'QImage::Format
    CustomRenderItem::m_textureFormat'.
    """
    #  reads the data member QImage::Format CustomRenderItem::m_textureFormat
    return QImage.Format(self.uglySide.call(
        'ritual_get_16CustomRenderItem15m_textureFormat',
    ))

  @m_sliceIndexX.GET
  def _getM_sliceIndexX(self) -> int:
    """
    Reads Qt's data member 'int CustomRenderItem::m_sliceIndexX'.
    """
    #  reads the data member int CustomRenderItem::m_sliceIndexX
    return self.uglySide.call('ritual_get_16CustomRenderItem13m_sliceIndexX')

  @m_sliceIndexY.GET
  def _getM_sliceIndexY(self) -> int:
    """
    Reads Qt's data member 'int CustomRenderItem::m_sliceIndexY'.
    """
    #  reads the data member int CustomRenderItem::m_sliceIndexY
    return self.uglySide.call('ritual_get_16CustomRenderItem13m_sliceIndexY')

  @m_sliceIndexZ.GET
  def _getM_sliceIndexZ(self) -> int:
    """
    Reads Qt's data member 'int CustomRenderItem::m_sliceIndexZ'.
    """
    #  reads the data member int CustomRenderItem::m_sliceIndexZ
    return self.uglySide.call('ritual_get_16CustomRenderItem13m_sliceIndexZ')

  @m_sliceFractions.GET
  def _getM_sliceFractions(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D CustomRenderItem::m_sliceFractions' in
    place: what it gives stands for the member itself, and a change made
    through it changes this CustomRenderItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D CustomRenderItem::m_sliceFractions
    address = self.uglySide.call(
        'ritual_get_16CustomRenderItem16m_sliceFractions',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_alphaMultiplier.GET
  def _getM_alphaMultiplier(self) -> float:
    """
    Reads Qt's data member 'float CustomRenderItem::m_alphaMultiplier'.
    """
    #  reads the data member float CustomRenderItem::m_alphaMultiplier
    return self.uglySide.call(
        'ritual_get_16CustomRenderItem17m_alphaMultiplier',
    )

  @m_preserveOpacity.GET
  def _getM_preserveOpacity(self) -> bool:
    """
    Reads Qt's data member 'bool CustomRenderItem::m_preserveOpacity'.
    """
    #  reads the data member bool CustomRenderItem::m_preserveOpacity
    return self.uglySide.call(
        'ritual_get_16CustomRenderItem17m_preserveOpacity',
    )

  @m_useHighDefShader.GET
  def _getM_useHighDefShader(self) -> bool:
    """
    Reads Qt's data member 'bool CustomRenderItem::m_useHighDefShader'.
    """
    #  reads the data member bool CustomRenderItem::m_useHighDefShader
    return self.uglySide.call(
        'ritual_get_16CustomRenderItem18m_useHighDefShader',
    )

  @m_minBounds.GET
  def _getM_minBounds(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D CustomRenderItem::m_minBounds' in
    place: what it gives stands for the member itself, and a change made
    through it changes this CustomRenderItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D CustomRenderItem::m_minBounds
    address = self.uglySide.call(
        'ritual_get_16CustomRenderItem11m_minBounds',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_maxBounds.GET
  def _getM_maxBounds(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D CustomRenderItem::m_maxBounds' in
    place: what it gives stands for the member itself, and a change made
    through it changes this CustomRenderItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D CustomRenderItem::m_maxBounds
    address = self.uglySide.call(
        'ritual_get_16CustomRenderItem11m_maxBounds',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_minBoundsNormal.GET
  def _getM_minBoundsNormal(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D CustomRenderItem::m_minBoundsNormal' in
    place: what it gives stands for the member itself, and a change made
    through it changes this CustomRenderItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D CustomRenderItem::m_minBoundsNormal
    address = self.uglySide.call(
        'ritual_get_16CustomRenderItem17m_minBoundsNormal',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_maxBoundsNormal.GET
  def _getM_maxBoundsNormal(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D CustomRenderItem::m_maxBoundsNormal' in
    place: what it gives stands for the member itself, and a change made
    through it changes this CustomRenderItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D CustomRenderItem::m_maxBoundsNormal
    address = self.uglySide.call(
        'ritual_get_16CustomRenderItem17m_maxBoundsNormal',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_drawSlices.GET
  def _getM_drawSlices(self) -> bool:
    """
    Reads Qt's data member 'bool CustomRenderItem::m_drawSlices'.
    """
    #  reads the data member bool CustomRenderItem::m_drawSlices
    return self.uglySide.call('ritual_get_16CustomRenderItem12m_drawSlices')

  @m_drawSliceFrames.GET
  def _getM_drawSliceFrames(self) -> bool:
    """
    Reads Qt's data member 'bool CustomRenderItem::m_drawSliceFrames'.
    """
    #  reads the data member bool CustomRenderItem::m_drawSliceFrames
    return self.uglySide.call(
        'ritual_get_16CustomRenderItem17m_drawSliceFrames',
    )

  @m_sliceFrameColor.GET
  def _getM_sliceFrameColor(self) -> QVector4D:
    """
    Reads Qt's data member 'QVector4D CustomRenderItem::m_sliceFrameColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this CustomRenderItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector4D CustomRenderItem::m_sliceFrameColor
    address = self.uglySide.call(
        'ritual_get_16CustomRenderItem17m_sliceFrameColor',
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteInside(address, self)

  @m_sliceFrameWidths.GET
  def _getM_sliceFrameWidths(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D CustomRenderItem::m_sliceFrameWidths'
    in place: what it gives stands for the member itself, and a change made
    through it changes this CustomRenderItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D CustomRenderItem::m_sliceFrameWidths
    address = self.uglySide.call(
        'ritual_get_16CustomRenderItem18m_sliceFrameWidths',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_sliceFrameGaps.GET
  def _getM_sliceFrameGaps(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D CustomRenderItem::m_sliceFrameGaps' in
    place: what it gives stands for the member itself, and a change made
    through it changes this CustomRenderItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D CustomRenderItem::m_sliceFrameGaps
    address = self.uglySide.call(
        'ritual_get_16CustomRenderItem16m_sliceFrameGaps',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_sliceFrameThicknesses.GET
  def _getM_sliceFrameThicknesses(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    CustomRenderItem::m_sliceFrameThicknesses' in place: what it gives stands
    for the member itself, and a change made through it changes this
    CustomRenderItem. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      CustomRenderItem::m_sliceFrameThicknesses
    address = self.uglySide.call(
        'ritual_get_16CustomRenderItem23m_sliceFrameThicknesses',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  def texture(self) -> int:
    """
    Calls Qt's 'GLuint CustomRenderItem::texture() const'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#texture
    """
    #  GLuint CustomRenderItem::texture() const
    return self.uglySide.call('ritual_ZNK16CustomRenderItem7textureEv')

  def mesh(self) -> Optional[ObjectHelper]:
    """
    Calls Qt's 'ObjectHelper *CustomRenderItem::mesh() const'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#mesh

    Returns
    -------

    Optional[ObjectHelper]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ObjectHelper *CustomRenderItem::mesh() const
    address = self.uglySide.call('ritual_ZNK16CustomRenderItem4meshEv')
    from . import ObjectHelper
    return ObjectHelper._cuteAt(address)

  def scaling(self) -> QVector3D:
    """
    Calls Qt's 'const QVector3D &CustomRenderItem::scaling() const'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#scaling

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  const QVector3D &CustomRenderItem::scaling() const
    address = self.uglySide.call('ritual_ZNK16CustomRenderItem7scalingEv')
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def origScaling(self) -> QVector3D:
    """
    Calls Qt's 'const QVector3D &CustomRenderItem::origScaling() const'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#origScaling

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  const QVector3D &CustomRenderItem::origScaling() const
    address = self.uglySide.call(
        'ritual_ZNK16CustomRenderItem11origScalingEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def position(self) -> QVector3D:
    """
    Calls Qt's 'const QVector3D &CustomRenderItem::position() const'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#position

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  const QVector3D &CustomRenderItem::position() const
    address = self.uglySide.call('ritual_ZNK16CustomRenderItem8positionEv')
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def origPosition(self) -> QVector3D:
    """
    Calls Qt's 'const QVector3D &CustomRenderItem::origPosition() const'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#origPosition

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  const QVector3D &CustomRenderItem::origPosition() const
    address = self.uglySide.call(
        'ritual_ZNK16CustomRenderItem12origPositionEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def isPositionAbsolute(self) -> bool:
    """
    Calls Qt's 'bool CustomRenderItem::isPositionAbsolute() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#isPositionAbsolute
    """
    #  bool CustomRenderItem::isPositionAbsolute() const
    return self.uglySide.call(
        'ritual_ZNK16CustomRenderItem18isPositionAbsoluteEv',
    )

  def isScalingAbsolute(self) -> bool:
    """
    Calls Qt's 'bool CustomRenderItem::isScalingAbsolute() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#isScalingAbsolute
    """
    #  bool CustomRenderItem::isScalingAbsolute() const
    return self.uglySide.call(
        'ritual_ZNK16CustomRenderItem17isScalingAbsoluteEv',
    )

  def isBlendNeeded(self) -> bool:
    """
    Calls Qt's 'bool CustomRenderItem::isBlendNeeded() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#isBlendNeeded
    """
    #  bool CustomRenderItem::isBlendNeeded() const
    return self.uglySide.call(
        'ritual_ZNK16CustomRenderItem13isBlendNeededEv',
    )

  def isVisible(self) -> bool:
    """
    Calls Qt's 'bool CustomRenderItem::isVisible() const'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#isVisible
    """
    #  bool CustomRenderItem::isVisible() const
    return self.uglySide.call('ritual_ZNK16CustomRenderItem9isVisibleEv')

  def itemPointer(self) -> Optional[QCustom3DItem]:
    """
    Calls Qt's 'QCustom3DItem *CustomRenderItem::itemPointer() const'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#itemPointer

    Returns
    -------

    Optional[QCustom3DItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCustom3DItem *CustomRenderItem::itemPointer() const
    address = self.uglySide.call(
        'ritual_ZNK16CustomRenderItem11itemPointerEv',
    )
    from . import QCustom3DItem
    return QCustom3DItem._cuteAt(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool CustomRenderItem::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#isValid
    """
    #  bool CustomRenderItem::isValid() const
    return self.uglySide.call('ritual_ZNK16CustomRenderItem7isValidEv')

  def index(self) -> int:
    """
    Calls Qt's 'int CustomRenderItem::index() const'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#index
    """
    #  int CustomRenderItem::index() const
    return self.uglySide.call('ritual_ZNK16CustomRenderItem5indexEv')

  def isShadowCasting(self) -> bool:
    """
    Calls Qt's 'bool CustomRenderItem::isShadowCasting() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#isShadowCasting
    """
    #  bool CustomRenderItem::isShadowCasting() const
    return self.uglySide.call(
        'ritual_ZNK16CustomRenderItem15isShadowCastingEv',
    )

  def isFacingCamera(self) -> bool:
    """
    Calls Qt's 'bool CustomRenderItem::isFacingCamera() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#isFacingCamera
    """
    #  bool CustomRenderItem::isFacingCamera() const
    return self.uglySide.call(
        'ritual_ZNK16CustomRenderItem14isFacingCameraEv',
    )

  def isLabel(self) -> bool:
    """
    Calls Qt's 'bool CustomRenderItem::isLabel() const'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#isLabel
    """
    #  bool CustomRenderItem::isLabel() const
    return self.uglySide.call('ritual_ZNK16CustomRenderItem7isLabelEv')

  def textureWidth(self) -> int:
    """
    Calls Qt's 'int CustomRenderItem::textureWidth() const'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#textureWidth
    """
    #  int CustomRenderItem::textureWidth() const
    return self.uglySide.call('ritual_ZNK16CustomRenderItem12textureWidthEv')

  def textureHeight(self) -> int:
    """
    Calls Qt's 'int CustomRenderItem::textureHeight() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#textureHeight
    """
    #  int CustomRenderItem::textureHeight() const
    return self.uglySide.call(
        'ritual_ZNK16CustomRenderItem13textureHeightEv',
    )

  def textureDepth(self) -> int:
    """
    Calls Qt's 'int CustomRenderItem::textureDepth() const'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#textureDepth
    """
    #  int CustomRenderItem::textureDepth() const
    return self.uglySide.call('ritual_ZNK16CustomRenderItem12textureDepthEv')

  def textureSize(self) -> int:
    """
    Calls Qt's 'int CustomRenderItem::textureSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#textureSize
    """
    #  int CustomRenderItem::textureSize() const
    return self.uglySide.call('ritual_ZNK16CustomRenderItem11textureSizeEv')

  def colorTable(self) -> QList[QVector4D]:
    """
    Calls Qt's 'const QList<QVector4D> &CustomRenderItem::colorTable()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#colorTable

    Returns
    -------

    QList[QVector4D]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<QVector4D> &CustomRenderItem::colorTable() const
    address = self.uglySide.call(
        'ritual_ZNK16CustomRenderItem10colorTableEv',
    )
    from ..QtGui import QVector4D
    return QList[QVector4D]._cuteOwning(address)

  def isVolume(self) -> bool:
    """
    Calls Qt's 'bool CustomRenderItem::isVolume() const'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#isVolume
    """
    #  bool CustomRenderItem::isVolume() const
    return self.uglySide.call('ritual_ZNK16CustomRenderItem8isVolumeEv')

  def textureFormat(self) -> QImage.Format:
    """
    Calls Qt's 'QImage::Format CustomRenderItem::textureFormat() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#textureFormat

    Returns
    -------

    QImage.Format
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QImage.Format(number)'
      gives.
    """
    #  QImage::Format CustomRenderItem::textureFormat() const
    return QImage.Format(self.uglySide.call(
        'ritual_ZNK16CustomRenderItem13textureFormatEv',
    ))

  def sliceFractions(self) -> QVector3D:
    """
    Calls Qt's 'const QVector3D &CustomRenderItem::sliceFractions() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#sliceFractions

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  const QVector3D &CustomRenderItem::sliceFractions() const
    address = self.uglySide.call(
        'ritual_ZNK16CustomRenderItem14sliceFractionsEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def sliceIndexX(self) -> int:
    """
    Calls Qt's 'int CustomRenderItem::sliceIndexX() const'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#sliceIndexX
    """
    #  int CustomRenderItem::sliceIndexX() const
    return self.uglySide.call('ritual_ZNK16CustomRenderItem11sliceIndexXEv')

  def sliceIndexY(self) -> int:
    """
    Calls Qt's 'int CustomRenderItem::sliceIndexY() const'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#sliceIndexY
    """
    #  int CustomRenderItem::sliceIndexY() const
    return self.uglySide.call('ritual_ZNK16CustomRenderItem11sliceIndexYEv')

  def sliceIndexZ(self) -> int:
    """
    Calls Qt's 'int CustomRenderItem::sliceIndexZ() const'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#sliceIndexZ
    """
    #  int CustomRenderItem::sliceIndexZ() const
    return self.uglySide.call('ritual_ZNK16CustomRenderItem11sliceIndexZEv')

  def alphaMultiplier(self) -> float:
    """
    Calls Qt's 'float CustomRenderItem::alphaMultiplier() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#alphaMultiplier
    """
    #  float CustomRenderItem::alphaMultiplier() const
    return self.uglySide.call(
        'ritual_ZNK16CustomRenderItem15alphaMultiplierEv',
    )

  def preserveOpacity(self) -> bool:
    """
    Calls Qt's 'bool CustomRenderItem::preserveOpacity() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#preserveOpacity
    """
    #  bool CustomRenderItem::preserveOpacity() const
    return self.uglySide.call(
        'ritual_ZNK16CustomRenderItem15preserveOpacityEv',
    )

  def useHighDefShader(self) -> bool:
    """
    Calls Qt's 'bool CustomRenderItem::useHighDefShader() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#useHighDefShader
    """
    #  bool CustomRenderItem::useHighDefShader() const
    return self.uglySide.call(
        'ritual_ZNK16CustomRenderItem16useHighDefShaderEv',
    )

  def minBounds(self) -> QVector3D:
    """
    Calls Qt's 'const QVector3D &CustomRenderItem::minBounds() const'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#minBounds

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  const QVector3D &CustomRenderItem::minBounds() const
    address = self.uglySide.call('ritual_ZNK16CustomRenderItem9minBoundsEv')
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def maxBounds(self) -> QVector3D:
    """
    Calls Qt's 'const QVector3D &CustomRenderItem::maxBounds() const'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#maxBounds

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  const QVector3D &CustomRenderItem::maxBounds() const
    address = self.uglySide.call('ritual_ZNK16CustomRenderItem9maxBoundsEv')
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def minBoundsNormal(self) -> QVector3D:
    """
    Calls Qt's 'const QVector3D &CustomRenderItem::minBoundsNormal() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#minBoundsNormal

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  const QVector3D &CustomRenderItem::minBoundsNormal() const
    address = self.uglySide.call(
        'ritual_ZNK16CustomRenderItem15minBoundsNormalEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def maxBoundsNormal(self) -> QVector3D:
    """
    Calls Qt's 'const QVector3D &CustomRenderItem::maxBoundsNormal() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#maxBoundsNormal

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  const QVector3D &CustomRenderItem::maxBoundsNormal() const
    address = self.uglySide.call(
        'ritual_ZNK16CustomRenderItem15maxBoundsNormalEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def drawSlices(self) -> bool:
    """
    Calls Qt's 'bool CustomRenderItem::drawSlices() const'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#drawSlices
    """
    #  bool CustomRenderItem::drawSlices() const
    return self.uglySide.call('ritual_ZNK16CustomRenderItem10drawSlicesEv')

  def drawSliceFrames(self) -> bool:
    """
    Calls Qt's 'bool CustomRenderItem::drawSliceFrames() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#drawSliceFrames
    """
    #  bool CustomRenderItem::drawSliceFrames() const
    return self.uglySide.call(
        'ritual_ZNK16CustomRenderItem15drawSliceFramesEv',
    )

  def sliceFrameColor(self) -> QVector4D:
    """
    Calls Qt's 'const QVector4D &CustomRenderItem::sliceFrameColor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#sliceFrameColor

    Returns
    -------

    QVector4D
      A new cute QVector4D around the copy Qt gave back. Python owns it.
    """
    #  const QVector4D &CustomRenderItem::sliceFrameColor() const
    address = self.uglySide.call(
        'ritual_ZNK16CustomRenderItem15sliceFrameColorEv',
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteOwning(address)

  def sliceFrameWidths(self) -> QVector3D:
    """
    Calls Qt's 'const QVector3D &CustomRenderItem::sliceFrameWidths() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#sliceFrameWidths

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  const QVector3D &CustomRenderItem::sliceFrameWidths() const
    address = self.uglySide.call(
        'ritual_ZNK16CustomRenderItem16sliceFrameWidthsEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def sliceFrameGaps(self) -> QVector3D:
    """
    Calls Qt's 'const QVector3D &CustomRenderItem::sliceFrameGaps() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#sliceFrameGaps

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  const QVector3D &CustomRenderItem::sliceFrameGaps() const
    address = self.uglySide.call(
        'ritual_ZNK16CustomRenderItem14sliceFrameGapsEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def sliceFrameThicknesses(self) -> QVector3D:
    """
    Calls Qt's 'const QVector3D &CustomRenderItem::sliceFrameThicknesses()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#sliceFrameThicknesses

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  const QVector3D &CustomRenderItem::sliceFrameThicknesses() const
    address = self.uglySide.call(
        'ritual_ZNK16CustomRenderItem21sliceFrameThicknessesEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.SET
  def _setM_texture(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint CustomRenderItem::m_texture'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_texture', value, int)
    #  writes the data member GLuint CustomRenderItem::m_texture
    self.uglySide.call('ritual_set_16CustomRenderItem9m_texture', value)

  @m_scaling.SET
  def _setM_scaling(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D CustomRenderItem::m_scaling'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_scaling', value, QVector3D)
    #  writes the data member QVector3D CustomRenderItem::m_scaling
    self.uglySide.call(
        'ritual_set_16CustomRenderItem9m_scaling', self._valueOf(value),
    )

  @m_origScaling.SET
  def _setM_origScaling(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D CustomRenderItem::m_origScaling'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_origScaling', value, QVector3D)
    #  writes the data member QVector3D CustomRenderItem::m_origScaling
    self.uglySide.call(
        'ritual_set_16CustomRenderItem13m_origScaling', self._valueOf(value),
    )

  @m_position.SET
  def _setM_position(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D CustomRenderItem::m_position'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_position', value, QVector3D)
    #  writes the data member QVector3D CustomRenderItem::m_position
    self.uglySide.call(
        'ritual_set_16CustomRenderItem10m_position', self._valueOf(value),
    )

  @m_origPosition.SET
  def _setM_origPosition(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D CustomRenderItem::m_origPosition'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_origPosition', value, QVector3D)
    #  writes the data member QVector3D CustomRenderItem::m_origPosition
    self.uglySide.call(
        'ritual_set_16CustomRenderItem14m_origPosition',
        self._valueOf(value),
    )

  @m_positionAbsolute.SET
  def _setM_positionAbsolute(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool CustomRenderItem::m_positionAbsolute'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_positionAbsolute', value, bool)
    #  writes the data member bool CustomRenderItem::m_positionAbsolute
    self.uglySide.call(
        'ritual_set_16CustomRenderItem18m_positionAbsolute', value,
    )

  @m_scalingAbsolute.SET
  def _setM_scalingAbsolute(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool CustomRenderItem::m_scalingAbsolute'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_scalingAbsolute', value, bool)
    #  writes the data member bool CustomRenderItem::m_scalingAbsolute
    self.uglySide.call(
        'ritual_set_16CustomRenderItem17m_scalingAbsolute', value,
    )

  @m_object.SET
  def _setM_object(self, value: ObjectHelper) -> None:
    """
    Writes Qt's data member 'ObjectHelper * CustomRenderItem::m_object'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import ObjectHelper
    if not isinstance(value, (ObjectHelper, NoneType)):
      raise TypeException('m_object', value, ObjectHelper, NoneType)
    #  writes the data member ObjectHelper * CustomRenderItem::m_object
    self.uglySide.call(
        'ritual_set_16CustomRenderItem8m_object', self._addressOf(value),
    )

  @m_needBlend.SET
  def _setM_needBlend(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool CustomRenderItem::m_needBlend'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_needBlend', value, bool)
    #  writes the data member bool CustomRenderItem::m_needBlend
    self.uglySide.call('ritual_set_16CustomRenderItem11m_needBlend', value)

  @m_visible.SET
  def _setM_visible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool CustomRenderItem::m_visible'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_visible', value, bool)
    #  writes the data member bool CustomRenderItem::m_visible
    self.uglySide.call('ritual_set_16CustomRenderItem9m_visible', value)

  @m_valid.SET
  def _setM_valid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool CustomRenderItem::m_valid'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_valid', value, bool)
    #  writes the data member bool CustomRenderItem::m_valid
    self.uglySide.call('ritual_set_16CustomRenderItem7m_valid', value)

  @m_index.SET
  def _setM_index(self, value: int) -> None:
    """
    Writes Qt's data member 'int CustomRenderItem::m_index'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_index', value, int)
    #  writes the data member int CustomRenderItem::m_index
    self.uglySide.call('ritual_set_16CustomRenderItem7m_index', value)

  @m_shadowCasting.SET
  def _setM_shadowCasting(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool CustomRenderItem::m_shadowCasting'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_shadowCasting', value, bool)
    #  writes the data member bool CustomRenderItem::m_shadowCasting
    self.uglySide.call(
        'ritual_set_16CustomRenderItem15m_shadowCasting', value,
    )

  @m_isFacingCamera.SET
  def _setM_isFacingCamera(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool CustomRenderItem::m_isFacingCamera'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isFacingCamera', value, bool)
    #  writes the data member bool CustomRenderItem::m_isFacingCamera
    self.uglySide.call(
        'ritual_set_16CustomRenderItem16m_isFacingCamera', value,
    )

  @m_item.SET
  def _setM_item(self, value: QCustom3DItem) -> None:
    """
    Writes Qt's data member 'QCustom3DItem * CustomRenderItem::m_item'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QCustom3DItem
    if not isinstance(value, (QCustom3DItem, NoneType)):
      raise TypeException('m_item', value, QCustom3DItem, NoneType)
    #  writes the data member QCustom3DItem * CustomRenderItem::m_item
    self.uglySide.call(
        'ritual_set_16CustomRenderItem6m_item', self._addressOf(value),
    )

  @m_renderer.SET
  def _setM_renderer(self, value: Abstract3DRenderer) -> None:
    """
    Writes Qt's data member 'Abstract3DRenderer *
    CustomRenderItem::m_renderer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import Abstract3DRenderer
    if not isinstance(value, (Abstract3DRenderer, NoneType)):
      raise TypeException('m_renderer', value, Abstract3DRenderer, NoneType)
    #  writes the data member Abstract3DRenderer *
    #      CustomRenderItem::m_renderer
    self.uglySide.call(
        'ritual_set_16CustomRenderItem10m_renderer', self._addressOf(value),
    )

  @m_labelItem.SET
  def _setM_labelItem(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool CustomRenderItem::m_labelItem'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_labelItem', value, bool)
    #  writes the data member bool CustomRenderItem::m_labelItem
    self.uglySide.call('ritual_set_16CustomRenderItem11m_labelItem', value)

  @m_textureWidth.SET
  def _setM_textureWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int CustomRenderItem::m_textureWidth'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_textureWidth', value, int)
    #  writes the data member int CustomRenderItem::m_textureWidth
    self.uglySide.call(
        'ritual_set_16CustomRenderItem14m_textureWidth', value,
    )

  @m_textureHeight.SET
  def _setM_textureHeight(self, value: int) -> None:
    """
    Writes Qt's data member 'int CustomRenderItem::m_textureHeight'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_textureHeight', value, int)
    #  writes the data member int CustomRenderItem::m_textureHeight
    self.uglySide.call(
        'ritual_set_16CustomRenderItem15m_textureHeight', value,
    )

  @m_textureDepth.SET
  def _setM_textureDepth(self, value: int) -> None:
    """
    Writes Qt's data member 'int CustomRenderItem::m_textureDepth'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_textureDepth', value, int)
    #  writes the data member int CustomRenderItem::m_textureDepth
    self.uglySide.call(
        'ritual_set_16CustomRenderItem14m_textureDepth', value,
    )

  @m_colorTable.SET
  def _setM_colorTable(self, value: QList[QVector4D]) -> None:
    """
    Writes Qt's data member 'QList<QVector4D>
    CustomRenderItem::m_colorTable'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QVector4D
    if isinstance(value, (list, tuple)):
      value = QList[QVector4D](value)
    if not isinstance(value, QList[QVector4D]):
      raise TypeException('m_colorTable', value, QList[QVector4D])
    #  writes the data member QList<QVector4D> CustomRenderItem::m_colorTable
    self.uglySide.call(
        'ritual_set_16CustomRenderItem12m_colorTable', self._valueOf(value),
    )

  @m_isVolume.SET
  def _setM_isVolume(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool CustomRenderItem::m_isVolume'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isVolume', value, bool)
    #  writes the data member bool CustomRenderItem::m_isVolume
    self.uglySide.call('ritual_set_16CustomRenderItem10m_isVolume', value)

  @m_textureFormat.SET
  def _setM_textureFormat(self, value: QImage.Format) -> None:
    """
    Writes Qt's data member 'QImage::Format
    CustomRenderItem::m_textureFormat'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QImage.Format):
      raise TypeException('m_textureFormat', value, QImage.Format)
    #  writes the data member QImage::Format
    #      CustomRenderItem::m_textureFormat
    self.uglySide.call(
        'ritual_set_16CustomRenderItem15m_textureFormat', value.value,
    )

  @m_sliceIndexX.SET
  def _setM_sliceIndexX(self, value: int) -> None:
    """
    Writes Qt's data member 'int CustomRenderItem::m_sliceIndexX'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_sliceIndexX', value, int)
    #  writes the data member int CustomRenderItem::m_sliceIndexX
    self.uglySide.call('ritual_set_16CustomRenderItem13m_sliceIndexX', value)

  @m_sliceIndexY.SET
  def _setM_sliceIndexY(self, value: int) -> None:
    """
    Writes Qt's data member 'int CustomRenderItem::m_sliceIndexY'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_sliceIndexY', value, int)
    #  writes the data member int CustomRenderItem::m_sliceIndexY
    self.uglySide.call('ritual_set_16CustomRenderItem13m_sliceIndexY', value)

  @m_sliceIndexZ.SET
  def _setM_sliceIndexZ(self, value: int) -> None:
    """
    Writes Qt's data member 'int CustomRenderItem::m_sliceIndexZ'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_sliceIndexZ', value, int)
    #  writes the data member int CustomRenderItem::m_sliceIndexZ
    self.uglySide.call('ritual_set_16CustomRenderItem13m_sliceIndexZ', value)

  @m_sliceFractions.SET
  def _setM_sliceFractions(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D CustomRenderItem::m_sliceFractions'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_sliceFractions', value, QVector3D)
    #  writes the data member QVector3D CustomRenderItem::m_sliceFractions
    self.uglySide.call(
        'ritual_set_16CustomRenderItem16m_sliceFractions',
        self._valueOf(value),
    )

  @m_alphaMultiplier.SET
  def _setM_alphaMultiplier(self, value: float) -> None:
    """
    Writes Qt's data member 'float CustomRenderItem::m_alphaMultiplier'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_alphaMultiplier', value, int, float)
    #  writes the data member float CustomRenderItem::m_alphaMultiplier
    self.uglySide.call(
        'ritual_set_16CustomRenderItem17m_alphaMultiplier', value,
    )

  @m_preserveOpacity.SET
  def _setM_preserveOpacity(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool CustomRenderItem::m_preserveOpacity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_preserveOpacity', value, bool)
    #  writes the data member bool CustomRenderItem::m_preserveOpacity
    self.uglySide.call(
        'ritual_set_16CustomRenderItem17m_preserveOpacity', value,
    )

  @m_useHighDefShader.SET
  def _setM_useHighDefShader(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool CustomRenderItem::m_useHighDefShader'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_useHighDefShader', value, bool)
    #  writes the data member bool CustomRenderItem::m_useHighDefShader
    self.uglySide.call(
        'ritual_set_16CustomRenderItem18m_useHighDefShader', value,
    )

  @m_minBounds.SET
  def _setM_minBounds(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D CustomRenderItem::m_minBounds'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_minBounds', value, QVector3D)
    #  writes the data member QVector3D CustomRenderItem::m_minBounds
    self.uglySide.call(
        'ritual_set_16CustomRenderItem11m_minBounds', self._valueOf(value),
    )

  @m_maxBounds.SET
  def _setM_maxBounds(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D CustomRenderItem::m_maxBounds'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_maxBounds', value, QVector3D)
    #  writes the data member QVector3D CustomRenderItem::m_maxBounds
    self.uglySide.call(
        'ritual_set_16CustomRenderItem11m_maxBounds', self._valueOf(value),
    )

  @m_minBoundsNormal.SET
  def _setM_minBoundsNormal(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D CustomRenderItem::m_minBoundsNormal'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_minBoundsNormal', value, QVector3D)
    #  writes the data member QVector3D CustomRenderItem::m_minBoundsNormal
    self.uglySide.call(
        'ritual_set_16CustomRenderItem17m_minBoundsNormal',
        self._valueOf(value),
    )

  @m_maxBoundsNormal.SET
  def _setM_maxBoundsNormal(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D CustomRenderItem::m_maxBoundsNormal'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_maxBoundsNormal', value, QVector3D)
    #  writes the data member QVector3D CustomRenderItem::m_maxBoundsNormal
    self.uglySide.call(
        'ritual_set_16CustomRenderItem17m_maxBoundsNormal',
        self._valueOf(value),
    )

  @m_drawSlices.SET
  def _setM_drawSlices(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool CustomRenderItem::m_drawSlices'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_drawSlices', value, bool)
    #  writes the data member bool CustomRenderItem::m_drawSlices
    self.uglySide.call('ritual_set_16CustomRenderItem12m_drawSlices', value)

  @m_drawSliceFrames.SET
  def _setM_drawSliceFrames(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool CustomRenderItem::m_drawSliceFrames'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_drawSliceFrames', value, bool)
    #  writes the data member bool CustomRenderItem::m_drawSliceFrames
    self.uglySide.call(
        'ritual_set_16CustomRenderItem17m_drawSliceFrames', value,
    )

  @m_sliceFrameColor.SET
  def _setM_sliceFrameColor(self, value: QVector4D) -> None:
    """
    Writes Qt's data member 'QVector4D CustomRenderItem::m_sliceFrameColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector4D
    if not isinstance(value, QVector4D):
      raise TypeException('m_sliceFrameColor', value, QVector4D)
    #  writes the data member QVector4D CustomRenderItem::m_sliceFrameColor
    self.uglySide.call(
        'ritual_set_16CustomRenderItem17m_sliceFrameColor',
        self._valueOf(value),
    )

  @m_sliceFrameWidths.SET
  def _setM_sliceFrameWidths(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D CustomRenderItem::m_sliceFrameWidths'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_sliceFrameWidths', value, QVector3D)
    #  writes the data member QVector3D CustomRenderItem::m_sliceFrameWidths
    self.uglySide.call(
        'ritual_set_16CustomRenderItem18m_sliceFrameWidths',
        self._valueOf(value),
    )

  @m_sliceFrameGaps.SET
  def _setM_sliceFrameGaps(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D CustomRenderItem::m_sliceFrameGaps'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_sliceFrameGaps', value, QVector3D)
    #  writes the data member QVector3D CustomRenderItem::m_sliceFrameGaps
    self.uglySide.call(
        'ritual_set_16CustomRenderItem16m_sliceFrameGaps',
        self._valueOf(value),
    )

  @m_sliceFrameThicknesses.SET
  def _setM_sliceFrameThicknesses(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    CustomRenderItem::m_sliceFrameThicknesses'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_sliceFrameThicknesses', value, QVector3D)
    #  writes the data member QVector3D
    #      CustomRenderItem::m_sliceFrameThicknesses
    self.uglySide.call(
        'ritual_set_16CustomRenderItem23m_sliceFrameThicknesses',
        self._valueOf(value),
    )

  @overload(int)
  def setTexture(self, texture: int) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setTexture(GLuint texture)'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#setTexture

    Parameters
    ----------

    texture : int
      Passed on as it is.
    """
    #  void CustomRenderItem::setTexture(GLuint texture)
    self.uglySide.call('ritual_ZN16CustomRenderItem10setTextureEj', texture)

  @overload(QVector3D)
  def setScaling(self, scaling: QVector3D) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setScaling(const QVector3D &scaling)'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#setScaling

    Parameters
    ----------

    scaling : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void CustomRenderItem::setScaling(const QVector3D &scaling)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem10setScalingERK9QVector3D',
        self._valueOf(scaling),
    )

  @overload(QVector3D)
  def setOrigScaling(self, scaling: QVector3D) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setOrigScaling(const QVector3D
    &scaling)'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#setOrigScaling

    Parameters
    ----------

    scaling : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void CustomRenderItem::setOrigScaling(const QVector3D &scaling)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem14setOrigScalingERK9QVector3D',
        self._valueOf(scaling),
    )

  @overload(QVector3D)
  def setPosition(self, position: QVector3D) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setPosition(const QVector3D
    &position)'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#setPosition

    Parameters
    ----------

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void CustomRenderItem::setPosition(const QVector3D &position)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem11setPositionERK9QVector3D',
        self._valueOf(position),
    )

  @overload(QVector3D)
  def setOrigPosition(self, position: QVector3D) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setOrigPosition(const QVector3D
    &position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#setOrigPosition

    Parameters
    ----------

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void CustomRenderItem::setOrigPosition(const QVector3D &position)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem15setOrigPositionERK9QVector3D',
        self._valueOf(position),
    )

  @overload(bool)
  def setPositionAbsolute(self, absolute: bool) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setPositionAbsolute(bool absolute)'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#setPositionAbsolute

    Parameters
    ----------

    absolute : bool
      Passed on as it is.
    """
    #  void CustomRenderItem::setPositionAbsolute(bool absolute)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem19setPositionAbsoluteEb', absolute,
    )

  @overload(bool)
  def setScalingAbsolute(self, absolute: bool) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setScalingAbsolute(bool absolute)'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#setScalingAbsolute

    Parameters
    ----------

    absolute : bool
      Passed on as it is.
    """
    #  void CustomRenderItem::setScalingAbsolute(bool absolute)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem18setScalingAbsoluteEb', absolute,
    )

  @overload(bool)
  def setBlendNeeded(self, blend: bool) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setBlendNeeded(bool blend)'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#setBlendNeeded

    Parameters
    ----------

    blend : bool
      Passed on as it is.
    """
    #  void CustomRenderItem::setBlendNeeded(bool blend)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem14setBlendNeededEb', blend,
    )

  @overload(bool)
  def setVisible(self, visible: bool) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setVisible(bool visible)'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#setVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void CustomRenderItem::setVisible(bool visible)
    self.uglySide.call('ritual_ZN16CustomRenderItem10setVisibleEb', visible)

  @overload(QCustom3DItem)
  @overload(NoneType)
  def setItemPointer(self, item: Optional[QCustom3DItem]) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setItemPointer(QCustom3DItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#setItemPointer

    Parameters
    ----------

    item : Optional[QCustom3DItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void CustomRenderItem::setItemPointer(QCustom3DItem *item)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem14setItemPointerEP13QCustom3DItem',
        self._addressOf(item),
    )

  @overload(bool)
  def setValid(self, valid: bool) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setValid(bool valid)'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#setValid

    Parameters
    ----------

    valid : bool
      Passed on as it is.
    """
    #  void CustomRenderItem::setValid(bool valid)
    self.uglySide.call('ritual_ZN16CustomRenderItem8setValidEb', valid)

  @overload(int)
  def setIndex(self, index: int) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setIndex(int index)'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#setIndex

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void CustomRenderItem::setIndex(int index)
    self.uglySide.call('ritual_ZN16CustomRenderItem8setIndexEi', index)

  @overload(bool)
  def setShadowCasting(self, shadowCasting: bool) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setShadowCasting(bool shadowCasting)'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#setShadowCasting

    Parameters
    ----------

    shadowCasting : bool
      Passed on as it is.
    """
    #  void CustomRenderItem::setShadowCasting(bool shadowCasting)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem16setShadowCastingEb', shadowCasting,
    )

  @overload(bool)
  def setFacingCamera(self, facing: bool) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setFacingCamera(bool facing)'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#setFacingCamera

    Parameters
    ----------

    facing : bool
      Passed on as it is.
    """
    #  void CustomRenderItem::setFacingCamera(bool facing)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem15setFacingCameraEb', facing,
    )

  @overload(Abstract3DRenderer)
  @overload(NoneType)
  def setRenderer(self, renderer: Optional[Abstract3DRenderer]) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setRenderer(Abstract3DRenderer
    *renderer)'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#setRenderer

    Parameters
    ----------

    renderer : Optional[Abstract3DRenderer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void CustomRenderItem::setRenderer(Abstract3DRenderer *renderer)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem11setRendererEP18Abstract3DRenderer',
        self._addressOf(renderer),
    )

  @overload(bool)
  def setLabelItem(self, isLabel: bool) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setLabelItem(bool isLabel)'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#setLabelItem

    Parameters
    ----------

    isLabel : bool
      Passed on as it is.
    """
    #  void CustomRenderItem::setLabelItem(bool isLabel)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem12setLabelItemEb', isLabel,
    )

  @overload(int)
  def setTextureWidth(self, width: int) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setTextureWidth(int width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#setTextureWidth

    Parameters
    ----------

    width : int
      Passed on as it is.
    """
    #  void CustomRenderItem::setTextureWidth(int width)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem15setTextureWidthEi', width,
    )

  @overload(int)
  def setTextureHeight(self, height: int) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setTextureHeight(int height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#setTextureHeight

    Parameters
    ----------

    height : int
      Passed on as it is.
    """
    #  void CustomRenderItem::setTextureHeight(int height)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem16setTextureHeightEi', height,
    )

  @overload(int)
  def setTextureDepth(self, depth: int) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setTextureDepth(int depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#setTextureDepth

    Parameters
    ----------

    depth : int
      Passed on as it is.
    """
    #  void CustomRenderItem::setTextureDepth(int depth)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem15setTextureDepthEi', depth,
    )

  @overload(QList[QVector4D])
  def setColorTable(self, colors: QList[QVector4D]) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setColorTable(const QList<QVector4D>
    &colors)'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#setColorTable

    Parameters
    ----------

    colors : QList[QVector4D]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void CustomRenderItem::setColorTable(const QList<QVector4D> &colors)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem13setColorTableERK5QListI9QVector4DE',
        self._valueOf(colors),
    )

  @overload(QList['quint32'])
  def setColorTable(self, colors: QList['quint32']) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setColorTable(const QList<QRgb>
    &colors)'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#setColorTable

    Parameters
    ----------

    colors : QList['quint32']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void CustomRenderItem::setColorTable(const QList<QRgb> &colors)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem13setColorTableERK5QListIjE',
        self._valueOf(colors),
    )

  @overload(bool)
  def setVolume(self, volume: bool) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setVolume(bool volume)'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#setVolume

    Parameters
    ----------

    volume : bool
      Passed on as it is.
    """
    #  void CustomRenderItem::setVolume(bool volume)
    self.uglySide.call('ritual_ZN16CustomRenderItem9setVolumeEb', volume)

  @overload(QImage.Format)
  def setTextureFormat(self, format: QImage.Format) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setTextureFormat(QImage::Format
    format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#setTextureFormat

    Parameters
    ----------

    format : QImage.Format
      Passed on as its number.
    """
    #  void CustomRenderItem::setTextureFormat(QImage::Format format)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem16setTextureFormatEN6QImage6FormatE',
        format.value,
    )

  @overload(int)
  def setSliceIndexX(self, index: int) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setSliceIndexX(int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#setSliceIndexX

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void CustomRenderItem::setSliceIndexX(int index)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem14setSliceIndexXEi', index,
    )

  @overload(int)
  def setSliceIndexY(self, index: int) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setSliceIndexY(int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#setSliceIndexY

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void CustomRenderItem::setSliceIndexY(int index)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem14setSliceIndexYEi', index,
    )

  @overload(int)
  def setSliceIndexZ(self, index: int) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setSliceIndexZ(int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#setSliceIndexZ

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void CustomRenderItem::setSliceIndexZ(int index)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem14setSliceIndexZEi', index,
    )

  @overload(float)
  def setAlphaMultiplier(self, mult: float) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setAlphaMultiplier(float mult)'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#setAlphaMultiplier

    Parameters
    ----------

    mult : float
      Passed on as it is.
    """
    #  void CustomRenderItem::setAlphaMultiplier(float mult)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem18setAlphaMultiplierEf', mult,
    )

  @overload(bool)
  def setPreserveOpacity(self, enable: bool) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setPreserveOpacity(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#setPreserveOpacity

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void CustomRenderItem::setPreserveOpacity(bool enable)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem18setPreserveOpacityEb', enable,
    )

  @overload(bool)
  def setUseHighDefShader(self, enable: bool) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setUseHighDefShader(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#setUseHighDefShader

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void CustomRenderItem::setUseHighDefShader(bool enable)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem19setUseHighDefShaderEb', enable,
    )

  @overload(QVector3D)
  def setMinBounds(self, bounds: QVector3D) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setMinBounds(const QVector3D
    &bounds)'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#setMinBounds

    Parameters
    ----------

    bounds : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void CustomRenderItem::setMinBounds(const QVector3D &bounds)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem12setMinBoundsERK9QVector3D',
        self._valueOf(bounds),
    )

  @overload(QVector3D)
  def setMaxBounds(self, bounds: QVector3D) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setMaxBounds(const QVector3D
    &bounds)'.

    Qt's own words: https://doc.qt.io/qt-6/customrenderitem.html#setMaxBounds

    Parameters
    ----------

    bounds : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void CustomRenderItem::setMaxBounds(const QVector3D &bounds)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem12setMaxBoundsERK9QVector3D',
        self._valueOf(bounds),
    )

  @overload(bool)
  def setDrawSlices(self, enable: bool) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setDrawSlices(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#setDrawSlices

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void CustomRenderItem::setDrawSlices(bool enable)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem13setDrawSlicesEb', enable,
    )

  @overload(bool)
  def setDrawSliceFrames(self, enable: bool) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setDrawSliceFrames(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#setDrawSliceFrames

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void CustomRenderItem::setDrawSliceFrames(bool enable)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem18setDrawSliceFramesEb', enable,
    )

  @overload(QColor)
  def setSliceFrameColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setSliceFrameColor(const QColor
    &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#setSliceFrameColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void CustomRenderItem::setSliceFrameColor(const QColor &color)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem18setSliceFrameColorERK6QColor',
        self._valueOf(color),
    )

  @overload(QVector3D)
  def setSliceFrameWidths(self, widths: QVector3D) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setSliceFrameWidths(const QVector3D
    &widths)'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#setSliceFrameWidths

    Parameters
    ----------

    widths : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void CustomRenderItem::setSliceFrameWidths(const QVector3D &widths)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem19setSliceFrameWidthsERK9QVector3D',
        self._valueOf(widths),
    )

  @overload(QVector3D)
  def setSliceFrameGaps(self, gaps: QVector3D) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setSliceFrameGaps(const QVector3D
    &gaps)'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#setSliceFrameGaps

    Parameters
    ----------

    gaps : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void CustomRenderItem::setSliceFrameGaps(const QVector3D &gaps)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem17setSliceFrameGapsERK9QVector3D',
        self._valueOf(gaps),
    )

  @overload(QVector3D)
  def setSliceFrameThicknesses(self, thicknesses: QVector3D) -> None:
    """
    Calls Qt's 'void CustomRenderItem::setSliceFrameThicknesses(const
    QVector3D &thicknesses)'.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#setSliceFrameThicknesses

    Parameters
    ----------

    thicknesses : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void CustomRenderItem::setSliceFrameThicknesses(const QVector3D
    #      &thicknesses)
    self.uglySide.call(
        'ritual_ZN16CustomRenderItem24setSliceFrameThicknessesERK9QVector3D',
        self._valueOf(thicknesses),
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
    Notes what was given, for Qt's 'CustomRenderItem::CustomRenderItem()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/customrenderitem.html#CustomRenderItem
    """
    #  CustomRenderItem::CustomRenderItem()
    self._noteCreation(CustomRenderItem, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN16CustomRenderItemC1Ev',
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
  def setMesh(*__, **_) -> Never:
    """
    Qt's 'bool CustomRenderItem::setMesh(const QString &meshFile)': leans on
    'MeshLoader::loadOBJ(QString const&, QList<QVector3D>&,
    QList<QVector2D>&, QList<QVector3D>&)', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'CustomRenderItem.setMesh' has no cute function yet. Qt's 'bool "
        "CustomRenderItem::setMesh(const QString &meshFile)': leans on "
        "'MeshLoader::loadOBJ(QString const&, QList<QVector3D>&, "
        "QList<QVector2D>&, QList<QVector3D>&)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")


#  Qt's 'QHash<QCustom3DItem *, CustomRenderItem *>', which
#  'QHash[QCustom3DItem, CustomRenderItem]' gives. It is completed here, in
#  the file of the class whose rituals it has. Qt has a name of its own for
#  it.
from . import QCustom3DItem
CustomRenderItemArray = QHash.createSpecialization(
    QCustom3DItem, CustomRenderItem, 'address',
    keyCrossing='address',
    name='CustomRenderItemArray',
    make='ritual_map_make_QHash_QCustom3DItem_ptr_CustomRenderItem_ptr',
    put='ritual_map_put_QHash_QCustom3DItem_ptr_CustomRenderItem_ptr',
    size='ritual_map_size_QHash_QCustom3DItem_ptr_CustomRenderItem_ptr',
    key='ritual_map_key_QHash_QCustom3DItem_ptr_CustomRenderItem_ptr',
    value='ritual_map_value_QHash_QCustom3DItem_ptr_CustomRenderItem_ptr',
    has='ritual_map_has_QHash_QCustom3DItem_ptr_CustomRenderItem_ptr',
    get='ritual_map_get_QHash_QCustom3DItem_ptr_CustomRenderItem_ptr',
    drop='ritual_map_drop_QHash_QCustom3DItem_ptr_CustomRenderItem_ptr',
)
