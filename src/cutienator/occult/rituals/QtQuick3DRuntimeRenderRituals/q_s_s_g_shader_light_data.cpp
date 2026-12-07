//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGShaderLightData::~QSSGShaderLightData()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGShaderLightDataD1Ev(QSSGShaderLightData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGShaderLightData::QSSGShaderLightData()
extern "C" Q_DECL_EXPORT
QSSGShaderLightData *ritual_ZN19QSSGShaderLightDataC1Ev() {
  return new QSSGShaderLightData();
}

//  QSSGShaderLightData::QSSGShaderLightData(const QSSGShaderLightData
//      &other)
extern "C" Q_DECL_EXPORT
QSSGShaderLightData *ritual_ZN19QSSGShaderLightDataC1ERKS_(
    const QSSGShaderLightData *other) {
  return new QSSGShaderLightData(*other);
}

//  reads the data member float QSSGShaderLightData::coneAngle
extern "C" Q_DECL_EXPORT
float ritual_get_19QSSGShaderLightData9coneAngle(QSSGShaderLightData *self) {
  return self->coneAngle;
}

//  writes the data member float QSSGShaderLightData::coneAngle
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGShaderLightData9coneAngle(
    QSSGShaderLightData *self,
    float value) {
  self->coneAngle = value;
}

//  reads the data member float QSSGShaderLightData::innerConeAngle
extern "C" Q_DECL_EXPORT
float ritual_get_19QSSGShaderLightData14innerConeAngle(
    QSSGShaderLightData *self) {
  return self->innerConeAngle;
}

//  writes the data member float QSSGShaderLightData::innerConeAngle
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGShaderLightData14innerConeAngle(
    QSSGShaderLightData *self,
    float value) {
  self->innerConeAngle = value;
}

//  reads the data member float QSSGShaderLightData::constantAttenuation
extern "C" Q_DECL_EXPORT
float ritual_get_19QSSGShaderLightData19constantAttenuation(
    QSSGShaderLightData *self) {
  return self->constantAttenuation;
}

//  writes the data member float QSSGShaderLightData::constantAttenuation
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGShaderLightData19constantAttenuation(
    QSSGShaderLightData *self,
    float value) {
  self->constantAttenuation = value;
}

//  reads the data member float QSSGShaderLightData::linearAttenuation
extern "C" Q_DECL_EXPORT
float ritual_get_19QSSGShaderLightData17linearAttenuation(
    QSSGShaderLightData *self) {
  return self->linearAttenuation;
}

//  writes the data member float QSSGShaderLightData::linearAttenuation
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGShaderLightData17linearAttenuation(
    QSSGShaderLightData *self,
    float value) {
  self->linearAttenuation = value;
}

//  reads the data member quint32 QSSGShaderLightData::lightmapState
extern "C" Q_DECL_EXPORT
quint32 ritual_get_19QSSGShaderLightData13lightmapState(
    QSSGShaderLightData *self) {
  return self->lightmapState;
}

//  writes the data member quint32 QSSGShaderLightData::lightmapState
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGShaderLightData13lightmapState(
    QSSGShaderLightData *self,
    quint32 value) {
  self->lightmapState = value;
}

//  reads the data member quint32 QSSGShaderLightData::shadowPcfSamples
extern "C" Q_DECL_EXPORT
quint32 ritual_get_19QSSGShaderLightData16shadowPcfSamples(
    QSSGShaderLightData *self) {
  return self->shadowPcfSamples;
}

//  writes the data member quint32 QSSGShaderLightData::shadowPcfSamples
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGShaderLightData16shadowPcfSamples(
    QSSGShaderLightData *self,
    quint32 value) {
  self->shadowPcfSamples = value;
}

//  reads the data member float QSSGShaderLightData::quadraticAttenuation
extern "C" Q_DECL_EXPORT
float ritual_get_19QSSGShaderLightData20quadraticAttenuation(
    QSSGShaderLightData *self) {
  return self->quadraticAttenuation;
}

//  writes the data member float QSSGShaderLightData::quadraticAttenuation
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGShaderLightData20quadraticAttenuation(
    QSSGShaderLightData *self,
    float value) {
  self->quadraticAttenuation = value;
}

