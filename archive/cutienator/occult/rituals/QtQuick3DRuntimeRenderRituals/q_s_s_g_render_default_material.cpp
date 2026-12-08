//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderdefaultmaterial_
//  p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderdefaultmaterial_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderDefaultMaterial::QSSGRenderDefaultMaterial(Type type)
extern "C" Q_DECL_EXPORT
QSSGRenderDefaultMaterial *ritual_ZN25QSSGRenderDefaultMaterialC1EN21QSSGRenderGraphObject4TypeE(
    QSSGRenderGraphObject::Type type) {
  return new QSSGRenderDefaultMaterial(type);
}

//  QSSGRenderDefaultMaterial::~QSSGRenderDefaultMaterial()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSSGRenderDefaultMaterialD1Ev(
    QSSGRenderDefaultMaterial *self) {
  delete self;
}

//  bool QSSGRenderDefaultMaterial::isSpecularEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QSSGRenderDefaultMaterial17isSpecularEnabledEv(
    const QSSGRenderDefaultMaterial *self) {
  return self->isSpecularEnabled();
}

//  bool QSSGRenderDefaultMaterial::isMetalnessEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QSSGRenderDefaultMaterial18isMetalnessEnabledEv(
    const QSSGRenderDefaultMaterial *self) {
  return self->isMetalnessEnabled();
}

//  bool QSSGRenderDefaultMaterial::isFresnelScaleBiasEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QSSGRenderDefaultMaterial25isFresnelScaleBiasEnabledEv(
    const QSSGRenderDefaultMaterial *self) {
  return self->isFresnelScaleBiasEnabled();
}

//  bool QSSGRenderDefaultMaterial::isClearcoatFresnelScaleBiasEnabled()
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QSSGRenderDefaultMaterial34isClearcoatFresnelScaleBiasEnabledEv(
    const QSSGRenderDefaultMaterial *self) {
  return self->isClearcoatFresnelScaleBiasEnabled();
}

//  bool QSSGRenderDefaultMaterial::isFresnelEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QSSGRenderDefaultMaterial16isFresnelEnabledEv(
    const QSSGRenderDefaultMaterial *self) {
  return self->isFresnelEnabled();
}

//  bool QSSGRenderDefaultMaterial::isVertexColorsEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QSSGRenderDefaultMaterial21isVertexColorsEnabledEv(
    const QSSGRenderDefaultMaterial *self) {
  return self->isVertexColorsEnabled();
}

//  bool QSSGRenderDefaultMaterial::isVertexColorsMaskEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QSSGRenderDefaultMaterial25isVertexColorsMaskEnabledEv(
    const QSSGRenderDefaultMaterial *self) {
  return self->isVertexColorsMaskEnabled();
}

//  bool QSSGRenderDefaultMaterial::isInvertOpacityMapValue() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QSSGRenderDefaultMaterial23isInvertOpacityMapValueEv(
    const QSSGRenderDefaultMaterial *self) {
  return self->isInvertOpacityMapValue();
}

//  bool QSSGRenderDefaultMaterial::isBaseColorSingleChannelEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QSSGRenderDefaultMaterial31isBaseColorSingleChannelEnabledEv(
    const QSSGRenderDefaultMaterial *self) {
  return self->isBaseColorSingleChannelEnabled();
}

//  bool QSSGRenderDefaultMaterial::isSpecularAmountSingleChannelEnabled()
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QSSGRenderDefaultMaterial36isSpecularAmountSingleChannelEnabledEv(
    const QSSGRenderDefaultMaterial *self) {
  return self->isSpecularAmountSingleChannelEnabled();
}

//  bool QSSGRenderDefaultMaterial::isEmissiveSingleChannelEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QSSGRenderDefaultMaterial30isEmissiveSingleChannelEnabledEv(
    const QSSGRenderDefaultMaterial *self) {
  return self->isEmissiveSingleChannelEnabled();
}

//  bool QSSGRenderDefaultMaterial::hasLighting() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QSSGRenderDefaultMaterial11hasLightingEv(
    const QSSGRenderDefaultMaterial *self) {
  return self->hasLighting();
}

//  bool QSSGRenderDefaultMaterial::isClearcoatEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QSSGRenderDefaultMaterial18isClearcoatEnabledEv(
    const QSSGRenderDefaultMaterial *self) {
  return self->isClearcoatEnabled();
}

//  bool QSSGRenderDefaultMaterial::isTransmissionEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QSSGRenderDefaultMaterial21isTransmissionEnabledEv(
    const QSSGRenderDefaultMaterial *self) {
  return self->isTransmissionEnabled();
}

//  bool QSSGRenderDefaultMaterial::isDirty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QSSGRenderDefaultMaterial7isDirtyEv(
    const QSSGRenderDefaultMaterial *self) {
  return self->isDirty();
}

