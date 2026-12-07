//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGShaderDirectionalLightData::~QSSGShaderDirectionalLightData()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QSSGShaderDirectionalLightDataD1Ev(
    QSSGShaderDirectionalLightData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGShaderDirectionalLightData::QSSGShaderDirectionalLightData()
extern "C" Q_DECL_EXPORT
QSSGShaderDirectionalLightData *ritual_ZN30QSSGShaderDirectionalLightDataC1Ev() {
  return new QSSGShaderDirectionalLightData();
}

//  QSSGShaderDirectionalLightData::QSSGShaderDirectionalLightData(const
//      QSSGShaderDirectionalLightData &other)
extern "C" Q_DECL_EXPORT
QSSGShaderDirectionalLightData *ritual_ZN30QSSGShaderDirectionalLightDataC1ERKS_(
    const QSSGShaderDirectionalLightData *other) {
  return new QSSGShaderDirectionalLightData(*other);
}

//  reads the data member float QSSGShaderDirectionalLightData::shadowBias
extern "C" Q_DECL_EXPORT
float ritual_get_30QSSGShaderDirectionalLightData10shadowBias(
    QSSGShaderDirectionalLightData *self) {
  return self->shadowBias;
}

//  writes the data member float QSSGShaderDirectionalLightData::shadowBias
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderDirectionalLightData10shadowBias(
    QSSGShaderDirectionalLightData *self,
    float value) {
  self->shadowBias = value;
}

//  reads the data member float QSSGShaderDirectionalLightData::shadowFactor
extern "C" Q_DECL_EXPORT
float ritual_get_30QSSGShaderDirectionalLightData12shadowFactor(
    QSSGShaderDirectionalLightData *self) {
  return self->shadowFactor;
}

//  writes the data member float QSSGShaderDirectionalLightData::shadowFactor
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderDirectionalLightData12shadowFactor(
    QSSGShaderDirectionalLightData *self,
    float value) {
  self->shadowFactor = value;
}

//  reads the data member float QSSGShaderDirectionalLightData::enableShadows
extern "C" Q_DECL_EXPORT
float ritual_get_30QSSGShaderDirectionalLightData13enableShadows(
    QSSGShaderDirectionalLightData *self) {
  return self->enableShadows;
}

//  writes the data member float
//      QSSGShaderDirectionalLightData::enableShadows
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderDirectionalLightData13enableShadows(
    QSSGShaderDirectionalLightData *self,
    float value) {
  self->enableShadows = value;
}

//  reads the data member quint32
//      QSSGShaderDirectionalLightData::lightmapState
extern "C" Q_DECL_EXPORT
quint32 ritual_get_30QSSGShaderDirectionalLightData13lightmapState(
    QSSGShaderDirectionalLightData *self) {
  return self->lightmapState;
}

//  writes the data member quint32
//      QSSGShaderDirectionalLightData::lightmapState
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderDirectionalLightData13lightmapState(
    QSSGShaderDirectionalLightData *self,
    quint32 value) {
  self->lightmapState = value;
}

//  reads the data member quint32
//      QSSGShaderDirectionalLightData::shadowPcfSamples
extern "C" Q_DECL_EXPORT
quint32 ritual_get_30QSSGShaderDirectionalLightData16shadowPcfSamples(
    QSSGShaderDirectionalLightData *self) {
  return self->shadowPcfSamples;
}

//  writes the data member quint32
//      QSSGShaderDirectionalLightData::shadowPcfSamples
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderDirectionalLightData16shadowPcfSamples(
    QSSGShaderDirectionalLightData *self,
    quint32 value) {
  self->shadowPcfSamples = value;
}

//  reads the data member quint32
//      QSSGShaderDirectionalLightData::csmNumSplits
extern "C" Q_DECL_EXPORT
quint32 ritual_get_30QSSGShaderDirectionalLightData12csmNumSplits(
    QSSGShaderDirectionalLightData *self) {
  return self->csmNumSplits;
}

//  writes the data member quint32
//      QSSGShaderDirectionalLightData::csmNumSplits
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderDirectionalLightData12csmNumSplits(
    QSSGShaderDirectionalLightData *self,
    quint32 value) {
  self->csmNumSplits = value;
}

//  reads the data member float
//      QSSGShaderDirectionalLightData::shadowPcfFactor
extern "C" Q_DECL_EXPORT
float ritual_get_30QSSGShaderDirectionalLightData15shadowPcfFactor(
    QSSGShaderDirectionalLightData *self) {
  return self->shadowPcfFactor;
}

//  writes the data member float
//      QSSGShaderDirectionalLightData::shadowPcfFactor
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderDirectionalLightData15shadowPcfFactor(
    QSSGShaderDirectionalLightData *self,
    float value) {
  self->shadowPcfFactor = value;
}

//  reads the data member float QSSGShaderDirectionalLightData::shadowMapFar
extern "C" Q_DECL_EXPORT
float ritual_get_30QSSGShaderDirectionalLightData12shadowMapFar(
    QSSGShaderDirectionalLightData *self) {
  return self->shadowMapFar;
}

//  writes the data member float QSSGShaderDirectionalLightData::shadowMapFar
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderDirectionalLightData12shadowMapFar(
    QSSGShaderDirectionalLightData *self,
    float value) {
  self->shadowMapFar = value;
}

//  reads the data member float QSSGShaderDirectionalLightData::csmBlendRatio
extern "C" Q_DECL_EXPORT
float ritual_get_30QSSGShaderDirectionalLightData13csmBlendRatio(
    QSSGShaderDirectionalLightData *self) {
  return self->csmBlendRatio;
}

//  writes the data member float
//      QSSGShaderDirectionalLightData::csmBlendRatio
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderDirectionalLightData13csmBlendRatio(
    QSSGShaderDirectionalLightData *self,
    float value) {
  self->csmBlendRatio = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGShaderDirectionalLightData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGShaderDirectionalLightData() {
  return new QMetaType(QMetaType::fromType<QSSGShaderDirectionalLightData>());
}
