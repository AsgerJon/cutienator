//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/updateworldboundingvolumejob_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/updateworldboundingvolumejob_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Render::UpdateWorldBoundingVolumeJob::UpdateWorldBoundingVolu
//      meJob()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::UpdateWorldBoundingVolumeJob *ritual_ZN10Qt3DRender6Render28UpdateWorldBoundingVolumeJobC1Ev() {
  return new Qt3DRender::Render::UpdateWorldBoundingVolumeJob();
}

//  void Qt3DRender::Render::UpdateWorldBoundingVolumeJob::setManager(EntityM
//      anager *manager)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render28UpdateWorldBoundingVolumeJob10setManagerEPNS0_13EntityManagerE(
    Qt3DRender::Render::UpdateWorldBoundingVolumeJob *self,
    Qt3DRender::Render::EntityManager *manager) {
  self->setManager(manager);
}

//  void Qt3DRender::Render::UpdateWorldBoundingVolumeJob::run()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render28UpdateWorldBoundingVolumeJob3runEv(
    Qt3DRender::Render::UpdateWorldBoundingVolumeJob *self) {
  self->run();
}

//  void Qt3DRender::Render::UpdateWorldBoundingVolumeJob::run()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render28UpdateWorldBoundingVolumeJob3runEv(
    Qt3DRender::Render::UpdateWorldBoundingVolumeJob *self) {
  self->Qt3DRender::Render::UpdateWorldBoundingVolumeJob::run();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member EntityManager *
//      Qt3DRender::Render::UpdateWorldBoundingVolumeJob::m_manager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::EntityManager *ritual_get_10Qt3DRender6Render28UpdateWorldBoundingVolumeJob9m_manager(
    Qt3DRender::Render::UpdateWorldBoundingVolumeJob *self) {
  return self->m_manager;
}

//  writes the data member EntityManager *
//      Qt3DRender::Render::UpdateWorldBoundingVolumeJob::m_manager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render28UpdateWorldBoundingVolumeJob9m_manager(
    Qt3DRender::Render::UpdateWorldBoundingVolumeJob *self,
    Qt3DRender::Render::EntityManager *value) {
  self->m_manager = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::UpdateWorldBoundingVolumeJob, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_UpdateWorldBoundingVolumeJob() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::UpdateWorldBoundingVolumeJob>());
}
