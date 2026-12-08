//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderlight_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderlight_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderLight::QSSGRenderLight(Type type)
extern "C" Q_DECL_EXPORT
QSSGRenderLight *ritual_ZN15QSSGRenderLightC1EN21QSSGRenderGraphObject4TypeE(
    QSSGRenderGraphObject::Type type) {
  return new QSSGRenderLight(type);
}

//  bool QSSGRenderLight::isEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSSGRenderLight9isEnabledEv(const QSSGRenderLight *self) {
  return self->isEnabled();
}

//  bool QSSGRenderLight::isDirty(DirtyFlag dirtyFlag) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSSGRenderLight7isDirtyENS_9DirtyFlagE(
    const QSSGRenderLight *self,
    QSSGRenderLight::DirtyFlag dirtyFlag) {
  return self->isDirty(dirtyFlag);
}

//  void QSSGRenderLight::markDirty(DirtyFlag dirtyFlag)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSSGRenderLight9markDirtyENS_9DirtyFlagE(
    QSSGRenderLight *self,
    QSSGRenderLight::DirtyFlag dirtyFlag) {
  self->markDirty(dirtyFlag);
}

//  void QSSGRenderLight::clearDirty(DirtyFlag dirtyFlag)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSSGRenderLight10clearDirtyENS_9DirtyFlagE(
    QSSGRenderLight *self,
    QSSGRenderLight::DirtyFlag dirtyFlag) {
  self->clearDirty(dirtyFlag);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>

//  reads the data member QSSGRenderNode * QSSGRenderLight::m_scope
extern "C" Q_DECL_EXPORT
QSSGRenderNode *ritual_get_15QSSGRenderLight7m_scope(QSSGRenderLight *self) {
  return self->m_scope;
}

//  writes the data member QSSGRenderNode * QSSGRenderLight::m_scope
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLight7m_scope(
    QSSGRenderLight *self,
    QSSGRenderNode *value) {
  self->m_scope = value;
}

//  reads the data member QVector3D QSSGRenderLight::m_diffuseColor
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_15QSSGRenderLight14m_diffuseColor(
    QSSGRenderLight *self) {
  return &self->m_diffuseColor;
}

//  writes the data member QVector3D QSSGRenderLight::m_diffuseColor
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLight14m_diffuseColor(
    QSSGRenderLight *self,
    const QVector3D *value) {
  self->m_diffuseColor = *value;
}

//  reads the data member QVector3D QSSGRenderLight::m_specularColor
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_15QSSGRenderLight15m_specularColor(
    QSSGRenderLight *self) {
  return &self->m_specularColor;
}

//  writes the data member QVector3D QSSGRenderLight::m_specularColor
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLight15m_specularColor(
    QSSGRenderLight *self,
    const QVector3D *value) {
  self->m_specularColor = *value;
}

//  reads the data member QVector3D QSSGRenderLight::m_ambientColor
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_15QSSGRenderLight14m_ambientColor(
    QSSGRenderLight *self) {
  return &self->m_ambientColor;
}

//  writes the data member QVector3D QSSGRenderLight::m_ambientColor
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLight14m_ambientColor(
    QSSGRenderLight *self,
    const QVector3D *value) {
  self->m_ambientColor = *value;
}

//  reads the data member float QSSGRenderLight::m_brightness
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLight12m_brightness(QSSGRenderLight *self) {
  return self->m_brightness;
}

//  writes the data member float QSSGRenderLight::m_brightness
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLight12m_brightness(
    QSSGRenderLight *self,
    float value) {
  self->m_brightness = value;
}

//  reads the data member float QSSGRenderLight::m_constantFade
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLight14m_constantFade(QSSGRenderLight *self) {
  return self->m_constantFade;
}

//  writes the data member float QSSGRenderLight::m_constantFade
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLight14m_constantFade(
    QSSGRenderLight *self,
    float value) {
  self->m_constantFade = value;
}

//  reads the data member float QSSGRenderLight::m_linearFade
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLight12m_linearFade(QSSGRenderLight *self) {
  return self->m_linearFade;
}

//  writes the data member float QSSGRenderLight::m_linearFade
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLight12m_linearFade(
    QSSGRenderLight *self,
    float value) {
  self->m_linearFade = value;
}

//  reads the data member float QSSGRenderLight::m_quadraticFade
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLight15m_quadraticFade(QSSGRenderLight *self) {
  return self->m_quadraticFade;
}

//  writes the data member float QSSGRenderLight::m_quadraticFade
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLight15m_quadraticFade(
    QSSGRenderLight *self,
    float value) {
  self->m_quadraticFade = value;
}

//  reads the data member float QSSGRenderLight::m_coneAngle
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLight11m_coneAngle(QSSGRenderLight *self) {
  return self->m_coneAngle;
}

//  writes the data member float QSSGRenderLight::m_coneAngle
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLight11m_coneAngle(
    QSSGRenderLight *self,
    float value) {
  self->m_coneAngle = value;
}

//  reads the data member float QSSGRenderLight::m_innerConeAngle
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLight16m_innerConeAngle(QSSGRenderLight *self) {
  return self->m_innerConeAngle;
}

//  writes the data member float QSSGRenderLight::m_innerConeAngle
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLight16m_innerConeAngle(
    QSSGRenderLight *self,
    float value) {
  self->m_innerConeAngle = value;
}

//  reads the data member FlagT QSSGRenderLight::m_lightDirtyFlags
extern "C" Q_DECL_EXPORT
QSSGRenderLight::FlagT ritual_get_15QSSGRenderLight17m_lightDirtyFlags(
    QSSGRenderLight *self) {
  return self->m_lightDirtyFlags;
}

//  writes the data member FlagT QSSGRenderLight::m_lightDirtyFlags
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLight17m_lightDirtyFlags(
    QSSGRenderLight *self,
    QSSGRenderLight::FlagT value) {
  self->m_lightDirtyFlags = value;
}

//  reads the data member bool QSSGRenderLight::m_castShadow
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderLight12m_castShadow(QSSGRenderLight *self) {
  return self->m_castShadow;
}

//  writes the data member bool QSSGRenderLight::m_castShadow
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLight12m_castShadow(
    QSSGRenderLight *self,
    bool value) {
  self->m_castShadow = value;
}

//  reads the data member float QSSGRenderLight::m_shadowBias
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLight12m_shadowBias(QSSGRenderLight *self) {
  return self->m_shadowBias;
}

//  writes the data member float QSSGRenderLight::m_shadowBias
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLight12m_shadowBias(
    QSSGRenderLight *self,
    float value) {
  self->m_shadowBias = value;
}

//  reads the data member float QSSGRenderLight::m_shadowFactor
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLight14m_shadowFactor(QSSGRenderLight *self) {
  return self->m_shadowFactor;
}

//  writes the data member float QSSGRenderLight::m_shadowFactor
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLight14m_shadowFactor(
    QSSGRenderLight *self,
    float value) {
  self->m_shadowFactor = value;
}

//  reads the data member quint32 QSSGRenderLight::m_shadowMapRes
extern "C" Q_DECL_EXPORT
quint32 ritual_get_15QSSGRenderLight14m_shadowMapRes(QSSGRenderLight *self) {
  return self->m_shadowMapRes;
}

//  writes the data member quint32 QSSGRenderLight::m_shadowMapRes
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLight14m_shadowMapRes(
    QSSGRenderLight *self,
    quint32 value) {
  self->m_shadowMapRes = value;
}

//  reads the data member float QSSGRenderLight::m_shadowMapFar
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLight14m_shadowMapFar(QSSGRenderLight *self) {
  return self->m_shadowMapFar;
}

//  writes the data member float QSSGRenderLight::m_shadowMapFar
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLight14m_shadowMapFar(
    QSSGRenderLight *self,
    float value) {
  self->m_shadowMapFar = value;
}

//  reads the data member float QSSGRenderLight::m_shadowFilter
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLight14m_shadowFilter(QSSGRenderLight *self) {
  return self->m_shadowFilter;
}

//  writes the data member float QSSGRenderLight::m_shadowFilter
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLight14m_shadowFilter(
    QSSGRenderLight *self,
    float value) {
  self->m_shadowFilter = value;
}

//  reads the data member SoftShadowQuality
//      QSSGRenderLight::m_softShadowQuality
extern "C" Q_DECL_EXPORT
QSSGRenderLight::SoftShadowQuality ritual_get_15QSSGRenderLight19m_softShadowQuality(
    QSSGRenderLight *self) {
  return self->m_softShadowQuality;
}

//  writes the data member SoftShadowQuality
//      QSSGRenderLight::m_softShadowQuality
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLight19m_softShadowQuality(
    QSSGRenderLight *self,
    QSSGRenderLight::SoftShadowQuality value) {
  self->m_softShadowQuality = value;
}

//  reads the data member float QSSGRenderLight::m_pcfFactor
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLight11m_pcfFactor(QSSGRenderLight *self) {
  return self->m_pcfFactor;
}

//  writes the data member float QSSGRenderLight::m_pcfFactor
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLight11m_pcfFactor(
    QSSGRenderLight *self,
    float value) {
  self->m_pcfFactor = value;
}

//  reads the data member bool QSSGRenderLight::m_use32BitShadowmap
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderLight19m_use32BitShadowmap(
    QSSGRenderLight *self) {
  return self->m_use32BitShadowmap;
}

//  writes the data member bool QSSGRenderLight::m_use32BitShadowmap
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLight19m_use32BitShadowmap(
    QSSGRenderLight *self,
    bool value) {
  self->m_use32BitShadowmap = value;
}

//  reads the data member bool QSSGRenderLight::m_bakingEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderLight15m_bakingEnabled(QSSGRenderLight *self) {
  return self->m_bakingEnabled;
}

