//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendermesh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/QVector3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h>
#include <QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderer_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrhicustommaterialsystem_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderlight_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderdefaultmaterialshadergenerator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderableobjects.cpp, line 31, as _ZN20QSSGSubsetRenderableC1EN20QSSGRenderableObject4TypeE25QSSGRenderableObjectFlagsRK9QVector3DP12QSSGRendererRK16QSSGRenderSubsetRK16QSSGModelContextfjRK21QSSGRenderGraphObjectP19QSSGRenderableImage25QSSGShaderBaseMaterialKeyI38QSSGShaderDefaultMaterialKeyPropertiesLm25EERK12QSSGDataViewI15QSSGShaderLightEb
inline QSSGSubsetRenderable::QSSGSubsetRenderable(Type type,
                                           QSSGRenderableObjectFlags inFlags,
                                           const QVector3D &inWorldCenterPt,
                                           QSSGRenderer *rendr,
                                           const QSSGRenderSubset &inSubset,
                                           const QSSGModelContext &inModelContext,
                                           float inOpacity,
                                           quint32 inSubsetLevelOfDetail,
                                           const QSSGRenderGraphObject &mat,
                                           QSSGRenderableImage *inFirstImage,
                                           QSSGShaderDefaultMaterialKey inShaderKey,
                                           const QSSGShaderLightListView &inLights,
                                           bool anyLightHasShadows)
    : QSSGRenderableObject(type,
                           inFlags,
                           inWorldCenterPt,
                           inSubset.bounds,
                           inModelContext.model.m_depthBiasSq,
                           inModelContext.model.instancingLodMin,
                           inModelContext.model.instancingLodMax)
    , subsetLevelOfDetail(inSubsetLevelOfDetail)
    , renderer(rendr)
    , modelContext(inModelContext)
    , subset(inSubset)
    , opacity(inOpacity)
    , material(mat)
    , firstImage(inFirstImage)
    , shaderDescription(inShaderKey)
    , lights(inLights)
{
    if (mat.type == QSSGRenderGraphObject::Type::CustomMaterial)
        depthWriteMode = static_cast<const QSSGRenderCustomMaterial *>(&mat)->m_depthDrawMode;
    else
        depthWriteMode = static_cast<const QSSGRenderDefaultMaterial *>(&mat)->depthDrawMode;

    const bool modelBlendParticle = (inModelContext.model.particleBuffer != nullptr
                                     && inModelContext.model.particleBuffer->particleCount());
    if (modelBlendParticle)
        globalBounds = inModelContext.model.particleBuffer->bounds();
    else
        globalBounds.transform(inModelContext.globalTransform);

    // Do we need instanced bounds
    const QSSGRenderInstanceTable *instanceTable = inModelContext.model.instanceTable;
    isInstanced = instanceTable != nullptr;
    if (!instanceTable || !anyLightHasShadows || !(inFlags.castsShadows() || inFlags.receivesShadows()))
        return;

    // Check for specified instancing shadow bounds
    QSSGBounds3 bounds = QSSGBounds3(instanceTable->getShadowBoundsMinimum(), instanceTable->getShadowBoundsMaximum());
    if (!bounds.isEmpty() && bounds.isFinite()) {
        globalBoundsInstancing = bounds;
        return;
    }

    // Calculate instancing shadow bounds
    const auto points = globalBounds.toQSSGBoxPointsNoEmptyCheck();
    for (int i = 0; i < instanceTable->count(); ++i) {
        const QMatrix4x4 transform = instanceTable->getTransform(i);
        for (const QVector3D &point : points) {
            globalBoundsInstancing.include(transform.map(point));
        }
    }
}
//  -----------------------------------------------------------------------