//  void QSSGRenderDefaultMaterial::clearDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSSGRenderDefaultMaterial10clearDirtyEv(
    QSSGRenderDefaultMaterial *self) {
  self->clearDirty();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>
#include <QtCore/qstring.h>

//  reads the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::colorMap
extern "C" Q_DECL_EXPORT
QSSGRenderImage *ritual_get_25QSSGRenderDefaultMaterial8colorMap(
    QSSGRenderDefaultMaterial *self) {
  return self->colorMap;
}

//  writes the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::colorMap
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial8colorMap(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderImage *value) {
  self->colorMap = value;
}

//  reads the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::iblProbe
extern "C" Q_DECL_EXPORT
QSSGRenderImage *ritual_get_25QSSGRenderDefaultMaterial8iblProbe(
    QSSGRenderDefaultMaterial *self) {
  return self->iblProbe;
}

//  writes the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::iblProbe
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial8iblProbe(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderImage *value) {
  self->iblProbe = value;
}

//  reads the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::emissiveMap
extern "C" Q_DECL_EXPORT
QSSGRenderImage *ritual_get_25QSSGRenderDefaultMaterial11emissiveMap(
    QSSGRenderDefaultMaterial *self) {
  return self->emissiveMap;
}

//  writes the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::emissiveMap
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial11emissiveMap(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderImage *value) {
  self->emissiveMap = value;
}

//  reads the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::specularReflection
extern "C" Q_DECL_EXPORT
QSSGRenderImage *ritual_get_25QSSGRenderDefaultMaterial18specularReflection(
    QSSGRenderDefaultMaterial *self) {
  return self->specularReflection;
}

//  writes the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::specularReflection
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial18specularReflection(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderImage *value) {
  self->specularReflection = value;
}

//  reads the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::specularMap
extern "C" Q_DECL_EXPORT
QSSGRenderImage *ritual_get_25QSSGRenderDefaultMaterial11specularMap(
    QSSGRenderDefaultMaterial *self) {
  return self->specularMap;
}

//  writes the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::specularMap
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial11specularMap(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderImage *value) {
  self->specularMap = value;
}

//  reads the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::roughnessMap
extern "C" Q_DECL_EXPORT
QSSGRenderImage *ritual_get_25QSSGRenderDefaultMaterial12roughnessMap(
    QSSGRenderDefaultMaterial *self) {
  return self->roughnessMap;
}

//  writes the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::roughnessMap
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial12roughnessMap(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderImage *value) {
  self->roughnessMap = value;
}

//  reads the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::opacityMap
extern "C" Q_DECL_EXPORT
QSSGRenderImage *ritual_get_25QSSGRenderDefaultMaterial10opacityMap(
    QSSGRenderDefaultMaterial *self) {
  return self->opacityMap;
}

//  writes the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::opacityMap
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial10opacityMap(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderImage *value) {
  self->opacityMap = value;
}

//  reads the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::bumpMap
extern "C" Q_DECL_EXPORT
QSSGRenderImage *ritual_get_25QSSGRenderDefaultMaterial7bumpMap(
    QSSGRenderDefaultMaterial *self) {
  return self->bumpMap;
}

//  writes the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::bumpMap
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial7bumpMap(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderImage *value) {
  self->bumpMap = value;
}

//  reads the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::normalMap
extern "C" Q_DECL_EXPORT
QSSGRenderImage *ritual_get_25QSSGRenderDefaultMaterial9normalMap(
    QSSGRenderDefaultMaterial *self) {
  return self->normalMap;
}

//  writes the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::normalMap
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial9normalMap(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderImage *value) {
  self->normalMap = value;
}

//  reads the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::translucencyMap
extern "C" Q_DECL_EXPORT
QSSGRenderImage *ritual_get_25QSSGRenderDefaultMaterial15translucencyMap(
    QSSGRenderDefaultMaterial *self) {
  return self->translucencyMap;
}

//  writes the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::translucencyMap
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial15translucencyMap(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderImage *value) {
  self->translucencyMap = value;
}

//  reads the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::metalnessMap
extern "C" Q_DECL_EXPORT
QSSGRenderImage *ritual_get_25QSSGRenderDefaultMaterial12metalnessMap(
    QSSGRenderDefaultMaterial *self) {
  return self->metalnessMap;
}

//  writes the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::metalnessMap
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial12metalnessMap(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderImage *value) {
  self->metalnessMap = value;
}

//  reads the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::occlusionMap
extern "C" Q_DECL_EXPORT
QSSGRenderImage *ritual_get_25QSSGRenderDefaultMaterial12occlusionMap(
    QSSGRenderDefaultMaterial *self) {
  return self->occlusionMap;
}

//  writes the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::occlusionMap
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial12occlusionMap(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderImage *value) {
  self->occlusionMap = value;
}

//  reads the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::heightMap
extern "C" Q_DECL_EXPORT
QSSGRenderImage *ritual_get_25QSSGRenderDefaultMaterial9heightMap(
    QSSGRenderDefaultMaterial *self) {
  return self->heightMap;
}

//  writes the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::heightMap
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial9heightMap(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderImage *value) {
  self->heightMap = value;
}

//  reads the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::clearcoatMap
extern "C" Q_DECL_EXPORT
QSSGRenderImage *ritual_get_25QSSGRenderDefaultMaterial12clearcoatMap(
    QSSGRenderDefaultMaterial *self) {
  return self->clearcoatMap;
}

//  writes the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::clearcoatMap
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial12clearcoatMap(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderImage *value) {
  self->clearcoatMap = value;
}

//  reads the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::clearcoatRoughnessMap
extern "C" Q_DECL_EXPORT
QSSGRenderImage *ritual_get_25QSSGRenderDefaultMaterial21clearcoatRoughnessMap(
    QSSGRenderDefaultMaterial *self) {
  return self->clearcoatRoughnessMap;
}

//  writes the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::clearcoatRoughnessMap
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial21clearcoatRoughnessMap(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderImage *value) {
  self->clearcoatRoughnessMap = value;
}

//  reads the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::clearcoatNormalMap
extern "C" Q_DECL_EXPORT
QSSGRenderImage *ritual_get_25QSSGRenderDefaultMaterial18clearcoatNormalMap(
    QSSGRenderDefaultMaterial *self) {
  return self->clearcoatNormalMap;
}

//  writes the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::clearcoatNormalMap
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial18clearcoatNormalMap(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderImage *value) {
  self->clearcoatNormalMap = value;
}

//  reads the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::transmissionMap
extern "C" Q_DECL_EXPORT
QSSGRenderImage *ritual_get_25QSSGRenderDefaultMaterial15transmissionMap(
    QSSGRenderDefaultMaterial *self) {
  return self->transmissionMap;
}

//  writes the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::transmissionMap
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial15transmissionMap(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderImage *value) {
  self->transmissionMap = value;
}

//  reads the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::thicknessMap
extern "C" Q_DECL_EXPORT
QSSGRenderImage *ritual_get_25QSSGRenderDefaultMaterial12thicknessMap(
    QSSGRenderDefaultMaterial *self) {
  return self->thicknessMap;
}

//  writes the data member QSSGRenderImage *
//      QSSGRenderDefaultMaterial::thicknessMap
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial12thicknessMap(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderImage *value) {
  self->thicknessMap = value;
}

//  reads the data member QVector3D QSSGRenderDefaultMaterial::specularTint
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_25QSSGRenderDefaultMaterial12specularTint(
    QSSGRenderDefaultMaterial *self) {
  return &self->specularTint;
}

//  writes the data member QVector3D QSSGRenderDefaultMaterial::specularTint
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial12specularTint(
    QSSGRenderDefaultMaterial *self,
    const QVector3D *value) {
  self->specularTint = *value;
}

//  reads the data member float QSSGRenderDefaultMaterial::ior
extern "C" Q_DECL_EXPORT
float ritual_get_25QSSGRenderDefaultMaterial3ior(
    QSSGRenderDefaultMaterial *self) {
  return self->ior;
}

//  writes the data member float QSSGRenderDefaultMaterial::ior
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial3ior(
    QSSGRenderDefaultMaterial *self,
    float value) {
  self->ior = value;
}

//  reads the data member QVector3D QSSGRenderDefaultMaterial::emissiveColor
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_25QSSGRenderDefaultMaterial13emissiveColor(
    QSSGRenderDefaultMaterial *self) {
  return &self->emissiveColor;
}

//  writes the data member QVector3D QSSGRenderDefaultMaterial::emissiveColor
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial13emissiveColor(
    QSSGRenderDefaultMaterial *self,
    const QVector3D *value) {
  self->emissiveColor = *value;
}

//  reads the data member QVector4D QSSGRenderDefaultMaterial::color
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_25QSSGRenderDefaultMaterial5color(
    QSSGRenderDefaultMaterial *self) {
  return &self->color;
}

//  writes the data member QVector4D QSSGRenderDefaultMaterial::color
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial5color(
    QSSGRenderDefaultMaterial *self,
    const QVector4D *value) {
  self->color = *value;
}

//  reads the data member float QSSGRenderDefaultMaterial::diffuseLightWrap
extern "C" Q_DECL_EXPORT
float ritual_get_25QSSGRenderDefaultMaterial16diffuseLightWrap(
    QSSGRenderDefaultMaterial *self) {
  return self->diffuseLightWrap;
}

//  writes the data member float QSSGRenderDefaultMaterial::diffuseLightWrap
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial16diffuseLightWrap(
    QSSGRenderDefaultMaterial *self,
    float value) {
  self->diffuseLightWrap = value;
}

//  reads the data member float
//      QSSGRenderDefaultMaterial::fresnelScaleBiasEnabled
extern "C" Q_DECL_EXPORT
float ritual_get_25QSSGRenderDefaultMaterial23fresnelScaleBiasEnabled(
    QSSGRenderDefaultMaterial *self) {
  return self->fresnelScaleBiasEnabled;
}

//  writes the data member float
//      QSSGRenderDefaultMaterial::fresnelScaleBiasEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial23fresnelScaleBiasEnabled(
    QSSGRenderDefaultMaterial *self,
    float value) {
  self->fresnelScaleBiasEnabled = value;
}

