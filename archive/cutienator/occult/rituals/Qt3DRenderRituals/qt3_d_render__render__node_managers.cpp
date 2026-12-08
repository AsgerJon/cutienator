//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/nodemanagers_p.h, Qt 6.12.0. Edited
//  by hand on 2026-11-25: added by hand, instances of templates of the
//  class: 11. Kept as it is when the generator runs again.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/nodemanagers_p.h>
#include <Qt3DRender/private/managers_p.h>
#include <Qt3DCore/qnodeid.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Render::NodeManagers::NodeManagers()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::NodeManagers *ritual_ZN10Qt3DRender6Render12NodeManagersC1Ev() {
  return new Qt3DRender::Render::NodeManagers();
}

//  Qt3DRender::Render::NodeManagers::~NodeManagers()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12NodeManagersD1Ev(
    Qt3DRender::Render::NodeManagers *self) {
  delete self;
}

//  CameraManager *Qt3DRender::Render::NodeManagers::cameraManager() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::CameraManager *ritual_ZNK10Qt3DRender6Render12NodeManagers13cameraManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->cameraManager();
}

//  EntityManager *Qt3DRender::Render::NodeManagers::renderNodesManager()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::EntityManager *ritual_ZNK10Qt3DRender6Render12NodeManagers18renderNodesManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->renderNodesManager();
}

//  MaterialManager *Qt3DRender::Render::NodeManagers::materialManager()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::MaterialManager *ritual_ZNK10Qt3DRender6Render12NodeManagers15materialManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->materialManager();
}

//  MatrixManager *Qt3DRender::Render::NodeManagers::worldMatrixManager()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::MatrixManager *ritual_ZNK10Qt3DRender6Render12NodeManagers18worldMatrixManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->worldMatrixManager();
}

//  ShaderManager *Qt3DRender::Render::NodeManagers::shaderManager() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ShaderManager *ritual_ZNK10Qt3DRender6Render12NodeManagers13shaderManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->shaderManager();
}

//  ShaderBuilderManager
//      *Qt3DRender::Render::NodeManagers::shaderBuilderManager() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ShaderBuilderManager *ritual_ZNK10Qt3DRender6Render12NodeManagers20shaderBuilderManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->shaderBuilderManager();
}

//  TechniqueManager *Qt3DRender::Render::NodeManagers::techniqueManager()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::TechniqueManager *ritual_ZNK10Qt3DRender6Render12NodeManagers16techniqueManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->techniqueManager();
}

//  EffectManager *Qt3DRender::Render::NodeManagers::effectManager() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::EffectManager *ritual_ZNK10Qt3DRender6Render12NodeManagers13effectManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->effectManager();
}

//  RenderPassManager *Qt3DRender::Render::NodeManagers::renderPassManager()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::RenderPassManager *ritual_ZNK10Qt3DRender6Render12NodeManagers17renderPassManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->renderPassManager();
}

//  TextureManager *Qt3DRender::Render::NodeManagers::textureManager() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::TextureManager *ritual_ZNK10Qt3DRender6Render12NodeManagers14textureManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->textureManager();
}

//  LayerManager *Qt3DRender::Render::NodeManagers::layerManager() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::LayerManager *ritual_ZNK10Qt3DRender6Render12NodeManagers12layerManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->layerManager();
}

//  LevelOfDetailManager
//      *Qt3DRender::Render::NodeManagers::levelOfDetailManager() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::LevelOfDetailManager *ritual_ZNK10Qt3DRender6Render12NodeManagers20levelOfDetailManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->levelOfDetailManager();
}

//  FilterKeyManager *Qt3DRender::Render::NodeManagers::filterKeyManager()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::FilterKeyManager *ritual_ZNK10Qt3DRender6Render12NodeManagers16filterKeyManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->filterKeyManager();
}

//  FrameGraphManager *Qt3DRender::Render::NodeManagers::frameGraphManager()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::FrameGraphManager *ritual_ZNK10Qt3DRender6Render12NodeManagers17frameGraphManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->frameGraphManager();
}

//  TransformManager *Qt3DRender::Render::NodeManagers::transformManager()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::TransformManager *ritual_ZNK10Qt3DRender6Render12NodeManagers16transformManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->transformManager();
}

