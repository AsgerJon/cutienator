//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgaosettings_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgaosettings_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGAmbientOcclusionSettings::~QSSGAmbientOcclusionSettings()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QSSGAmbientOcclusionSettingsD1Ev(
    QSSGAmbientOcclusionSettings *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGAmbientOcclusionSettings::QSSGAmbientOcclusionSettings()
extern "C" Q_DECL_EXPORT
QSSGAmbientOcclusionSettings *ritual_ZN28QSSGAmbientOcclusionSettingsC1Ev() {
  return new QSSGAmbientOcclusionSettings();
}

//  QSSGAmbientOcclusionSettings::QSSGAmbientOcclusionSettings(const
//      QSSGAmbientOcclusionSettings &other)
extern "C" Q_DECL_EXPORT
QSSGAmbientOcclusionSettings *ritual_ZN28QSSGAmbientOcclusionSettingsC1ERKS_(
    const QSSGAmbientOcclusionSettings *other) {
  return new QSSGAmbientOcclusionSettings(*other);
}

//  reads the data member float QSSGAmbientOcclusionSettings::aoStrength
extern "C" Q_DECL_EXPORT
float ritual_get_28QSSGAmbientOcclusionSettings10aoStrength(
    QSSGAmbientOcclusionSettings *self) {
  return self->aoStrength;
}

//  writes the data member float QSSGAmbientOcclusionSettings::aoStrength
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGAmbientOcclusionSettings10aoStrength(
    QSSGAmbientOcclusionSettings *self,
    float value) {
  self->aoStrength = value;
}

//  reads the data member float QSSGAmbientOcclusionSettings::aoDistance
extern "C" Q_DECL_EXPORT
float ritual_get_28QSSGAmbientOcclusionSettings10aoDistance(
    QSSGAmbientOcclusionSettings *self) {
  return self->aoDistance;
}

//  writes the data member float QSSGAmbientOcclusionSettings::aoDistance
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGAmbientOcclusionSettings10aoDistance(
    QSSGAmbientOcclusionSettings *self,
    float value) {
  self->aoDistance = value;
}

//  reads the data member float QSSGAmbientOcclusionSettings::aoSoftness
extern "C" Q_DECL_EXPORT
float ritual_get_28QSSGAmbientOcclusionSettings10aoSoftness(
    QSSGAmbientOcclusionSettings *self) {
  return self->aoSoftness;
}

//  writes the data member float QSSGAmbientOcclusionSettings::aoSoftness
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGAmbientOcclusionSettings10aoSoftness(
    QSSGAmbientOcclusionSettings *self,
    float value) {
  self->aoSoftness = value;
}

//  reads the data member float QSSGAmbientOcclusionSettings::aoBias
extern "C" Q_DECL_EXPORT
float ritual_get_28QSSGAmbientOcclusionSettings6aoBias(
    QSSGAmbientOcclusionSettings *self) {
  return self->aoBias;
}

//  writes the data member float QSSGAmbientOcclusionSettings::aoBias
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGAmbientOcclusionSettings6aoBias(
    QSSGAmbientOcclusionSettings *self,
    float value) {
  self->aoBias = value;
}

//  reads the data member qint32 QSSGAmbientOcclusionSettings::aoSamplerate
extern "C" Q_DECL_EXPORT
qint32 ritual_get_28QSSGAmbientOcclusionSettings12aoSamplerate(
    QSSGAmbientOcclusionSettings *self) {
  return self->aoSamplerate;
}

//  writes the data member qint32 QSSGAmbientOcclusionSettings::aoSamplerate
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGAmbientOcclusionSettings12aoSamplerate(
    QSSGAmbientOcclusionSettings *self,
    qint32 value) {
  self->aoSamplerate = value;
}

//  reads the data member bool QSSGAmbientOcclusionSettings::aoDither
extern "C" Q_DECL_EXPORT
bool ritual_get_28QSSGAmbientOcclusionSettings8aoDither(
    QSSGAmbientOcclusionSettings *self) {
  return self->aoDither;
}

//  writes the data member bool QSSGAmbientOcclusionSettings::aoDither
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGAmbientOcclusionSettings8aoDither(
    QSSGAmbientOcclusionSettings *self,
    bool value) {
  self->aoDither = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGAmbientOcclusionSettings, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGAmbientOcclusionSettings() {
  return new QMetaType(QMetaType::fromType<QSSGAmbientOcclusionSettings>());
}