//  reads the data member float QSSGRenderDefaultMaterial::fresnelScale
extern "C" Q_DECL_EXPORT
float ritual_get_25QSSGRenderDefaultMaterial12fresnelScale(
    QSSGRenderDefaultMaterial *self) {
  return self->fresnelScale;
}

//  writes the data member float QSSGRenderDefaultMaterial::fresnelScale
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial12fresnelScale(
    QSSGRenderDefaultMaterial *self,
    float value) {
  self->fresnelScale = value;
}

//  reads the data member float QSSGRenderDefaultMaterial::fresnelBias
extern "C" Q_DECL_EXPORT
float ritual_get_25QSSGRenderDefaultMaterial11fresnelBias(
    QSSGRenderDefaultMaterial *self) {
  return self->fresnelBias;
}

//  writes the data member float QSSGRenderDefaultMaterial::fresnelBias
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial11fresnelBias(
    QSSGRenderDefaultMaterial *self,
    float value) {
  self->fresnelBias = value;
}

//  reads the data member float QSSGRenderDefaultMaterial::fresnelPower
extern "C" Q_DECL_EXPORT
float ritual_get_25QSSGRenderDefaultMaterial12fresnelPower(
    QSSGRenderDefaultMaterial *self) {
  return self->fresnelPower;
}

//  writes the data member float QSSGRenderDefaultMaterial::fresnelPower
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial12fresnelPower(
    QSSGRenderDefaultMaterial *self,
    float value) {
  self->fresnelPower = value;
}

//  reads the data member float
//      QSSGRenderDefaultMaterial::clearcoatFresnelScaleBiasEnabled
extern "C" Q_DECL_EXPORT
float ritual_get_25QSSGRenderDefaultMaterial32clearcoatFresnelScaleBiasEnabled(
    QSSGRenderDefaultMaterial *self) {
  return self->clearcoatFresnelScaleBiasEnabled;
}

//  writes the data member float
//      QSSGRenderDefaultMaterial::clearcoatFresnelScaleBiasEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial32clearcoatFresnelScaleBiasEnabled(
    QSSGRenderDefaultMaterial *self,
    float value) {
  self->clearcoatFresnelScaleBiasEnabled = value;
}

//  reads the data member float
//      QSSGRenderDefaultMaterial::clearcoatFresnelScale
extern "C" Q_DECL_EXPORT
float ritual_get_25QSSGRenderDefaultMaterial21clearcoatFresnelScale(
    QSSGRenderDefaultMaterial *self) {
  return self->clearcoatFresnelScale;
}

//  writes the data member float
//      QSSGRenderDefaultMaterial::clearcoatFresnelScale
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial21clearcoatFresnelScale(
    QSSGRenderDefaultMaterial *self,
    float value) {
  self->clearcoatFresnelScale = value;
}

//  reads the data member float
//      QSSGRenderDefaultMaterial::clearcoatFresnelBias
extern "C" Q_DECL_EXPORT
float ritual_get_25QSSGRenderDefaultMaterial20clearcoatFresnelBias(
    QSSGRenderDefaultMaterial *self) {
  return self->clearcoatFresnelBias;
}

//  writes the data member float
//      QSSGRenderDefaultMaterial::clearcoatFresnelBias
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial20clearcoatFresnelBias(
    QSSGRenderDefaultMaterial *self,
    float value) {
  self->clearcoatFresnelBias = value;
}

//  reads the data member float
//      QSSGRenderDefaultMaterial::clearcoatFresnelPower
extern "C" Q_DECL_EXPORT
float ritual_get_25QSSGRenderDefaultMaterial21clearcoatFresnelPower(
    QSSGRenderDefaultMaterial *self) {
  return self->clearcoatFresnelPower;
}

