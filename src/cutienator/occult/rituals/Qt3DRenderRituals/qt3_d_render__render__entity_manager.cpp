//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/managers_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/managers_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Render::EntityManager::EntityManager()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::EntityManager *ritual_ZN10Qt3DRender6Render13EntityManagerC1Ev() {
  return new Qt3DRender::Render::EntityManager();
}

//  Qt3DRender::Render::EntityManager::~EntityManager()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render13EntityManagerD1Ev(
    Qt3DRender::Render::EntityManager *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::EntityManager, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_EntityManager() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::EntityManager>());
}