//  QSSGSubsetRenderable::QSSGSubsetRenderable(Type type,
//      QSSGRenderableObjectFlags inFlags, const QVector3D &inWorldCenterPt,
//      QSSGRenderer *rendr, const QSSGRenderSubset &inSubset, const
//      QSSGModelContext &inModelContext, float inOpacity, quint32
//      inSubsetLevelOfDetail, const QSSGRenderGraphObject &mat,
//      QSSGRenderableImage *inFirstImage, QSSGShaderDefaultMaterialKey
//      inShaderKey, const QSSGShaderLightListView &inLights, bool
//      anyLightHasShadows)
extern "C" Q_DECL_EXPORT
QSSGSubsetRenderable *ritual_ZN20QSSGSubsetRenderableC1EN20QSSGRenderableObject4TypeE25QSSGRenderableObjectFlagsRK9QVector3DP12QSSGRendererRK16QSSGRenderSubsetRK16QSSGModelContextfjRK21QSSGRenderGraphObjectP19QSSGRenderableImage25QSSGShaderBaseMaterialKeyI38QSSGShaderDefaultMaterialKeyPropertiesLm25EERK12QSSGDataViewI15QSSGShaderLightEb(
    QSSGRenderableObject::Type type,
    const QSSGRenderableObjectFlags *inFlags,
    const QVector3D *inWorldCenterPt,
    QSSGRenderer *rendr,
    const QSSGRenderSubset *inSubset,
    const QSSGModelContext *inModelContext,
    float inOpacity,
    quint32 inSubsetLevelOfDetail,
    const QSSGRenderGraphObject *mat,
    QSSGRenderableImage *inFirstImage,
    const QSSGShaderDefaultMaterialKey *inShaderKey,
    const QSSGShaderLightListView *inLights,
    bool anyLightHasShadows) {
  return new QSSGSubsetRenderable(
      type,
      *inFlags,
      *inWorldCenterPt,
      rendr,
      *inSubset,
      *inModelContext,
      inOpacity,
      inSubsetLevelOfDetail,
      *mat,
      inFirstImage,
      *inShaderKey,
      *inLights,
      anyLightHasShadows);
}

