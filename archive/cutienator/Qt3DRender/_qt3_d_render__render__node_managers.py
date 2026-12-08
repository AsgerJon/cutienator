"""
Qt3DRender::Render::NodeManagers binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/nodemanagers_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::NodeManagers to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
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
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class NodeManagers(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::NodeManagers: a plain Python
  object standing in front of one C++ Qt3DRender::Render::NodeManagers.

  C++ hands a Qt3DRender::Render::NodeManagers around as a copy, so every C++
  Qt3DRender::Render::NodeManagers behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::NodeManagers that has a ritual
  and that Python can call so far, 36 names in all: 'cameraManager',
  'renderNodesManager', 'materialManager', 'worldMatrixManager',
  'shaderManager', 'shaderBuilderManager', 'techniqueManager',
  'effectManager', 'renderPassManager', 'textureManager', 'layerManager',
  'levelOfDetailManager', 'filterKeyManager', 'frameGraphManager',
  'transformManager', 'renderTargetManager', 'sceneManager',
  'attachmentManager', 'parameterManager', 'shaderDataManager',
  'textureImageManager', 'bufferManager', 'attributeManager',
  'geometryManager', 'geometryRendererManager', 'objectPickerManager',
  'rayCasterManager', 'lightManager', 'environmentLightManager',
  'computeJobManager', 'renderStateManager', 'armatureManager',
  'skeletonManager', 'jointManager', 'shaderImageManager',
  'pickingProxyManager'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's Qt3DRender::Render::NodeManagers that
  Python can read are attributes, 36 in all: 'm_cameraManager',
  'm_renderNodesManager', 'm_materialManager', 'm_worldMatrixManager',
  'm_shaderManager', 'm_shaderBuilderManager', 'm_techniqueManager',
  'm_effectManager', 'm_renderPassManager', 'm_textureManager',
  'm_textureImageManager', 'm_layerManager', 'm_levelOfDetailManager',
  'm_filterKeyManager', 'm_frameGraphManager', 'm_transformManager',
  'm_renderTargetManager', 'm_sceneManager', 'm_attachmentManager',
  'm_parameterManager', 'm_shaderDataManager', 'm_bufferManager',
  'm_attributeManager', 'm_geometryManager', 'm_geometryRendererManager',
  'm_objectPickerManager', 'm_rayCasterManager', 'm_lightManager',
  'm_environmentLightManager', 'm_computeJobManager', 'm_renderStateManager',
  'm_armatureManager', 'm_skeletonManager', 'm_jointManager',
  'm_shaderImageManager', 'm_pickingProxyManager'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::NodeManagers::~NodeManagers()': the destructor:
    Python removes its C++ Qt3DRender::Render::NodeManagers by it, and has no
    other use for it.

  What has no ritual
  ------------------

  4 of the 43 functions Qt declares: 4 a template.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::NodeManagers is created at the first use, not
    by 'Qt3DRender::Render::NodeManagers(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::NodeManagers back gives a copy
    the ritual made for Python, in a new cute
    Qt3DRender::Render::NodeManagers.
  - Each name of Qt's Qt3DRender::Render::NodeManagers that has no cute
    function yet, 'data', 'lookupHandle', 'lookupResource', 'manager', holds
    a function that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::NodeManagers'

  #  Qt's '~Qt3DRender::Render::NodeManagers()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DRender::Render::NodeManagers behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender6Render12NodeManagersD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::NodeManagers, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_cameraManager = Field()
  m_renderNodesManager = Field()
  m_materialManager = Field()
  m_worldMatrixManager = Field()
  m_shaderManager = Field()
  m_shaderBuilderManager = Field()
  m_techniqueManager = Field()
  m_effectManager = Field()
  m_renderPassManager = Field()
  m_textureManager = Field()
  m_textureImageManager = Field()
  m_layerManager = Field()
  m_levelOfDetailManager = Field()
  m_filterKeyManager = Field()
  m_frameGraphManager = Field()
  m_transformManager = Field()
  m_renderTargetManager = Field()
  m_sceneManager = Field()
  m_attachmentManager = Field()
  m_parameterManager = Field()
  m_shaderDataManager = Field()
  m_bufferManager = Field()
  m_attributeManager = Field()
  m_geometryManager = Field()
  m_geometryRendererManager = Field()
  m_objectPickerManager = Field()
  m_rayCasterManager = Field()
  m_lightManager = Field()
  m_environmentLightManager = Field()
  m_computeJobManager = Field()
  m_renderStateManager = Field()
  m_armatureManager = Field()
  m_skeletonManager = Field()
  m_jointManager = Field()
  m_shaderImageManager = Field()
  m_pickingProxyManager = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_cameraManager.GET
  def _getM_cameraManager(self) -> Optional[Qt3DRender.Render.CameraManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::CameraManager *
    Qt3DRender::Render::NodeManagers::m_cameraManager'.
    """
    #  reads the data member CameraManager *
    #      Qt3DRender::Render::NodeManagers::m_cameraManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers15m_cameraManager',
    )
    return Qt3DRender.Render.CameraManager._cuteAt(address)

  @m_renderNodesManager.GET
  def _getM_renderNodesManager(
      self,
  ) -> Optional[Qt3DRender.Render.EntityManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::EntityManager *
    Qt3DRender::Render::NodeManagers::m_renderNodesManager'.
    """
    #  reads the data member EntityManager *
    #      Qt3DRender::Render::NodeManagers::m_renderNodesManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers20m_renderNodesManager',
    )
    return Qt3DRender.Render.EntityManager._cuteAt(address)

  @m_materialManager.GET
  def _getM_materialManager(
      self,
  ) -> Optional[Qt3DRender.Render.MaterialManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::MaterialManager *
    Qt3DRender::Render::NodeManagers::m_materialManager'.
    """
    #  reads the data member MaterialManager *
    #      Qt3DRender::Render::NodeManagers::m_materialManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers17m_materialManager',
    )
    return Qt3DRender.Render.MaterialManager._cuteAt(address)

  @m_worldMatrixManager.GET
  def _getM_worldMatrixManager(
      self,
  ) -> Optional[Qt3DRender.Render.MatrixManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::MatrixManager *
    Qt3DRender::Render::NodeManagers::m_worldMatrixManager'.
    """
    #  reads the data member MatrixManager *
    #      Qt3DRender::Render::NodeManagers::m_worldMatrixManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers20m_worldMatrixManager',
    )
    return Qt3DRender.Render.MatrixManager._cuteAt(address)

  @m_shaderManager.GET
  def _getM_shaderManager(self) -> Optional[Qt3DRender.Render.ShaderManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::ShaderManager *
    Qt3DRender::Render::NodeManagers::m_shaderManager'.
    """
    #  reads the data member ShaderManager *
    #      Qt3DRender::Render::NodeManagers::m_shaderManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers15m_shaderManager',
    )
    return Qt3DRender.Render.ShaderManager._cuteAt(address)

  @m_shaderBuilderManager.GET
  def _getM_shaderBuilderManager(
      self,
  ) -> Optional[Qt3DRender.Render.ShaderBuilderManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::ShaderBuilderManager *
    Qt3DRender::Render::NodeManagers::m_shaderBuilderManager'.
    """
    #  reads the data member ShaderBuilderManager *
    #      Qt3DRender::Render::NodeManagers::m_shaderBuilderManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers22m_shaderBuilderManag'
        'er',
    )
    return Qt3DRender.Render.ShaderBuilderManager._cuteAt(address)

  @m_techniqueManager.GET
  def _getM_techniqueManager(
      self,
  ) -> Optional[Qt3DRender.Render.TechniqueManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::TechniqueManager *
    Qt3DRender::Render::NodeManagers::m_techniqueManager'.
    """
    #  reads the data member TechniqueManager *
    #      Qt3DRender::Render::NodeManagers::m_techniqueManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers18m_techniqueManager',
    )
    return Qt3DRender.Render.TechniqueManager._cuteAt(address)

  @m_effectManager.GET
  def _getM_effectManager(self) -> Optional[Qt3DRender.Render.EffectManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::EffectManager *
    Qt3DRender::Render::NodeManagers::m_effectManager'.
    """
    #  reads the data member EffectManager *
    #      Qt3DRender::Render::NodeManagers::m_effectManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers15m_effectManager',
    )
    return Qt3DRender.Render.EffectManager._cuteAt(address)

  @m_renderPassManager.GET
  def _getM_renderPassManager(
      self,
  ) -> Optional[Qt3DRender.Render.RenderPassManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::RenderPassManager *
    Qt3DRender::Render::NodeManagers::m_renderPassManager'.
    """
    #  reads the data member RenderPassManager *
    #      Qt3DRender::Render::NodeManagers::m_renderPassManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers19m_renderPassManager',
    )
    return Qt3DRender.Render.RenderPassManager._cuteAt(address)

  @m_textureManager.GET
  def _getM_textureManager(
      self,
  ) -> Optional[Qt3DRender.Render.TextureManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::TextureManager *
    Qt3DRender::Render::NodeManagers::m_textureManager'.
    """
    #  reads the data member TextureManager *
    #      Qt3DRender::Render::NodeManagers::m_textureManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers16m_textureManager',
    )
    return Qt3DRender.Render.TextureManager._cuteAt(address)

  @m_textureImageManager.GET
  def _getM_textureImageManager(
      self,
  ) -> Optional[Qt3DRender.Render.TextureImageManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::TextureImageManager *
    Qt3DRender::Render::NodeManagers::m_textureImageManager'.
    """
    #  reads the data member TextureImageManager *
    #      Qt3DRender::Render::NodeManagers::m_textureImageManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers21m_textureImageManage'
        'r',
    )
    return Qt3DRender.Render.TextureImageManager._cuteAt(address)

  @m_layerManager.GET
  def _getM_layerManager(self) -> Optional[Qt3DRender.Render.LayerManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::LayerManager *
    Qt3DRender::Render::NodeManagers::m_layerManager'.
    """
    #  reads the data member LayerManager *
    #      Qt3DRender::Render::NodeManagers::m_layerManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers14m_layerManager',
    )
    return Qt3DRender.Render.LayerManager._cuteAt(address)

  @m_levelOfDetailManager.GET
  def _getM_levelOfDetailManager(
      self,
  ) -> Optional[Qt3DRender.Render.LevelOfDetailManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::LevelOfDetailManager *
    Qt3DRender::Render::NodeManagers::m_levelOfDetailManager'.
    """
    #  reads the data member LevelOfDetailManager *
    #      Qt3DRender::Render::NodeManagers::m_levelOfDetailManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers22m_levelOfDetailManag'
        'er',
    )
    return Qt3DRender.Render.LevelOfDetailManager._cuteAt(address)

  @m_filterKeyManager.GET
  def _getM_filterKeyManager(
      self,
  ) -> Optional[Qt3DRender.Render.FilterKeyManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::FilterKeyManager *
    Qt3DRender::Render::NodeManagers::m_filterKeyManager'.
    """
    #  reads the data member FilterKeyManager *
    #      Qt3DRender::Render::NodeManagers::m_filterKeyManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers18m_filterKeyManager',
    )
    return Qt3DRender.Render.FilterKeyManager._cuteAt(address)

  @m_frameGraphManager.GET
  def _getM_frameGraphManager(
      self,
  ) -> Optional[Qt3DRender.Render.FrameGraphManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::FrameGraphManager *
    Qt3DRender::Render::NodeManagers::m_frameGraphManager'.
    """
    #  reads the data member FrameGraphManager *
    #      Qt3DRender::Render::NodeManagers::m_frameGraphManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers19m_frameGraphManager',
    )
    return Qt3DRender.Render.FrameGraphManager._cuteAt(address)

  @m_transformManager.GET
  def _getM_transformManager(
      self,
  ) -> Optional[Qt3DRender.Render.TransformManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::TransformManager *
    Qt3DRender::Render::NodeManagers::m_transformManager'.
    """
    #  reads the data member TransformManager *
    #      Qt3DRender::Render::NodeManagers::m_transformManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers18m_transformManager',
    )
    return Qt3DRender.Render.TransformManager._cuteAt(address)

  @m_renderTargetManager.GET
  def _getM_renderTargetManager(
      self,
  ) -> Optional[Qt3DRender.Render.RenderTargetManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::RenderTargetManager *
    Qt3DRender::Render::NodeManagers::m_renderTargetManager'.
    """
    #  reads the data member RenderTargetManager *
    #      Qt3DRender::Render::NodeManagers::m_renderTargetManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers21m_renderTargetManage'
        'r',
    )
    return Qt3DRender.Render.RenderTargetManager._cuteAt(address)

  @m_sceneManager.GET
  def _getM_sceneManager(self) -> Optional[Qt3DRender.Render.SceneManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::SceneManager *
    Qt3DRender::Render::NodeManagers::m_sceneManager'.
    """
    #  reads the data member SceneManager *
    #      Qt3DRender::Render::NodeManagers::m_sceneManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers14m_sceneManager',
    )
    return Qt3DRender.Render.SceneManager._cuteAt(address)

  @m_attachmentManager.GET
  def _getM_attachmentManager(
      self,
  ) -> Optional[Qt3DRender.Render.AttachmentManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::AttachmentManager *
    Qt3DRender::Render::NodeManagers::m_attachmentManager'.
    """
    #  reads the data member AttachmentManager *
    #      Qt3DRender::Render::NodeManagers::m_attachmentManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers19m_attachmentManager',
    )
    return Qt3DRender.Render.AttachmentManager._cuteAt(address)

  @m_parameterManager.GET
  def _getM_parameterManager(
      self,
  ) -> Optional[Qt3DRender.Render.ParameterManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::ParameterManager *
    Qt3DRender::Render::NodeManagers::m_parameterManager'.
    """
    #  reads the data member ParameterManager *
    #      Qt3DRender::Render::NodeManagers::m_parameterManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers18m_parameterManager',
    )
    return Qt3DRender.Render.ParameterManager._cuteAt(address)

  @m_shaderDataManager.GET
  def _getM_shaderDataManager(
      self,
  ) -> Optional[Qt3DRender.Render.ShaderDataManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::ShaderDataManager *
    Qt3DRender::Render::NodeManagers::m_shaderDataManager'.
    """
    #  reads the data member ShaderDataManager *
    #      Qt3DRender::Render::NodeManagers::m_shaderDataManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers19m_shaderDataManager',
    )
    return Qt3DRender.Render.ShaderDataManager._cuteAt(address)

  @m_bufferManager.GET
  def _getM_bufferManager(self) -> Optional[Qt3DRender.Render.BufferManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::BufferManager *
    Qt3DRender::Render::NodeManagers::m_bufferManager'.
    """
    #  reads the data member BufferManager *
    #      Qt3DRender::Render::NodeManagers::m_bufferManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers15m_bufferManager',
    )
    return Qt3DRender.Render.BufferManager._cuteAt(address)

  @m_attributeManager.GET
  def _getM_attributeManager(
      self,
  ) -> Optional[Qt3DRender.Render.AttributeManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::AttributeManager *
    Qt3DRender::Render::NodeManagers::m_attributeManager'.
    """
    #  reads the data member AttributeManager *
    #      Qt3DRender::Render::NodeManagers::m_attributeManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers18m_attributeManager',
    )
    return Qt3DRender.Render.AttributeManager._cuteAt(address)

  @m_geometryManager.GET
  def _getM_geometryManager(
      self,
  ) -> Optional[Qt3DRender.Render.GeometryManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::GeometryManager *
    Qt3DRender::Render::NodeManagers::m_geometryManager'.
    """
    #  reads the data member GeometryManager *
    #      Qt3DRender::Render::NodeManagers::m_geometryManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers17m_geometryManager',
    )
    return Qt3DRender.Render.GeometryManager._cuteAt(address)

  @m_geometryRendererManager.GET
  def _getM_geometryRendererManager(
      self,
  ) -> Optional[Qt3DRender.Render.GeometryRendererManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::GeometryRendererManager *
    Qt3DRender::Render::NodeManagers::m_geometryRendererManager'.
    """
    #  reads the data member GeometryRendererManager *
    #      Qt3DRender::Render::NodeManagers::m_geometryRendererManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers25m_geometryRendererMa'
        'nager',
    )
    return Qt3DRender.Render.GeometryRendererManager._cuteAt(address)

  @m_objectPickerManager.GET
  def _getM_objectPickerManager(
      self,
  ) -> Optional[Qt3DRender.Render.ObjectPickerManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::ObjectPickerManager *
    Qt3DRender::Render::NodeManagers::m_objectPickerManager'.
    """
    #  reads the data member ObjectPickerManager *
    #      Qt3DRender::Render::NodeManagers::m_objectPickerManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers21m_objectPickerManage'
        'r',
    )
    return Qt3DRender.Render.ObjectPickerManager._cuteAt(address)

  @m_rayCasterManager.GET
  def _getM_rayCasterManager(
      self,
  ) -> Optional[Qt3DRender.Render.RayCasterManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::RayCasterManager *
    Qt3DRender::Render::NodeManagers::m_rayCasterManager'.
    """
    #  reads the data member RayCasterManager *
    #      Qt3DRender::Render::NodeManagers::m_rayCasterManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers18m_rayCasterManager',
    )
    return Qt3DRender.Render.RayCasterManager._cuteAt(address)

  @m_lightManager.GET
  def _getM_lightManager(self) -> Optional[Qt3DRender.Render.LightManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::LightManager *
    Qt3DRender::Render::NodeManagers::m_lightManager'.
    """
    #  reads the data member LightManager *
    #      Qt3DRender::Render::NodeManagers::m_lightManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers14m_lightManager',
    )
    return Qt3DRender.Render.LightManager._cuteAt(address)

  @m_environmentLightManager.GET
  def _getM_environmentLightManager(
      self,
  ) -> Optional[Qt3DRender.Render.EnvironmentLightManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::EnvironmentLightManager *
    Qt3DRender::Render::NodeManagers::m_environmentLightManager'.
    """
    #  reads the data member EnvironmentLightManager *
    #      Qt3DRender::Render::NodeManagers::m_environmentLightManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers25m_environmentLightMa'
        'nager',
    )
    return Qt3DRender.Render.EnvironmentLightManager._cuteAt(address)

  @m_computeJobManager.GET
  def _getM_computeJobManager(
      self,
  ) -> Optional[Qt3DRender.Render.ComputeCommandManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::ComputeCommandManager *
    Qt3DRender::Render::NodeManagers::m_computeJobManager'.
    """
    #  reads the data member ComputeCommandManager *
    #      Qt3DRender::Render::NodeManagers::m_computeJobManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers19m_computeJobManager',
    )
    return Qt3DRender.Render.ComputeCommandManager._cuteAt(address)

  @m_renderStateManager.GET
  def _getM_renderStateManager(
      self,
  ) -> Optional[Qt3DRender.Render.RenderStateManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::RenderStateManager *
    Qt3DRender::Render::NodeManagers::m_renderStateManager'.
    """
    #  reads the data member RenderStateManager *
    #      Qt3DRender::Render::NodeManagers::m_renderStateManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers20m_renderStateManager',
    )
    return Qt3DRender.Render.RenderStateManager._cuteAt(address)

  @m_armatureManager.GET
  def _getM_armatureManager(
      self,
  ) -> Optional[Qt3DRender.Render.ArmatureManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::ArmatureManager *
    Qt3DRender::Render::NodeManagers::m_armatureManager'.
    """
    #  reads the data member ArmatureManager *
    #      Qt3DRender::Render::NodeManagers::m_armatureManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers17m_armatureManager',
    )
    return Qt3DRender.Render.ArmatureManager._cuteAt(address)

  @m_skeletonManager.GET
  def _getM_skeletonManager(
      self,
  ) -> Optional[Qt3DRender.Render.SkeletonManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::SkeletonManager *
    Qt3DRender::Render::NodeManagers::m_skeletonManager'.
    """
    #  reads the data member SkeletonManager *
    #      Qt3DRender::Render::NodeManagers::m_skeletonManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers17m_skeletonManager',
    )
    return Qt3DRender.Render.SkeletonManager._cuteAt(address)

  @m_jointManager.GET
  def _getM_jointManager(self) -> Optional[Qt3DRender.Render.JointManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::JointManager *
    Qt3DRender::Render::NodeManagers::m_jointManager'.
    """
    #  reads the data member JointManager *
    #      Qt3DRender::Render::NodeManagers::m_jointManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers14m_jointManager',
    )
    return Qt3DRender.Render.JointManager._cuteAt(address)

  @m_shaderImageManager.GET
  def _getM_shaderImageManager(
      self,
  ) -> Optional[Qt3DRender.Render.ShaderImageManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::ShaderImageManager *
    Qt3DRender::Render::NodeManagers::m_shaderImageManager'.
    """
    #  reads the data member ShaderImageManager *
    #      Qt3DRender::Render::NodeManagers::m_shaderImageManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers20m_shaderImageManager',
    )
    return Qt3DRender.Render.ShaderImageManager._cuteAt(address)

  @m_pickingProxyManager.GET
  def _getM_pickingProxyManager(
      self,
  ) -> Optional[Qt3DRender.Render.PickingProxyManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::PickingProxyManager *
    Qt3DRender::Render::NodeManagers::m_pickingProxyManager'.
    """
    #  reads the data member PickingProxyManager *
    #      Qt3DRender::Render::NodeManagers::m_pickingProxyManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12NodeManagers21m_pickingProxyManage'
        'r',
    )
    return Qt3DRender.Render.PickingProxyManager._cuteAt(address)

  def cameraManager(self) -> Optional[Qt3DRender.Render.CameraManager]:
    """
    Calls Qt's 'CameraManager
    *Qt3DRender::Render::NodeManagers::cameraManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html#cameraManager

    Returns
    -------

    Optional[Qt3DRender.Render.CameraManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  CameraManager *Qt3DRender::Render::NodeManagers::cameraManager() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers13cameraManagerEv',
    )
    return Qt3DRender.Render.CameraManager._cuteAt(address)

  def renderNodesManager(self) -> Optional[Qt3DRender.Render.EntityManager]:
    """
    Calls Qt's 'EntityManager
    *Qt3DRender::Render::NodeManagers::renderNodesManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html

    Returns
    -------

    Optional[Qt3DRender.Render.EntityManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  EntityManager *Qt3DRender::Render::NodeManagers::renderNodesManager()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers18renderNodesManagerEv',
    )
    return Qt3DRender.Render.EntityManager._cuteAt(address)

  def materialManager(self) -> Optional[Qt3DRender.Render.MaterialManager]:
    """
    Calls Qt's 'MaterialManager
    *Qt3DRender::Render::NodeManagers::materialManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html

    Returns
    -------

    Optional[Qt3DRender.Render.MaterialManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  MaterialManager *Qt3DRender::Render::NodeManagers::materialManager()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers15materialManagerEv',
    )
    return Qt3DRender.Render.MaterialManager._cuteAt(address)

  def worldMatrixManager(self) -> Optional[Qt3DRender.Render.MatrixManager]:
    """
    Calls Qt's 'MatrixManager
    *Qt3DRender::Render::NodeManagers::worldMatrixManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html

    Returns
    -------

    Optional[Qt3DRender.Render.MatrixManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  MatrixManager *Qt3DRender::Render::NodeManagers::worldMatrixManager()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers18worldMatrixManagerEv',
    )
    return Qt3DRender.Render.MatrixManager._cuteAt(address)

  def shaderManager(self) -> Optional[Qt3DRender.Render.ShaderManager]:
    """
    Calls Qt's 'ShaderManager
    *Qt3DRender::Render::NodeManagers::shaderManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html#shaderManager

    Returns
    -------

    Optional[Qt3DRender.Render.ShaderManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ShaderManager *Qt3DRender::Render::NodeManagers::shaderManager() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers13shaderManagerEv',
    )
    return Qt3DRender.Render.ShaderManager._cuteAt(address)

  def shaderBuilderManager(
      self,
  ) -> Optional[Qt3DRender.Render.ShaderBuilderManager]:
    """
    Calls Qt's 'ShaderBuilderManager
    *Qt3DRender::Render::NodeManagers::shaderBuilderManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html

    Returns
    -------

    Optional[Qt3DRender.Render.ShaderBuilderManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ShaderBuilderManager
    #      *Qt3DRender::Render::NodeManagers::shaderBuilderManager() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers20shaderBuilderManagerE'
        'v',
    )
    return Qt3DRender.Render.ShaderBuilderManager._cuteAt(address)

  def techniqueManager(self) -> Optional[Qt3DRender.Render.TechniqueManager]:
    """
    Calls Qt's 'TechniqueManager
    *Qt3DRender::Render::NodeManagers::techniqueManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html

    Returns
    -------

    Optional[Qt3DRender.Render.TechniqueManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  TechniqueManager *Qt3DRender::Render::NodeManagers::techniqueManager()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers16techniqueManagerEv',
    )
    return Qt3DRender.Render.TechniqueManager._cuteAt(address)

  def effectManager(self) -> Optional[Qt3DRender.Render.EffectManager]:
    """
    Calls Qt's 'EffectManager
    *Qt3DRender::Render::NodeManagers::effectManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html#effectManager

    Returns
    -------

    Optional[Qt3DRender.Render.EffectManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  EffectManager *Qt3DRender::Render::NodeManagers::effectManager() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers13effectManagerEv',
    )
    return Qt3DRender.Render.EffectManager._cuteAt(address)

  def renderPassManager(
      self,
  ) -> Optional[Qt3DRender.Render.RenderPassManager]:
    """
    Calls Qt's 'RenderPassManager
    *Qt3DRender::Render::NodeManagers::renderPassManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html

    Returns
    -------

    Optional[Qt3DRender.Render.RenderPassManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  RenderPassManager
    #      *Qt3DRender::Render::NodeManagers::renderPassManager() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers17renderPassManagerEv',
    )
    return Qt3DRender.Render.RenderPassManager._cuteAt(address)

  def textureManager(self) -> Optional[Qt3DRender.Render.TextureManager]:
    """
    Calls Qt's 'TextureManager
    *Qt3DRender::Render::NodeManagers::textureManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html#textureManager

    Returns
    -------

    Optional[Qt3DRender.Render.TextureManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  TextureManager *Qt3DRender::Render::NodeManagers::textureManager()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers14textureManagerEv',
    )
    return Qt3DRender.Render.TextureManager._cuteAt(address)

  def layerManager(self) -> Optional[Qt3DRender.Render.LayerManager]:
    """
    Calls Qt's 'LayerManager
    *Qt3DRender::Render::NodeManagers::layerManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html#layerManager

    Returns
    -------

    Optional[Qt3DRender.Render.LayerManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  LayerManager *Qt3DRender::Render::NodeManagers::layerManager() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers12layerManagerEv',
    )
    return Qt3DRender.Render.LayerManager._cuteAt(address)

  def levelOfDetailManager(
      self,
  ) -> Optional[Qt3DRender.Render.LevelOfDetailManager]:
    """
    Calls Qt's 'LevelOfDetailManager
    *Qt3DRender::Render::NodeManagers::levelOfDetailManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html

    Returns
    -------

    Optional[Qt3DRender.Render.LevelOfDetailManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  LevelOfDetailManager
    #      *Qt3DRender::Render::NodeManagers::levelOfDetailManager() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers20levelOfDetailManagerE'
        'v',
    )
    return Qt3DRender.Render.LevelOfDetailManager._cuteAt(address)

  def filterKeyManager(self) -> Optional[Qt3DRender.Render.FilterKeyManager]:
    """
    Calls Qt's 'FilterKeyManager
    *Qt3DRender::Render::NodeManagers::filterKeyManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html

    Returns
    -------

    Optional[Qt3DRender.Render.FilterKeyManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  FilterKeyManager *Qt3DRender::Render::NodeManagers::filterKeyManager()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers16filterKeyManagerEv',
    )
    return Qt3DRender.Render.FilterKeyManager._cuteAt(address)

  def frameGraphManager(
      self,
  ) -> Optional[Qt3DRender.Render.FrameGraphManager]:
    """
    Calls Qt's 'FrameGraphManager
    *Qt3DRender::Render::NodeManagers::frameGraphManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html

    Returns
    -------

    Optional[Qt3DRender.Render.FrameGraphManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  FrameGraphManager
    #      *Qt3DRender::Render::NodeManagers::frameGraphManager() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers17frameGraphManagerEv',
    )
    return Qt3DRender.Render.FrameGraphManager._cuteAt(address)

  def transformManager(self) -> Optional[Qt3DRender.Render.TransformManager]:
    """
    Calls Qt's 'TransformManager
    *Qt3DRender::Render::NodeManagers::transformManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html

    Returns
    -------

    Optional[Qt3DRender.Render.TransformManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  TransformManager *Qt3DRender::Render::NodeManagers::transformManager()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers16transformManagerEv',
    )
    return Qt3DRender.Render.TransformManager._cuteAt(address)

  def renderTargetManager(
      self,
  ) -> Optional[Qt3DRender.Render.RenderTargetManager]:
    """
    Calls Qt's 'RenderTargetManager
    *Qt3DRender::Render::NodeManagers::renderTargetManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html

    Returns
    -------

    Optional[Qt3DRender.Render.RenderTargetManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  RenderTargetManager
    #      *Qt3DRender::Render::NodeManagers::renderTargetManager() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers19renderTargetManagerEv',
    )
    return Qt3DRender.Render.RenderTargetManager._cuteAt(address)

  def sceneManager(self) -> Optional[Qt3DRender.Render.SceneManager]:
    """
    Calls Qt's 'SceneManager
    *Qt3DRender::Render::NodeManagers::sceneManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html#sceneManager

    Returns
    -------

    Optional[Qt3DRender.Render.SceneManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  SceneManager *Qt3DRender::Render::NodeManagers::sceneManager() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers12sceneManagerEv',
    )
    return Qt3DRender.Render.SceneManager._cuteAt(address)

  def attachmentManager(
      self,
  ) -> Optional[Qt3DRender.Render.AttachmentManager]:
    """
    Calls Qt's 'AttachmentManager
    *Qt3DRender::Render::NodeManagers::attachmentManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html

    Returns
    -------

    Optional[Qt3DRender.Render.AttachmentManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  AttachmentManager
    #      *Qt3DRender::Render::NodeManagers::attachmentManager() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers17attachmentManagerEv',
    )
    return Qt3DRender.Render.AttachmentManager._cuteAt(address)

  def parameterManager(self) -> Optional[Qt3DRender.Render.ParameterManager]:
    """
    Calls Qt's 'ParameterManager
    *Qt3DRender::Render::NodeManagers::parameterManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html

    Returns
    -------

    Optional[Qt3DRender.Render.ParameterManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ParameterManager *Qt3DRender::Render::NodeManagers::parameterManager()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers16parameterManagerEv',
    )
    return Qt3DRender.Render.ParameterManager._cuteAt(address)

  def shaderDataManager(
      self,
  ) -> Optional[Qt3DRender.Render.ShaderDataManager]:
    """
    Calls Qt's 'ShaderDataManager
    *Qt3DRender::Render::NodeManagers::shaderDataManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html

    Returns
    -------

    Optional[Qt3DRender.Render.ShaderDataManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ShaderDataManager
    #      *Qt3DRender::Render::NodeManagers::shaderDataManager() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers17shaderDataManagerEv',
    )
    return Qt3DRender.Render.ShaderDataManager._cuteAt(address)

  def textureImageManager(
      self,
  ) -> Optional[Qt3DRender.Render.TextureImageManager]:
    """
    Calls Qt's 'TextureImageManager
    *Qt3DRender::Render::NodeManagers::textureImageManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html

    Returns
    -------

    Optional[Qt3DRender.Render.TextureImageManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  TextureImageManager
    #      *Qt3DRender::Render::NodeManagers::textureImageManager() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers19textureImageManagerEv',
    )
    return Qt3DRender.Render.TextureImageManager._cuteAt(address)

  def bufferManager(self) -> Optional[Qt3DRender.Render.BufferManager]:
    """
    Calls Qt's 'BufferManager
    *Qt3DRender::Render::NodeManagers::bufferManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html#bufferManager

    Returns
    -------

    Optional[Qt3DRender.Render.BufferManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  BufferManager *Qt3DRender::Render::NodeManagers::bufferManager() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers13bufferManagerEv',
    )
    return Qt3DRender.Render.BufferManager._cuteAt(address)

  def attributeManager(self) -> Optional[Qt3DRender.Render.AttributeManager]:
    """
    Calls Qt's 'AttributeManager
    *Qt3DRender::Render::NodeManagers::attributeManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html

    Returns
    -------

    Optional[Qt3DRender.Render.AttributeManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  AttributeManager *Qt3DRender::Render::NodeManagers::attributeManager()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers16attributeManagerEv',
    )
    return Qt3DRender.Render.AttributeManager._cuteAt(address)

  def geometryManager(self) -> Optional[Qt3DRender.Render.GeometryManager]:
    """
    Calls Qt's 'GeometryManager
    *Qt3DRender::Render::NodeManagers::geometryManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html

    Returns
    -------

    Optional[Qt3DRender.Render.GeometryManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  GeometryManager *Qt3DRender::Render::NodeManagers::geometryManager()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers15geometryManagerEv',
    )
    return Qt3DRender.Render.GeometryManager._cuteAt(address)

  def geometryRendererManager(
      self,
  ) -> Optional[Qt3DRender.Render.GeometryRendererManager]:
    """
    Calls Qt's 'GeometryRendererManager
    *Qt3DRender::Render::NodeManagers::geometryRendererManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html

    Returns
    -------

    Optional[Qt3DRender.Render.GeometryRendererManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  GeometryRendererManager
    #      *Qt3DRender::Render::NodeManagers::geometryRendererManager() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers23geometryRendererManag'
        'erEv',
    )
    return Qt3DRender.Render.GeometryRendererManager._cuteAt(address)

  def objectPickerManager(
      self,
  ) -> Optional[Qt3DRender.Render.ObjectPickerManager]:
    """
    Calls Qt's 'ObjectPickerManager
    *Qt3DRender::Render::NodeManagers::objectPickerManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html

    Returns
    -------

    Optional[Qt3DRender.Render.ObjectPickerManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ObjectPickerManager
    #      *Qt3DRender::Render::NodeManagers::objectPickerManager() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers19objectPickerManagerEv',
    )
    return Qt3DRender.Render.ObjectPickerManager._cuteAt(address)

  def rayCasterManager(self) -> Optional[Qt3DRender.Render.RayCasterManager]:
    """
    Calls Qt's 'RayCasterManager
    *Qt3DRender::Render::NodeManagers::rayCasterManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html

    Returns
    -------

    Optional[Qt3DRender.Render.RayCasterManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  RayCasterManager *Qt3DRender::Render::NodeManagers::rayCasterManager()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers16rayCasterManagerEv',
    )
    return Qt3DRender.Render.RayCasterManager._cuteAt(address)

  def lightManager(self) -> Optional[Qt3DRender.Render.LightManager]:
    """
    Calls Qt's 'LightManager
    *Qt3DRender::Render::NodeManagers::lightManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html#lightManager

    Returns
    -------

    Optional[Qt3DRender.Render.LightManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  LightManager *Qt3DRender::Render::NodeManagers::lightManager() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers12lightManagerEv',
    )
    return Qt3DRender.Render.LightManager._cuteAt(address)

  def environmentLightManager(
      self,
  ) -> Optional[Qt3DRender.Render.EnvironmentLightManager]:
    """
    Calls Qt's 'EnvironmentLightManager
    *Qt3DRender::Render::NodeManagers::environmentLightManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html

    Returns
    -------

    Optional[Qt3DRender.Render.EnvironmentLightManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  EnvironmentLightManager
    #      *Qt3DRender::Render::NodeManagers::environmentLightManager() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers23environmentLightManag'
        'erEv',
    )
    return Qt3DRender.Render.EnvironmentLightManager._cuteAt(address)

  def computeJobManager(
      self,
  ) -> Optional[Qt3DRender.Render.ComputeCommandManager]:
    """
    Calls Qt's 'ComputeCommandManager
    *Qt3DRender::Render::NodeManagers::computeJobManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html

    Returns
    -------

    Optional[Qt3DRender.Render.ComputeCommandManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ComputeCommandManager
    #      *Qt3DRender::Render::NodeManagers::computeJobManager() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers17computeJobManagerEv',
    )
    return Qt3DRender.Render.ComputeCommandManager._cuteAt(address)

  def renderStateManager(
      self,
  ) -> Optional[Qt3DRender.Render.RenderStateManager]:
    """
    Calls Qt's 'RenderStateManager
    *Qt3DRender::Render::NodeManagers::renderStateManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html

    Returns
    -------

    Optional[Qt3DRender.Render.RenderStateManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  RenderStateManager
    #      *Qt3DRender::Render::NodeManagers::renderStateManager() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers18renderStateManagerEv',
    )
    return Qt3DRender.Render.RenderStateManager._cuteAt(address)

  def armatureManager(self) -> Optional[Qt3DRender.Render.ArmatureManager]:
    """
    Calls Qt's 'ArmatureManager
    *Qt3DRender::Render::NodeManagers::armatureManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html

    Returns
    -------

    Optional[Qt3DRender.Render.ArmatureManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ArmatureManager *Qt3DRender::Render::NodeManagers::armatureManager()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers15armatureManagerEv',
    )
    return Qt3DRender.Render.ArmatureManager._cuteAt(address)

  def skeletonManager(self) -> Optional[Qt3DRender.Render.SkeletonManager]:
    """
    Calls Qt's 'SkeletonManager
    *Qt3DRender::Render::NodeManagers::skeletonManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html

    Returns
    -------

    Optional[Qt3DRender.Render.SkeletonManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  SkeletonManager *Qt3DRender::Render::NodeManagers::skeletonManager()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers15skeletonManagerEv',
    )
    return Qt3DRender.Render.SkeletonManager._cuteAt(address)

  def jointManager(self) -> Optional[Qt3DRender.Render.JointManager]:
    """
    Calls Qt's 'JointManager
    *Qt3DRender::Render::NodeManagers::jointManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html#jointManager

    Returns
    -------

    Optional[Qt3DRender.Render.JointManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  JointManager *Qt3DRender::Render::NodeManagers::jointManager() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers12jointManagerEv',
    )
    return Qt3DRender.Render.JointManager._cuteAt(address)

  def shaderImageManager(
      self,
  ) -> Optional[Qt3DRender.Render.ShaderImageManager]:
    """
    Calls Qt's 'ShaderImageManager
    *Qt3DRender::Render::NodeManagers::shaderImageManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html

    Returns
    -------

    Optional[Qt3DRender.Render.ShaderImageManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ShaderImageManager
    #      *Qt3DRender::Render::NodeManagers::shaderImageManager() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers18shaderImageManagerEv',
    )
    return Qt3DRender.Render.ShaderImageManager._cuteAt(address)

  def pickingProxyManager(
      self,
  ) -> Optional[Qt3DRender.Render.PickingProxyManager]:
    """
    Calls Qt's 'PickingProxyManager
    *Qt3DRender::Render::NodeManagers::pickingProxyManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html

    Returns
    -------

    Optional[Qt3DRender.Render.PickingProxyManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  PickingProxyManager
    #      *Qt3DRender::Render::NodeManagers::pickingProxyManager() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12NodeManagers19pickingProxyManagerEv',
    )
    return Qt3DRender.Render.PickingProxyManager._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_cameraManager.SET
  def _setM_cameraManager(
      self,
      value: Qt3DRender.Render.CameraManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::CameraManager *
    Qt3DRender::Render::NodeManagers::m_cameraManager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.CameraManager, NoneType)):
      raise TypeException(
          'm_cameraManager', value, Qt3DRender.Render.CameraManager, NoneType)
    #  writes the data member CameraManager *
    #      Qt3DRender::Render::NodeManagers::m_cameraManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers15m_cameraManager',
        self._addressOf(value),
    )

  @m_renderNodesManager.SET
  def _setM_renderNodesManager(
      self,
      value: Qt3DRender.Render.EntityManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::EntityManager *
    Qt3DRender::Render::NodeManagers::m_renderNodesManager'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.EntityManager, NoneType)):
      raise TypeException(
          'm_renderNodesManager', value, Qt3DRender.Render.EntityManager, NoneType)
    #  writes the data member EntityManager *
    #      Qt3DRender::Render::NodeManagers::m_renderNodesManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers20m_renderNodesManager',
        self._addressOf(value),
    )

  @m_materialManager.SET
  def _setM_materialManager(
      self,
      value: Qt3DRender.Render.MaterialManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::MaterialManager *
    Qt3DRender::Render::NodeManagers::m_materialManager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.MaterialManager, NoneType)):
      raise TypeException(
          'm_materialManager', value, Qt3DRender.Render.MaterialManager, NoneType)
    #  writes the data member MaterialManager *
    #      Qt3DRender::Render::NodeManagers::m_materialManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers17m_materialManager',
        self._addressOf(value),
    )

  @m_worldMatrixManager.SET
  def _setM_worldMatrixManager(
      self,
      value: Qt3DRender.Render.MatrixManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::MatrixManager *
    Qt3DRender::Render::NodeManagers::m_worldMatrixManager'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.MatrixManager, NoneType)):
      raise TypeException(
          'm_worldMatrixManager', value, Qt3DRender.Render.MatrixManager, NoneType)
    #  writes the data member MatrixManager *
    #      Qt3DRender::Render::NodeManagers::m_worldMatrixManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers20m_worldMatrixManager',
        self._addressOf(value),
    )

  @m_shaderManager.SET
  def _setM_shaderManager(
      self,
      value: Qt3DRender.Render.ShaderManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::ShaderManager *
    Qt3DRender::Render::NodeManagers::m_shaderManager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.ShaderManager, NoneType)):
      raise TypeException(
          'm_shaderManager', value, Qt3DRender.Render.ShaderManager, NoneType)
    #  writes the data member ShaderManager *
    #      Qt3DRender::Render::NodeManagers::m_shaderManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers15m_shaderManager',
        self._addressOf(value),
    )

  @m_shaderBuilderManager.SET
  def _setM_shaderBuilderManager(
      self,
      value: Qt3DRender.Render.ShaderBuilderManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::ShaderBuilderManager *
    Qt3DRender::Render::NodeManagers::m_shaderBuilderManager'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.ShaderBuilderManager, NoneType)):
      raise TypeException(
          'm_shaderBuilderManager', value, Qt3DRender.Render.ShaderBuilderManager, NoneType)
    #  writes the data member ShaderBuilderManager *
    #      Qt3DRender::Render::NodeManagers::m_shaderBuilderManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers22m_shaderBuilderManag'
        'er',
        self._addressOf(value),
    )

  @m_techniqueManager.SET
  def _setM_techniqueManager(
      self,
      value: Qt3DRender.Render.TechniqueManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::TechniqueManager *
    Qt3DRender::Render::NodeManagers::m_techniqueManager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.TechniqueManager, NoneType)):
      raise TypeException(
          'm_techniqueManager', value, Qt3DRender.Render.TechniqueManager, NoneType)
    #  writes the data member TechniqueManager *
    #      Qt3DRender::Render::NodeManagers::m_techniqueManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers18m_techniqueManager',
        self._addressOf(value),
    )

  @m_effectManager.SET
  def _setM_effectManager(
      self,
      value: Qt3DRender.Render.EffectManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::EffectManager *
    Qt3DRender::Render::NodeManagers::m_effectManager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.EffectManager, NoneType)):
      raise TypeException(
          'm_effectManager', value, Qt3DRender.Render.EffectManager, NoneType)
    #  writes the data member EffectManager *
    #      Qt3DRender::Render::NodeManagers::m_effectManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers15m_effectManager',
        self._addressOf(value),
    )

  @m_renderPassManager.SET
  def _setM_renderPassManager(
      self,
      value: Qt3DRender.Render.RenderPassManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::RenderPassManager *
    Qt3DRender::Render::NodeManagers::m_renderPassManager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.RenderPassManager, NoneType)):
      raise TypeException(
          'm_renderPassManager', value, Qt3DRender.Render.RenderPassManager, NoneType)
    #  writes the data member RenderPassManager *
    #      Qt3DRender::Render::NodeManagers::m_renderPassManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers19m_renderPassManager',
        self._addressOf(value),
    )

  @m_textureManager.SET
  def _setM_textureManager(
      self,
      value: Qt3DRender.Render.TextureManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::TextureManager *
    Qt3DRender::Render::NodeManagers::m_textureManager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.TextureManager, NoneType)):
      raise TypeException(
          'm_textureManager', value, Qt3DRender.Render.TextureManager, NoneType)
    #  writes the data member TextureManager *
    #      Qt3DRender::Render::NodeManagers::m_textureManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers16m_textureManager',
        self._addressOf(value),
    )

  @m_textureImageManager.SET
  def _setM_textureImageManager(
      self,
      value: Qt3DRender.Render.TextureImageManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::TextureImageManager *
    Qt3DRender::Render::NodeManagers::m_textureImageManager'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.TextureImageManager, NoneType)):
      raise TypeException(
          'm_textureImageManager', value, Qt3DRender.Render.TextureImageManager, NoneType)
    #  writes the data member TextureImageManager *
    #      Qt3DRender::Render::NodeManagers::m_textureImageManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers21m_textureImageManage'
        'r',
        self._addressOf(value),
    )

  @m_layerManager.SET
  def _setM_layerManager(
      self,
      value: Qt3DRender.Render.LayerManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::LayerManager *
    Qt3DRender::Render::NodeManagers::m_layerManager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.LayerManager, NoneType)):
      raise TypeException(
          'm_layerManager', value, Qt3DRender.Render.LayerManager, NoneType)
    #  writes the data member LayerManager *
    #      Qt3DRender::Render::NodeManagers::m_layerManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers14m_layerManager',
        self._addressOf(value),
    )

  @m_levelOfDetailManager.SET
  def _setM_levelOfDetailManager(
      self,
      value: Qt3DRender.Render.LevelOfDetailManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::LevelOfDetailManager *
    Qt3DRender::Render::NodeManagers::m_levelOfDetailManager'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.LevelOfDetailManager, NoneType)):
      raise TypeException(
          'm_levelOfDetailManager', value, Qt3DRender.Render.LevelOfDetailManager, NoneType)
    #  writes the data member LevelOfDetailManager *
    #      Qt3DRender::Render::NodeManagers::m_levelOfDetailManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers22m_levelOfDetailManag'
        'er',
        self._addressOf(value),
    )

  @m_filterKeyManager.SET
  def _setM_filterKeyManager(
      self,
      value: Qt3DRender.Render.FilterKeyManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::FilterKeyManager *
    Qt3DRender::Render::NodeManagers::m_filterKeyManager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.FilterKeyManager, NoneType)):
      raise TypeException(
          'm_filterKeyManager', value, Qt3DRender.Render.FilterKeyManager, NoneType)
    #  writes the data member FilterKeyManager *
    #      Qt3DRender::Render::NodeManagers::m_filterKeyManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers18m_filterKeyManager',
        self._addressOf(value),
    )

  @m_frameGraphManager.SET
  def _setM_frameGraphManager(
      self,
      value: Qt3DRender.Render.FrameGraphManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::FrameGraphManager *
    Qt3DRender::Render::NodeManagers::m_frameGraphManager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.FrameGraphManager, NoneType)):
      raise TypeException(
          'm_frameGraphManager', value, Qt3DRender.Render.FrameGraphManager, NoneType)
    #  writes the data member FrameGraphManager *
    #      Qt3DRender::Render::NodeManagers::m_frameGraphManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers19m_frameGraphManager',
        self._addressOf(value),
    )

  @m_transformManager.SET
  def _setM_transformManager(
      self,
      value: Qt3DRender.Render.TransformManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::TransformManager *
    Qt3DRender::Render::NodeManagers::m_transformManager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.TransformManager, NoneType)):
      raise TypeException(
          'm_transformManager', value, Qt3DRender.Render.TransformManager, NoneType)
    #  writes the data member TransformManager *
    #      Qt3DRender::Render::NodeManagers::m_transformManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers18m_transformManager',
        self._addressOf(value),
    )

  @m_renderTargetManager.SET
  def _setM_renderTargetManager(
      self,
      value: Qt3DRender.Render.RenderTargetManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::RenderTargetManager *
    Qt3DRender::Render::NodeManagers::m_renderTargetManager'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.RenderTargetManager, NoneType)):
      raise TypeException(
          'm_renderTargetManager', value, Qt3DRender.Render.RenderTargetManager, NoneType)
    #  writes the data member RenderTargetManager *
    #      Qt3DRender::Render::NodeManagers::m_renderTargetManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers21m_renderTargetManage'
        'r',
        self._addressOf(value),
    )

  @m_sceneManager.SET
  def _setM_sceneManager(
      self,
      value: Qt3DRender.Render.SceneManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::SceneManager *
    Qt3DRender::Render::NodeManagers::m_sceneManager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.SceneManager, NoneType)):
      raise TypeException(
          'm_sceneManager', value, Qt3DRender.Render.SceneManager, NoneType)
    #  writes the data member SceneManager *
    #      Qt3DRender::Render::NodeManagers::m_sceneManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers14m_sceneManager',
        self._addressOf(value),
    )

  @m_attachmentManager.SET
  def _setM_attachmentManager(
      self,
      value: Qt3DRender.Render.AttachmentManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::AttachmentManager *
    Qt3DRender::Render::NodeManagers::m_attachmentManager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.AttachmentManager, NoneType)):
      raise TypeException(
          'm_attachmentManager', value, Qt3DRender.Render.AttachmentManager, NoneType)
    #  writes the data member AttachmentManager *
    #      Qt3DRender::Render::NodeManagers::m_attachmentManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers19m_attachmentManager',
        self._addressOf(value),
    )

  @m_parameterManager.SET
  def _setM_parameterManager(
      self,
      value: Qt3DRender.Render.ParameterManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::ParameterManager *
    Qt3DRender::Render::NodeManagers::m_parameterManager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.ParameterManager, NoneType)):
      raise TypeException(
          'm_parameterManager', value, Qt3DRender.Render.ParameterManager, NoneType)
    #  writes the data member ParameterManager *
    #      Qt3DRender::Render::NodeManagers::m_parameterManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers18m_parameterManager',
        self._addressOf(value),
    )

  @m_shaderDataManager.SET
  def _setM_shaderDataManager(
      self,
      value: Qt3DRender.Render.ShaderDataManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::ShaderDataManager *
    Qt3DRender::Render::NodeManagers::m_shaderDataManager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.ShaderDataManager, NoneType)):
      raise TypeException(
          'm_shaderDataManager', value, Qt3DRender.Render.ShaderDataManager, NoneType)
    #  writes the data member ShaderDataManager *
    #      Qt3DRender::Render::NodeManagers::m_shaderDataManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers19m_shaderDataManager',
        self._addressOf(value),
    )

  @m_bufferManager.SET
  def _setM_bufferManager(
      self,
      value: Qt3DRender.Render.BufferManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::BufferManager *
    Qt3DRender::Render::NodeManagers::m_bufferManager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.BufferManager, NoneType)):
      raise TypeException(
          'm_bufferManager', value, Qt3DRender.Render.BufferManager, NoneType)
    #  writes the data member BufferManager *
    #      Qt3DRender::Render::NodeManagers::m_bufferManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers15m_bufferManager',
        self._addressOf(value),
    )

  @m_attributeManager.SET
  def _setM_attributeManager(
      self,
      value: Qt3DRender.Render.AttributeManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::AttributeManager *
    Qt3DRender::Render::NodeManagers::m_attributeManager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.AttributeManager, NoneType)):
      raise TypeException(
          'm_attributeManager', value, Qt3DRender.Render.AttributeManager, NoneType)
    #  writes the data member AttributeManager *
    #      Qt3DRender::Render::NodeManagers::m_attributeManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers18m_attributeManager',
        self._addressOf(value),
    )

  @m_geometryManager.SET
  def _setM_geometryManager(
      self,
      value: Qt3DRender.Render.GeometryManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::GeometryManager *
    Qt3DRender::Render::NodeManagers::m_geometryManager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.GeometryManager, NoneType)):
      raise TypeException(
          'm_geometryManager', value, Qt3DRender.Render.GeometryManager, NoneType)
    #  writes the data member GeometryManager *
    #      Qt3DRender::Render::NodeManagers::m_geometryManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers17m_geometryManager',
        self._addressOf(value),
    )

  @m_geometryRendererManager.SET
  def _setM_geometryRendererManager(
      self,
      value: Qt3DRender.Render.GeometryRendererManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::GeometryRendererManager *
    Qt3DRender::Render::NodeManagers::m_geometryRendererManager'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.GeometryRendererManager, NoneType)):
      raise TypeException(
          'm_geometryRendererManager', value, Qt3DRender.Render.GeometryRendererManager, NoneType)
    #  writes the data member GeometryRendererManager *
    #      Qt3DRender::Render::NodeManagers::m_geometryRendererManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers25m_geometryRendererMa'
        'nager',
        self._addressOf(value),
    )

  @m_objectPickerManager.SET
  def _setM_objectPickerManager(
      self,
      value: Qt3DRender.Render.ObjectPickerManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::ObjectPickerManager *
    Qt3DRender::Render::NodeManagers::m_objectPickerManager'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.ObjectPickerManager, NoneType)):
      raise TypeException(
          'm_objectPickerManager', value, Qt3DRender.Render.ObjectPickerManager, NoneType)
    #  writes the data member ObjectPickerManager *
    #      Qt3DRender::Render::NodeManagers::m_objectPickerManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers21m_objectPickerManage'
        'r',
        self._addressOf(value),
    )

  @m_rayCasterManager.SET
  def _setM_rayCasterManager(
      self,
      value: Qt3DRender.Render.RayCasterManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::RayCasterManager *
    Qt3DRender::Render::NodeManagers::m_rayCasterManager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.RayCasterManager, NoneType)):
      raise TypeException(
          'm_rayCasterManager', value, Qt3DRender.Render.RayCasterManager, NoneType)
    #  writes the data member RayCasterManager *
    #      Qt3DRender::Render::NodeManagers::m_rayCasterManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers18m_rayCasterManager',
        self._addressOf(value),
    )

  @m_lightManager.SET
  def _setM_lightManager(
      self,
      value: Qt3DRender.Render.LightManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::LightManager *
    Qt3DRender::Render::NodeManagers::m_lightManager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.LightManager, NoneType)):
      raise TypeException(
          'm_lightManager', value, Qt3DRender.Render.LightManager, NoneType)
    #  writes the data member LightManager *
    #      Qt3DRender::Render::NodeManagers::m_lightManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers14m_lightManager',
        self._addressOf(value),
    )

  @m_environmentLightManager.SET
  def _setM_environmentLightManager(
      self,
      value: Qt3DRender.Render.EnvironmentLightManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::EnvironmentLightManager *
    Qt3DRender::Render::NodeManagers::m_environmentLightManager'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.EnvironmentLightManager, NoneType)):
      raise TypeException(
          'm_environmentLightManager', value, Qt3DRender.Render.EnvironmentLightManager, NoneType)
    #  writes the data member EnvironmentLightManager *
    #      Qt3DRender::Render::NodeManagers::m_environmentLightManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers25m_environmentLightMa'
        'nager',
        self._addressOf(value),
    )

  @m_computeJobManager.SET
  def _setM_computeJobManager(
      self,
      value: Qt3DRender.Render.ComputeCommandManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::ComputeCommandManager *
    Qt3DRender::Render::NodeManagers::m_computeJobManager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.ComputeCommandManager, NoneType)):
      raise TypeException(
          'm_computeJobManager', value, Qt3DRender.Render.ComputeCommandManager, NoneType)
    #  writes the data member ComputeCommandManager *
    #      Qt3DRender::Render::NodeManagers::m_computeJobManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers19m_computeJobManager',
        self._addressOf(value),
    )

  @m_renderStateManager.SET
  def _setM_renderStateManager(
      self,
      value: Qt3DRender.Render.RenderStateManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::RenderStateManager *
    Qt3DRender::Render::NodeManagers::m_renderStateManager'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.RenderStateManager, NoneType)):
      raise TypeException(
          'm_renderStateManager', value, Qt3DRender.Render.RenderStateManager, NoneType)
    #  writes the data member RenderStateManager *
    #      Qt3DRender::Render::NodeManagers::m_renderStateManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers20m_renderStateManager',
        self._addressOf(value),
    )

  @m_armatureManager.SET
  def _setM_armatureManager(
      self,
      value: Qt3DRender.Render.ArmatureManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::ArmatureManager *
    Qt3DRender::Render::NodeManagers::m_armatureManager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.ArmatureManager, NoneType)):
      raise TypeException(
          'm_armatureManager', value, Qt3DRender.Render.ArmatureManager, NoneType)
    #  writes the data member ArmatureManager *
    #      Qt3DRender::Render::NodeManagers::m_armatureManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers17m_armatureManager',
        self._addressOf(value),
    )

  @m_skeletonManager.SET
  def _setM_skeletonManager(
      self,
      value: Qt3DRender.Render.SkeletonManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::SkeletonManager *
    Qt3DRender::Render::NodeManagers::m_skeletonManager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.SkeletonManager, NoneType)):
      raise TypeException(
          'm_skeletonManager', value, Qt3DRender.Render.SkeletonManager, NoneType)
    #  writes the data member SkeletonManager *
    #      Qt3DRender::Render::NodeManagers::m_skeletonManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers17m_skeletonManager',
        self._addressOf(value),
    )

  @m_jointManager.SET
  def _setM_jointManager(
      self,
      value: Qt3DRender.Render.JointManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::JointManager *
    Qt3DRender::Render::NodeManagers::m_jointManager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.JointManager, NoneType)):
      raise TypeException(
          'm_jointManager', value, Qt3DRender.Render.JointManager, NoneType)
    #  writes the data member JointManager *
    #      Qt3DRender::Render::NodeManagers::m_jointManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers14m_jointManager',
        self._addressOf(value),
    )

  @m_shaderImageManager.SET
  def _setM_shaderImageManager(
      self,
      value: Qt3DRender.Render.ShaderImageManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::ShaderImageManager *
    Qt3DRender::Render::NodeManagers::m_shaderImageManager'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.ShaderImageManager, NoneType)):
      raise TypeException(
          'm_shaderImageManager', value, Qt3DRender.Render.ShaderImageManager, NoneType)
    #  writes the data member ShaderImageManager *
    #      Qt3DRender::Render::NodeManagers::m_shaderImageManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers20m_shaderImageManager',
        self._addressOf(value),
    )

  @m_pickingProxyManager.SET
  def _setM_pickingProxyManager(
      self,
      value: Qt3DRender.Render.PickingProxyManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::PickingProxyManager *
    Qt3DRender::Render::NodeManagers::m_pickingProxyManager'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.PickingProxyManager, NoneType)):
      raise TypeException(
          'm_pickingProxyManager', value, Qt3DRender.Render.PickingProxyManager, NoneType)
    #  writes the data member PickingProxyManager *
    #      Qt3DRender::Render::NodeManagers::m_pickingProxyManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12NodeManagers21m_pickingProxyManage'
        'r',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> NodeManagers:
    """
    Gives a new Qt3DRender::Render::NodeManagers made by Qt's copy
    constructor: a C++ Qt3DRender::Render::NodeManagers of its own, which
    Python owns, holding what this one holds.
    """
    return NodeManagers(self)

  def __deepcopy__(self, memo: dict) -> NodeManagers:
    """As '__copy__': C++ copies a Qt3DRender::Render::NodeManagers whole."""
    return NodeManagers(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::NodeManagers::NodeManagers()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html#NodeManagers
    """
    #  Qt3DRender::Render::NodeManagers::NodeManagers()
    self._noteCreation(NodeManagers, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render12NodeManagersC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: NodeManagers) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::NodeManagers::NodeManagers(const
    Qt3DRender::Render::NodeManagers &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-nodemanagers.html#NodeManagers

    Parameters
    ----------

    other : NodeManagers
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::NodeManagers, which stays Python's own.
    """
    #  Qt3DRender::Render::NodeManagers::NodeManagers(const
    #      Qt3DRender::Render::NodeManagers &other)
    self._noteCreation(NodeManagers, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render12NodeManagersC1ERKS1_',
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
  def data(*__, **_) -> Never:
    """
    Qt's 'Qt3DRender::Render::NodeManagers::data': a template: a pattern and
    no single function.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.NodeManagers.data' has no cute function yet. "
        "Qt's 'Qt3DRender::Render::NodeManagers::data': a template: a "
        "pattern and no single function.")

  @staticmethod
  def lookupHandle(*__, **_) -> Never:
    """
    Qt's 'Qt3DRender::Render::NodeManagers::lookupHandle': a template: a
    pattern and no single function.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.NodeManagers.lookupHandle' has no cute function "
        "yet. Qt's 'Qt3DRender::Render::NodeManagers::lookupHandle': a "
        "template: a pattern and no single function.")

  @staticmethod
  def lookupResource(*__, **_) -> Never:
    """
    Qt's 'Qt3DRender::Render::NodeManagers::lookupResource': a template: a
    pattern and no single function.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.NodeManagers.lookupResource' has no cute "
        "function yet. Qt's "
        "'Qt3DRender::Render::NodeManagers::lookupResource': a template: a "
        "pattern and no single function.")

  @staticmethod
  def manager(*__, **_) -> Never:
    """
    Qt's 'Qt3DRender::Render::NodeManagers::manager': a template: a pattern
    and no single function.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.NodeManagers.manager' has no cute function yet. "
        "Qt's 'Qt3DRender::Render::NodeManagers::manager': a template: a "
        "pattern and no single function.")