//  RenderTargetManager
//      *Qt3DRender::Render::NodeManagers::renderTargetManager() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::RenderTargetManager *ritual_ZNK10Qt3DRender6Render12NodeManagers19renderTargetManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->renderTargetManager();
}

//  SceneManager *Qt3DRender::Render::NodeManagers::sceneManager() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::SceneManager *ritual_ZNK10Qt3DRender6Render12NodeManagers12sceneManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->sceneManager();
}

//  AttachmentManager *Qt3DRender::Render::NodeManagers::attachmentManager()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::AttachmentManager *ritual_ZNK10Qt3DRender6Render12NodeManagers17attachmentManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->attachmentManager();
}

//  ParameterManager *Qt3DRender::Render::NodeManagers::parameterManager()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ParameterManager *ritual_ZNK10Qt3DRender6Render12NodeManagers16parameterManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->parameterManager();
}

//  ShaderDataManager *Qt3DRender::Render::NodeManagers::shaderDataManager()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ShaderDataManager *ritual_ZNK10Qt3DRender6Render12NodeManagers17shaderDataManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->shaderDataManager();
}

//  TextureImageManager
//      *Qt3DRender::Render::NodeManagers::textureImageManager() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::TextureImageManager *ritual_ZNK10Qt3DRender6Render12NodeManagers19textureImageManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->textureImageManager();
}

//  BufferManager *Qt3DRender::Render::NodeManagers::bufferManager() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::BufferManager *ritual_ZNK10Qt3DRender6Render12NodeManagers13bufferManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->bufferManager();
}

//  AttributeManager *Qt3DRender::Render::NodeManagers::attributeManager()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::AttributeManager *ritual_ZNK10Qt3DRender6Render12NodeManagers16attributeManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->attributeManager();
}

//  GeometryManager *Qt3DRender::Render::NodeManagers::geometryManager()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::GeometryManager *ritual_ZNK10Qt3DRender6Render12NodeManagers15geometryManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->geometryManager();
}

//  GeometryRendererManager
//      *Qt3DRender::Render::NodeManagers::geometryRendererManager() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::GeometryRendererManager *ritual_ZNK10Qt3DRender6Render12NodeManagers23geometryRendererManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->geometryRendererManager();
}

//  ObjectPickerManager
//      *Qt3DRender::Render::NodeManagers::objectPickerManager() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ObjectPickerManager *ritual_ZNK10Qt3DRender6Render12NodeManagers19objectPickerManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->objectPickerManager();
}

//  RayCasterManager *Qt3DRender::Render::NodeManagers::rayCasterManager()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::RayCasterManager *ritual_ZNK10Qt3DRender6Render12NodeManagers16rayCasterManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->rayCasterManager();
}

//  LightManager *Qt3DRender::Render::NodeManagers::lightManager() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::LightManager *ritual_ZNK10Qt3DRender6Render12NodeManagers12lightManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->lightManager();
}

//  EnvironmentLightManager
//      *Qt3DRender::Render::NodeManagers::environmentLightManager() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::EnvironmentLightManager *ritual_ZNK10Qt3DRender6Render12NodeManagers23environmentLightManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->environmentLightManager();
}

//  ComputeCommandManager
//      *Qt3DRender::Render::NodeManagers::computeJobManager() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ComputeCommandManager *ritual_ZNK10Qt3DRender6Render12NodeManagers17computeJobManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->computeJobManager();
}

//  RenderStateManager
//      *Qt3DRender::Render::NodeManagers::renderStateManager() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::RenderStateManager *ritual_ZNK10Qt3DRender6Render12NodeManagers18renderStateManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->renderStateManager();
}

//  ArmatureManager *Qt3DRender::Render::NodeManagers::armatureManager()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ArmatureManager *ritual_ZNK10Qt3DRender6Render12NodeManagers15armatureManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->armatureManager();
}

//  SkeletonManager *Qt3DRender::Render::NodeManagers::skeletonManager()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::SkeletonManager *ritual_ZNK10Qt3DRender6Render12NodeManagers15skeletonManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->skeletonManager();
}

//  JointManager *Qt3DRender::Render::NodeManagers::jointManager() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::JointManager *ritual_ZNK10Qt3DRender6Render12NodeManagers12jointManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->jointManager();
}

