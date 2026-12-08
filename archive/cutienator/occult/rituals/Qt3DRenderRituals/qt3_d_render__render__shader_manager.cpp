//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/managers_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/managers_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#include <QtCore/QList>
#include <Qt3DCore/Qt3DCore>

//  Qt3DRender::Render::ShaderManager::ShaderManager()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ShaderManager *ritual_ZN10Qt3DRender6Render13ShaderManagerC1Ev() {
  return new Qt3DRender::Render::ShaderManager();
}

//  void
//      Qt3DRender::Render::ShaderManager::addShaderIdToCleanup(Qt3DCore::QNo
//      deId id)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render13ShaderManager20addShaderIdToCleanupEN8Qt3DCore7QNodeIdE(
    Qt3DRender::Render::ShaderManager *self,
    const Qt3DCore::QNodeId *id) {
  self->addShaderIdToCleanup(*id);
}

//  void Qt3DRender::Render::ShaderManager::removeShaderIdFromIdsToCleanup(Qt
//      3DCore::QNodeId id)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render13ShaderManager30removeShaderIdFromIdsToCleanupEN8Qt3DCore7QNodeIdE(
    Qt3DRender::Render::ShaderManager *self,
    const Qt3DCore::QNodeId *id) {
  self->removeShaderIdFromIdsToCleanup(*id);
}

//  bool
//      Qt3DRender::Render::ShaderManager::hasShaderIdToCleanup(Qt3DCore::QNo
//      deId id) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender6Render13ShaderManager20hasShaderIdToCleanupEN8Qt3DCore7QNodeIdE(
    const Qt3DRender::Render::ShaderManager *self,
    const Qt3DCore::QNodeId *id) {
  return self->hasShaderIdToCleanup(*id);
}

//  QList<Qt3DCore::QNodeId>
//      Qt3DRender::Render::ShaderManager::shaderIdsToCleanup() const
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_ZNK10Qt3DRender6Render13ShaderManager18shaderIdsToCleanupEv(
    const Qt3DRender::Render::ShaderManager *self) {
  return new QList<Qt3DCore::QNodeId>(self->shaderIdsToCleanup());
}

//  QList<Qt3DCore::QNodeId>
//      Qt3DRender::Render::ShaderManager::takeShaderIdsToCleanup()
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_ZN10Qt3DRender6Render13ShaderManager22takeShaderIdsToCleanupEv(
    Qt3DRender::Render::ShaderManager *self) {
  return new QList<Qt3DCore::QNodeId>(self->takeShaderIdsToCleanup());
}

//  a QList<Qt3DCore::QNodeId> a ritual of Qt3DRender::Render::ShaderManager
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Render_ShaderManager__QList_Qt3DCore_QNodeId(
    QList<Qt3DCore::QNodeId> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QList<Qt3DCore::QNodeId>
//      Qt3DRender::Render::ShaderManager::m_shaderIdsToCleanup
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_get_10Qt3DRender6Render13ShaderManager20m_shaderIdsToCleanup(
    Qt3DRender::Render::ShaderManager *self) {
  return &self->m_shaderIdsToCleanup;
}

//  writes the data member QList<Qt3DCore::QNodeId>
//      Qt3DRender::Render::ShaderManager::m_shaderIdsToCleanup
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render13ShaderManager20m_shaderIdsToCleanup(
    Qt3DRender::Render::ShaderManager *self,
    const QList<Qt3DCore::QNodeId> *value) {
  self->m_shaderIdsToCleanup = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::ShaderManager, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_ShaderManager() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::ShaderManager>());
}
