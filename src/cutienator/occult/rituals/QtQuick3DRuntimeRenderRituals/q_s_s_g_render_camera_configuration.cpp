//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercamera_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendercamera_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderCameraConfiguration::~QSSGRenderCameraConfiguration()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QSSGRenderCameraConfigurationD1Ev(
    QSSGRenderCameraConfiguration *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRenderCameraConfiguration::QSSGRenderCameraConfiguration()
extern "C" Q_DECL_EXPORT
QSSGRenderCameraConfiguration *ritual_ZN29QSSGRenderCameraConfigurationC1Ev() {
  return new QSSGRenderCameraConfiguration();
}

//  QSSGRenderCameraConfiguration::QSSGRenderCameraConfiguration(const
//      QSSGRenderCameraConfiguration &other)
extern "C" Q_DECL_EXPORT
QSSGRenderCameraConfiguration *ritual_ZN29QSSGRenderCameraConfigurationC1ERKS_(
    const QSSGRenderCameraConfiguration *other) {
  return new QSSGRenderCameraConfiguration(*other);
}

//  reads the data member float QSSGRenderCameraConfiguration::dpr
extern "C" Q_DECL_EXPORT
float ritual_get_29QSSGRenderCameraConfiguration3dpr(
    QSSGRenderCameraConfiguration *self) {
  return self->dpr;
}

//  writes the data member float QSSGRenderCameraConfiguration::dpr
extern "C" Q_DECL_EXPORT
void ritual_set_29QSSGRenderCameraConfiguration3dpr(
    QSSGRenderCameraConfiguration *self,
    float value) {
  self->dpr = value;
}

//  reads the data member float QSSGRenderCameraConfiguration::ssaaMultiplier
extern "C" Q_DECL_EXPORT
float ritual_get_29QSSGRenderCameraConfiguration14ssaaMultiplier(
    QSSGRenderCameraConfiguration *self) {
  return self->ssaaMultiplier;
}

//  writes the data member float
//      QSSGRenderCameraConfiguration::ssaaMultiplier
extern "C" Q_DECL_EXPORT
void ritual_set_29QSSGRenderCameraConfiguration14ssaaMultiplier(
    QSSGRenderCameraConfiguration *self,
    float value) {
  self->ssaaMultiplier = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderCameraConfiguration, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderCameraConfiguration() {
  return new QMetaType(QMetaType::fromType<QSSGRenderCameraConfiguration>());
}