//  writes the data member bool QSSGRenderLight::m_bakingEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLight15m_bakingEnabled(
    QSSGRenderLight *self,
    bool value) {
  self->m_bakingEnabled = value;
}

//  reads the data member bool QSSGRenderLight::m_fullyBaked
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderLight12m_fullyBaked(QSSGRenderLight *self) {
  return self->m_fullyBaked;
}

//  writes the data member bool QSSGRenderLight::m_fullyBaked
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLight12m_fullyBaked(
    QSSGRenderLight *self,
    bool value) {
  self->m_fullyBaked = value;
}

//  reads the data member float QSSGRenderLight::m_csmSplit1
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLight11m_csmSplit1(QSSGRenderLight *self) {
  return self->m_csmSplit1;
}

//  writes the data member float QSSGRenderLight::m_csmSplit1
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLight11m_csmSplit1(
    QSSGRenderLight *self,
    float value) {
  self->m_csmSplit1 = value;
}

//  reads the data member float QSSGRenderLight::m_csmSplit2
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLight11m_csmSplit2(QSSGRenderLight *self) {
  return self->m_csmSplit2;
}

//  writes the data member float QSSGRenderLight::m_csmSplit2
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLight11m_csmSplit2(
    QSSGRenderLight *self,
    float value) {
  self->m_csmSplit2 = value;
}

