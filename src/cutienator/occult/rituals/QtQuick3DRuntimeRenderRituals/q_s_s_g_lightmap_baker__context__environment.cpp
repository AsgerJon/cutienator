//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssglightmapbaker_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssglightmapbaker_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGLightmapBaker::Context::Environment::~Environment()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSSGLightmapBaker7Context11EnvironmentD1Ev(
    QSSGLightmapBaker::Context::Environment *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DRuntimeRender/ssg/qssglightmapper.h>

//  QSSGLightmapBaker::Context::Environment::Environment()
extern "C" Q_DECL_EXPORT
QSSGLightmapBaker::Context::Environment *ritual_ZN17QSSGLightmapBaker7Context11EnvironmentC1Ev() {
  return new QSSGLightmapBaker::Context::Environment();
}

//  QSSGLightmapBaker::Context::Environment::Environment(const
//      QSSGLightmapBaker::Context::Environment &other)
extern "C" Q_DECL_EXPORT
QSSGLightmapBaker::Context::Environment *ritual_ZN17QSSGLightmapBaker7Context11EnvironmentC1ERKS1_(
    const QSSGLightmapBaker::Context::Environment *other) {
  return new QSSGLightmapBaker::Context::Environment(*other);
}

//  reads the data member QSSGRhiContext *
//      QSSGLightmapBaker::Context::Environment::rhiCtx
extern "C" Q_DECL_EXPORT
QSSGRhiContext *ritual_get_17QSSGLightmapBaker7Context11Environment6rhiCtx(
    QSSGLightmapBaker::Context::Environment *self) {
  return self->rhiCtx;
}

//  writes the data member QSSGRhiContext *
//      QSSGLightmapBaker::Context::Environment::rhiCtx
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGLightmapBaker7Context11Environment6rhiCtx(
    QSSGLightmapBaker::Context::Environment *self,
    QSSGRhiContext *value) {
  self->rhiCtx = value;
}

//  reads the data member QSSGRenderer *
//      QSSGLightmapBaker::Context::Environment::renderer
extern "C" Q_DECL_EXPORT
QSSGRenderer *ritual_get_17QSSGLightmapBaker7Context11Environment8renderer(
    QSSGLightmapBaker::Context::Environment *self) {
  return self->renderer;
}

//  writes the data member QSSGRenderer *
//      QSSGLightmapBaker::Context::Environment::renderer
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGLightmapBaker7Context11Environment8renderer(
    QSSGLightmapBaker::Context::Environment *self,
    QSSGRenderer *value) {
  self->renderer = value;
}

//  reads the data member QSSGLightmapperOptions
//      QSSGLightmapBaker::Context::Environment::lmOptions
extern "C" Q_DECL_EXPORT
QSSGLightmapperOptions *ritual_get_17QSSGLightmapBaker7Context11Environment9lmOptions(
    QSSGLightmapBaker::Context::Environment *self) {
  return &self->lmOptions;
}

//  writes the data member QSSGLightmapperOptions
//      QSSGLightmapBaker::Context::Environment::lmOptions
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGLightmapBaker7Context11Environment9lmOptions(
    QSSGLightmapBaker::Context::Environment *self,
    const QSSGLightmapperOptions *value) {
  self->lmOptions = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGLightmapBaker::Context::Environment, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGLightmapBaker_Context_Environment() {
  return new QMetaType(QMetaType::fromType<QSSGLightmapBaker::Context::Environment>());
}
