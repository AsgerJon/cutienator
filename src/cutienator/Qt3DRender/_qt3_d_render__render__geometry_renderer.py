"""
Qt3DRender::Render::GeometryRenderer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/geometryrenderer_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::Render::GeometryRenderer to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class GeometryRenderer(Qt3DRender.Render.BackendNode):
  """
  The cute side of Qt's Qt3DRender::Render::GeometryRenderer: a plain Python
  object standing in front of one C++ Qt3DRender::Render::GeometryRenderer.

  It is built on the cute 'Qt3DRender::Render::BackendNode', as Qt's
  Qt3DRender::Render::GeometryRenderer is built on Qt's
  Qt3DRender::Render::BackendNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::GeometryRenderer that has a
  ritual and that Python can call so far, 20 names in all: 'cleanup',
  'setManager', 'syncFromFrontEnd', 'executeFunctor', 'geometryId',
  'instanceCount', 'vertexCount', 'indexOffset', 'firstInstance',
  'firstVertex', 'indexBufferByteOffset', 'restartIndexValue',
  'verticesPerPatch', 'primitiveRestartEnabled', 'primitiveType', 'isDirty',
  'geometryFactory', 'unsetDirty', 'hasView', 'sortIndex'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::Render::GeometryRenderer that Python can read are attributes,
  16 in all: 'm_geometryId', 'm_instanceCount', 'm_vertexCount',
  'm_indexOffset', 'm_firstInstance', 'm_firstVertex',
  'm_indexBufferByteOffset', 'm_restartIndexValue', 'm_verticesPerPatch',
  'm_primitiveRestartEnabled', 'm_primitiveType', 'm_dirty', 'm_hasView',
  'm_geometryFactory', 'm_manager', 'm_sortIndex'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::GeometryRenderer::~GeometryRenderer()': the
    destructor: Python never removes a C++
    Qt3DRender::Render::GeometryRenderer.
  - Qt's 'writes the data member Qt3DCore::QGeometryFactoryPtr
    Qt3DRender::Render::GeometryRenderer::m_geometryFactory': a data member
    of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::GeometryRenderer is created at the first use,
    not by 'Qt3DRender::Render::GeometryRenderer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::GeometryRenderer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::GeometryRenderer'

  #  A C++ Qt3DRender::Render::GeometryRenderer Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_Render_GeometryRenderer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::GeometryRenderer, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_geometryId = Field()
  m_instanceCount = Field()
  m_vertexCount = Field()
  m_indexOffset = Field()
  m_firstInstance = Field()
  m_firstVertex = Field()
  m_indexBufferByteOffset = Field()
  m_restartIndexValue = Field()
  m_verticesPerPatch = Field()
  m_primitiveRestartEnabled = Field()
  m_primitiveType = Field()
  m_dirty = Field()
  m_hasView = Field()
  m_geometryFactory = Field()
  m_manager = Field()
  m_sortIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_geometryId.GET
  def _getM_geometryId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::GeometryRenderer::m_geometryId' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::Render::GeometryRenderer. It keeps this object alive
    while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::GeometryRenderer::m_geometryId
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render16GeometryRenderer12m_geometryId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_instanceCount.GET
  def _getM_instanceCount(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::Render::GeometryRenderer::m_instanceCount'.
    """
    #  reads the data member int
    #      Qt3DRender::Render::GeometryRenderer::m_instanceCount
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render16GeometryRenderer15m_instanceCount',
    )

  @m_vertexCount.GET
  def _getM_vertexCount(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::Render::GeometryRenderer::m_vertexCount'.
    """
    #  reads the data member int
    #      Qt3DRender::Render::GeometryRenderer::m_vertexCount
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render16GeometryRenderer13m_vertexCount',
    )

  @m_indexOffset.GET
  def _getM_indexOffset(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::Render::GeometryRenderer::m_indexOffset'.
    """
    #  reads the data member int
    #      Qt3DRender::Render::GeometryRenderer::m_indexOffset
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render16GeometryRenderer13m_indexOffset',
    )

  @m_firstInstance.GET
  def _getM_firstInstance(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::Render::GeometryRenderer::m_firstInstance'.
    """
    #  reads the data member int
    #      Qt3DRender::Render::GeometryRenderer::m_firstInstance
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render16GeometryRenderer15m_firstInstance',
    )

  @m_firstVertex.GET
  def _getM_firstVertex(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::Render::GeometryRenderer::m_firstVertex'.
    """
    #  reads the data member int
    #      Qt3DRender::Render::GeometryRenderer::m_firstVertex
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render16GeometryRenderer13m_firstVertex',
    )

  @m_indexBufferByteOffset.GET
  def _getM_indexBufferByteOffset(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::Render::GeometryRenderer::m_indexBufferByteOffset'.
    """
    #  reads the data member int
    #      Qt3DRender::Render::GeometryRenderer::m_indexBufferByteOffset
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render16GeometryRenderer23m_indexBufferByt'
        'eOffset',
    )

  @m_restartIndexValue.GET
  def _getM_restartIndexValue(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::Render::GeometryRenderer::m_restartIndexValue'.
    """
    #  reads the data member int
    #      Qt3DRender::Render::GeometryRenderer::m_restartIndexValue
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render16GeometryRenderer19m_restartIndexVa'
        'lue',
    )

  @m_verticesPerPatch.GET
  def _getM_verticesPerPatch(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::Render::GeometryRenderer::m_verticesPerPatch'.
    """
    #  reads the data member int
    #      Qt3DRender::Render::GeometryRenderer::m_verticesPerPatch
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render16GeometryRenderer18m_verticesPerPat'
        'ch',
    )

  @m_primitiveRestartEnabled.GET
  def _getM_primitiveRestartEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Render::GeometryRenderer::m_primitiveRestartEnabled'.
    """
    #  reads the data member bool
    #      Qt3DRender::Render::GeometryRenderer::m_primitiveRestartEnabled
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render16GeometryRenderer25m_primitiveResta'
        'rtEnabled',
    )

  @m_primitiveType.GET
  def _getM_primitiveType(
      self,
  ) -> Qt3DRender.QGeometryRenderer.PrimitiveType:
    """
    Reads Qt's data member 'Qt3DRender::QGeometryRenderer::PrimitiveType
    Qt3DRender::Render::GeometryRenderer::m_primitiveType'.
    """
    #  reads the data member QGeometryRenderer::PrimitiveType
    #      Qt3DRender::Render::GeometryRenderer::m_primitiveType
    return Qt3DRender.QGeometryRenderer.PrimitiveType(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render16GeometryRenderer15m_primitiveType',
    ))

  @m_dirty.GET
  def _getM_dirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Render::GeometryRenderer::m_dirty'.
    """
    #  reads the data member bool
    #      Qt3DRender::Render::GeometryRenderer::m_dirty
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render16GeometryRenderer7m_dirty',
    )

  @m_hasView.GET
  def _getM_hasView(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Render::GeometryRenderer::m_hasView'.
    """
    #  reads the data member bool
    #      Qt3DRender::Render::GeometryRenderer::m_hasView
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render16GeometryRenderer9m_hasView',
    )

  @m_geometryFactory.GET
  def _getM_geometryFactory(self) -> Optional[Qt3DCore.QGeometryFactory]:
    """
    Reads Qt's data member 'Qt3DCore::QGeometryFactoryPtr
    Qt3DRender::Render::GeometryRenderer::m_geometryFactory'.
    """
    #  reads the data member Qt3DCore::QGeometryFactoryPtr
    #      Qt3DRender::Render::GeometryRenderer::m_geometryFactory
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render16GeometryRenderer17m_geometryFactor'
        'y',
    )
    return Qt3DCore.QGeometryFactory._cuteShared(
        address,
        'Qt3DRender',
        'Qt3DRender_Render_GeometryRenderer__qsp_Qt3DCore_QGeometryFactory')

  @m_manager.GET
  def _getM_manager(
      self,
  ) -> Optional[Qt3DRender.Render.GeometryRendererManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::GeometryRendererManager *
    Qt3DRender::Render::GeometryRenderer::m_manager'.
    """
    #  reads the data member GeometryRendererManager *
    #      Qt3DRender::Render::GeometryRenderer::m_manager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render16GeometryRenderer9m_manager',
    )
    return Qt3DRender.Render.GeometryRendererManager._cuteAt(address)

  @m_sortIndex.GET
  def _getM_sortIndex(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DRender::Render::GeometryRenderer::m_sortIndex'.
    """
    #  reads the data member float
    #      Qt3DRender::Render::GeometryRenderer::m_sortIndex
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render16GeometryRenderer11m_sortIndex',
    )

  def geometryId(self) -> Qt3DCore.QNodeId:
    """
    Calls Qt's 'Qt3DCore::QNodeId
    Qt3DRender::Render::GeometryRenderer::geometryId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-geometryrenderer.html#geometryId

    Returns
    -------

    Qt3DCore.QNodeId
      A new cute Qt3DCore::QNodeId around the copy Qt gave back. Python owns
      it.
    """
    #  Qt3DCore::QNodeId Qt3DRender::Render::GeometryRenderer::geometryId()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render16GeometryRenderer10geometryIdEv',
    )
    return Qt3DCore.QNodeId._cuteOwning(address)

  def instanceCount(self) -> int:
    """
    Calls Qt's 'int Qt3DRender::Render::GeometryRenderer::instanceCount()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-geometryrenderer.html
    """
    #  int Qt3DRender::Render::GeometryRenderer::instanceCount() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render16GeometryRenderer13instanceCountEv',
    )

  def vertexCount(self) -> int:
    """
    Calls Qt's 'int Qt3DRender::Render::GeometryRenderer::vertexCount()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-geometryrenderer.html
    """
    #  int Qt3DRender::Render::GeometryRenderer::vertexCount() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render16GeometryRenderer11vertexCountEv',
    )

  def indexOffset(self) -> int:
    """
    Calls Qt's 'int Qt3DRender::Render::GeometryRenderer::indexOffset()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-geometryrenderer.html
    """
    #  int Qt3DRender::Render::GeometryRenderer::indexOffset() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render16GeometryRenderer11indexOffsetEv',
    )

  def firstInstance(self) -> int:
    """
    Calls Qt's 'int Qt3DRender::Render::GeometryRenderer::firstInstance()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-geometryrenderer.html
    """
    #  int Qt3DRender::Render::GeometryRenderer::firstInstance() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render16GeometryRenderer13firstInstanceEv',
    )

  def firstVertex(self) -> int:
    """
    Calls Qt's 'int Qt3DRender::Render::GeometryRenderer::firstVertex()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-geometryrenderer.html
    """
    #  int Qt3DRender::Render::GeometryRenderer::firstVertex() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render16GeometryRenderer11firstVertexEv',
    )

  def indexBufferByteOffset(self) -> int:
    """
    Calls Qt's 'int
    Qt3DRender::Render::GeometryRenderer::indexBufferByteOffset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-geometryrenderer.html
    """
    #  int Qt3DRender::Render::GeometryRenderer::indexBufferByteOffset()
    #      const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render16GeometryRenderer21indexBufferByteOf'
        'fsetEv',
    )

  def restartIndexValue(self) -> int:
    """
    Calls Qt's 'int Qt3DRender::Render::GeometryRenderer::restartIndexValue()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-geometryrenderer.html
    """
    #  int Qt3DRender::Render::GeometryRenderer::restartIndexValue() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render16GeometryRenderer17restartIndexValue'
        'Ev',
    )

  def verticesPerPatch(self) -> int:
    """
    Calls Qt's 'int Qt3DRender::Render::GeometryRenderer::verticesPerPatch()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-geometryrenderer.html
    """
    #  int Qt3DRender::Render::GeometryRenderer::verticesPerPatch() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render16GeometryRenderer16verticesPerPatchE'
        'v',
    )

  def primitiveRestartEnabled(self) -> bool:
    """
    Calls Qt's 'bool
    Qt3DRender::Render::GeometryRenderer::primitiveRestartEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-geometryrenderer.html
    """
    #  bool Qt3DRender::Render::GeometryRenderer::primitiveRestartEnabled()
    #      const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render16GeometryRenderer23primitiveRestartE'
        'nabledEv',
    )

  def primitiveType(self) -> Qt3DRender.QGeometryRenderer.PrimitiveType:
    """
    Calls Qt's 'QGeometryRenderer::PrimitiveType
    Qt3DRender::Render::GeometryRenderer::primitiveType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-geometryrenderer.html

    Returns
    -------

    Qt3DRender.QGeometryRenderer.PrimitiveType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt3DRender.QGeometryRenderer.PrimitiveType(number)' gives.
    """
    #  QGeometryRenderer::PrimitiveType
    #      Qt3DRender::Render::GeometryRenderer::primitiveType() const
    return Qt3DRender.QGeometryRenderer.PrimitiveType(self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render16GeometryRenderer13primitiveTypeEv',
    ))

  def isDirty(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::GeometryRenderer::isDirty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-geometryrenderer.html#isDirty
    """
    #  bool Qt3DRender::Render::GeometryRenderer::isDirty() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render16GeometryRenderer7isDirtyEv',
    )

  def geometryFactory(self) -> Optional[Qt3DCore.QGeometryFactory]:
    """
    Calls Qt's 'Qt3DCore::QGeometryFactoryPtr
    Qt3DRender::Render::GeometryRenderer::geometryFactory() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-geometryrenderer.html

    Returns
    -------

    Optional[Qt3DCore.QGeometryFactory]
      The cute object the QSharedPointer<Qt3DCore::QGeometryFactory> Qt gave
      back points at, which holds a copy of it, so the object lives as long
      as Python holds it; None when it points at none.
    """
    #  Qt3DCore::QGeometryFactoryPtr
    #      Qt3DRender::Render::GeometryRenderer::geometryFactory() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render16GeometryRenderer15geometryFactoryEv',
    )
    return Qt3DCore.QGeometryFactory._cuteShared(
        address,
        'Qt3DRender',
        'Qt3DRender_Render_GeometryRenderer__qsp_Qt3DCore_QGeometryFactory')

  def hasView(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::GeometryRenderer::hasView() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-geometryrenderer.html#hasView
    """
    #  bool Qt3DRender::Render::GeometryRenderer::hasView() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render16GeometryRenderer7hasViewEv',
    )

  def sortIndex(self) -> float:
    """
    Calls Qt's 'float Qt3DRender::Render::GeometryRenderer::sortIndex()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-geometryrenderer.html#sortIndex
    """
    #  float Qt3DRender::Render::GeometryRenderer::sortIndex() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render16GeometryRenderer9sortIndexEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_geometryId.SET
  def _setM_geometryId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::GeometryRenderer::m_geometryId'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_geometryId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::GeometryRenderer::m_geometryId
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render16GeometryRenderer12m_geometryId',
        self._valueOf(value),
    )

  @m_instanceCount.SET
  def _setM_instanceCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::Render::GeometryRenderer::m_instanceCount'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_instanceCount', value, int)
    #  writes the data member int
    #      Qt3DRender::Render::GeometryRenderer::m_instanceCount
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render16GeometryRenderer15m_instanceCount',
        value,
    )

  @m_vertexCount.SET
  def _setM_vertexCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::Render::GeometryRenderer::m_vertexCount'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_vertexCount', value, int)
    #  writes the data member int
    #      Qt3DRender::Render::GeometryRenderer::m_vertexCount
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render16GeometryRenderer13m_vertexCount',
        value,
    )

  @m_indexOffset.SET
  def _setM_indexOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::Render::GeometryRenderer::m_indexOffset'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_indexOffset', value, int)
    #  writes the data member int
    #      Qt3DRender::Render::GeometryRenderer::m_indexOffset
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render16GeometryRenderer13m_indexOffset',
        value,
    )

  @m_firstInstance.SET
  def _setM_firstInstance(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::Render::GeometryRenderer::m_firstInstance'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_firstInstance', value, int)
    #  writes the data member int
    #      Qt3DRender::Render::GeometryRenderer::m_firstInstance
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render16GeometryRenderer15m_firstInstance',
        value,
    )

  @m_firstVertex.SET
  def _setM_firstVertex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::Render::GeometryRenderer::m_firstVertex'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_firstVertex', value, int)
    #  writes the data member int
    #      Qt3DRender::Render::GeometryRenderer::m_firstVertex
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render16GeometryRenderer13m_firstVertex',
        value,
    )

  @m_indexBufferByteOffset.SET
  def _setM_indexBufferByteOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::Render::GeometryRenderer::m_indexBufferByteOffset'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_indexBufferByteOffset', value, int)
    #  writes the data member int
    #      Qt3DRender::Render::GeometryRenderer::m_indexBufferByteOffset
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render16GeometryRenderer23m_indexBufferByt'
        'eOffset',
        value,
    )

  @m_restartIndexValue.SET
  def _setM_restartIndexValue(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::Render::GeometryRenderer::m_restartIndexValue'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_restartIndexValue', value, int)
    #  writes the data member int
    #      Qt3DRender::Render::GeometryRenderer::m_restartIndexValue
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render16GeometryRenderer19m_restartIndexVa'
        'lue',
        value,
    )

  @m_verticesPerPatch.SET
  def _setM_verticesPerPatch(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::Render::GeometryRenderer::m_verticesPerPatch'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_verticesPerPatch', value, int)
    #  writes the data member int
    #      Qt3DRender::Render::GeometryRenderer::m_verticesPerPatch
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render16GeometryRenderer18m_verticesPerPat'
        'ch',
        value,
    )

  @m_primitiveRestartEnabled.SET
  def _setM_primitiveRestartEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Render::GeometryRenderer::m_primitiveRestartEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_primitiveRestartEnabled', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Render::GeometryRenderer::m_primitiveRestartEnabled
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render16GeometryRenderer25m_primitiveResta'
        'rtEnabled',
        value,
    )

  @m_primitiveType.SET
  def _setM_primitiveType(
      self,
      value: Qt3DRender.QGeometryRenderer.PrimitiveType,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QGeometryRenderer::PrimitiveType
    Qt3DRender::Render::GeometryRenderer::m_primitiveType'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QGeometryRenderer.PrimitiveType):
      raise TypeException(
          'm_primitiveType', value, Qt3DRender.QGeometryRenderer.PrimitiveType)
    #  writes the data member QGeometryRenderer::PrimitiveType
    #      Qt3DRender::Render::GeometryRenderer::m_primitiveType
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render16GeometryRenderer15m_primitiveType',
        value.value,
    )

  @m_dirty.SET
  def _setM_dirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Render::GeometryRenderer::m_dirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dirty', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Render::GeometryRenderer::m_dirty
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render16GeometryRenderer7m_dirty', value,
    )

  @m_hasView.SET
  def _setM_hasView(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Render::GeometryRenderer::m_hasView'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasView', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Render::GeometryRenderer::m_hasView
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render16GeometryRenderer9m_hasView', value,
    )

  @m_manager.SET
  def _setM_manager(
      self,
      value: Qt3DRender.Render.GeometryRendererManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::GeometryRendererManager *
    Qt3DRender::Render::GeometryRenderer::m_manager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.GeometryRendererManager, NoneType)):
      raise TypeException(
          'm_manager', value, Qt3DRender.Render.GeometryRendererManager, NoneType)
    #  writes the data member GeometryRendererManager *
    #      Qt3DRender::Render::GeometryRenderer::m_manager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render16GeometryRenderer9m_manager',
        self._addressOf(value),
    )

  @m_sortIndex.SET
  def _setM_sortIndex(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DRender::Render::GeometryRenderer::m_sortIndex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_sortIndex', value, int, float)
    #  writes the data member float
    #      Qt3DRender::Render::GeometryRenderer::m_sortIndex
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render16GeometryRenderer11m_sortIndex',
        value,
    )

  @overload(WAIT['Qt3DRender.Render.GeometryRendererManager'])
  @overload(NoneType)
  def setManager(
      self,
      manager: Optional[Qt3DRender.Render.GeometryRendererManager],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::GeometryRenderer::setManager(GeometryRendererManager
    *manager)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-geometryrenderer.html#setManager

    Parameters
    ----------

    manager : Optional[Qt3DRender.Render.GeometryRendererManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Render::GeometryRenderer::setManager(
    #      GeometryRendererManager *manager)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render16GeometryRenderer10setManagerEPNS0_23'
        'GeometryRendererManagerE',
        self._addressOf(manager),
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
    'Qt3DRender::Render::GeometryRenderer::GeometryRenderer()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-geometryrenderer.html
    """
    #  Qt3DRender::Render::GeometryRenderer::GeometryRenderer()
    self._noteCreation(GeometryRenderer, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render16GeometryRendererC1Ev',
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

  def cleanup(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::GeometryRenderer::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-geometryrenderer.html#cleanup
    """
    #  void Qt3DRender::Render::GeometryRenderer::cleanup()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render16GeometryRenderer7cleanupEv',
    )

  @overload(WAIT['Qt3DCore.QNode'], bool)
  @overload(NoneType, bool)
  def syncFromFrontEnd(
      self,
      frontEnd: Optional[Qt3DCore.QNode],
      firstTime: bool,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::GeometryRenderer::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-geometryrenderer.html

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::GeometryRenderer::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN10Qt3DRender6Render16GeometryRenderer16syncFromFrontEndEP'
        'KN8Qt3DCore5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render16GeometryRenderer16syncFromFron'
          'tEndEPKN8Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)

  def executeFunctor(self) -> Qt3DRender.Render.GeometryFunctorResult:
    """
    Calls Qt's 'GeometryFunctorResult
    Qt3DRender::Render::GeometryRenderer::executeFunctor()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-geometryrenderer.html

    Returns
    -------

    Qt3DRender.Render.GeometryFunctorResult
      A new cute Qt3DRender::Render::GeometryFunctorResult around the copy Qt
      gave back. Python owns it.
    """
    #  GeometryFunctorResult
    #      Qt3DRender::Render::GeometryRenderer::executeFunctor()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render16GeometryRenderer14executeFunctorEv',
    )
    return Qt3DRender.Render.GeometryFunctorResult._cuteOwning(address)

  def unsetDirty(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::GeometryRenderer::unsetDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-geometryrenderer.html#unsetDirty
    """
    #  void Qt3DRender::Render::GeometryRenderer::unsetDirty()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render16GeometryRenderer10unsetDirtyEv',
    )