//  ShaderImageManager
//      *Qt3DRender::Render::NodeManagers::shaderImageManager() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ShaderImageManager *ritual_ZNK10Qt3DRender6Render12NodeManagers18shaderImageManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->shaderImageManager();
}

//  PickingProxyManager
//      *Qt3DRender::Render::NodeManagers::pickingProxyManager() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PickingProxyManager *ritual_ZNK10Qt3DRender6Render12NodeManagers19pickingProxyManagerEv(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->pickingProxyManager();
}

//  Qt3DRender::Render::EntityManager
//      *Qt3DRender::Render::NodeManagers::manager<Entity, EntityManager>()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::EntityManager * ritual_ZNK10Qt3DRender6Render12NodeManagers7managerINS0_6EntityENS0_13EntityManagerEEEPT0_v(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->manager<Qt3DRender::Render::Entity, Qt3DRender::Render::EntityManager>();
}

//  Qt3DRender::Render::MaterialManager
//      *Qt3DRender::Render::NodeManagers::manager<Material,
//      MaterialManager>() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::MaterialManager * ritual_ZNK10Qt3DRender6Render12NodeManagers7managerINS0_8MaterialENS0_15MaterialManagerEEEPT0_v(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->manager<Qt3DRender::Render::Material, Qt3DRender::Render::MaterialManager>();
}

//  Qt3DRender::Render::TextureManager
//      *Qt3DRender::Render::NodeManagers::manager<Texture, TextureManager>()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::TextureManager * ritual_ZNK10Qt3DRender6Render12NodeManagers7managerINS0_7TextureENS0_14TextureManagerEEEPT0_v(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->manager<Qt3DRender::Render::Texture, Qt3DRender::Render::TextureManager>();
}

//  Qt3DRender::Render::ShaderManager
//      *Qt3DRender::Render::NodeManagers::manager<Shader, ShaderManager>()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ShaderManager * ritual_ZNK10Qt3DRender6Render12NodeManagers7managerINS0_6ShaderENS0_13ShaderManagerEEEPT0_v(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->manager<Qt3DRender::Render::Shader, Qt3DRender::Render::ShaderManager>();
}

//  Qt3DRender::Render::TransformManager
//      *Qt3DRender::Render::NodeManagers::manager<Transform,
//      TransformManager>() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::TransformManager * ritual_ZNK10Qt3DRender6Render12NodeManagers7managerINS0_9TransformENS0_16TransformManagerEEEPT0_v(
    const Qt3DRender::Render::NodeManagers *self) {
  return self->manager<Qt3DRender::Render::Transform, Qt3DRender::Render::TransformManager>();
}

//  Qt3DRender::Render::Entity
//      *Qt3DRender::Render::NodeManagers::lookupResource<Qt3DRender::Render::Entity,
//      Qt3DRender::Render::EntityManager, Qt3DCore::QNodeId>(const
//      Qt3DCore::QNodeId &id) const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Entity * ritual_ZNK10Qt3DRender6Render12NodeManagers14lookupResourceINS0_6EntityENS0_13EntityManagerEN8Qt3DCore7QNodeIdEEEPT_RKT1_(
    const Qt3DRender::Render::NodeManagers *self,
    const Qt3DCore::QNodeId *id) {
  return self->lookupResource<Qt3DRender::Render::Entity, Qt3DRender::Render::EntityManager, Qt3DCore::QNodeId>(*id);
}

//  Qt3DCore::QHandle<Qt3DRender::Render::Entity>
//      Qt3DRender::Render::NodeManagers::lookupHandle<Qt3DRender::Render::Entity,
//      Qt3DRender::Render::EntityManager,
//      Qt3DCore::QHandle<Qt3DRender::Render::Entity>,
//      Qt3DCore::QNodeId>(const Qt3DCore::QNodeId &id) const
extern "C" Q_DECL_EXPORT
Qt3DCore::QHandle<Qt3DRender::Render::Entity> * ritual_ZNK10Qt3DRender6Render12NodeManagers12lookupHandleINS0_6EntityENS0_13EntityManagerEN8Qt3DCore7QHandleIS3_EENS5_7QNodeIdEEET1_RKT2_(
    const Qt3DRender::Render::NodeManagers *self,
    const Qt3DCore::QNodeId *id) {
  return new Qt3DCore::QHandle<Qt3DRender::Render::Entity>(self->lookupHandle<Qt3DRender::Render::Entity, Qt3DRender::Render::EntityManager, Qt3DCore::QHandle<Qt3DRender::Render::Entity>,
      Qt3DCore::QNodeId>(*id));
}

