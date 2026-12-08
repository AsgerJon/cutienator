//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/lightgatherer_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/lightgatherer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Render::LightGatherer::LightGatherer()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::LightGatherer *ritual_ZN10Qt3DRender6Render13LightGathererC1Ev() {
  return new Qt3DRender::Render::LightGatherer();
}

//  void Qt3DRender::Render::LightGatherer::setManager(EntityManager
//      *manager)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render13LightGatherer10setManagerEPNS0_13EntityManagerE(
    Qt3DRender::Render::LightGatherer *self,
    Qt3DRender::Render::EntityManager *manager) {
  self->setManager(manager);
}

//  std::vector<LightSource> &Qt3DRender::Render::LightGatherer::lights()
extern "C" Q_DECL_EXPORT
std::vector<Qt3DRender::Render::LightSource> *ritual_ZN10Qt3DRender6Render13LightGatherer6lightsEv(
    Qt3DRender::Render::LightGatherer *self) {
  return &(self->lights());
}

//  EnvironmentLight *Qt3DRender::Render::LightGatherer::environmentLight()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::EnvironmentLight *ritual_ZNK10Qt3DRender6Render13LightGatherer16environmentLightEv(
    const Qt3DRender::Render::LightGatherer *self) {
  return self->environmentLight();
}

//  void Qt3DRender::Render::LightGatherer::run()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render13LightGatherer3runEv(
    Qt3DRender::Render::LightGatherer *self) {
  self->run();
}

//  void Qt3DRender::Render::LightGatherer::run()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render13LightGatherer3runEv(
    Qt3DRender::Render::LightGatherer *self) {
  self->Qt3DRender::Render::LightGatherer::run();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member EntityManager *
//      Qt3DRender::Render::LightGatherer::m_manager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::EntityManager *ritual_get_10Qt3DRender6Render13LightGatherer9m_manager(
    Qt3DRender::Render::LightGatherer *self) {
  return self->m_manager;
}

//  writes the data member EntityManager *
//      Qt3DRender::Render::LightGatherer::m_manager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render13LightGatherer9m_manager(
    Qt3DRender::Render::LightGatherer *self,
    Qt3DRender::Render::EntityManager *value) {
  self->m_manager = value;
}

//  reads the data member EnvironmentLight *
//      Qt3DRender::Render::LightGatherer::m_environmentLight
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::EnvironmentLight *ritual_get_10Qt3DRender6Render13LightGatherer18m_environmentLight(
    Qt3DRender::Render::LightGatherer *self) {
  return self->m_environmentLight;
}

//  writes the data member EnvironmentLight *
//      Qt3DRender::Render::LightGatherer::m_environmentLight
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render13LightGatherer18m_environmentLight(
    Qt3DRender::Render::LightGatherer *self,
    Qt3DRender::Render::EnvironmentLight *value) {
  self->m_environmentLight = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::LightGatherer, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_LightGatherer() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::LightGatherer>());
}
