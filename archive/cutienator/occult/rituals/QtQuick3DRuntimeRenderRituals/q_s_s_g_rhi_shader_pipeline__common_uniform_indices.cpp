//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRhiShaderPipeline::CommonUniformIndices::~CommonUniformIndices()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGRhiShaderPipeline20CommonUniformIndicesD1Ev(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRhiShaderPipeline::CommonUniformIndices::CommonUniformIndices()
extern "C" Q_DECL_EXPORT
QSSGRhiShaderPipeline::CommonUniformIndices *ritual_ZN21QSSGRhiShaderPipeline20CommonUniformIndicesC1Ev() {
  return new QSSGRhiShaderPipeline::CommonUniformIndices();
}

//  QSSGRhiShaderPipeline::CommonUniformIndices::CommonUniformIndices(const
//      QSSGRhiShaderPipeline::CommonUniformIndices &other)
extern "C" Q_DECL_EXPORT
QSSGRhiShaderPipeline::CommonUniformIndices *ritual_ZN21QSSGRhiShaderPipeline20CommonUniformIndicesC1ERKS0_(
    const QSSGRhiShaderPipeline::CommonUniformIndices *other) {
  return new QSSGRhiShaderPipeline::CommonUniformIndices(*other);
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::cameraPositionIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices17cameraPositionIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->cameraPositionIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::cameraPositionIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices17cameraPositionIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->cameraPositionIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::cameraDirectionIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices18cameraDirectionIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->cameraDirectionIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::cameraDirectionIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices18cameraDirectionIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->cameraDirectionIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::viewProjectionMatrixIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices23viewProjectionMatrixIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->viewProjectionMatrixIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::viewProjectionMatrixIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices23viewProjectionMatrixIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->viewProjectionMatrixIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::projectionMatrixIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices19projectionMatrixIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->projectionMatrixIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::projectionMatrixIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices19projectionMatrixIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->projectionMatrixIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::inverseProjectionMatrixI
//      dx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices26inverseProjectionMatrixIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->inverseProjectionMatrixIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::inverseProjectionMatrixI
//      dx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices26inverseProjectionMatrixIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->inverseProjectionMatrixIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::viewMatrixIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices13viewMatrixIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->viewMatrixIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::viewMatrixIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices13viewMatrixIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->viewMatrixIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::modelViewProjectionIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices22modelViewProjectionIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->modelViewProjectionIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::modelViewProjectionIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices22modelViewProjectionIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->modelViewProjectionIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::normalMatrixIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices15normalMatrixIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->normalMatrixIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::normalMatrixIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices15normalMatrixIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->normalMatrixIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::modelMatrixIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices14modelMatrixIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->modelMatrixIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::modelMatrixIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices14modelMatrixIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->modelMatrixIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::lightProbeOrientationIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices24lightProbeOrientationIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->lightProbeOrientationIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::lightProbeOrientationIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices24lightProbeOrientationIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->lightProbeOrientationIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::lightProbePropertiesIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices23lightProbePropertiesIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->lightProbePropertiesIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::lightProbePropertiesIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices23lightProbePropertiesIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->lightProbePropertiesIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::material_emissiveColorId
//      x
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices25material_emissiveColorIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->material_emissiveColorIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::material_emissiveColorId
//      x
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices25material_emissiveColorIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->material_emissiveColorIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::material_baseColorIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices21material_baseColorIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->material_baseColorIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::material_baseColorIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices21material_baseColorIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->material_baseColorIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::material_specularIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices20material_specularIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->material_specularIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::material_specularIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices20material_specularIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->material_specularIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::cameraPropertiesIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices19cameraPropertiesIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->cameraPropertiesIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::cameraPropertiesIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices19cameraPropertiesIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->cameraPropertiesIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::light_ambient_totalIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices22light_ambient_totalIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->light_ambient_totalIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::light_ambient_totalIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices22light_ambient_totalIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->light_ambient_totalIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::material_propertiesIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices22material_propertiesIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->material_propertiesIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::material_propertiesIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices22material_propertiesIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->material_propertiesIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::material_properties2Idx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices23material_properties2Idx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->material_properties2Idx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::material_properties2Idx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices23material_properties2Idx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->material_properties2Idx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::material_properties3Idx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices23material_properties3Idx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->material_properties3Idx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::material_properties3Idx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices23material_properties3Idx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->material_properties3Idx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::material_properties4Idx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices23material_properties4Idx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->material_properties4Idx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::material_properties4Idx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices23material_properties4Idx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->material_properties4Idx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::material_properties5Idx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices23material_properties5Idx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->material_properties5Idx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::material_properties5Idx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices23material_properties5Idx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->material_properties5Idx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::material_attenuationIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices23material_attenuationIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->material_attenuationIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::material_attenuationIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices23material_attenuationIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->material_attenuationIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::thicknessFactorIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices18thicknessFactorIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->thicknessFactorIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::thicknessFactorIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices18thicknessFactorIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->thicknessFactorIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::clearcoatNormalStrengthI
//      dx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices26clearcoatNormalStrengthIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->clearcoatNormalStrengthIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::clearcoatNormalStrengthI
//      dx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices26clearcoatNormalStrengthIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->clearcoatNormalStrengthIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::clearcoatFresnelPowerIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices24clearcoatFresnelPowerIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->clearcoatFresnelPowerIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::clearcoatFresnelPowerIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices24clearcoatFresnelPowerIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->clearcoatFresnelPowerIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::rhiPropertiesIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices16rhiPropertiesIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->rhiPropertiesIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::rhiPropertiesIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices16rhiPropertiesIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->rhiPropertiesIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::displaceAmountIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices17displaceAmountIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->displaceAmountIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::displaceAmountIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices17displaceAmountIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->displaceAmountIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::boneTransformsIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices17boneTransformsIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->boneTransformsIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::boneTransformsIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices17boneTransformsIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->boneTransformsIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::boneNormalTransformsIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices23boneNormalTransformsIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->boneNormalTransformsIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::boneNormalTransformsIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices23boneNormalTransformsIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->boneNormalTransformsIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::shadowDepthAdjustIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices20shadowDepthAdjustIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->shadowDepthAdjustIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::shadowDepthAdjustIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices20shadowDepthAdjustIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->shadowDepthAdjustIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::pointSizeIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices12pointSizeIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->pointSizeIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::pointSizeIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices12pointSizeIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->pointSizeIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::morphWeightsIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices15morphWeightsIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->morphWeightsIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::morphWeightsIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices15morphWeightsIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->morphWeightsIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::reflectionProbeCubeMapCe
//      nter
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices28reflectionProbeCubeMapCenter(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->reflectionProbeCubeMapCenter;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::reflectionProbeCubeMapCe
//      nter
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices28reflectionProbeCubeMapCenter(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->reflectionProbeCubeMapCenter = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::reflectionProbeBoxMax
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices21reflectionProbeBoxMax(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->reflectionProbeBoxMax;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::reflectionProbeBoxMax
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices21reflectionProbeBoxMax(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->reflectionProbeBoxMax = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::reflectionProbeBoxMin
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices21reflectionProbeBoxMin(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->reflectionProbeBoxMin;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::reflectionProbeBoxMin
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices21reflectionProbeBoxMin(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->reflectionProbeBoxMin = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::reflectionProbeCorrectio
//      n
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices25reflectionProbeCorrection(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->reflectionProbeCorrection;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::reflectionProbeCorrectio
//      n
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices25reflectionProbeCorrection(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->reflectionProbeCorrection = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::specularAAIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices13specularAAIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->specularAAIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::specularAAIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices13specularAAIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->specularAAIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::fogColorIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices11fogColorIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->fogColorIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::fogColorIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices11fogColorIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->fogColorIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::fogSunColorIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices14fogSunColorIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->fogSunColorIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::fogSunColorIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices14fogSunColorIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->fogSunColorIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::fogDepthPropertiesIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices21fogDepthPropertiesIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->fogDepthPropertiesIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::fogDepthPropertiesIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices21fogDepthPropertiesIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->fogDepthPropertiesIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::fogHeightPropertiesIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices22fogHeightPropertiesIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->fogHeightPropertiesIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::fogHeightPropertiesIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices22fogHeightPropertiesIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->fogHeightPropertiesIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::fogTransmitPropertiesIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices24fogTransmitPropertiesIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->fogTransmitPropertiesIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::fogTransmitPropertiesIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices24fogTransmitPropertiesIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->fogTransmitPropertiesIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::lightAndShadowCountsIdx
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices23lightAndShadowCountsIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->lightAndShadowCountsIdx;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::lightAndShadowCountsIdx
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices23lightAndShadowCountsIdx(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->lightAndShadowCountsIdx = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::abufImageWidth
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices14abufImageWidth(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->abufImageWidth;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::abufImageWidth
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices14abufImageWidth(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->abufImageWidth = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::listNodeCount
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices13listNodeCount(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->listNodeCount;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::listNodeCount
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices13listNodeCount(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->listNodeCount = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::viewSize
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices8viewSize(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->viewSize;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::viewSize
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices8viewSize(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->viewSize = value;
}

//  reads the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::samples
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices7samples(
    QSSGRhiShaderPipeline::CommonUniformIndices *self) {
  return self->samples;
}

//  writes the data member int
//      QSSGRhiShaderPipeline::CommonUniformIndices::samples
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices7samples(
    QSSGRhiShaderPipeline::CommonUniformIndices *self,
    int value) {
  self->samples = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRhiShaderPipeline::CommonUniformIndices, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRhiShaderPipeline_CommonUniformIndices() {
  return new QMetaType(QMetaType::fromType<QSSGRhiShaderPipeline::CommonUniformIndices>());
}
