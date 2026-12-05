"""
Qt3DRender::Render::PickingProxy binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/pickingproxy_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::PickingProxy to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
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


class PickingProxy(Qt3DRender.Render.BackendNode):
  """
  The cute side of Qt's Qt3DRender::Render::PickingProxy: a plain Python
  object standing in front of one C++ Qt3DRender::Render::PickingProxy.

  It is built on the cute 'Qt3DRender::Render::BackendNode', as Qt's
  Qt3DRender::Render::PickingProxy is built on Qt's
  Qt3DRender::Render::BackendNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::PickingProxy that has a ritual
  and that Python can call so far, 17 names in all: 'cleanup', 'setManager',
  'syncFromFrontEnd', 'geometryId', 'instanceCount', 'vertexCount',
  'indexOffset', 'firstInstance', 'firstVertex', 'indexBufferByteOffset',
  'restartIndexValue', 'verticesPerPatch', 'primitiveRestartEnabled',
  'primitiveType', 'isValid', 'isDirty', 'unsetDirty'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::Render::PickingProxy that Python can read are attributes, 14 in
  all: 'm_geometryId', 'm_instanceCount', 'm_vertexCount', 'm_indexOffset',
  'm_firstInstance', 'm_firstVertex', 'm_indexBufferByteOffset',
  'm_restartIndexValue', 'm_verticesPerPatch', 'm_primitiveRestartEnabled',
  'm_dirty', 'm_valid', 'm_primitiveType', 'm_manager'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::PickingProxy::~PickingProxy()': the destructor:
    Python never removes a C++ Qt3DRender::Render::PickingProxy.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::PickingProxy is created at the first use, not
    by 'Qt3DRender::Render::PickingProxy(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::PickingProxy.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::PickingProxy'

  #  A C++ Qt3DRender::Render::PickingProxy Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_Render_PickingProxy'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::PickingProxy, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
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
  m_dirty = Field()
  m_valid = Field()
  m_primitiveType = Field()
  m_manager = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_geometryId.GET
  def _getM_geometryId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::PickingProxy::m_geometryId' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::PickingProxy. It keeps this object alive while it is
    held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::PickingProxy::m_geometryId
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingProxy12m_geometryId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_instanceCount.GET
  def _getM_instanceCount(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::Render::PickingProxy::m_instanceCount'.
    """
    #  reads the data member int
    #      Qt3DRender::Render::PickingProxy::m_instanceCount
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingProxy15m_instanceCount',
    )

  @m_vertexCount.GET
  def _getM_vertexCount(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::Render::PickingProxy::m_vertexCount'.
    """
    #  reads the data member int
    #      Qt3DRender::Render::PickingProxy::m_vertexCount
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingProxy13m_vertexCount',
    )

  @m_indexOffset.GET
  def _getM_indexOffset(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::Render::PickingProxy::m_indexOffset'.
    """
    #  reads the data member int
    #      Qt3DRender::Render::PickingProxy::m_indexOffset
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingProxy13m_indexOffset',
    )

  @m_firstInstance.GET
  def _getM_firstInstance(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::Render::PickingProxy::m_firstInstance'.
    """
    #  reads the data member int
    #      Qt3DRender::Render::PickingProxy::m_firstInstance
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingProxy15m_firstInstance',
    )

  @m_firstVertex.GET
  def _getM_firstVertex(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::Render::PickingProxy::m_firstVertex'.
    """
    #  reads the data member int
    #      Qt3DRender::Render::PickingProxy::m_firstVertex
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingProxy13m_firstVertex',
    )

  @m_indexBufferByteOffset.GET
  def _getM_indexBufferByteOffset(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::Render::PickingProxy::m_indexBufferByteOffset'.
    """
    #  reads the data member int
    #      Qt3DRender::Render::PickingProxy::m_indexBufferByteOffset
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingProxy23m_indexBufferByteOff'
        'set',
    )

  @m_restartIndexValue.GET
  def _getM_restartIndexValue(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::Render::PickingProxy::m_restartIndexValue'.
    """
    #  reads the data member int
    #      Qt3DRender::Render::PickingProxy::m_restartIndexValue
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingProxy19m_restartIndexValue',
    )

  @m_verticesPerPatch.GET
  def _getM_verticesPerPatch(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::Render::PickingProxy::m_verticesPerPatch'.
    """
    #  reads the data member int
    #      Qt3DRender::Render::PickingProxy::m_verticesPerPatch
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingProxy18m_verticesPerPatch',
    )

  @m_primitiveRestartEnabled.GET
  def _getM_primitiveRestartEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Render::PickingProxy::m_primitiveRestartEnabled'.
    """
    #  reads the data member bool
    #      Qt3DRender::Render::PickingProxy::m_primitiveRestartEnabled
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingProxy25m_primitiveRestartEn'
        'abled',
    )

  @m_dirty.GET
  def _getM_dirty(self) -> bool:
    """
    Reads Qt's data member 'bool Qt3DRender::Render::PickingProxy::m_dirty'.
    """
    #  reads the data member bool Qt3DRender::Render::PickingProxy::m_dirty
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingProxy7m_dirty',
    )

  @m_valid.GET
  def _getM_valid(self) -> bool:
    """
    Reads Qt's data member 'bool Qt3DRender::Render::PickingProxy::m_valid'.
    """
    #  reads the data member bool Qt3DRender::Render::PickingProxy::m_valid
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingProxy7m_valid',
    )

  @m_primitiveType.GET
  def _getM_primitiveType(self) -> Qt3DCore.QGeometryView.PrimitiveType:
    """
    Reads Qt's data member 'Qt3DCore::QGeometryView::PrimitiveType
    Qt3DRender::Render::PickingProxy::m_primitiveType'.
    """
    #  reads the data member Qt3DCore::QGeometryView::PrimitiveType
    #      Qt3DRender::Render::PickingProxy::m_primitiveType
    return Qt3DCore.QGeometryView.PrimitiveType(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingProxy15m_primitiveType',
    ))

  @m_manager.GET
  def _getM_manager(self) -> Optional[Qt3DRender.Render.PickingProxyManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::PickingProxyManager *
    Qt3DRender::Render::PickingProxy::m_manager'.
    """
    #  reads the data member PickingProxyManager *
    #      Qt3DRender::Render::PickingProxy::m_manager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingProxy9m_manager',
    )
    return Qt3DRender.Render.PickingProxyManager._cuteAt(address)

  def geometryId(self) -> Qt3DCore.QNodeId:
    """
    Calls Qt's 'Qt3DCore::QNodeId
    Qt3DRender::Render::PickingProxy::geometryId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingproxy.html#geometryId

    Returns
    -------

    Qt3DCore.QNodeId
      A new cute Qt3DCore::QNodeId around the copy Qt gave back. Python owns
      it.
    """
    #  Qt3DCore::QNodeId Qt3DRender::Render::PickingProxy::geometryId() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12PickingProxy10geometryIdEv',
    )
    return Qt3DCore.QNodeId._cuteOwning(address)

  def instanceCount(self) -> int:
    """
    Calls Qt's 'int Qt3DRender::Render::PickingProxy::instanceCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingproxy.html#instanceCount
    """
    #  int Qt3DRender::Render::PickingProxy::instanceCount() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12PickingProxy13instanceCountEv',
    )

  def vertexCount(self) -> int:
    """
    Calls Qt's 'int Qt3DRender::Render::PickingProxy::vertexCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingproxy.html#vertexCount
    """
    #  int Qt3DRender::Render::PickingProxy::vertexCount() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12PickingProxy11vertexCountEv',
    )

  def indexOffset(self) -> int:
    """
    Calls Qt's 'int Qt3DRender::Render::PickingProxy::indexOffset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingproxy.html#indexOffset
    """
    #  int Qt3DRender::Render::PickingProxy::indexOffset() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12PickingProxy11indexOffsetEv',
    )

  def firstInstance(self) -> int:
    """
    Calls Qt's 'int Qt3DRender::Render::PickingProxy::firstInstance() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingproxy.html#firstInstance
    """
    #  int Qt3DRender::Render::PickingProxy::firstInstance() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12PickingProxy13firstInstanceEv',
    )

  def firstVertex(self) -> int:
    """
    Calls Qt's 'int Qt3DRender::Render::PickingProxy::firstVertex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingproxy.html#firstVertex
    """
    #  int Qt3DRender::Render::PickingProxy::firstVertex() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12PickingProxy11firstVertexEv',
    )

  def indexBufferByteOffset(self) -> int:
    """
    Calls Qt's 'int Qt3DRender::Render::PickingProxy::indexBufferByteOffset()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingproxy.html
    """
    #  int Qt3DRender::Render::PickingProxy::indexBufferByteOffset() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12PickingProxy21indexBufferByteOffset'
        'Ev',
    )

  def restartIndexValue(self) -> int:
    """
    Calls Qt's 'int Qt3DRender::Render::PickingProxy::restartIndexValue()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingproxy.html
    """
    #  int Qt3DRender::Render::PickingProxy::restartIndexValue() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12PickingProxy17restartIndexValueEv',
    )

  def verticesPerPatch(self) -> int:
    """
    Calls Qt's 'int Qt3DRender::Render::PickingProxy::verticesPerPatch()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingproxy.html
    """
    #  int Qt3DRender::Render::PickingProxy::verticesPerPatch() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12PickingProxy16verticesPerPatchEv',
    )

  def primitiveRestartEnabled(self) -> bool:
    """
    Calls Qt's 'bool
    Qt3DRender::Render::PickingProxy::primitiveRestartEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingproxy.html
    """
    #  bool Qt3DRender::Render::PickingProxy::primitiveRestartEnabled() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12PickingProxy23primitiveRestartEnabl'
        'edEv',
    )

  def primitiveType(self) -> Qt3DCore.QGeometryView.PrimitiveType:
    """
    Calls Qt's 'Qt3DCore::QGeometryView::PrimitiveType
    Qt3DRender::Render::PickingProxy::primitiveType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingproxy.html#primitiveType

    Returns
    -------

    Qt3DCore.QGeometryView.PrimitiveType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt3DCore.QGeometryView.PrimitiveType(number)' gives.
    """
    #  Qt3DCore::QGeometryView::PrimitiveType
    #      Qt3DRender::Render::PickingProxy::primitiveType() const
    return Qt3DCore.QGeometryView.PrimitiveType(self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12PickingProxy13primitiveTypeEv',
    ))

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::PickingProxy::isValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingproxy.html#isValid
    """
    #  bool Qt3DRender::Render::PickingProxy::isValid() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12PickingProxy7isValidEv',
    )

  def isDirty(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::PickingProxy::isDirty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingproxy.html#isDirty
    """
    #  bool Qt3DRender::Render::PickingProxy::isDirty() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12PickingProxy7isDirtyEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_geometryId.SET
  def _setM_geometryId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::PickingProxy::m_geometryId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_geometryId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::PickingProxy::m_geometryId
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingProxy12m_geometryId',
        self._valueOf(value),
    )

  @m_instanceCount.SET
  def _setM_instanceCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::Render::PickingProxy::m_instanceCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_instanceCount', value, int)
    #  writes the data member int
    #      Qt3DRender::Render::PickingProxy::m_instanceCount
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingProxy15m_instanceCount',
        value,
    )

  @m_vertexCount.SET
  def _setM_vertexCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::Render::PickingProxy::m_vertexCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_vertexCount', value, int)
    #  writes the data member int
    #      Qt3DRender::Render::PickingProxy::m_vertexCount
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingProxy13m_vertexCount', value,
    )

  @m_indexOffset.SET
  def _setM_indexOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::Render::PickingProxy::m_indexOffset'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_indexOffset', value, int)
    #  writes the data member int
    #      Qt3DRender::Render::PickingProxy::m_indexOffset
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingProxy13m_indexOffset', value,
    )

  @m_firstInstance.SET
  def _setM_firstInstance(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::Render::PickingProxy::m_firstInstance'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_firstInstance', value, int)
    #  writes the data member int
    #      Qt3DRender::Render::PickingProxy::m_firstInstance
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingProxy15m_firstInstance',
        value,
    )

  @m_firstVertex.SET
  def _setM_firstVertex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::Render::PickingProxy::m_firstVertex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_firstVertex', value, int)
    #  writes the data member int
    #      Qt3DRender::Render::PickingProxy::m_firstVertex
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingProxy13m_firstVertex', value,
    )

  @m_indexBufferByteOffset.SET
  def _setM_indexBufferByteOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::Render::PickingProxy::m_indexBufferByteOffset'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_indexBufferByteOffset', value, int)
    #  writes the data member int
    #      Qt3DRender::Render::PickingProxy::m_indexBufferByteOffset
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingProxy23m_indexBufferByteOff'
        'set',
        value,
    )

  @m_restartIndexValue.SET
  def _setM_restartIndexValue(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::Render::PickingProxy::m_restartIndexValue'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_restartIndexValue', value, int)
    #  writes the data member int
    #      Qt3DRender::Render::PickingProxy::m_restartIndexValue
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingProxy19m_restartIndexValue',
        value,
    )

  @m_verticesPerPatch.SET
  def _setM_verticesPerPatch(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::Render::PickingProxy::m_verticesPerPatch'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_verticesPerPatch', value, int)
    #  writes the data member int
    #      Qt3DRender::Render::PickingProxy::m_verticesPerPatch
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingProxy18m_verticesPerPatch',
        value,
    )

  @m_primitiveRestartEnabled.SET
  def _setM_primitiveRestartEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Render::PickingProxy::m_primitiveRestartEnabled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_primitiveRestartEnabled', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Render::PickingProxy::m_primitiveRestartEnabled
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingProxy25m_primitiveRestartEn'
        'abled',
        value,
    )

  @m_dirty.SET
  def _setM_dirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Qt3DRender::Render::PickingProxy::m_dirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dirty', value, bool)
    #  writes the data member bool Qt3DRender::Render::PickingProxy::m_dirty
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingProxy7m_dirty', value,
    )

  @m_valid.SET
  def _setM_valid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Qt3DRender::Render::PickingProxy::m_valid'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_valid', value, bool)
    #  writes the data member bool Qt3DRender::Render::PickingProxy::m_valid
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingProxy7m_valid', value,
    )

  @m_primitiveType.SET
  def _setM_primitiveType(
      self,
      value: Qt3DCore.QGeometryView.PrimitiveType,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QGeometryView::PrimitiveType
    Qt3DRender::Render::PickingProxy::m_primitiveType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QGeometryView.PrimitiveType):
      raise TypeException(
          'm_primitiveType', value, Qt3DCore.QGeometryView.PrimitiveType)
    #  writes the data member Qt3DCore::QGeometryView::PrimitiveType
    #      Qt3DRender::Render::PickingProxy::m_primitiveType
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingProxy15m_primitiveType',
        value.value,
    )

  @m_manager.SET
  def _setM_manager(
      self,
      value: Qt3DRender.Render.PickingProxyManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::PickingProxyManager *
    Qt3DRender::Render::PickingProxy::m_manager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.PickingProxyManager, NoneType)):
      raise TypeException(
          'm_manager', value, Qt3DRender.Render.PickingProxyManager, NoneType)
    #  writes the data member PickingProxyManager *
    #      Qt3DRender::Render::PickingProxy::m_manager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingProxy9m_manager',
        self._addressOf(value),
    )

  @overload(WAIT['Qt3DRender.Render.PickingProxyManager'])
  @overload(NoneType)
  def setManager(
      self,
      manager: Optional[Qt3DRender.Render.PickingProxyManager],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::PickingProxy::setManager(PickingProxyManager
    *manager)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingproxy.html#setManager

    Parameters
    ----------

    manager : Optional[Qt3DRender.Render.PickingProxyManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Render::PickingProxy::setManager(PickingProxyManager
    #      *manager)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render12PickingProxy10setManagerEPNS0_19Pick'
        'ingProxyManagerE',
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
    'Qt3DRender::Render::PickingProxy::PickingProxy()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingproxy.html#PickingProxy
    """
    #  Qt3DRender::Render::PickingProxy::PickingProxy()
    self._noteCreation(PickingProxy, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render12PickingProxyC1Ev',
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
    Calls Qt's 'void Qt3DRender::Render::PickingProxy::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingproxy.html#cleanup
    """
    #  void Qt3DRender::Render::PickingProxy::cleanup()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render12PickingProxy7cleanupEv',
    )

  @overload(WAIT['Qt3DCore.QNode'], bool)
  @overload(NoneType, bool)
  def syncFromFrontEnd(
      self,
      frontEnd: Optional[Qt3DCore.QNode],
      firstTime: bool,
  ) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::PickingProxy::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingproxy.html

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::PickingProxy::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN10Qt3DRender6Render12PickingProxy16syncFromFrontEndEPKN8Q'
        't3DCore5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render12PickingProxy16syncFromFrontEnd'
          'EPKN8Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)

  def unsetDirty(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::PickingProxy::unsetDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingproxy.html#unsetDirty
    """
    #  void Qt3DRender::Render::PickingProxy::unsetDirty()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render12PickingProxy10unsetDirtyEv',
    )