//  writes the data member float
//      QSSGRenderDefaultMaterial::clearcoatFresnelPower
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial21clearcoatFresnelPower(
    QSSGRenderDefaultMaterial *self,
    float value) {
  self->clearcoatFresnelPower = value;
}

//  reads the data member float QSSGRenderDefaultMaterial::specularAmount
extern "C" Q_DECL_EXPORT
float ritual_get_25QSSGRenderDefaultMaterial14specularAmount(
    QSSGRenderDefaultMaterial *self) {
  return self->specularAmount;
}

//  writes the data member float QSSGRenderDefaultMaterial::specularAmount
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial14specularAmount(
    QSSGRenderDefaultMaterial *self,
    float value) {
  self->specularAmount = value;
}

//  reads the data member float QSSGRenderDefaultMaterial::specularRoughness
extern "C" Q_DECL_EXPORT
float ritual_get_25QSSGRenderDefaultMaterial17specularRoughness(
    QSSGRenderDefaultMaterial *self) {
  return self->specularRoughness;
}

//  writes the data member float QSSGRenderDefaultMaterial::specularRoughness
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial17specularRoughness(
    QSSGRenderDefaultMaterial *self,
    float value) {
  self->specularRoughness = value;
}

//  reads the data member float QSSGRenderDefaultMaterial::metalnessAmount
extern "C" Q_DECL_EXPORT
float ritual_get_25QSSGRenderDefaultMaterial15metalnessAmount(
    QSSGRenderDefaultMaterial *self) {
  return self->metalnessAmount;
}

//  writes the data member float QSSGRenderDefaultMaterial::metalnessAmount
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial15metalnessAmount(
    QSSGRenderDefaultMaterial *self,
    float value) {
  self->metalnessAmount = value;
}

//  reads the data member float QSSGRenderDefaultMaterial::opacity
extern "C" Q_DECL_EXPORT
float ritual_get_25QSSGRenderDefaultMaterial7opacity(
    QSSGRenderDefaultMaterial *self) {
  return self->opacity;
}

//  writes the data member float QSSGRenderDefaultMaterial::opacity
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial7opacity(
    QSSGRenderDefaultMaterial *self,
    float value) {
  self->opacity = value;
}

//  reads the data member bool
//      QSSGRenderDefaultMaterial::invertOpacityMapValue
extern "C" Q_DECL_EXPORT
bool ritual_get_25QSSGRenderDefaultMaterial21invertOpacityMapValue(
    QSSGRenderDefaultMaterial *self) {
  return self->invertOpacityMapValue;
}

//  writes the data member bool
//      QSSGRenderDefaultMaterial::invertOpacityMapValue
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial21invertOpacityMapValue(
    QSSGRenderDefaultMaterial *self,
    bool value) {
  self->invertOpacityMapValue = value;
}

//  reads the data member bool
//      QSSGRenderDefaultMaterial::baseColorSingleChannelEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_25QSSGRenderDefaultMaterial29baseColorSingleChannelEnabled(
    QSSGRenderDefaultMaterial *self) {
  return self->baseColorSingleChannelEnabled;
}

//  writes the data member bool
//      QSSGRenderDefaultMaterial::baseColorSingleChannelEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial29baseColorSingleChannelEnabled(
    QSSGRenderDefaultMaterial *self,
    bool value) {
  self->baseColorSingleChannelEnabled = value;
}

//  reads the data member bool
//      QSSGRenderDefaultMaterial::specularAmountSingleChannelEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_25QSSGRenderDefaultMaterial34specularAmountSingleChannelEnabled(
    QSSGRenderDefaultMaterial *self) {
  return self->specularAmountSingleChannelEnabled;
}

//  writes the data member bool
//      QSSGRenderDefaultMaterial::specularAmountSingleChannelEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial34specularAmountSingleChannelEnabled(
    QSSGRenderDefaultMaterial *self,
    bool value) {
  self->specularAmountSingleChannelEnabled = value;
}

//  reads the data member bool
//      QSSGRenderDefaultMaterial::emissiveSingleChannelEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_25QSSGRenderDefaultMaterial28emissiveSingleChannelEnabled(
    QSSGRenderDefaultMaterial *self) {
  return self->emissiveSingleChannelEnabled;
}

//  writes the data member bool
//      QSSGRenderDefaultMaterial::emissiveSingleChannelEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial28emissiveSingleChannelEnabled(
    QSSGRenderDefaultMaterial *self,
    bool value) {
  self->emissiveSingleChannelEnabled = value;
}

//  reads the data member float QSSGRenderDefaultMaterial::bumpAmount
extern "C" Q_DECL_EXPORT
float ritual_get_25QSSGRenderDefaultMaterial10bumpAmount(
    QSSGRenderDefaultMaterial *self) {
  return self->bumpAmount;
}

//  writes the data member float QSSGRenderDefaultMaterial::bumpAmount
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial10bumpAmount(
    QSSGRenderDefaultMaterial *self,
    float value) {
  self->bumpAmount = value;
}

//  reads the data member float QSSGRenderDefaultMaterial::translucentFalloff
extern "C" Q_DECL_EXPORT
float ritual_get_25QSSGRenderDefaultMaterial18translucentFalloff(
    QSSGRenderDefaultMaterial *self) {
  return self->translucentFalloff;
}

//  writes the data member float
//      QSSGRenderDefaultMaterial::translucentFalloff
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial18translucentFalloff(
    QSSGRenderDefaultMaterial *self,
    float value) {
  self->translucentFalloff = value;
}

//  reads the data member float QSSGRenderDefaultMaterial::occlusionAmount
extern "C" Q_DECL_EXPORT
float ritual_get_25QSSGRenderDefaultMaterial15occlusionAmount(
    QSSGRenderDefaultMaterial *self) {
  return self->occlusionAmount;
}

//  writes the data member float QSSGRenderDefaultMaterial::occlusionAmount
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial15occlusionAmount(
    QSSGRenderDefaultMaterial *self,
    float value) {
  self->occlusionAmount = value;
}

//  reads the data member float QSSGRenderDefaultMaterial::alphaCutoff
extern "C" Q_DECL_EXPORT
float ritual_get_25QSSGRenderDefaultMaterial11alphaCutoff(
    QSSGRenderDefaultMaterial *self) {
  return self->alphaCutoff;
}

