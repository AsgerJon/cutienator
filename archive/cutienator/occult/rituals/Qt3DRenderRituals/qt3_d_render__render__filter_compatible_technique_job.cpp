//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/filtercompatibletechniquejob_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/filtercompatibletechniquejob_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Render::FilterCompatibleTechniqueJob::FilterCompatibleTechniq
//      ueJob()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::FilterCompatibleTechniqueJob *ritual_ZN10Qt3DRender6Render28FilterCompatibleTechniqueJobC1Ev() {
  return new Qt3DRender::Render::FilterCompatibleTechniqueJob();
}

//  void Qt3DRender::Render::FilterCompatibleTechniqueJob::setManager(Techniq
//      ueManager *managers)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render28FilterCompatibleTechniqueJob10setManagerEPNS0_16TechniqueManagerE(
    Qt3DRender::Render::FilterCompatibleTechniqueJob *self,
    Qt3DRender::Render::TechniqueManager *managers) {
  self->setManager(managers);
}

//  TechniqueManager
//      *Qt3DRender::Render::FilterCompatibleTechniqueJob::manager() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::TechniqueManager *ritual_ZNK10Qt3DRender6Render28FilterCompatibleTechniqueJob7managerEv(
    const Qt3DRender::Render::FilterCompatibleTechniqueJob *self) {
  return self->manager();
}

//  void Qt3DRender::Render::FilterCompatibleTechniqueJob::setRenderer(Abstra
//      ctRenderer *renderer)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render28FilterCompatibleTechniqueJob11setRendererEPNS0_16AbstractRendererE(
    Qt3DRender::Render::FilterCompatibleTechniqueJob *self,
    Qt3DRender::Render::AbstractRenderer *renderer) {
  self->setRenderer(renderer);
}

//  AbstractRenderer
//      *Qt3DRender::Render::FilterCompatibleTechniqueJob::renderer() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::AbstractRenderer *ritual_ZNK10Qt3DRender6Render28FilterCompatibleTechniqueJob8rendererEv(
    const Qt3DRender::Render::FilterCompatibleTechniqueJob *self) {
  return self->renderer();
}

//  void Qt3DRender::Render::FilterCompatibleTechniqueJob::run()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render28FilterCompatibleTechniqueJob3runEv(
    Qt3DRender::Render::FilterCompatibleTechniqueJob *self) {
  self->run();
}

//  void Qt3DRender::Render::FilterCompatibleTechniqueJob::run()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render28FilterCompatibleTechniqueJob3runEv(
    Qt3DRender::Render::FilterCompatibleTechniqueJob *self) {
  self->Qt3DRender::Render::FilterCompatibleTechniqueJob::run();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member TechniqueManager *
//      Qt3DRender::Render::FilterCompatibleTechniqueJob::m_manager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::TechniqueManager *ritual_get_10Qt3DRender6Render28FilterCompatibleTechniqueJob9m_manager(
    Qt3DRender::Render::FilterCompatibleTechniqueJob *self) {
  return self->m_manager;
}

//  writes the data member TechniqueManager *
//      Qt3DRender::Render::FilterCompatibleTechniqueJob::m_manager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render28FilterCompatibleTechniqueJob9m_manager(
    Qt3DRender::Render::FilterCompatibleTechniqueJob *self,
    Qt3DRender::Render::TechniqueManager *value) {
  self->m_manager = value;
}

//  reads the data member AbstractRenderer *
//      Qt3DRender::Render::FilterCompatibleTechniqueJob::m_renderer
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::AbstractRenderer *ritual_get_10Qt3DRender6Render28FilterCompatibleTechniqueJob10m_renderer(
    Qt3DRender::Render::FilterCompatibleTechniqueJob *self) {
  return self->m_renderer;
}

//  writes the data member AbstractRenderer *
//      Qt3DRender::Render::FilterCompatibleTechniqueJob::m_renderer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render28FilterCompatibleTechniqueJob10m_renderer(
    Qt3DRender::Render::FilterCompatibleTechniqueJob *self,
    Qt3DRender::Render::AbstractRenderer *value) {
  self->m_renderer = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::FilterCompatibleTechniqueJob, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_FilterCompatibleTechniqueJob() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::FilterCompatibleTechniqueJob>());
}
