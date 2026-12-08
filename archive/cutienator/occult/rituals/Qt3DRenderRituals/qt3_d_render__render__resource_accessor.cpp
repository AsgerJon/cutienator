//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/resourceaccessor_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/resourceaccessor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>

//  Qt3DRender::Render::ResourceAccessor::ResourceAccessor(AbstractRenderer
//      *renderer, NodeManagers *mgr)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ResourceAccessor *ritual_ZN10Qt3DRender6Render16ResourceAccessorC1EPNS0_16AbstractRendererEPNS0_12NodeManagersE(
    Qt3DRender::Render::AbstractRenderer *renderer,
    Qt3DRender::Render::NodeManagers *mgr) {
  return new Qt3DRender::Render::ResourceAccessor(renderer, mgr);
}

//  bool Qt3DRender::Render::ResourceAccessor::accessResource(ResourceType
//      type, Qt3DCore::QNodeId nodeId, void **handle, QMutex **lock)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10Qt3DRender6Render16ResourceAccessor14accessResourceENS0_29RenderBackendResourceAccessor12ResourceTypeEN8Qt3DCore7QNodeIdEPPvPP6QMutex(
    Qt3DRender::Render::ResourceAccessor *self,
    Qt3DRender::Render::RenderBackendResourceAccessor::ResourceType type,
    const Qt3DCore::QNodeId *nodeId,
    void **handle,
    QMutex **lock) {
  return self->accessResource(type, *nodeId, handle, lock);
}

//  Qt3DRender::Render::ResourceAccessor::~ResourceAccessor()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render16ResourceAccessorD1Ev(
    Qt3DRender::Render::ResourceAccessor *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::Render::ResourceAccessor::ResourceAccessor(const
//      Qt3DRender::Render::ResourceAccessor &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ResourceAccessor *ritual_ZN10Qt3DRender6Render16ResourceAccessorC1ERKS1_(
    const Qt3DRender::Render::ResourceAccessor *other) {
  return new Qt3DRender::Render::ResourceAccessor(*other);
}

//  reads the data member AbstractRenderer *
//      Qt3DRender::Render::ResourceAccessor::m_renderer
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::AbstractRenderer *ritual_get_10Qt3DRender6Render16ResourceAccessor10m_renderer(
    Qt3DRender::Render::ResourceAccessor *self) {
  return self->m_renderer;
}

//  writes the data member AbstractRenderer *
//      Qt3DRender::Render::ResourceAccessor::m_renderer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render16ResourceAccessor10m_renderer(
    Qt3DRender::Render::ResourceAccessor *self,
    Qt3DRender::Render::AbstractRenderer *value) {
  self->m_renderer = value;
}

//  reads the data member TextureManager *
//      Qt3DRender::Render::ResourceAccessor::m_textureManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::TextureManager *ritual_get_10Qt3DRender6Render16ResourceAccessor16m_textureManager(
    Qt3DRender::Render::ResourceAccessor *self) {
  return self->m_textureManager;
}

//  writes the data member TextureManager *
//      Qt3DRender::Render::ResourceAccessor::m_textureManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render16ResourceAccessor16m_textureManager(
    Qt3DRender::Render::ResourceAccessor *self,
    Qt3DRender::Render::TextureManager *value) {
  self->m_textureManager = value;
}

//  reads the data member AttachmentManager *
//      Qt3DRender::Render::ResourceAccessor::m_attachmentManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::AttachmentManager *ritual_get_10Qt3DRender6Render16ResourceAccessor19m_attachmentManager(
    Qt3DRender::Render::ResourceAccessor *self) {
  return self->m_attachmentManager;
}

//  writes the data member AttachmentManager *
//      Qt3DRender::Render::ResourceAccessor::m_attachmentManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render16ResourceAccessor19m_attachmentManager(
    Qt3DRender::Render::ResourceAccessor *self,
    Qt3DRender::Render::AttachmentManager *value) {
  self->m_attachmentManager = value;
}

//  reads the data member EntityManager *
//      Qt3DRender::Render::ResourceAccessor::m_entityManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::EntityManager *ritual_get_10Qt3DRender6Render16ResourceAccessor15m_entityManager(
    Qt3DRender::Render::ResourceAccessor *self) {
  return self->m_entityManager;
}

//  writes the data member EntityManager *
//      Qt3DRender::Render::ResourceAccessor::m_entityManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render16ResourceAccessor15m_entityManager(
    Qt3DRender::Render::ResourceAccessor *self,
    Qt3DRender::Render::EntityManager *value) {
  self->m_entityManager = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::ResourceAccessor, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_ResourceAccessor() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::ResourceAccessor>());
}