//  writes the data member float QSSGRenderDefaultMaterial::alphaCutoff
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial11alphaCutoff(
    QSSGRenderDefaultMaterial *self,
    float value) {
  self->alphaCutoff = value;
}

//  reads the data member float QSSGRenderDefaultMaterial::heightAmount
extern "C" Q_DECL_EXPORT
float ritual_get_25QSSGRenderDefaultMaterial12heightAmount(
    QSSGRenderDefaultMaterial *self) {
  return self->heightAmount;
}

//  writes the data member float QSSGRenderDefaultMaterial::heightAmount
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial12heightAmount(
    QSSGRenderDefaultMaterial *self,
    float value) {
  self->heightAmount = value;
}

//  reads the data member int QSSGRenderDefaultMaterial::minHeightSamples
extern "C" Q_DECL_EXPORT
int ritual_get_25QSSGRenderDefaultMaterial16minHeightSamples(
    QSSGRenderDefaultMaterial *self) {
  return self->minHeightSamples;
}

//  writes the data member int QSSGRenderDefaultMaterial::minHeightSamples
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial16minHeightSamples(
    QSSGRenderDefaultMaterial *self,
    int value) {
  self->minHeightSamples = value;
}

//  reads the data member int QSSGRenderDefaultMaterial::maxHeightSamples
extern "C" Q_DECL_EXPORT
int ritual_get_25QSSGRenderDefaultMaterial16maxHeightSamples(
    QSSGRenderDefaultMaterial *self) {
  return self->maxHeightSamples;
}

//  writes the data member int QSSGRenderDefaultMaterial::maxHeightSamples
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial16maxHeightSamples(
    QSSGRenderDefaultMaterial *self,
    int value) {
  self->maxHeightSamples = value;
}

//  reads the data member float QSSGRenderDefaultMaterial::clearcoatAmount
extern "C" Q_DECL_EXPORT
float ritual_get_25QSSGRenderDefaultMaterial15clearcoatAmount(
    QSSGRenderDefaultMaterial *self) {
  return self->clearcoatAmount;
}

//  writes the data member float QSSGRenderDefaultMaterial::clearcoatAmount
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial15clearcoatAmount(
    QSSGRenderDefaultMaterial *self,
    float value) {
  self->clearcoatAmount = value;
}

//  reads the data member float
//      QSSGRenderDefaultMaterial::clearcoatRoughnessAmount
extern "C" Q_DECL_EXPORT
float ritual_get_25QSSGRenderDefaultMaterial24clearcoatRoughnessAmount(
    QSSGRenderDefaultMaterial *self) {
  return self->clearcoatRoughnessAmount;
}

//  writes the data member float
//      QSSGRenderDefaultMaterial::clearcoatRoughnessAmount
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial24clearcoatRoughnessAmount(
    QSSGRenderDefaultMaterial *self,
    float value) {
  self->clearcoatRoughnessAmount = value;
}

//  reads the data member float
//      QSSGRenderDefaultMaterial::clearcoatNormalStrength
extern "C" Q_DECL_EXPORT
float ritual_get_25QSSGRenderDefaultMaterial23clearcoatNormalStrength(
    QSSGRenderDefaultMaterial *self) {
  return self->clearcoatNormalStrength;
}

//  writes the data member float
//      QSSGRenderDefaultMaterial::clearcoatNormalStrength
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial23clearcoatNormalStrength(
    QSSGRenderDefaultMaterial *self,
    float value) {
  self->clearcoatNormalStrength = value;
}

//  reads the data member float QSSGRenderDefaultMaterial::transmissionFactor
extern "C" Q_DECL_EXPORT
float ritual_get_25QSSGRenderDefaultMaterial18transmissionFactor(
    QSSGRenderDefaultMaterial *self) {
  return self->transmissionFactor;
}

//  writes the data member float
//      QSSGRenderDefaultMaterial::transmissionFactor
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial18transmissionFactor(
    QSSGRenderDefaultMaterial *self,
    float value) {
  self->transmissionFactor = value;
}

//  reads the data member float QSSGRenderDefaultMaterial::thicknessFactor
extern "C" Q_DECL_EXPORT
float ritual_get_25QSSGRenderDefaultMaterial15thicknessFactor(
    QSSGRenderDefaultMaterial *self) {
  return self->thicknessFactor;
}

//  writes the data member float QSSGRenderDefaultMaterial::thicknessFactor
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial15thicknessFactor(
    QSSGRenderDefaultMaterial *self,
    float value) {
  self->thicknessFactor = value;
}

//  reads the data member float
//      QSSGRenderDefaultMaterial::attenuationDistance
extern "C" Q_DECL_EXPORT
float ritual_get_25QSSGRenderDefaultMaterial19attenuationDistance(
    QSSGRenderDefaultMaterial *self) {
  return self->attenuationDistance;
}

//  writes the data member float
//      QSSGRenderDefaultMaterial::attenuationDistance
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial19attenuationDistance(
    QSSGRenderDefaultMaterial *self,
    float value) {
  self->attenuationDistance = value;
}

//  reads the data member QVector3D
//      QSSGRenderDefaultMaterial::attenuationColor
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_25QSSGRenderDefaultMaterial16attenuationColor(
    QSSGRenderDefaultMaterial *self) {
  return &self->attenuationColor;
}

//  writes the data member QVector3D
//      QSSGRenderDefaultMaterial::attenuationColor
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial16attenuationColor(
    QSSGRenderDefaultMaterial *self,
    const QVector3D *value) {
  self->attenuationColor = *value;
}

//  reads the data member MaterialLighting
//      QSSGRenderDefaultMaterial::lighting
extern "C" Q_DECL_EXPORT
QSSGRenderDefaultMaterial::MaterialLighting ritual_get_25QSSGRenderDefaultMaterial8lighting(
    QSSGRenderDefaultMaterial *self) {
  return self->lighting;
}

//  writes the data member MaterialLighting
//      QSSGRenderDefaultMaterial::lighting
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial8lighting(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderDefaultMaterial::MaterialLighting value) {
  self->lighting = value;
}