//  Qt3DRender::Render::Entity
//      *Qt3DRender::Render::NodeManagers::data<Qt3DRender::Render::Entity,
//      Qt3DRender::Render::EntityManager,
//      Qt3DCore::QHandle<Qt3DRender::Render::Entity>>(Qt3DCore::QHandle<Qt3DRender::Render::Entity>
//      handle)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Entity * ritual_ZN10Qt3DRender6Render12NodeManagers4dataINS0_6EntityENS0_13EntityManagerEN8Qt3DCore7QHandleIS3_EEEEPT_T1_(
    Qt3DRender::Render::NodeManagers *self,
    const Qt3DCore::QHandle<Qt3DRender::Render::Entity> *handle) {
  return self->data<Qt3DRender::Render::Entity, Qt3DRender::Render::EntityManager, Qt3DCore::QHandle<Qt3DRender::Render::Entity>>(*handle);
}

//  Qt3DRender::Render::Material
//      *Qt3DRender::Render::NodeManagers::lookupResource<Qt3DRender::Render::Material,
//      Qt3DRender::Render::MaterialManager, Qt3DCore::QNodeId>(const
//      Qt3DCore::QNodeId &id) const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Material * ritual_ZNK10Qt3DRender6Render12NodeManagers14lookupResourceINS0_8MaterialENS0_15MaterialManagerEN8Qt3DCore7QNodeIdEEEPT_RKT1_(
    const Qt3DRender::Render::NodeManagers *self,
    const Qt3DCore::QNodeId *id) {
  return self->lookupResource<Qt3DRender::Render::Material, Qt3DRender::Render::MaterialManager, Qt3DCore::QNodeId>(*id);
}

//  Qt3DCore::QHandle<Qt3DRender::Render::Material>
//      Qt3DRender::Render::NodeManagers::lookupHandle<Qt3DRender::Render::Material,
//      Qt3DRender::Render::MaterialManager,
//      Qt3DCore::QHandle<Qt3DRender::Render::Material>,
//      Qt3DCore::QNodeId>(const Qt3DCore::QNodeId &id) const
extern "C" Q_DECL_EXPORT
Qt3DCore::QHandle<Qt3DRender::Render::Material> * ritual_ZNK10Qt3DRender6Render12NodeManagers12lookupHandleINS0_8MaterialENS0_15MaterialManagerEN8Qt3DCore7QHandleIS3_EENS5_7QNodeIdEEET1_RKT2_(
    const Qt3DRender::Render::NodeManagers *self,
    const Qt3DCore::QNodeId *id) {
  return new Qt3DCore::QHandle<Qt3DRender::Render::Material>(self->lookupHandle<Qt3DRender::Render::Material, Qt3DRender::Render::MaterialManager, Qt3DCore::QHandle<Qt3DRender::Render::Material>,
      Qt3DCore::QNodeId>(*id));
}

//  Qt3DRender::Render::Material
//      *Qt3DRender::Render::NodeManagers::data<Qt3DRender::Render::Material,
//      Qt3DRender::Render::MaterialManager,
//      Qt3DCore::QHandle<Qt3DRender::Render::Material>>(Qt3DCore::QHandle<Qt3DRender::Render::Material>
//      handle)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Material * ritual_ZN10Qt3DRender6Render12NodeManagers4dataINS0_8MaterialENS0_15MaterialManagerEN8Qt3DCore7QHandleIS3_EEEEPT_T1_(
    Qt3DRender::Render::NodeManagers *self,
    const Qt3DCore::QHandle<Qt3DRender::Render::Material> *handle) {
  return self->data<Qt3DRender::Render::Material, Qt3DRender::Render::MaterialManager, Qt3DCore::QHandle<Qt3DRender::Render::Material>>(*handle);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::Render::NodeManagers::NodeManagers(const
//      Qt3DRender::Render::NodeManagers &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::NodeManagers *ritual_ZN10Qt3DRender6Render12NodeManagersC1ERKS1_(
    const Qt3DRender::Render::NodeManagers *other) {
  return new Qt3DRender::Render::NodeManagers(*other);
}

//  reads the data member CameraManager *
//      Qt3DRender::Render::NodeManagers::m_cameraManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::CameraManager *ritual_get_10Qt3DRender6Render12NodeManagers15m_cameraManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_cameraManager;
}