//  reads the data member float QSSGRenderLight::m_csmSplit3
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLight11m_csmSplit3(QSSGRenderLight *self) {
  return self->m_csmSplit3;
}

//  writes the data member float QSSGRenderLight::m_csmSplit3
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLight11m_csmSplit3(
    QSSGRenderLight *self,
    float value) {
  self->m_csmSplit3 = value;
}

//  reads the data member int QSSGRenderLight::m_csmNumSplits
extern "C" Q_DECL_EXPORT
int ritual_get_15QSSGRenderLight14m_csmNumSplits(QSSGRenderLight *self) {
  return self->m_csmNumSplits;
}

//  writes the data member int QSSGRenderLight::m_csmNumSplits
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLight14m_csmNumSplits(
    QSSGRenderLight *self,
    int value) {
  self->m_csmNumSplits = value;
}

//  reads the data member float QSSGRenderLight::m_csmBlendRatio
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLight15m_csmBlendRatio(QSSGRenderLight *self) {
  return self->m_csmBlendRatio;
}

//  writes the data member float QSSGRenderLight::m_csmBlendRatio
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLight15m_csmBlendRatio(
    QSSGRenderLight *self,
    float value) {
  self->m_csmBlendRatio = value;
}

//  reads the data member bool QSSGRenderLight::m_lockShadowmapTexels
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderLight21m_lockShadowmapTexels(
    QSSGRenderLight *self) {
  return self->m_lockShadowmapTexels;
}

//  writes the data member bool QSSGRenderLight::m_lockShadowmapTexels
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLight21m_lockShadowmapTexels(
    QSSGRenderLight *self,
    bool value) {
  self->m_lockShadowmapTexels = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderLight, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderLight() {
  return new QMetaType(QMetaType::fromType<QSSGRenderLight>());
}
