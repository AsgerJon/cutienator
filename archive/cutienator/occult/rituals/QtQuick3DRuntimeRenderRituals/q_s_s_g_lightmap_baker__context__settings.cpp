//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssglightmapbaker_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssglightmapbaker_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGLightmapBaker::Context::Settings::~Settings()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSSGLightmapBaker7Context8SettingsD1Ev(
    QSSGLightmapBaker::Context::Settings *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGLightmapBaker::Context::Settings::Settings()
extern "C" Q_DECL_EXPORT
QSSGLightmapBaker::Context::Settings *ritual_ZN17QSSGLightmapBaker7Context8SettingsC1Ev() {
  return new QSSGLightmapBaker::Context::Settings();
}

//  QSSGLightmapBaker::Context::Settings::Settings(const
//      QSSGLightmapBaker::Context::Settings &other)
extern "C" Q_DECL_EXPORT
QSSGLightmapBaker::Context::Settings *ritual_ZN17QSSGLightmapBaker7Context8SettingsC1ERKS1_(
    const QSSGLightmapBaker::Context::Settings *other) {
  return new QSSGLightmapBaker::Context::Settings(*other);
}

//  reads the data member bool
//      QSSGLightmapBaker::Context::Settings::bakeRequested
extern "C" Q_DECL_EXPORT
bool ritual_get_17QSSGLightmapBaker7Context8Settings13bakeRequested(
    QSSGLightmapBaker::Context::Settings *self) {
  return self->bakeRequested;
}

//  writes the data member bool
//      QSSGLightmapBaker::Context::Settings::bakeRequested
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGLightmapBaker7Context8Settings13bakeRequested(
    QSSGLightmapBaker::Context::Settings *self,
    bool value) {
  self->bakeRequested = value;
}

//  reads the data member bool
//      QSSGLightmapBaker::Context::Settings::denoiseRequested
extern "C" Q_DECL_EXPORT
bool ritual_get_17QSSGLightmapBaker7Context8Settings16denoiseRequested(
    QSSGLightmapBaker::Context::Settings *self) {
  return self->denoiseRequested;
}

//  writes the data member bool
//      QSSGLightmapBaker::Context::Settings::denoiseRequested
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGLightmapBaker7Context8Settings16denoiseRequested(
    QSSGLightmapBaker::Context::Settings *self,
    bool value) {
  self->denoiseRequested = value;
}

//  reads the data member bool
//      QSSGLightmapBaker::Context::Settings::quitWhenFinished
extern "C" Q_DECL_EXPORT
bool ritual_get_17QSSGLightmapBaker7Context8Settings16quitWhenFinished(
    QSSGLightmapBaker::Context::Settings *self) {
  return self->quitWhenFinished;
}

//  writes the data member bool
//      QSSGLightmapBaker::Context::Settings::quitWhenFinished
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGLightmapBaker7Context8Settings16quitWhenFinished(
    QSSGLightmapBaker::Context::Settings *self,
    bool value) {
  self->quitWhenFinished = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGLightmapBaker::Context::Settings, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGLightmapBaker_Context_Settings() {
  return new QMetaType(QMetaType::fromType<QSSGLightmapBaker::Context::Settings>());
}