//  writes the data member CameraManager *
//      Qt3DRender::Render::NodeManagers::m_cameraManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers15m_cameraManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::CameraManager *value) {
  self->m_cameraManager = value;
}

//  reads the data member EntityManager *
//      Qt3DRender::Render::NodeManagers::m_renderNodesManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::EntityManager *ritual_get_10Qt3DRender6Render12NodeManagers20m_renderNodesManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_renderNodesManager;
}

//  writes the data member EntityManager *
//      Qt3DRender::Render::NodeManagers::m_renderNodesManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers20m_renderNodesManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::EntityManager *value) {
  self->m_renderNodesManager = value;
}

//  reads the data member MaterialManager *
//      Qt3DRender::Render::NodeManagers::m_materialManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::MaterialManager *ritual_get_10Qt3DRender6Render12NodeManagers17m_materialManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_materialManager;
}

//  writes the data member MaterialManager *
//      Qt3DRender::Render::NodeManagers::m_materialManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers17m_materialManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::MaterialManager *value) {
  self->m_materialManager = value;
}

//  reads the data member MatrixManager *
//      Qt3DRender::Render::NodeManagers::m_worldMatrixManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::MatrixManager *ritual_get_10Qt3DRender6Render12NodeManagers20m_worldMatrixManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_worldMatrixManager;
}

//  writes the data member MatrixManager *
//      Qt3DRender::Render::NodeManagers::m_worldMatrixManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers20m_worldMatrixManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::MatrixManager *value) {
  self->m_worldMatrixManager = value;
}

//  reads the data member ShaderManager *
//      Qt3DRender::Render::NodeManagers::m_shaderManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ShaderManager *ritual_get_10Qt3DRender6Render12NodeManagers15m_shaderManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_shaderManager;
}

//  writes the data member ShaderManager *
//      Qt3DRender::Render::NodeManagers::m_shaderManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers15m_shaderManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::ShaderManager *value) {
  self->m_shaderManager = value;
}

//  reads the data member ShaderBuilderManager *
//      Qt3DRender::Render::NodeManagers::m_shaderBuilderManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ShaderBuilderManager *ritual_get_10Qt3DRender6Render12NodeManagers22m_shaderBuilderManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_shaderBuilderManager;
}

//  writes the data member ShaderBuilderManager *
//      Qt3DRender::Render::NodeManagers::m_shaderBuilderManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers22m_shaderBuilderManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::ShaderBuilderManager *value) {
  self->m_shaderBuilderManager = value;
}

//  reads the data member TechniqueManager *
//      Qt3DRender::Render::NodeManagers::m_techniqueManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::TechniqueManager *ritual_get_10Qt3DRender6Render12NodeManagers18m_techniqueManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_techniqueManager;
}

//  writes the data member TechniqueManager *
//      Qt3DRender::Render::NodeManagers::m_techniqueManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers18m_techniqueManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::TechniqueManager *value) {
  self->m_techniqueManager = value;
}

//  reads the data member EffectManager *
//      Qt3DRender::Render::NodeManagers::m_effectManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::EffectManager *ritual_get_10Qt3DRender6Render12NodeManagers15m_effectManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_effectManager;
}

//  writes the data member EffectManager *
//      Qt3DRender::Render::NodeManagers::m_effectManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers15m_effectManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::EffectManager *value) {
  self->m_effectManager = value;
}

//  reads the data member RenderPassManager *
//      Qt3DRender::Render::NodeManagers::m_renderPassManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::RenderPassManager *ritual_get_10Qt3DRender6Render12NodeManagers19m_renderPassManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_renderPassManager;
}

//  writes the data member RenderPassManager *
//      Qt3DRender::Render::NodeManagers::m_renderPassManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers19m_renderPassManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::RenderPassManager *value) {
  self->m_renderPassManager = value;
}