//  reads the data member float QSSGShaderLightData::shadowTextureSize
extern "C" Q_DECL_EXPORT
float ritual_get_19QSSGShaderLightData17shadowTextureSize(
    QSSGShaderLightData *self) {
  return self->shadowTextureSize;
}

//  writes the data member float QSSGShaderLightData::shadowTextureSize
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGShaderLightData17shadowTextureSize(
    QSSGShaderLightData *self,
    float value) {
  self->shadowTextureSize = value;
}

//  reads the data member float QSSGShaderLightData::shadowAtlasLayer0
extern "C" Q_DECL_EXPORT
float ritual_get_19QSSGShaderLightData17shadowAtlasLayer0(
    QSSGShaderLightData *self) {
  return self->shadowAtlasLayer0;
}

//  writes the data member float QSSGShaderLightData::shadowAtlasLayer0
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGShaderLightData17shadowAtlasLayer0(
    QSSGShaderLightData *self,
    float value) {
  self->shadowAtlasLayer0 = value;
}

//  reads the data member float QSSGShaderLightData::shadowAtlasLayer1
extern "C" Q_DECL_EXPORT
float ritual_get_19QSSGShaderLightData17shadowAtlasLayer1(
    QSSGShaderLightData *self) {
  return self->shadowAtlasLayer1;
}

//  writes the data member float QSSGShaderLightData::shadowAtlasLayer1
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGShaderLightData17shadowAtlasLayer1(
    QSSGShaderLightData *self,
    float value) {
  self->shadowAtlasLayer1 = value;
}

//  reads the data member float QSSGShaderLightData::shadowPcfFactor
extern "C" Q_DECL_EXPORT
float ritual_get_19QSSGShaderLightData15shadowPcfFactor(
    QSSGShaderLightData *self) {
  return self->shadowPcfFactor;
}

//  writes the data member float QSSGShaderLightData::shadowPcfFactor
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGShaderLightData15shadowPcfFactor(
    QSSGShaderLightData *self,
    float value) {
  self->shadowPcfFactor = value;
}

//  reads the data member float QSSGShaderLightData::enableShadows
extern "C" Q_DECL_EXPORT
float ritual_get_19QSSGShaderLightData13enableShadows(
    QSSGShaderLightData *self) {
  return self->enableShadows;
}

//  writes the data member float QSSGShaderLightData::enableShadows
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGShaderLightData13enableShadows(
    QSSGShaderLightData *self,
    float value) {
  self->enableShadows = value;
}

//  reads the data member float QSSGShaderLightData::shadowBias
extern "C" Q_DECL_EXPORT
float ritual_get_19QSSGShaderLightData10shadowBias(
    QSSGShaderLightData *self) {
  return self->shadowBias;
}

//  writes the data member float QSSGShaderLightData::shadowBias
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGShaderLightData10shadowBias(
    QSSGShaderLightData *self,
    float value) {
  self->shadowBias = value;
}

//  reads the data member float QSSGShaderLightData::shadowFactor
extern "C" Q_DECL_EXPORT
float ritual_get_19QSSGShaderLightData12shadowFactor(
    QSSGShaderLightData *self) {
  return self->shadowFactor;
}

//  writes the data member float QSSGShaderLightData::shadowFactor
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGShaderLightData12shadowFactor(
    QSSGShaderLightData *self,
    float value) {
  self->shadowFactor = value;
}

//  reads the data member float QSSGShaderLightData::shadowClipNear
extern "C" Q_DECL_EXPORT
float ritual_get_19QSSGShaderLightData14shadowClipNear(
    QSSGShaderLightData *self) {
  return self->shadowClipNear;
}

//  writes the data member float QSSGShaderLightData::shadowClipNear
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGShaderLightData14shadowClipNear(
    QSSGShaderLightData *self,
    float value) {
  self->shadowClipNear = value;
}

//  reads the data member float QSSGShaderLightData::shadowMapFar
extern "C" Q_DECL_EXPORT
float ritual_get_19QSSGShaderLightData12shadowMapFar(
    QSSGShaderLightData *self) {
  return self->shadowMapFar;
}

//  writes the data member float QSSGShaderLightData::shadowMapFar
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGShaderLightData12shadowMapFar(
    QSSGShaderLightData *self,
    float value) {
  self->shadowMapFar = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGShaderLightData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGShaderLightData() {
  return new QMetaType(QMetaType::fromType<QSSGShaderLightData>());
}