//  const QSSGRenderGraphObject &QSSGSubsetRenderable::getMaterial() const
extern "C" Q_DECL_EXPORT
const QSSGRenderGraphObject *ritual_ZNK20QSSGSubsetRenderable11getMaterialEv(
    const QSSGSubsetRenderable *self) {
  return &(self->getMaterial());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int QSSGSubsetRenderable::reflectionProbeIndex
extern "C" Q_DECL_EXPORT
int ritual_get_20QSSGSubsetRenderable20reflectionProbeIndex(
    QSSGSubsetRenderable *self) {
  return self->reflectionProbeIndex;
}

//  writes the data member int QSSGSubsetRenderable::reflectionProbeIndex
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGSubsetRenderable20reflectionProbeIndex(
    QSSGSubsetRenderable *self,
    int value) {
  self->reflectionProbeIndex = value;
}

//  reads the data member float
//      QSSGSubsetRenderable::distanceFromReflectionProbe
extern "C" Q_DECL_EXPORT
float ritual_get_20QSSGSubsetRenderable27distanceFromReflectionProbe(
    QSSGSubsetRenderable *self) {
  return self->distanceFromReflectionProbe;
}

//  writes the data member float
//      QSSGSubsetRenderable::distanceFromReflectionProbe
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGSubsetRenderable27distanceFromReflectionProbe(
    QSSGSubsetRenderable *self,
    float value) {
  self->distanceFromReflectionProbe = value;
}

//  reads the data member quint32 QSSGSubsetRenderable::subsetLevelOfDetail
extern "C" Q_DECL_EXPORT
quint32 ritual_get_20QSSGSubsetRenderable19subsetLevelOfDetail(
    QSSGSubsetRenderable *self) {
  return self->subsetLevelOfDetail;
}

//  writes the data member quint32 QSSGSubsetRenderable::subsetLevelOfDetail
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGSubsetRenderable19subsetLevelOfDetail(
    QSSGSubsetRenderable *self,
    quint32 value) {
  self->subsetLevelOfDetail = value;
}

//  reads the data member QSSGShaderReflectionProbe
//      QSSGSubsetRenderable::reflectionProbe
extern "C" Q_DECL_EXPORT
QSSGShaderReflectionProbe *ritual_get_20QSSGSubsetRenderable15reflectionProbe(
    QSSGSubsetRenderable *self) {
  return &self->reflectionProbe;
}

//  writes the data member QSSGShaderReflectionProbe
//      QSSGSubsetRenderable::reflectionProbe
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGSubsetRenderable15reflectionProbe(
    QSSGSubsetRenderable *self,
    const QSSGShaderReflectionProbe *value) {
  self->reflectionProbe = *value;
}

//  reads the data member QSSGRenderer * QSSGSubsetRenderable::renderer
extern "C" Q_DECL_EXPORT
QSSGRenderer *ritual_get_20QSSGSubsetRenderable8renderer(
    QSSGSubsetRenderable *self) {
  return self->renderer;
}

//  writes the data member QSSGRenderer * QSSGSubsetRenderable::renderer
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGSubsetRenderable8renderer(
    QSSGSubsetRenderable *self,
    QSSGRenderer *value) {
  self->renderer = value;
}

//  reads the data member const QSSGModelContext &
//      QSSGSubsetRenderable::modelContext
extern "C" Q_DECL_EXPORT
const QSSGModelContext *ritual_get_20QSSGSubsetRenderable12modelContext(
    QSSGSubsetRenderable *self) {
  return &(self->modelContext);
}

//  reads the data member const QSSGRenderSubset &
//      QSSGSubsetRenderable::subset
extern "C" Q_DECL_EXPORT
QSSGRenderSubset *ritual_get_20QSSGSubsetRenderable6subset(
    QSSGSubsetRenderable *self) {
  return new QSSGRenderSubset(self->subset);
}

//  reads the data member QRhiBuffer * QSSGSubsetRenderable::instanceBuffer
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_20QSSGSubsetRenderable14instanceBuffer(
    QSSGSubsetRenderable *self) {
  return self->instanceBuffer;
}

//  writes the data member QRhiBuffer * QSSGSubsetRenderable::instanceBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGSubsetRenderable14instanceBuffer(
    QSSGSubsetRenderable *self,
    QRhiBuffer *value) {
  self->instanceBuffer = value;
}

//  reads the data member float QSSGSubsetRenderable::opacity
extern "C" Q_DECL_EXPORT
float ritual_get_20QSSGSubsetRenderable7opacity(QSSGSubsetRenderable *self) {
  return self->opacity;
}

//  writes the data member float QSSGSubsetRenderable::opacity
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGSubsetRenderable7opacity(
    QSSGSubsetRenderable *self,
    float value) {
  self->opacity = value;
}

//  reads the data member const QSSGRenderGraphObject &
//      QSSGSubsetRenderable::material
extern "C" Q_DECL_EXPORT
const QSSGRenderGraphObject *ritual_get_20QSSGSubsetRenderable8material(
    QSSGSubsetRenderable *self) {
  return &(self->material);
}

//  reads the data member QSSGRenderableImage *
//      QSSGSubsetRenderable::firstImage
extern "C" Q_DECL_EXPORT
QSSGRenderableImage *ritual_get_20QSSGSubsetRenderable10firstImage(
    QSSGSubsetRenderable *self) {
  return self->firstImage;
}

//  writes the data member QSSGRenderableImage *
//      QSSGSubsetRenderable::firstImage
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGSubsetRenderable10firstImage(
    QSSGSubsetRenderable *self,
    QSSGRenderableImage *value) {
  self->firstImage = value;
}

//  reads the data member const QSSGShaderLightListView &
//      QSSGSubsetRenderable::lights
extern "C" Q_DECL_EXPORT
const QSSGShaderLightListView *ritual_get_20QSSGSubsetRenderable6lights(
    QSSGSubsetRenderable *self) {
  return &(self->lights);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGSubsetRenderable, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGSubsetRenderable() {
  return new QMetaType(QMetaType::fromType<QSSGSubsetRenderable>());
}