//  reads the data member TextureManager *
//      Qt3DRender::Render::NodeManagers::m_textureManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::TextureManager *ritual_get_10Qt3DRender6Render12NodeManagers16m_textureManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_textureManager;
}

//  writes the data member TextureManager *
//      Qt3DRender::Render::NodeManagers::m_textureManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers16m_textureManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::TextureManager *value) {
  self->m_textureManager = value;
}

//  reads the data member TextureImageManager *
//      Qt3DRender::Render::NodeManagers::m_textureImageManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::TextureImageManager *ritual_get_10Qt3DRender6Render12NodeManagers21m_textureImageManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_textureImageManager;
}

//  writes the data member TextureImageManager *
//      Qt3DRender::Render::NodeManagers::m_textureImageManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers21m_textureImageManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::TextureImageManager *value) {
  self->m_textureImageManager = value;
}

//  reads the data member LayerManager *
//      Qt3DRender::Render::NodeManagers::m_layerManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::LayerManager *ritual_get_10Qt3DRender6Render12NodeManagers14m_layerManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_layerManager;
}

//  writes the data member LayerManager *
//      Qt3DRender::Render::NodeManagers::m_layerManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers14m_layerManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::LayerManager *value) {
  self->m_layerManager = value;
}

//  reads the data member LevelOfDetailManager *
//      Qt3DRender::Render::NodeManagers::m_levelOfDetailManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::LevelOfDetailManager *ritual_get_10Qt3DRender6Render12NodeManagers22m_levelOfDetailManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_levelOfDetailManager;
}

//  writes the data member LevelOfDetailManager *
//      Qt3DRender::Render::NodeManagers::m_levelOfDetailManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers22m_levelOfDetailManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::LevelOfDetailManager *value) {
  self->m_levelOfDetailManager = value;
}

//  reads the data member FilterKeyManager *
//      Qt3DRender::Render::NodeManagers::m_filterKeyManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::FilterKeyManager *ritual_get_10Qt3DRender6Render12NodeManagers18m_filterKeyManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_filterKeyManager;
}

//  writes the data member FilterKeyManager *
//      Qt3DRender::Render::NodeManagers::m_filterKeyManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers18m_filterKeyManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::FilterKeyManager *value) {
  self->m_filterKeyManager = value;
}

//  reads the data member FrameGraphManager *
//      Qt3DRender::Render::NodeManagers::m_frameGraphManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::FrameGraphManager *ritual_get_10Qt3DRender6Render12NodeManagers19m_frameGraphManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_frameGraphManager;
}

//  writes the data member FrameGraphManager *
//      Qt3DRender::Render::NodeManagers::m_frameGraphManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers19m_frameGraphManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::FrameGraphManager *value) {
  self->m_frameGraphManager = value;
}

//  reads the data member TransformManager *
//      Qt3DRender::Render::NodeManagers::m_transformManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::TransformManager *ritual_get_10Qt3DRender6Render12NodeManagers18m_transformManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_transformManager;
}

//  writes the data member TransformManager *
//      Qt3DRender::Render::NodeManagers::m_transformManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers18m_transformManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::TransformManager *value) {
  self->m_transformManager = value;
}

//  reads the data member RenderTargetManager *
//      Qt3DRender::Render::NodeManagers::m_renderTargetManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::RenderTargetManager *ritual_get_10Qt3DRender6Render12NodeManagers21m_renderTargetManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_renderTargetManager;
}

//  writes the data member RenderTargetManager *
//      Qt3DRender::Render::NodeManagers::m_renderTargetManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers21m_renderTargetManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::RenderTargetManager *value) {
  self->m_renderTargetManager = value;
}

//  reads the data member SceneManager *
//      Qt3DRender::Render::NodeManagers::m_sceneManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::SceneManager *ritual_get_10Qt3DRender6Render12NodeManagers14m_sceneManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_sceneManager;
}

//  writes the data member SceneManager *
//      Qt3DRender::Render::NodeManagers::m_sceneManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers14m_sceneManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::SceneManager *value) {
  self->m_sceneManager = value;
}

