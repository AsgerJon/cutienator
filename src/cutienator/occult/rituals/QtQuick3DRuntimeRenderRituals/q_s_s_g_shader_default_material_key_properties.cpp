//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershaderkeys_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendershaderkeys_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGShaderDefaultMaterialKeyProperties::QSSGShaderDefaultMaterialKeyPrope
//      rties()
extern "C" Q_DECL_EXPORT
QSSGShaderDefaultMaterialKeyProperties *ritual_ZN38QSSGShaderDefaultMaterialKeyPropertiesC1Ev() {
  return new QSSGShaderDefaultMaterialKeyProperties();
}

//  void QSSGShaderDefaultMaterialKeyProperties::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN38QSSGShaderDefaultMaterialKeyProperties4initEv(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  self->init();
}

//  QSSGShaderDefaultMaterialKeyProperties::~QSSGShaderDefaultMaterialKeyProp
//      erties()
extern "C" Q_DECL_EXPORT
void ritual_ZN38QSSGShaderDefaultMaterialKeyPropertiesD1Ev(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGShaderDefaultMaterialKeyProperties::QSSGShaderDefaultMaterialKeyPrope
//      rties(const QSSGShaderDefaultMaterialKeyProperties &other)
extern "C" Q_DECL_EXPORT
QSSGShaderDefaultMaterialKeyProperties *ritual_ZN38QSSGShaderDefaultMaterialKeyPropertiesC1ERKS_(
    const QSSGShaderDefaultMaterialKeyProperties *other) {
  return new QSSGShaderDefaultMaterialKeyProperties(*other);
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_hasLighting
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties13m_hasLighting(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_hasLighting;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_hasLighting
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties13m_hasLighting(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_hasLighting = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_hasPunctualLights
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties19m_hasPunctualLights(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_hasPunctualLights;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_hasPunctualLights
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties19m_hasPunctualLights(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_hasPunctualLights = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_hasShadows
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties12m_hasShadows(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_hasShadows;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_hasShadows
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties12m_hasShadows(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_hasShadows = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_hasIbl
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties8m_hasIbl(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_hasIbl;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_hasIbl
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties8m_hasIbl(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_hasIbl = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_specularEnabled
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties17m_specularEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_specularEnabled;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_specularEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties17m_specularEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_specularEnabled = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_fresnelScaleBiasEnabled
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties25m_fresnelScaleBiasEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_fresnelScaleBiasEnabled;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_fresnelScaleBiasEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties25m_fresnelScaleBiasEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_fresnelScaleBiasEnabled = *value;
}

//  reads the data member QSSGShaderKeyBoolean QSSGShaderDefaultMaterialKeyPr
//      operties::m_clearcoatFresnelScaleBiasEnabled
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties34m_clearcoatFresnelScaleBiasEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_clearcoatFresnelScaleBiasEnabled;
}

//  writes the data member QSSGShaderKeyBoolean QSSGShaderDefaultMaterialKeyP
//      roperties::m_clearcoatFresnelScaleBiasEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties34m_clearcoatFresnelScaleBiasEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_clearcoatFresnelScaleBiasEnabled = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_fresnelEnabled
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties16m_fresnelEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_fresnelEnabled;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_fresnelEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties16m_fresnelEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_fresnelEnabled = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_baseColorSingleChannelEnabl
//      ed
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties31m_baseColorSingleChannelEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_baseColorSingleChannelEnabled;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_baseColorSingleChannelEnabl
//      ed
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties31m_baseColorSingleChannelEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_baseColorSingleChannelEnabled = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_specularSingleChannelEnable
//      d
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties30m_specularSingleChannelEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_specularSingleChannelEnabled;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_specularSingleChannelEnable
//      d
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties30m_specularSingleChannelEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_specularSingleChannelEnabled = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_emissiveSingleChannelEnable
//      d
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties30m_emissiveSingleChannelEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_emissiveSingleChannelEnabled;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_emissiveSingleChannelEnable
//      d
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties30m_emissiveSingleChannelEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_emissiveSingleChannelEnabled = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_invertOpacityMapValue
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties23m_invertOpacityMapValue(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_invertOpacityMapValue;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_invertOpacityMapValue
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties23m_invertOpacityMapValue(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_invertOpacityMapValue = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_vertexColorsEnabled
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties21m_vertexColorsEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_vertexColorsEnabled;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_vertexColorsEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties21m_vertexColorsEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_vertexColorsEnabled = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_vertexColorsMaskEnabled
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties25m_vertexColorsMaskEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_vertexColorsMaskEnabled;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_vertexColorsMaskEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties25m_vertexColorsMaskEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_vertexColorsMaskEnabled = *value;
}

//  reads the data member QSSGShaderKeySpecularModel
//      QSSGShaderDefaultMaterialKeyProperties::m_specularModel
extern "C" Q_DECL_EXPORT
QSSGShaderKeySpecularModel *ritual_get_38QSSGShaderDefaultMaterialKeyProperties15m_specularModel(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_specularModel;
}

//  writes the data member QSSGShaderKeySpecularModel
//      QSSGShaderDefaultMaterialKeyProperties::m_specularModel
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties15m_specularModel(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeySpecularModel *value) {
  self->m_specularModel = *value;
}

//  reads the data member QSSGShaderKeyDiffuseModel
//      QSSGShaderDefaultMaterialKeyProperties::m_diffuseModel
extern "C" Q_DECL_EXPORT
QSSGShaderKeyDiffuseModel *ritual_get_38QSSGShaderDefaultMaterialKeyProperties14m_diffuseModel(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_diffuseModel;
}

//  writes the data member QSSGShaderKeyDiffuseModel
//      QSSGShaderDefaultMaterialKeyProperties::m_diffuseModel
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties14m_diffuseModel(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyDiffuseModel *value) {
  self->m_diffuseModel = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_isDoubleSided
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties15m_isDoubleSided(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_isDoubleSided;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_isDoubleSided
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties15m_isDoubleSided(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_isDoubleSided = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_overridesPosition
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties19m_overridesPosition(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_overridesPosition;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_overridesPosition
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties19m_overridesPosition(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_overridesPosition = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_usesProjectionMatrix
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties22m_usesProjectionMatrix(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_usesProjectionMatrix;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_usesProjectionMatrix
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties22m_usesProjectionMatrix(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_usesProjectionMatrix = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_usesInverseProjectionMatrix
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties29m_usesInverseProjectionMatrix(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_usesInverseProjectionMatrix;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_usesInverseProjectionMatrix
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties29m_usesInverseProjectionMatrix(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_usesInverseProjectionMatrix = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_usesPointsTopology
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties20m_usesPointsTopology(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_usesPointsTopology;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_usesPointsTopology
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties20m_usesPointsTopology(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_usesPointsTopology = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_usesVarColor
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties14m_usesVarColor(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_usesVarColor;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_usesVarColor
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties14m_usesVarColor(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_usesVarColor = *value;
}

//  reads the data member QSSGShaderKeyAlphaMode
//      QSSGShaderDefaultMaterialKeyProperties::m_alphaMode
extern "C" Q_DECL_EXPORT
QSSGShaderKeyAlphaMode *ritual_get_38QSSGShaderDefaultMaterialKeyProperties11m_alphaMode(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_alphaMode;
}

//  writes the data member QSSGShaderKeyAlphaMode
//      QSSGShaderDefaultMaterialKeyProperties::m_alphaMode
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties11m_alphaMode(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyAlphaMode *value) {
  self->m_alphaMode = *value;
}

//  reads the data member QSSGShaderKeyVertexAttribute
//      QSSGShaderDefaultMaterialKeyProperties::m_vertexAttributes
extern "C" Q_DECL_EXPORT
QSSGShaderKeyVertexAttribute *ritual_get_38QSSGShaderDefaultMaterialKeyProperties18m_vertexAttributes(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_vertexAttributes;
}

//  writes the data member QSSGShaderKeyVertexAttribute
//      QSSGShaderDefaultMaterialKeyProperties::m_vertexAttributes
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties18m_vertexAttributes(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyVertexAttribute *value) {
  self->m_vertexAttributes = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_usesFloatJointIndices
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties23m_usesFloatJointIndices(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_usesFloatJointIndices;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_usesFloatJointIndices
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties23m_usesFloatJointIndices(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_usesFloatJointIndices = *value;
}

//  reads the data member qsizetype
//      QSSGShaderDefaultMaterialKeyProperties::m_stringBufferSizeHint
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_38QSSGShaderDefaultMaterialKeyProperties22m_stringBufferSizeHint(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return self->m_stringBufferSizeHint;
}

//  writes the data member qsizetype
//      QSSGShaderDefaultMaterialKeyProperties::m_stringBufferSizeHint
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties22m_stringBufferSizeHint(
    QSSGShaderDefaultMaterialKeyProperties *self,
    qsizetype value) {
  self->m_stringBufferSizeHint = value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_usesInstancing
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties16m_usesInstancing(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_usesInstancing;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_usesInstancing
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties16m_usesInstancing(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_usesInstancing = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_blendParticles
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties16m_blendParticles(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_blendParticles;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_blendParticles
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties16m_blendParticles(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_blendParticles = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_clearcoatEnabled
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties18m_clearcoatEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_clearcoatEnabled;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_clearcoatEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties18m_clearcoatEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_clearcoatEnabled = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_transmissionEnabled
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties21m_transmissionEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_transmissionEnabled;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_transmissionEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties21m_transmissionEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_transmissionEnabled = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_specularAAEnabled
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties19m_specularAAEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_specularAAEnabled;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_specularAAEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties19m_specularAAEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_specularAAEnabled = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_lightmapEnabled
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties17m_lightmapEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_lightmapEnabled;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_lightmapEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties17m_lightmapEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_lightmapEnabled = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_specularGlossyEnabled
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties23m_specularGlossyEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_specularGlossyEnabled;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_specularGlossyEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties23m_specularGlossyEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_specularGlossyEnabled = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_metallicRoughnessEnabled
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties26m_metallicRoughnessEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_metallicRoughnessEnabled;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_metallicRoughnessEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties26m_metallicRoughnessEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_metallicRoughnessEnabled = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_fogEnabled
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties12m_fogEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_fogEnabled;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_fogEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties12m_fogEnabled(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_fogEnabled = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_usesViewIndex
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties15m_usesViewIndex(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_usesViewIndex;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_usesViewIndex
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties15m_usesViewIndex(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_usesViewIndex = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_oitMSAA
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_38QSSGShaderDefaultMaterialKeyProperties9m_oitMSAA(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_oitMSAA;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderDefaultMaterialKeyProperties::m_oitMSAA
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties9m_oitMSAA(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_oitMSAA = *value;
}

//  reads the data member QSSGShaderKeyShadowSoftness
//      QSSGShaderDefaultMaterialKeyProperties::m_shadowSoftness
extern "C" Q_DECL_EXPORT
QSSGShaderKeyShadowSoftness *ritual_get_38QSSGShaderDefaultMaterialKeyProperties16m_shadowSoftness(
    QSSGShaderDefaultMaterialKeyProperties *self) {
  return &self->m_shadowSoftness;
}

//  writes the data member QSSGShaderKeyShadowSoftness
//      QSSGShaderDefaultMaterialKeyProperties::m_shadowSoftness
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties16m_shadowSoftness(
    QSSGShaderDefaultMaterialKeyProperties *self,
    const QSSGShaderKeyShadowSoftness *value) {
  self->m_shadowSoftness = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGShaderDefaultMaterialKeyProperties, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGShaderDefaultMaterialKeyProperties() {
  return new QMetaType(QMetaType::fromType<QSSGShaderDefaultMaterialKeyProperties>());
}
