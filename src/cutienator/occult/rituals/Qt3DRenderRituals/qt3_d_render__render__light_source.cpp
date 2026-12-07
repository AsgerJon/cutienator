//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/lightsource_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/lightsource_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Render::LightSource::LightSource()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::LightSource *ritual_ZN10Qt3DRender6Render11LightSourceC1Ev() {
  return new Qt3DRender::Render::LightSource();
}

//  Qt3DRender::Render::LightSource::LightSource(const Entity *entity, const
//      std::vector<Light *> &lights)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::LightSource *ritual_ZN10Qt3DRender6Render11LightSourceC1EPKNS0_6EntityERKSt6vectorIPNS0_5LightESaIS7_EE(
    const Qt3DRender::Render::Entity *entity,
    const std::vector<Qt3DRender::Render::Light *> *lights) {
  return new Qt3DRender::Render::LightSource(entity, *lights);
}

//  Qt3DRender::Render::LightSource::~LightSource()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render11LightSourceD1Ev(
    Qt3DRender::Render::LightSource *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::Render::LightSource::LightSource(const
//      Qt3DRender::Render::LightSource &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::LightSource *ritual_ZN10Qt3DRender6Render11LightSourceC1ERKS1_(
    const Qt3DRender::Render::LightSource *other) {
  return new Qt3DRender::Render::LightSource(*other);
}

//  reads the data member const Entity *
//      Qt3DRender::Render::LightSource::entity
extern "C" Q_DECL_EXPORT
const Qt3DRender::Render::Entity *ritual_get_10Qt3DRender6Render11LightSource6entity(
    Qt3DRender::Render::LightSource *self) {
  return self->entity;
}

//  writes the data member const Entity *
//      Qt3DRender::Render::LightSource::entity
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render11LightSource6entity(
    Qt3DRender::Render::LightSource *self,
    const Qt3DRender::Render::Entity *value) {
  self->entity = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::LightSource, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_LightSource() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::LightSource>());
}