//  reads the data member AttachmentManager *
//      Qt3DRender::Render::NodeManagers::m_attachmentManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::AttachmentManager *ritual_get_10Qt3DRender6Render12NodeManagers19m_attachmentManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_attachmentManager;
}

//  writes the data member AttachmentManager *
//      Qt3DRender::Render::NodeManagers::m_attachmentManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers19m_attachmentManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::AttachmentManager *value) {
  self->m_attachmentManager = value;
}

//  reads the data member ParameterManager *
//      Qt3DRender::Render::NodeManagers::m_parameterManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ParameterManager *ritual_get_10Qt3DRender6Render12NodeManagers18m_parameterManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_parameterManager;
}

//  writes the data member ParameterManager *
//      Qt3DRender::Render::NodeManagers::m_parameterManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers18m_parameterManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::ParameterManager *value) {
  self->m_parameterManager = value;
}

//  reads the data member ShaderDataManager *
//      Qt3DRender::Render::NodeManagers::m_shaderDataManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ShaderDataManager *ritual_get_10Qt3DRender6Render12NodeManagers19m_shaderDataManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_shaderDataManager;
}

//  writes the data member ShaderDataManager *
//      Qt3DRender::Render::NodeManagers::m_shaderDataManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers19m_shaderDataManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::ShaderDataManager *value) {
  self->m_shaderDataManager = value;
}

//  reads the data member BufferManager *
//      Qt3DRender::Render::NodeManagers::m_bufferManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::BufferManager *ritual_get_10Qt3DRender6Render12NodeManagers15m_bufferManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_bufferManager;
}

//  writes the data member BufferManager *
//      Qt3DRender::Render::NodeManagers::m_bufferManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers15m_bufferManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::BufferManager *value) {
  self->m_bufferManager = value;
}

//  reads the data member AttributeManager *
//      Qt3DRender::Render::NodeManagers::m_attributeManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::AttributeManager *ritual_get_10Qt3DRender6Render12NodeManagers18m_attributeManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_attributeManager;
}

//  writes the data member AttributeManager *
//      Qt3DRender::Render::NodeManagers::m_attributeManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers18m_attributeManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::AttributeManager *value) {
  self->m_attributeManager = value;
}

//  reads the data member GeometryManager *
//      Qt3DRender::Render::NodeManagers::m_geometryManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::GeometryManager *ritual_get_10Qt3DRender6Render12NodeManagers17m_geometryManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_geometryManager;
}

//  writes the data member GeometryManager *
//      Qt3DRender::Render::NodeManagers::m_geometryManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers17m_geometryManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::GeometryManager *value) {
  self->m_geometryManager = value;
}

//  reads the data member GeometryRendererManager *
//      Qt3DRender::Render::NodeManagers::m_geometryRendererManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::GeometryRendererManager *ritual_get_10Qt3DRender6Render12NodeManagers25m_geometryRendererManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_geometryRendererManager;
}

//  writes the data member GeometryRendererManager *
//      Qt3DRender::Render::NodeManagers::m_geometryRendererManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers25m_geometryRendererManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::GeometryRendererManager *value) {
  self->m_geometryRendererManager = value;
}

//  reads the data member ObjectPickerManager *
//      Qt3DRender::Render::NodeManagers::m_objectPickerManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ObjectPickerManager *ritual_get_10Qt3DRender6Render12NodeManagers21m_objectPickerManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_objectPickerManager;
}

//  writes the data member ObjectPickerManager *
//      Qt3DRender::Render::NodeManagers::m_objectPickerManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers21m_objectPickerManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::ObjectPickerManager *value) {
  self->m_objectPickerManager = value;
}

//  reads the data member RayCasterManager *
//      Qt3DRender::Render::NodeManagers::m_rayCasterManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::RayCasterManager *ritual_get_10Qt3DRender6Render12NodeManagers18m_rayCasterManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_rayCasterManager;
}

//  writes the data member RayCasterManager *
//      Qt3DRender::Render::NodeManagers::m_rayCasterManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers18m_rayCasterManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::RayCasterManager *value) {
  self->m_rayCasterManager = value;
}

//  reads the data member LightManager *
//      Qt3DRender::Render::NodeManagers::m_lightManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::LightManager *ritual_get_10Qt3DRender6Render12NodeManagers14m_lightManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_lightManager;
}

