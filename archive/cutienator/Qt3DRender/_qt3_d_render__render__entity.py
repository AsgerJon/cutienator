"""
Qt3DRender::Render::Entity binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/entity_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DRender::Render::Entity to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtGui import QMatrix4x4

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Entity(Qt3DRender.Render.BackendNode):
  """
  The cute side of Qt's Qt3DRender::Render::Entity: a plain Python object
  standing in front of one C++ Qt3DRender::Render::Entity.

  It is built on the cute 'Qt3DRender::Render::BackendNode', as Qt's
  Qt3DRender::Render::Entity is built on Qt's
  Qt3DRender::Render::BackendNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::Entity that has a ritual and
  that Python can call so far, 25 names in all: 'cleanup', 'setNodeManagers',
  'syncFromFrontEnd', 'dump', 'parent', 'removeFromParentChildHandles',
  'children', 'hasChildren', 'worldTransform', 'isParentLessTransform',
  'setParentLessTransform', 'localBoundingVolume', 'worldBoundingVolume',
  'worldBoundingVolumeWithChildren', 'addComponent', 'removeComponent',
  'isBoundingVolumeDirty', 'unsetBoundingVolumeDirty', 'setTreeEnabled',
  'isTreeEnabled', 'layerIds', 'addRecursiveLayerId',
  'removeRecursiveLayerId', 'clearRecursiveLayerIds', 'd_func'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::Render::Entity that Python can read are attributes, 24 in all:
  'm_nodeManagers', 'm_parentLessTransform', 'm_localBoundingVolume',
  'm_worldBoundingVolume', 'm_worldBoundingVolumeWithChildren',
  'm_transformComponent', 'm_materialComponent', 'm_cameraComponent',
  'm_layerComponents', 'm_levelOfDetailComponents', 'm_rayCasterComponents',
  'm_shaderDataComponents', 'm_lightComponents',
  'm_environmentLightComponents', 'm_geometryRendererComponent',
  'm_pickingProxyComponent', 'm_objectPickerComponent',
  'm_boundingVolumeDebugComponent', 'm_computeComponent',
  'm_armatureComponent', 'm_recursiveLayerComponents', 'm_objectName',
  'm_boundingDirty', 'm_treeEnabled'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::Entity::~Entity()': the destructor: Python
    never removes a C++ Qt3DRender::Render::Entity.
  - Qt's 'void Qt3DRender::Render::Entity::setParentHandle(HEntity
    parentHandle)': takes a type Python has no way to hand over yet.
  - Qt's 'void Qt3DRender::Render::Entity::setHandle(HEntity handle)': takes
    a type Python has no way to hand over yet.
  - Qt's 'HEntity Qt3DRender::Render::Entity::handle() const': gives a type
    Python has no way to take yet.
  - Qt's 'HEntity Qt3DRender::Render::Entity::parentHandle() const': gives a
    type Python has no way to take yet.
  - Qt's 'void Qt3DRender::Render::Entity::removeChildHandle(HEntity
    childHandle)': takes a type Python has no way to hand over yet.
  - Qt's 'const QList<HEntity> &Qt3DRender::Render::Entity::childrenHandles()
    const': gives 'QList<Qt3DRender::Render::HEntity>', which has no cute
    class yet.
  - Qt's 'void Qt3DRender::Render::Entity::traverse(const std::function<void
    (Entity *)> &operation)': names 'std::function<void
    (Qt3DRender::Render::Entity *)>', which has no cute class yet.
  - Qt's 'void Qt3DRender::Render::Entity::traverse(const std::function<void
    (const Entity *)> &operation) const': names 'std::function<void (const
    Qt3DRender::Render::Entity *)>', which has no cute class yet.
  - Qt's 'const Matrix4x4 *Qt3DRender::Render::Entity::worldTransform()
    const': takes in Python what 'Matrix4x4
    *Qt3DRender::Render::Entity::worldTransform()' takes.
  - Qt's 'const EntityPrivate *Qt3DRender::Render::Entity::d_func() const':
    takes in Python what 'EntityPrivate
    *Qt3DRender::Render::Entity::d_func()' takes.
  - Qt's 'writes the data member QSharedPointer<Sphere>
    Qt3DRender::Render::Entity::m_localBoundingVolume': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member QSharedPointer<Sphere>
    Qt3DRender::Render::Entity::m_worldBoundingVolume': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member QSharedPointer<Sphere>
    Qt3DRender::Render::Entity::m_worldBoundingVolumeWithChildren': a data
    member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  9 of the 46 functions Qt declares: 8 a template; 1 cannot be called and
  cannot be called through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::Entity is created at the first use, not by
    'Qt3DRender::Render::Entity(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::Entity.
  - Each name of Qt's Qt3DRender::Render::Entity that has no cute function
    yet, 'appendChildHandle', 'childrenHandles', 'componentHandle',
    'componentUuid', 'componentsHandle', 'componentsUuid',
    'containsComponentsOfType', 'handle', 'parentHandle',
    'removeChildHandle', 'renderComponent', 'renderComponents', 'setHandle',
    'setParentHandle', 'traverse', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::Entity'

  #  A C++ Qt3DRender::Render::Entity Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_Render_Entity'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::Entity, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_nodeManagers = Field()
  m_parentLessTransform = Field()
  m_localBoundingVolume = Field()
  m_worldBoundingVolume = Field()
  m_worldBoundingVolumeWithChildren = Field()
  m_transformComponent = Field()
  m_materialComponent = Field()
  m_cameraComponent = Field()
  m_layerComponents = Field()
  m_levelOfDetailComponents = Field()
  m_rayCasterComponents = Field()
  m_shaderDataComponents = Field()
  m_lightComponents = Field()
  m_environmentLightComponents = Field()
  m_geometryRendererComponent = Field()
  m_pickingProxyComponent = Field()
  m_objectPickerComponent = Field()
  m_boundingVolumeDebugComponent = Field()
  m_computeComponent = Field()
  m_armatureComponent = Field()
  m_recursiveLayerComponents = Field()
  m_objectName = Field()
  m_boundingDirty = Field()
  m_treeEnabled = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_nodeManagers.GET
  def _getM_nodeManagers(self) -> Optional[Qt3DRender.Render.NodeManagers]:
    """
    Reads Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::Render::Entity::m_nodeManagers'.
    """
    #  reads the data member NodeManagers *
    #      Qt3DRender::Render::Entity::m_nodeManagers
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render6Entity14m_nodeManagers',
    )
    return Qt3DRender.Render.NodeManagers._cuteAt(address)

  @m_parentLessTransform.GET
  def _getM_parentLessTransform(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Render::Entity::m_parentLessTransform'.
    """
    #  reads the data member bool
    #      Qt3DRender::Render::Entity::m_parentLessTransform
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render6Entity21m_parentLessTransform',
    )

  @m_localBoundingVolume.GET
  def _getM_localBoundingVolume(self) -> Optional[Qt3DRender.Render.Sphere]:
    """
    Reads Qt's data member 'QSharedPointer<Qt3DRender::Render::Sphere>
    Qt3DRender::Render::Entity::m_localBoundingVolume'.
    """
    #  reads the data member QSharedPointer<Sphere>
    #      Qt3DRender::Render::Entity::m_localBoundingVolume
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render6Entity21m_localBoundingVolume',
    )
    return Qt3DRender.Render.Sphere._cuteShared(
        address,
        'Qt3DRender',
        'Qt3DRender_Render_Entity__qsp_Qt3DRender_Render_Sphere')

  @m_worldBoundingVolume.GET
  def _getM_worldBoundingVolume(self) -> Optional[Qt3DRender.Render.Sphere]:
    """
    Reads Qt's data member 'QSharedPointer<Qt3DRender::Render::Sphere>
    Qt3DRender::Render::Entity::m_worldBoundingVolume'.
    """
    #  reads the data member QSharedPointer<Sphere>
    #      Qt3DRender::Render::Entity::m_worldBoundingVolume
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render6Entity21m_worldBoundingVolume',
    )
    return Qt3DRender.Render.Sphere._cuteShared(
        address,
        'Qt3DRender',
        'Qt3DRender_Render_Entity__qsp_Qt3DRender_Render_Sphere')

  @m_worldBoundingVolumeWithChildren.GET
  def _getM_worldBoundingVolumeWithChildren(
      self,
  ) -> Optional[Qt3DRender.Render.Sphere]:
    """
    Reads Qt's data member 'QSharedPointer<Qt3DRender::Render::Sphere>
    Qt3DRender::Render::Entity::m_worldBoundingVolumeWithChildren'.
    """
    #  reads the data member QSharedPointer<Sphere>
    #      Qt3DRender::Render::Entity::m_worldBoundingVolumeWithChildren
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render6Entity33m_worldBoundingVolumeWithCh'
        'ildren',
    )
    return Qt3DRender.Render.Sphere._cuteShared(
        address,
        'Qt3DRender',
        'Qt3DRender_Render_Entity__qsp_Qt3DRender_Render_Sphere')

  @m_transformComponent.GET
  def _getM_transformComponent(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Entity::m_transformComponent' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::Entity. It keeps this object alive while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Entity::m_transformComponent
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render6Entity20m_transformComponent',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_materialComponent.GET
  def _getM_materialComponent(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Entity::m_materialComponent' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::Entity. It keeps this object alive while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Entity::m_materialComponent
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render6Entity19m_materialComponent',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_cameraComponent.GET
  def _getM_cameraComponent(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Entity::m_cameraComponent' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::Entity. It keeps this object alive while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Entity::m_cameraComponent
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render6Entity17m_cameraComponent',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_layerComponents.GET
  def _getM_layerComponents(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::Entity::m_layerComponents' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::Entity. It keeps this object alive while it is held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::Entity::m_layerComponents
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render6Entity17m_layerComponents',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @m_levelOfDetailComponents.GET
  def _getM_levelOfDetailComponents(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::Entity::m_levelOfDetailComponents' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::Render::Entity. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::Entity::m_levelOfDetailComponents
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render6Entity25m_levelOfDetailComponents',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @m_rayCasterComponents.GET
  def _getM_rayCasterComponents(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::Entity::m_rayCasterComponents' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::Render::Entity. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::Entity::m_rayCasterComponents
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render6Entity21m_rayCasterComponents',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @m_shaderDataComponents.GET
  def _getM_shaderDataComponents(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::Entity::m_shaderDataComponents' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::Render::Entity. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::Entity::m_shaderDataComponents
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render6Entity22m_shaderDataComponents',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @m_lightComponents.GET
  def _getM_lightComponents(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::Entity::m_lightComponents' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::Entity. It keeps this object alive while it is held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::Entity::m_lightComponents
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render6Entity17m_lightComponents',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @m_environmentLightComponents.GET
  def _getM_environmentLightComponents(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::Entity::m_environmentLightComponents' in place: what
    it gives stands for the member itself, and a change made through it
    changes this Qt3DRender::Render::Entity. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::Entity::m_environmentLightComponents
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render6Entity28m_environmentLightComponent'
        's',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @m_geometryRendererComponent.GET
  def _getM_geometryRendererComponent(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Entity::m_geometryRendererComponent' in place: what
    it gives stands for the member itself, and a change made through it
    changes this Qt3DRender::Render::Entity. It keeps this object alive while
    it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Entity::m_geometryRendererComponent
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render6Entity27m_geometryRendererComponent',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_pickingProxyComponent.GET
  def _getM_pickingProxyComponent(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Entity::m_pickingProxyComponent' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::Render::Entity. It keeps this object alive while it is
    held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Entity::m_pickingProxyComponent
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render6Entity23m_pickingProxyComponent',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_objectPickerComponent.GET
  def _getM_objectPickerComponent(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Entity::m_objectPickerComponent' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::Render::Entity. It keeps this object alive while it is
    held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Entity::m_objectPickerComponent
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render6Entity23m_objectPickerComponent',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_boundingVolumeDebugComponent.GET
  def _getM_boundingVolumeDebugComponent(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Entity::m_boundingVolumeDebugComponent' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DRender::Render::Entity. It keeps this object alive while
    it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Entity::m_boundingVolumeDebugComponent
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render6Entity30m_boundingVolumeDebugCompon'
        'ent',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_computeComponent.GET
  def _getM_computeComponent(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Entity::m_computeComponent' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::Entity. It keeps this object alive while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Entity::m_computeComponent
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render6Entity18m_computeComponent',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_armatureComponent.GET
  def _getM_armatureComponent(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Entity::m_armatureComponent' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::Entity. It keeps this object alive while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Entity::m_armatureComponent
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render6Entity19m_armatureComponent',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_recursiveLayerComponents.GET
  def _getM_recursiveLayerComponents(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'Qt3DCore::QNodeIdVector
    Qt3DRender::Render::Entity::m_recursiveLayerComponents' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::Render::Entity. It keeps this object alive while it is
    held.
    """
    #  reads the data member Qt3DCore::QNodeIdVector
    #      Qt3DRender::Render::Entity::m_recursiveLayerComponents
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render6Entity26m_recursiveLayerComponents',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @m_objectName.GET
  def _getM_objectName(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DRender::Render::Entity::m_objectName'.
    """
    #  reads the data member QString Qt3DRender::Render::Entity::m_objectName
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render6Entity12m_objectName',
    )

  @m_boundingDirty.GET
  def _getM_boundingDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Render::Entity::m_boundingDirty'.
    """
    #  reads the data member bool Qt3DRender::Render::Entity::m_boundingDirty
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render6Entity15m_boundingDirty',
    )

  @m_treeEnabled.GET
  def _getM_treeEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool Qt3DRender::Render::Entity::m_treeEnabled'.
    """
    #  reads the data member bool Qt3DRender::Render::Entity::m_treeEnabled
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render6Entity13m_treeEnabled',
    )

  def parent(self) -> Optional[Entity]:
    """
    Calls Qt's 'Entity *Qt3DRender::Render::Entity::parent() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-entity.html#parent

    Returns
    -------

    Optional[Entity]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Entity *Qt3DRender::Render::Entity::parent() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render6Entity6parentEv',
    )
    return Entity._cuteAt(address)

  def children(self) -> QList[Entity]:
    """
    Calls Qt's 'QList<Entity *> Qt3DRender::Render::Entity::children()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-entity.html#children

    Returns
    -------

    QList[Entity]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Entity *> Qt3DRender::Render::Entity::children() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render6Entity8childrenEv',
    )
    return QList[Entity]._cuteOwning(address)

  def hasChildren(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::Entity::hasChildren() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-entity.html#hasChildren
    """
    #  bool Qt3DRender::Render::Entity::hasChildren() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render6Entity11hasChildrenEv',
    )

  def isParentLessTransform(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::Entity::isParentLessTransform()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-entity.html
    """
    #  bool Qt3DRender::Render::Entity::isParentLessTransform() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render6Entity21isParentLessTransformEv',
    )

  def localBoundingVolume(self) -> Optional[Qt3DRender.Render.Sphere]:
    """
    Calls Qt's 'Sphere *Qt3DRender::Render::Entity::localBoundingVolume()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-entity.html#localBoundingVolume

    Returns
    -------

    Optional[Qt3DRender.Render.Sphere]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Sphere *Qt3DRender::Render::Entity::localBoundingVolume() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render6Entity19localBoundingVolumeEv',
    )
    return Qt3DRender.Render.Sphere._cuteAt(address)

  def worldBoundingVolume(self) -> Optional[Qt3DRender.Render.Sphere]:
    """
    Calls Qt's 'Sphere *Qt3DRender::Render::Entity::worldBoundingVolume()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-entity.html#worldBoundingVolume

    Returns
    -------

    Optional[Qt3DRender.Render.Sphere]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Sphere *Qt3DRender::Render::Entity::worldBoundingVolume() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render6Entity19worldBoundingVolumeEv',
    )
    return Qt3DRender.Render.Sphere._cuteAt(address)

  def worldBoundingVolumeWithChildren(
      self,
  ) -> Optional[Qt3DRender.Render.Sphere]:
    """
    Calls Qt's 'Sphere
    *Qt3DRender::Render::Entity::worldBoundingVolumeWithChildren() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-entity.html

    Returns
    -------

    Optional[Qt3DRender.Render.Sphere]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Sphere *Qt3DRender::Render::Entity::worldBoundingVolumeWithChildren()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render6Entity31worldBoundingVolumeWithChild'
        'renEv',
    )
    return Qt3DRender.Render.Sphere._cuteAt(address)

  def isBoundingVolumeDirty(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::Entity::isBoundingVolumeDirty()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-entity.html
    """
    #  bool Qt3DRender::Render::Entity::isBoundingVolumeDirty() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render6Entity21isBoundingVolumeDirtyEv',
    )

  def isTreeEnabled(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::Entity::isTreeEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-entity.html#isTreeEnabled
    """
    #  bool Qt3DRender::Render::Entity::isTreeEnabled() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render6Entity13isTreeEnabledEv',
    )

  def layerIds(self) -> QList[Qt3DCore.QNodeId]:
    """
    Calls Qt's 'Qt3DCore::QNodeIdVector
    Qt3DRender::Render::Entity::layerIds() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-entity.html#layerIds

    Returns
    -------

    QList[Qt3DCore.QNodeId]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  Qt3DCore::QNodeIdVector Qt3DRender::Render::Entity::layerIds() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render6Entity8layerIdsEv',
    )
    return QList[Qt3DCore.QNodeId]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_nodeManagers.SET
  def _setM_nodeManagers(
      self,
      value: Qt3DRender.Render.NodeManagers,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::Render::Entity::m_nodeManagers'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.NodeManagers, NoneType)):
      raise TypeException(
          'm_nodeManagers', value, Qt3DRender.Render.NodeManagers, NoneType)
    #  writes the data member NodeManagers *
    #      Qt3DRender::Render::Entity::m_nodeManagers
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render6Entity14m_nodeManagers',
        self._addressOf(value),
    )

  @m_parentLessTransform.SET
  def _setM_parentLessTransform(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Render::Entity::m_parentLessTransform'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_parentLessTransform', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Render::Entity::m_parentLessTransform
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render6Entity21m_parentLessTransform',
        value,
    )

  @m_transformComponent.SET
  def _setM_transformComponent(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Entity::m_transformComponent'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_transformComponent', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Entity::m_transformComponent
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render6Entity20m_transformComponent',
        self._valueOf(value),
    )

  @m_materialComponent.SET
  def _setM_materialComponent(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Entity::m_materialComponent'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_materialComponent', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Entity::m_materialComponent
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render6Entity19m_materialComponent',
        self._valueOf(value),
    )

  @m_cameraComponent.SET
  def _setM_cameraComponent(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Entity::m_cameraComponent'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_cameraComponent', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Entity::m_cameraComponent
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render6Entity17m_cameraComponent',
        self._valueOf(value),
    )

  @m_layerComponents.SET
  def _setM_layerComponents(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::Entity::m_layerComponents'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException(
          'm_layerComponents', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::Entity::m_layerComponents
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render6Entity17m_layerComponents',
        self._valueOf(value),
    )

  @m_levelOfDetailComponents.SET
  def _setM_levelOfDetailComponents(
      self,
      value: QList[Qt3DCore.QNodeId],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::Entity::m_levelOfDetailComponents'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException(
          'm_levelOfDetailComponents', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::Entity::m_levelOfDetailComponents
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render6Entity25m_levelOfDetailComponents',
        self._valueOf(value),
    )

  @m_rayCasterComponents.SET
  def _setM_rayCasterComponents(
      self,
      value: QList[Qt3DCore.QNodeId],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::Entity::m_rayCasterComponents'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException(
          'm_rayCasterComponents', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::Entity::m_rayCasterComponents
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render6Entity21m_rayCasterComponents',
        self._valueOf(value),
    )

  @m_shaderDataComponents.SET
  def _setM_shaderDataComponents(
      self,
      value: QList[Qt3DCore.QNodeId],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::Entity::m_shaderDataComponents'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException(
          'm_shaderDataComponents', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::Entity::m_shaderDataComponents
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render6Entity22m_shaderDataComponents',
        self._valueOf(value),
    )

  @m_lightComponents.SET
  def _setM_lightComponents(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::Entity::m_lightComponents'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException(
          'm_lightComponents', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::Entity::m_lightComponents
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render6Entity17m_lightComponents',
        self._valueOf(value),
    )

  @m_environmentLightComponents.SET
  def _setM_environmentLightComponents(
      self,
      value: QList[Qt3DCore.QNodeId],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::Entity::m_environmentLightComponents'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException(
          'm_environmentLightComponents', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::Entity::m_environmentLightComponents
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render6Entity28m_environmentLightComponent'
        's',
        self._valueOf(value),
    )

  @m_geometryRendererComponent.SET
  def _setM_geometryRendererComponent(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Entity::m_geometryRendererComponent'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException(
          'm_geometryRendererComponent', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Entity::m_geometryRendererComponent
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render6Entity27m_geometryRendererComponent',
        self._valueOf(value),
    )

  @m_pickingProxyComponent.SET
  def _setM_pickingProxyComponent(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Entity::m_pickingProxyComponent'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_pickingProxyComponent', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Entity::m_pickingProxyComponent
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render6Entity23m_pickingProxyComponent',
        self._valueOf(value),
    )

  @m_objectPickerComponent.SET
  def _setM_objectPickerComponent(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Entity::m_objectPickerComponent'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_objectPickerComponent', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Entity::m_objectPickerComponent
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render6Entity23m_objectPickerComponent',
        self._valueOf(value),
    )

  @m_boundingVolumeDebugComponent.SET
  def _setM_boundingVolumeDebugComponent(
      self,
      value: Qt3DCore.QNodeId,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Entity::m_boundingVolumeDebugComponent'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException(
          'm_boundingVolumeDebugComponent', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Entity::m_boundingVolumeDebugComponent
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render6Entity30m_boundingVolumeDebugCompon'
        'ent',
        self._valueOf(value),
    )

  @m_computeComponent.SET
  def _setM_computeComponent(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Entity::m_computeComponent'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_computeComponent', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Entity::m_computeComponent
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render6Entity18m_computeComponent',
        self._valueOf(value),
    )

  @m_armatureComponent.SET
  def _setM_armatureComponent(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Entity::m_armatureComponent'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_armatureComponent', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Entity::m_armatureComponent
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render6Entity19m_armatureComponent',
        self._valueOf(value),
    )

  @m_recursiveLayerComponents.SET
  def _setM_recursiveLayerComponents(
      self,
      value: QList[Qt3DCore.QNodeId],
  ) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeIdVector
    Qt3DRender::Render::Entity::m_recursiveLayerComponents'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException(
          'm_recursiveLayerComponents', value, QList[Qt3DCore.QNodeId])
    #  writes the data member Qt3DCore::QNodeIdVector
    #      Qt3DRender::Render::Entity::m_recursiveLayerComponents
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render6Entity26m_recursiveLayerComponents',
        self._valueOf(value),
    )

  @m_objectName.SET
  def _setM_objectName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DRender::Render::Entity::m_objectName'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_objectName', value, str)
    #  writes the data member QString
    #      Qt3DRender::Render::Entity::m_objectName
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render6Entity12m_objectName', value,
    )

  @m_boundingDirty.SET
  def _setM_boundingDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Render::Entity::m_boundingDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_boundingDirty', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Render::Entity::m_boundingDirty
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render6Entity15m_boundingDirty', value,
    )

  @m_treeEnabled.SET
  def _setM_treeEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Qt3DRender::Render::Entity::m_treeEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_treeEnabled', value, bool)
    #  writes the data member bool Qt3DRender::Render::Entity::m_treeEnabled
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render6Entity13m_treeEnabled', value,
    )

  @overload(WAIT['Qt3DRender.Render.NodeManagers'])
  @overload(NoneType)
  def setNodeManagers(
      self,
      manager: Optional[Qt3DRender.Render.NodeManagers],
  ) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::Entity::setNodeManagers(NodeManagers
    *manager)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-entity.html#setNodeManagers

    Parameters
    ----------

    manager : Optional[Qt3DRender.Render.NodeManagers]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Render::Entity::setNodeManagers(NodeManagers
    #      *manager)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render6Entity15setNodeManagersEPNS0_12NodeMa'
        'nagersE',
        self._addressOf(manager),
    )

  @overload(bool)
  def setParentLessTransform(self, v: bool) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::Entity::setParentLessTransform(bool
    v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-entity.html

    Parameters
    ----------

    v : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::Entity::setParentLessTransform(bool v)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render6Entity22setParentLessTransformEb', v,
    )

  @overload(bool)
  def setTreeEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::Entity::setTreeEnabled(bool
    enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-entity.html#setTreeEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::Entity::setTreeEnabled(bool enabled)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render6Entity14setTreeEnabledEb', enabled,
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
    Notes what was given, for Qt's 'Qt3DRender::Render::Entity::Entity()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-entity.html#Entity
    """
    #  Qt3DRender::Render::Entity::Entity()
    self._noteCreation(Entity, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render6EntityC1Ev',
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
    Calls Qt's 'void Qt3DRender::Render::Entity::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-entity.html#cleanup
    """
    #  void Qt3DRender::Render::Entity::cleanup()
    self.uglySide.call('ritual_ZN10Qt3DRender6Render6Entity7cleanupEv')

  @overload(WAIT['Qt3DCore.QNode'], bool)
  @overload(NoneType, bool)
  def syncFromFrontEnd(
      self,
      frontEnd: Optional[Qt3DCore.QNode],
      firstTime: bool,
  ) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::Entity::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-entity.html#syncFromFrontEnd

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::Entity::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN10Qt3DRender6Render6Entity16syncFromFrontEndEPKN8Qt3DCore'
        '5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render6Entity16syncFromFrontEndEPKN8Qt'
          '3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)

  def dump(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::Entity::dump() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3drender-render-entity.html#dump
    """
    #  void Qt3DRender::Render::Entity::dump() const
    self.uglySide.call('ritual_ZNK10Qt3DRender6Render6Entity4dumpEv')

  def removeFromParentChildHandles(self) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::Entity::removeFromParentChildHandles()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-entity.html
    """
    #  void Qt3DRender::Render::Entity::removeFromParentChildHandles()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render6Entity28removeFromParentChildHandlesE'
        'v',
    )

  def worldTransform(self) -> Optional[QMatrix4x4]:
    """
    Calls Qt's 'Matrix4x4 *Qt3DRender::Render::Entity::worldTransform()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-entity.html#worldTransform

    Returns
    -------

    Optional[QMatrix4x4]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Matrix4x4 *Qt3DRender::Render::Entity::worldTransform()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render6Entity14worldTransformEv',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteAt(address)

  @overload(WAIT['Qt3DCore.QNodeIdTypePair'])
  def addComponent(self, idAndType: Qt3DCore.QNodeIdTypePair) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::Entity::addComponent(Qt3DCore::QNodeIdTypePair
    idAndType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-entity.html#addComponent

    Parameters
    ----------

    idAndType : Qt3DCore.QNodeIdTypePair
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeIdTypePair, which
      stays Python's own.
    """
    #  void
    #      Qt3DRender::Render::Entity::addComponent(Qt3DCore::QNodeIdTypePair
    #      idAndType)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render6Entity12addComponentEN8Qt3DCore15QNod'
        'eIdTypePairE',
        self._valueOf(idAndType),
    )

  @overload(WAIT['Qt3DCore.QNodeId'])
  def removeComponent(self, nodeId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::Entity::removeComponent(Qt3DCore::QNodeId nodeId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-entity.html#removeComponent

    Parameters
    ----------

    nodeId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::Entity::removeComponent(Qt3DCore::QNodeId
    #      nodeId)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render6Entity15removeComponentEN8Qt3DCore7QN'
        'odeIdE',
        self._valueOf(nodeId),
    )

  def unsetBoundingVolumeDirty(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::Entity::unsetBoundingVolumeDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-entity.html
    """
    #  void Qt3DRender::Render::Entity::unsetBoundingVolumeDirty()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render6Entity24unsetBoundingVolumeDirtyEv',
    )

  @overload(WAIT['Qt3DCore.QNodeId'])
  def addRecursiveLayerId(self, layerId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::Entity::addRecursiveLayerId(const
    Qt3DCore::QNodeId layerId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-entity.html#addRecursiveLayerId

    Parameters
    ----------

    layerId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::Entity::addRecursiveLayerId(const
    #      Qt3DCore::QNodeId layerId)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render6Entity19addRecursiveLayerIdEN8Qt3DCor'
        'e7QNodeIdE',
        self._valueOf(layerId),
    )

  @overload(WAIT['Qt3DCore.QNodeId'])
  def removeRecursiveLayerId(self, layerId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::Entity::removeRecursiveLayerId(const
    Qt3DCore::QNodeId layerId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-entity.html

    Parameters
    ----------

    layerId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::Entity::removeRecursiveLayerId(const
    #      Qt3DCore::QNodeId layerId)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render6Entity22removeRecursiveLayerIdEN8Qt3D'
        'Core7QNodeIdE',
        self._valueOf(layerId),
    )

  def clearRecursiveLayerIds(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::Entity::clearRecursiveLayerIds()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-entity.html
    """
    #  void Qt3DRender::Render::Entity::clearRecursiveLayerIds()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render6Entity22clearRecursiveLayerIdsEv',
    )

  def d_func(self) -> Optional[Qt3DRender.Render.EntityPrivate]:
    """
    Calls Qt's 'EntityPrivate *Qt3DRender::Render::Entity::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-entity.html#d_func

    Returns
    -------

    Optional[Qt3DRender.Render.EntityPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  EntityPrivate *Qt3DRender::Render::Entity::d_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render6Entity6d_funcEv',
    )
    return Qt3DRender.Render.EntityPrivate._cuteAt(address)

  @staticmethod
  def appendChildHandle(*__, **_) -> Never:
    """
    Qt's 'void Qt3DRender::Render::Entity::appendChildHandle(HEntity
    childHandle)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.Entity.appendChildHandle' has no cute function "
        "yet. Qt's 'void "
        "Qt3DRender::Render::Entity::appendChildHandle(HEntity "
        "childHandle)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def childrenHandles(*__, **_) -> Never:
    """
    Qt's 'const QList<HEntity> &Qt3DRender::Render::Entity::childrenHandles()
    const': gives 'QList<Qt3DRender::Render::HEntity>', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.Entity.childrenHandles' has no cute function "
        "yet. Qt's 'const QList<HEntity> "
        "&Qt3DRender::Render::Entity::childrenHandles() const': gives "
        "'QList<Qt3DRender::Render::HEntity>', which has no cute class yet.")

  @staticmethod
  def componentHandle(*__, **_) -> Never:
    """
    Qt's 'Qt3DRender::Render::Entity::componentHandle': a template: a pattern
    and no single function.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.Entity.componentHandle' has no cute function "
        "yet. Qt's 'Qt3DRender::Render::Entity::componentHandle': a "
        "template: a pattern and no single function.")

  @staticmethod
  def componentUuid(*__, **_) -> Never:
    """
    Qt's 'Qt3DRender::Render::Entity::componentUuid': a template: a pattern
    and no single function.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.Entity.componentUuid' has no cute function yet. "
        "Qt's 'Qt3DRender::Render::Entity::componentUuid': a template: a "
        "pattern and no single function.")

  @staticmethod
  def componentsHandle(*__, **_) -> Never:
    """
    Qt's 'Qt3DRender::Render::Entity::componentsHandle': a template: a
    pattern and no single function.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.Entity.componentsHandle' has no cute function "
        "yet. Qt's 'Qt3DRender::Render::Entity::componentsHandle': a "
        "template: a pattern and no single function.")

  @staticmethod
  def componentsUuid(*__, **_) -> Never:
    """
    Qt's 'Qt3DRender::Render::Entity::componentsUuid': a template: a pattern
    and no single function.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.Entity.componentsUuid' has no cute function "
        "yet. Qt's 'Qt3DRender::Render::Entity::componentsUuid': a "
        "template: a pattern and no single function.")

  @staticmethod
  def containsComponentsOfType(*__, **_) -> Never:
    """
    Qt's 'Qt3DRender::Render::Entity::containsComponentsOfType': a template:
    a pattern and no single function.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.Entity.containsComponentsOfType' has no cute "
        "function yet. Qt's "
        "'Qt3DRender::Render::Entity::containsComponentsOfType': a "
        "template: a pattern and no single function.")

  @staticmethod
  def handle(*__, **_) -> Never:
    """
    Qt's 'HEntity Qt3DRender::Render::Entity::handle() const': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.Entity.handle' has no cute function yet. Qt's "
        "'HEntity Qt3DRender::Render::Entity::handle() const': gives a type "
        "Python has no way to take yet.")

  @staticmethod
  def parentHandle(*__, **_) -> Never:
    """
    Qt's 'HEntity Qt3DRender::Render::Entity::parentHandle() const': gives a
    type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.Entity.parentHandle' has no cute function yet. "
        "Qt's 'HEntity Qt3DRender::Render::Entity::parentHandle() const': "
        "gives a type Python has no way to take yet.")

  @staticmethod
  def removeChildHandle(*__, **_) -> Never:
    """
    Qt's 'void Qt3DRender::Render::Entity::removeChildHandle(HEntity
    childHandle)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.Entity.removeChildHandle' has no cute function "
        "yet. Qt's 'void "
        "Qt3DRender::Render::Entity::removeChildHandle(HEntity "
        "childHandle)': takes a type Python has no way to hand over yet.")

  @staticmethod
  def renderComponent(*__, **_) -> Never:
    """
    Qt's 'Qt3DRender::Render::Entity::renderComponent': a template: a pattern
    and no single function.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.Entity.renderComponent' has no cute function "
        "yet. Qt's 'Qt3DRender::Render::Entity::renderComponent': a "
        "template: a pattern and no single function.")

  @staticmethod
  def renderComponents(*__, **_) -> Never:
    """
    Qt's 'Qt3DRender::Render::Entity::renderComponents': a template: a
    pattern and no single function.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.Entity.renderComponents' has no cute function "
        "yet. Qt's 'Qt3DRender::Render::Entity::renderComponents': a "
        "template: a pattern and no single function.")

  @staticmethod
  def setHandle(*__, **_) -> Never:
    """
    Qt's 'void Qt3DRender::Render::Entity::setHandle(HEntity handle)': takes
    a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.Entity.setHandle' has no cute function yet. "
        "Qt's 'void Qt3DRender::Render::Entity::setHandle(HEntity handle)': "
        "takes a type Python has no way to hand over yet.")

  @staticmethod
  def setParentHandle(*__, **_) -> Never:
    """
    Qt's 'void Qt3DRender::Render::Entity::setParentHandle(HEntity
    parentHandle)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.Entity.setParentHandle' has no cute function "
        "yet. Qt's 'void "
        "Qt3DRender::Render::Entity::setParentHandle(HEntity "
        "parentHandle)': takes a type Python has no way to hand over yet.")

  @staticmethod
  def traverse(*__, **_) -> Never:
    """
    - Qt's 'void Qt3DRender::Render::Entity::traverse(const
      std::function<void (Entity *)> &operation)': names 'std::function<void
      (Qt3DRender::Render::Entity *)>', which has no cute class yet.
    - Qt's 'void Qt3DRender::Render::Entity::traverse(const
      std::function<void (const Entity *)> &operation) const': names
      'std::function<void (const Qt3DRender::Render::Entity *)>', which has
      no cute class yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.Entity.traverse' has no cute function yet. Qt's "
        "'void Qt3DRender::Render::Entity::traverse(const "
        "std::function<void (Entity *)> &operation)': names "
        "'std::function<void (Qt3DRender::Render::Entity *)>', which has no "
        "cute class yet. Qt's 'void "
        "Qt3DRender::Render::Entity::traverse(const std::function<void "
        "(const Entity *)> &operation) const': names 'std::function<void "
        "(const Qt3DRender::Render::Entity *)>', which has no cute class "
        "yet.")


#  Qt's 'QList<Qt3DRender::Render::Entity *>': the list of
#  Qt3DRender::Render::Entity, which 'QList[Entity]' gives. It is made here,
#  so that there is one as soon as there can be a Qt3DRender::Render::Entity.
QList.createSpecialization(
    Entity, 'address',
    make='ritual_list_make_Qt3DRender__Render__Entity_ptr',
    add='ritual_list_add_Qt3DRender__Render__Entity_ptr',
    size='ritual_list_size_Qt3DRender__Render__Entity_ptr',
    at='ritual_list_at_Qt3DRender__Render__Entity_ptr',
    drop='ritual_list_drop_Qt3DRender__Render__Entity_ptr',
)