//  reads the data member QSSGRenderDefaultMaterial::MaterialBlendMode
//      QSSGRenderDefaultMaterial::blendMode
extern "C" Q_DECL_EXPORT
QSSGRenderDefaultMaterial::MaterialBlendMode ritual_get_25QSSGRenderDefaultMaterial9blendMode(
    QSSGRenderDefaultMaterial *self) {
  return self->blendMode;
}

//  writes the data member QSSGRenderDefaultMaterial::MaterialBlendMode
//      QSSGRenderDefaultMaterial::blendMode
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial9blendMode(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderDefaultMaterial::MaterialBlendMode value) {
  self->blendMode = value;
}

//  reads the data member QSSGRenderDefaultMaterial::MaterialSpecularModel
//      QSSGRenderDefaultMaterial::specularModel
extern "C" Q_DECL_EXPORT
QSSGRenderDefaultMaterial::MaterialSpecularModel ritual_get_25QSSGRenderDefaultMaterial13specularModel(
    QSSGRenderDefaultMaterial *self) {
  return self->specularModel;
}

//  writes the data member QSSGRenderDefaultMaterial::MaterialSpecularModel
//      QSSGRenderDefaultMaterial::specularModel
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial13specularModel(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderDefaultMaterial::MaterialSpecularModel value) {
  self->specularModel = value;
}

//  reads the data member QSSGRenderDefaultMaterial::MaterialDiffuseModel
//      QSSGRenderDefaultMaterial::diffuseModel
extern "C" Q_DECL_EXPORT
QSSGRenderDefaultMaterial::MaterialDiffuseModel ritual_get_25QSSGRenderDefaultMaterial12diffuseModel(
    QSSGRenderDefaultMaterial *self) {
  return self->diffuseModel;
}

//  writes the data member QSSGRenderDefaultMaterial::MaterialDiffuseModel
//      QSSGRenderDefaultMaterial::diffuseModel
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial12diffuseModel(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderDefaultMaterial::MaterialDiffuseModel value) {
  self->diffuseModel = value;
}

//  reads the data member QSSGRenderDefaultMaterial::MaterialAlphaMode
//      QSSGRenderDefaultMaterial::alphaMode
extern "C" Q_DECL_EXPORT
QSSGRenderDefaultMaterial::MaterialAlphaMode ritual_get_25QSSGRenderDefaultMaterial9alphaMode(
    QSSGRenderDefaultMaterial *self) {
  return self->alphaMode;
}

//  writes the data member QSSGRenderDefaultMaterial::MaterialAlphaMode
//      QSSGRenderDefaultMaterial::alphaMode
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial9alphaMode(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderDefaultMaterial::MaterialAlphaMode value) {
  self->alphaMode = value;
}

//  reads the data member QSSGCullFaceMode
//      QSSGRenderDefaultMaterial::cullMode
extern "C" Q_DECL_EXPORT
QSSGCullFaceMode ritual_get_25QSSGRenderDefaultMaterial8cullMode(
    QSSGRenderDefaultMaterial *self) {
  return self->cullMode;
}

//  writes the data member QSSGCullFaceMode
//      QSSGRenderDefaultMaterial::cullMode
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial8cullMode(
    QSSGRenderDefaultMaterial *self,
    QSSGCullFaceMode value) {
  self->cullMode = value;
}

//  reads the data member QSSGDepthDrawMode
//      QSSGRenderDefaultMaterial::depthDrawMode
extern "C" Q_DECL_EXPORT
QSSGDepthDrawMode ritual_get_25QSSGRenderDefaultMaterial13depthDrawMode(
    QSSGRenderDefaultMaterial *self) {
  return self->depthDrawMode;
}

//  writes the data member QSSGDepthDrawMode
//      QSSGRenderDefaultMaterial::depthDrawMode
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial13depthDrawMode(
    QSSGRenderDefaultMaterial *self,
    QSSGDepthDrawMode value) {
  self->depthDrawMode = value;
}

//  reads the data member bool QSSGRenderDefaultMaterial::vertexColorsEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_25QSSGRenderDefaultMaterial19vertexColorsEnabled(
    QSSGRenderDefaultMaterial *self) {
  return self->vertexColorsEnabled;
}

//  writes the data member bool
//      QSSGRenderDefaultMaterial::vertexColorsEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial19vertexColorsEnabled(
    QSSGRenderDefaultMaterial *self,
    bool value) {
  self->vertexColorsEnabled = value;
}

//  reads the data member bool
//      QSSGRenderDefaultMaterial::vertexColorsMaskEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_25QSSGRenderDefaultMaterial23vertexColorsMaskEnabled(
    QSSGRenderDefaultMaterial *self) {
  return self->vertexColorsMaskEnabled;
}

//  writes the data member bool
//      QSSGRenderDefaultMaterial::vertexColorsMaskEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial23vertexColorsMaskEnabled(
    QSSGRenderDefaultMaterial *self,
    bool value) {
  self->vertexColorsMaskEnabled = value;
}

//  reads the data member bool QSSGRenderDefaultMaterial::dirty
extern "C" Q_DECL_EXPORT
bool ritual_get_25QSSGRenderDefaultMaterial5dirty(
    QSSGRenderDefaultMaterial *self) {
  return self->dirty;
}

//  writes the data member bool QSSGRenderDefaultMaterial::dirty
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial5dirty(
    QSSGRenderDefaultMaterial *self,
    bool value) {
  self->dirty = value;
}

//  reads the data member TextureChannelMapping
//      QSSGRenderDefaultMaterial::roughnessChannel
extern "C" Q_DECL_EXPORT
QSSGRenderDefaultMaterial::TextureChannelMapping ritual_get_25QSSGRenderDefaultMaterial16roughnessChannel(
    QSSGRenderDefaultMaterial *self) {
  return self->roughnessChannel;
}

//  writes the data member TextureChannelMapping
//      QSSGRenderDefaultMaterial::roughnessChannel
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial16roughnessChannel(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderDefaultMaterial::TextureChannelMapping value) {
  self->roughnessChannel = value;
}

//  reads the data member TextureChannelMapping
//      QSSGRenderDefaultMaterial::opacityChannel
extern "C" Q_DECL_EXPORT
QSSGRenderDefaultMaterial::TextureChannelMapping ritual_get_25QSSGRenderDefaultMaterial14opacityChannel(
    QSSGRenderDefaultMaterial *self) {
  return self->opacityChannel;
}