//  writes the data member LightManager *
//      Qt3DRender::Render::NodeManagers::m_lightManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers14m_lightManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::LightManager *value) {
  self->m_lightManager = value;
}

//  reads the data member EnvironmentLightManager *
//      Qt3DRender::Render::NodeManagers::m_environmentLightManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::EnvironmentLightManager *ritual_get_10Qt3DRender6Render12NodeManagers25m_environmentLightManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_environmentLightManager;
}

//  writes the data member EnvironmentLightManager *
//      Qt3DRender::Render::NodeManagers::m_environmentLightManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers25m_environmentLightManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::EnvironmentLightManager *value) {
  self->m_environmentLightManager = value;
}

//  reads the data member ComputeCommandManager *
//      Qt3DRender::Render::NodeManagers::m_computeJobManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ComputeCommandManager *ritual_get_10Qt3DRender6Render12NodeManagers19m_computeJobManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_computeJobManager;
}

//  writes the data member ComputeCommandManager *
//      Qt3DRender::Render::NodeManagers::m_computeJobManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers19m_computeJobManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::ComputeCommandManager *value) {
  self->m_computeJobManager = value;
}

//  reads the data member RenderStateManager *
//      Qt3DRender::Render::NodeManagers::m_renderStateManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::RenderStateManager *ritual_get_10Qt3DRender6Render12NodeManagers20m_renderStateManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_renderStateManager;
}

//  writes the data member RenderStateManager *
//      Qt3DRender::Render::NodeManagers::m_renderStateManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers20m_renderStateManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::RenderStateManager *value) {
  self->m_renderStateManager = value;
}

//  reads the data member ArmatureManager *
//      Qt3DRender::Render::NodeManagers::m_armatureManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ArmatureManager *ritual_get_10Qt3DRender6Render12NodeManagers17m_armatureManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_armatureManager;
}

//  writes the data member ArmatureManager *
//      Qt3DRender::Render::NodeManagers::m_armatureManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers17m_armatureManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::ArmatureManager *value) {
  self->m_armatureManager = value;
}

//  reads the data member SkeletonManager *
//      Qt3DRender::Render::NodeManagers::m_skeletonManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::SkeletonManager *ritual_get_10Qt3DRender6Render12NodeManagers17m_skeletonManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_skeletonManager;
}

//  writes the data member SkeletonManager *
//      Qt3DRender::Render::NodeManagers::m_skeletonManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers17m_skeletonManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::SkeletonManager *value) {
  self->m_skeletonManager = value;
}

//  reads the data member JointManager *
//      Qt3DRender::Render::NodeManagers::m_jointManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::JointManager *ritual_get_10Qt3DRender6Render12NodeManagers14m_jointManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_jointManager;
}

//  writes the data member JointManager *
//      Qt3DRender::Render::NodeManagers::m_jointManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers14m_jointManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::JointManager *value) {
  self->m_jointManager = value;
}

//  reads the data member ShaderImageManager *
//      Qt3DRender::Render::NodeManagers::m_shaderImageManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ShaderImageManager *ritual_get_10Qt3DRender6Render12NodeManagers20m_shaderImageManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_shaderImageManager;
}

//  writes the data member ShaderImageManager *
//      Qt3DRender::Render::NodeManagers::m_shaderImageManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers20m_shaderImageManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::ShaderImageManager *value) {
  self->m_shaderImageManager = value;
}

//  reads the data member PickingProxyManager *
//      Qt3DRender::Render::NodeManagers::m_pickingProxyManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PickingProxyManager *ritual_get_10Qt3DRender6Render12NodeManagers21m_pickingProxyManager(
    Qt3DRender::Render::NodeManagers *self) {
  return self->m_pickingProxyManager;
}

//  writes the data member PickingProxyManager *
//      Qt3DRender::Render::NodeManagers::m_pickingProxyManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12NodeManagers21m_pickingProxyManager(
    Qt3DRender::Render::NodeManagers *self,
    Qt3DRender::Render::PickingProxyManager *value) {
  self->m_pickingProxyManager = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::NodeManagers, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_NodeManagers() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::NodeManagers>());
}
