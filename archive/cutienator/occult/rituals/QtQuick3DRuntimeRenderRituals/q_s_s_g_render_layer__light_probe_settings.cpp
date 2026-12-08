//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderlayer_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderlayer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderLayer::LightProbeSettings::~LightProbeSettings()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSSGRenderLayer18LightProbeSettingsD1Ev(
    QSSGRenderLayer::LightProbeSettings *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>

//  QSSGRenderLayer::LightProbeSettings::LightProbeSettings()
extern "C" Q_DECL_EXPORT
QSSGRenderLayer::LightProbeSettings *ritual_ZN15QSSGRenderLayer18LightProbeSettingsC1Ev() {
  return new QSSGRenderLayer::LightProbeSettings();
}

//  QSSGRenderLayer::LightProbeSettings::LightProbeSettings(const
//      QSSGRenderLayer::LightProbeSettings &other)
extern "C" Q_DECL_EXPORT
QSSGRenderLayer::LightProbeSettings *ritual_ZN15QSSGRenderLayer18LightProbeSettingsC1ERKS0_(
    const QSSGRenderLayer::LightProbeSettings *other) {
  return new QSSGRenderLayer::LightProbeSettings(*other);
}

//  reads the data member float
//      QSSGRenderLayer::LightProbeSettings::probeExposure
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLayer18LightProbeSettings13probeExposure(
    QSSGRenderLayer::LightProbeSettings *self) {
  return self->probeExposure;
}

//  writes the data member float
//      QSSGRenderLayer::LightProbeSettings::probeExposure
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer18LightProbeSettings13probeExposure(
    QSSGRenderLayer::LightProbeSettings *self,
    float value) {
  self->probeExposure = value;
}

//  reads the data member float
//      QSSGRenderLayer::LightProbeSettings::probeHorizon
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLayer18LightProbeSettings12probeHorizon(
    QSSGRenderLayer::LightProbeSettings *self) {
  return self->probeHorizon;
}

//  writes the data member float
//      QSSGRenderLayer::LightProbeSettings::probeHorizon
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer18LightProbeSettings12probeHorizon(
    QSSGRenderLayer::LightProbeSettings *self,
    float value) {
  self->probeHorizon = value;
}

//  reads the data member QVector3D
//      QSSGRenderLayer::LightProbeSettings::probeOrientationAngles
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_15QSSGRenderLayer18LightProbeSettings22probeOrientationAngles(
    QSSGRenderLayer::LightProbeSettings *self) {
  return &self->probeOrientationAngles;
}

//  writes the data member QVector3D
//      QSSGRenderLayer::LightProbeSettings::probeOrientationAngles
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer18LightProbeSettings22probeOrientationAngles(
    QSSGRenderLayer::LightProbeSettings *self,
    const QVector3D *value) {
  self->probeOrientationAngles = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderLayer::LightProbeSettings, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderLayer_LightProbeSettings() {
  return new QMetaType(QMetaType::fromType<QSSGRenderLayer::LightProbeSettings>());
}