//  writes the data member TextureChannelMapping
//      QSSGRenderDefaultMaterial::opacityChannel
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial14opacityChannel(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderDefaultMaterial::TextureChannelMapping value) {
  self->opacityChannel = value;
}

//  reads the data member TextureChannelMapping
//      QSSGRenderDefaultMaterial::translucencyChannel
extern "C" Q_DECL_EXPORT
QSSGRenderDefaultMaterial::TextureChannelMapping ritual_get_25QSSGRenderDefaultMaterial19translucencyChannel(
    QSSGRenderDefaultMaterial *self) {
  return self->translucencyChannel;
}

//  writes the data member TextureChannelMapping
//      QSSGRenderDefaultMaterial::translucencyChannel
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial19translucencyChannel(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderDefaultMaterial::TextureChannelMapping value) {
  self->translucencyChannel = value;
}

//  reads the data member TextureChannelMapping
//      QSSGRenderDefaultMaterial::metalnessChannel
extern "C" Q_DECL_EXPORT
QSSGRenderDefaultMaterial::TextureChannelMapping ritual_get_25QSSGRenderDefaultMaterial16metalnessChannel(
    QSSGRenderDefaultMaterial *self) {
  return self->metalnessChannel;
}

//  writes the data member TextureChannelMapping
//      QSSGRenderDefaultMaterial::metalnessChannel
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial16metalnessChannel(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderDefaultMaterial::TextureChannelMapping value) {
  self->metalnessChannel = value;
}

//  reads the data member TextureChannelMapping
//      QSSGRenderDefaultMaterial::occlusionChannel
extern "C" Q_DECL_EXPORT
QSSGRenderDefaultMaterial::TextureChannelMapping ritual_get_25QSSGRenderDefaultMaterial16occlusionChannel(
    QSSGRenderDefaultMaterial *self) {
  return self->occlusionChannel;
}

//  writes the data member TextureChannelMapping
//      QSSGRenderDefaultMaterial::occlusionChannel
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial16occlusionChannel(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderDefaultMaterial::TextureChannelMapping value) {
  self->occlusionChannel = value;
}

//  reads the data member TextureChannelMapping
//      QSSGRenderDefaultMaterial::heightChannel
extern "C" Q_DECL_EXPORT
QSSGRenderDefaultMaterial::TextureChannelMapping ritual_get_25QSSGRenderDefaultMaterial13heightChannel(
    QSSGRenderDefaultMaterial *self) {
  return self->heightChannel;
}

//  writes the data member TextureChannelMapping
//      QSSGRenderDefaultMaterial::heightChannel
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial13heightChannel(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderDefaultMaterial::TextureChannelMapping value) {
  self->heightChannel = value;
}

//  reads the data member TextureChannelMapping
//      QSSGRenderDefaultMaterial::clearcoatChannel
extern "C" Q_DECL_EXPORT
QSSGRenderDefaultMaterial::TextureChannelMapping ritual_get_25QSSGRenderDefaultMaterial16clearcoatChannel(
    QSSGRenderDefaultMaterial *self) {
  return self->clearcoatChannel;
}

//  writes the data member TextureChannelMapping
//      QSSGRenderDefaultMaterial::clearcoatChannel
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial16clearcoatChannel(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderDefaultMaterial::TextureChannelMapping value) {
  self->clearcoatChannel = value;
}

//  reads the data member TextureChannelMapping
//      QSSGRenderDefaultMaterial::clearcoatRoughnessChannel
extern "C" Q_DECL_EXPORT
QSSGRenderDefaultMaterial::TextureChannelMapping ritual_get_25QSSGRenderDefaultMaterial25clearcoatRoughnessChannel(
    QSSGRenderDefaultMaterial *self) {
  return self->clearcoatRoughnessChannel;
}

//  writes the data member TextureChannelMapping
//      QSSGRenderDefaultMaterial::clearcoatRoughnessChannel
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial25clearcoatRoughnessChannel(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderDefaultMaterial::TextureChannelMapping value) {
  self->clearcoatRoughnessChannel = value;
}

//  reads the data member TextureChannelMapping
//      QSSGRenderDefaultMaterial::transmissionChannel
extern "C" Q_DECL_EXPORT
QSSGRenderDefaultMaterial::TextureChannelMapping ritual_get_25QSSGRenderDefaultMaterial19transmissionChannel(
    QSSGRenderDefaultMaterial *self) {
  return self->transmissionChannel;
}

//  writes the data member TextureChannelMapping
//      QSSGRenderDefaultMaterial::transmissionChannel
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial19transmissionChannel(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderDefaultMaterial::TextureChannelMapping value) {
  self->transmissionChannel = value;
}

//  reads the data member TextureChannelMapping
//      QSSGRenderDefaultMaterial::thicknessChannel
extern "C" Q_DECL_EXPORT
QSSGRenderDefaultMaterial::TextureChannelMapping ritual_get_25QSSGRenderDefaultMaterial16thicknessChannel(
    QSSGRenderDefaultMaterial *self) {
  return self->thicknessChannel;
}

//  writes the data member TextureChannelMapping
//      QSSGRenderDefaultMaterial::thicknessChannel
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial16thicknessChannel(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderDefaultMaterial::TextureChannelMapping value) {
  self->thicknessChannel = value;
}

//  reads the data member TextureChannelMapping
//      QSSGRenderDefaultMaterial::baseColorChannel
extern "C" Q_DECL_EXPORT
QSSGRenderDefaultMaterial::TextureChannelMapping ritual_get_25QSSGRenderDefaultMaterial16baseColorChannel(
    QSSGRenderDefaultMaterial *self) {
  return self->baseColorChannel;
}

//  writes the data member TextureChannelMapping
//      QSSGRenderDefaultMaterial::baseColorChannel
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial16baseColorChannel(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderDefaultMaterial::TextureChannelMapping value) {
  self->baseColorChannel = value;
}

//  reads the data member TextureChannelMapping
//      QSSGRenderDefaultMaterial::specularAmountChannel
extern "C" Q_DECL_EXPORT
QSSGRenderDefaultMaterial::TextureChannelMapping ritual_get_25QSSGRenderDefaultMaterial21specularAmountChannel(
    QSSGRenderDefaultMaterial *self) {
  return self->specularAmountChannel;
}

