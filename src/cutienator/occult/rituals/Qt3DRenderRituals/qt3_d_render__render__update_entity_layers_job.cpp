//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/updateentitylayersjob_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/updateentitylayersjob_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Render::UpdateEntityLayersJob::UpdateEntityLayersJob()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::UpdateEntityLayersJob *ritual_ZN10Qt3DRender6Render21UpdateEntityLayersJobC1Ev() {
  return new Qt3DRender::Render::UpdateEntityLayersJob();
}

//  void Qt3DRender::Render::UpdateEntityLayersJob::setManager(NodeManagers
//      *manager)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render21UpdateEntityLayersJob10setManagerEPNS0_12NodeManagersE(
    Qt3DRender::Render::UpdateEntityLayersJob *self,
    Qt3DRender::Render::NodeManagers *manager) {
  self->setManager(manager);
}

//  NodeManagers *Qt3DRender::Render::UpdateEntityLayersJob::manager() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::NodeManagers *ritual_ZNK10Qt3DRender6Render21UpdateEntityLayersJob7managerEv(
    const Qt3DRender::Render::UpdateEntityLayersJob *self) {
  return self->manager();
}

//  void Qt3DRender::Render::UpdateEntityLayersJob::run()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render21UpdateEntityLayersJob3runEv(
    Qt3DRender::Render::UpdateEntityLayersJob *self) {
  self->run();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member NodeManagers *
//      Qt3DRender::Render::UpdateEntityLayersJob::m_manager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::NodeManagers *ritual_get_10Qt3DRender6Render21UpdateEntityLayersJob9m_manager(
    Qt3DRender::Render::UpdateEntityLayersJob *self) {
  return self->m_manager;
}

//  writes the data member NodeManagers *
//      Qt3DRender::Render::UpdateEntityLayersJob::m_manager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render21UpdateEntityLayersJob9m_manager(
    Qt3DRender::Render::UpdateEntityLayersJob *self,
    Qt3DRender::Render::NodeManagers *value) {
  self->m_manager = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::UpdateEntityLayersJob, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_UpdateEntityLayersJob() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::UpdateEntityLayersJob>());
}