//  writes the data member TextureChannelMapping
//      QSSGRenderDefaultMaterial::specularAmountChannel
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial21specularAmountChannel(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderDefaultMaterial::TextureChannelMapping value) {
  self->specularAmountChannel = value;
}

//  reads the data member TextureChannelMapping
//      QSSGRenderDefaultMaterial::emissiveChannel
extern "C" Q_DECL_EXPORT
QSSGRenderDefaultMaterial::TextureChannelMapping ritual_get_25QSSGRenderDefaultMaterial15emissiveChannel(
    QSSGRenderDefaultMaterial *self) {
  return self->emissiveChannel;
}

//  writes the data member TextureChannelMapping
//      QSSGRenderDefaultMaterial::emissiveChannel
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial15emissiveChannel(
    QSSGRenderDefaultMaterial *self,
    QSSGRenderDefaultMaterial::TextureChannelMapping value) {
  self->emissiveChannel = value;
}

//  reads the data member float QSSGRenderDefaultMaterial::pointSize
extern "C" Q_DECL_EXPORT
float ritual_get_25QSSGRenderDefaultMaterial9pointSize(
    QSSGRenderDefaultMaterial *self) {
  return self->pointSize;
}

//  writes the data member float QSSGRenderDefaultMaterial::pointSize
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial9pointSize(
    QSSGRenderDefaultMaterial *self,
    float value) {
  self->pointSize = value;
}

//  reads the data member float QSSGRenderDefaultMaterial::lineWidth
extern "C" Q_DECL_EXPORT
float ritual_get_25QSSGRenderDefaultMaterial9lineWidth(
    QSSGRenderDefaultMaterial *self) {
  return self->lineWidth;
}

//  writes the data member float QSSGRenderDefaultMaterial::lineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial9lineWidth(
    QSSGRenderDefaultMaterial *self,
    float value) {
  self->lineWidth = value;
}

//  reads the data member VertexColorMaskFlags
//      QSSGRenderDefaultMaterial::vertexColorRedMask
extern "C" Q_DECL_EXPORT
int ritual_get_25QSSGRenderDefaultMaterial18vertexColorRedMask(
    QSSGRenderDefaultMaterial *self) {
  return static_cast<int>(self->vertexColorRedMask.toInt());
}

//  writes the data member VertexColorMaskFlags
//      QSSGRenderDefaultMaterial::vertexColorRedMask
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial18vertexColorRedMask(
    QSSGRenderDefaultMaterial *self,
    int value) {
  self->vertexColorRedMask = QFlags<QSSGRenderDefaultMaterial::VertexColorMask>::fromInt(value);
}

//  reads the data member VertexColorMaskFlags
//      QSSGRenderDefaultMaterial::vertexColorGreenMask
extern "C" Q_DECL_EXPORT
int ritual_get_25QSSGRenderDefaultMaterial20vertexColorGreenMask(
    QSSGRenderDefaultMaterial *self) {
  return static_cast<int>(self->vertexColorGreenMask.toInt());
}

//  writes the data member VertexColorMaskFlags
//      QSSGRenderDefaultMaterial::vertexColorGreenMask
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial20vertexColorGreenMask(
    QSSGRenderDefaultMaterial *self,
    int value) {
  self->vertexColorGreenMask = QFlags<QSSGRenderDefaultMaterial::VertexColorMask>::fromInt(value);
}

//  reads the data member VertexColorMaskFlags
//      QSSGRenderDefaultMaterial::vertexColorBlueMask
extern "C" Q_DECL_EXPORT
int ritual_get_25QSSGRenderDefaultMaterial19vertexColorBlueMask(
    QSSGRenderDefaultMaterial *self) {
  return static_cast<int>(self->vertexColorBlueMask.toInt());
}

//  writes the data member VertexColorMaskFlags
//      QSSGRenderDefaultMaterial::vertexColorBlueMask
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial19vertexColorBlueMask(
    QSSGRenderDefaultMaterial *self,
    int value) {
  self->vertexColorBlueMask = QFlags<QSSGRenderDefaultMaterial::VertexColorMask>::fromInt(value);
}

//  reads the data member VertexColorMaskFlags
//      QSSGRenderDefaultMaterial::vertexColorAlphaMask
extern "C" Q_DECL_EXPORT
int ritual_get_25QSSGRenderDefaultMaterial20vertexColorAlphaMask(
    QSSGRenderDefaultMaterial *self) {
  return static_cast<int>(self->vertexColorAlphaMask.toInt());
}

//  writes the data member VertexColorMaskFlags
//      QSSGRenderDefaultMaterial::vertexColorAlphaMask
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial20vertexColorAlphaMask(
    QSSGRenderDefaultMaterial *self,
    int value) {
  self->vertexColorAlphaMask = QFlags<QSSGRenderDefaultMaterial::VertexColorMask>::fromInt(value);
}

//  reads the data member QSSGShaderMaterialAdapter *
//      QSSGRenderDefaultMaterial::adapter
extern "C" Q_DECL_EXPORT
QSSGShaderMaterialAdapter *ritual_get_25QSSGRenderDefaultMaterial7adapter(
    QSSGRenderDefaultMaterial *self) {
  return self->adapter;
}

//  writes the data member QSSGShaderMaterialAdapter *
//      QSSGRenderDefaultMaterial::adapter
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial7adapter(
    QSSGRenderDefaultMaterial *self,
    QSSGShaderMaterialAdapter *value) {
  self->adapter = value;
}

//  reads the data member QString QSSGRenderDefaultMaterial::debugObjectName
extern "C" Q_DECL_EXPORT
QString *ritual_get_25QSSGRenderDefaultMaterial15debugObjectName(
    QSSGRenderDefaultMaterial *self) {
  return new QString(self->debugObjectName);
}

//  writes the data member QString QSSGRenderDefaultMaterial::debugObjectName
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderDefaultMaterial15debugObjectName(
    QSSGRenderDefaultMaterial *self,
    const QString *value) {
  self->debugObjectName = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderDefaultMaterial, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderDefaultMaterial() {
  return new QMetaType(QMetaType::fromType<QSSGRenderDefaultMaterial>());
}
