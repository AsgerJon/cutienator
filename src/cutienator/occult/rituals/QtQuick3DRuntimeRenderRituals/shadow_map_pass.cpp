//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrendercontextcore.h>
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderpass_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrhiquadrenderer_p.h>
#include <QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h>
#include <QtQuick3DRuntimeRender/private/qssgdebugdrawsystem_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderhelpers_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrendercommands_p.h>
#include <QtQuick/private/qsgrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderpass.cpp, line 169, as _ZN13ShadowMapPass10renderPrepER12QSSGRendererR19QSSGLayerRenderData
inline void ShadowMapPass::renderPrep(QSSGRenderer &renderer, QSSGLayerRenderData &data)
{
    Q_UNUSED(renderer)
    using namespace RenderHelpers;

    QSSG_ASSERT(!data.renderedCameras.isEmpty(), return);
    camera = data.renderedCameras[0];

    QSSG_ASSERT(shadowPassObjects.isEmpty(), shadowPassObjects.clear());

    data.getShadowCastingObjects(*camera, shadowPassObjects, castingObjectsBox, receivingObjectsBox);

    globalLights = data.globalLights;
    enabled = !shadowPassObjects.isEmpty() || !globalLights.isEmpty();

    if (enabled) {
        shadowMapManager = data.requestShadowMapManager();

        ps = data.getPipelineState();
        ps.flags |= { QSSGRhiGraphicsPipelineState::Flag::DepthTestEnabled, QSSGRhiGraphicsPipelineState::Flag::DepthWriteEnabled };
        // Try reducing self-shadowing and artifacts.
        ps.depthBias = 2;
        ps.slopeScaledDepthBias = 1.5f;

        if (!debugCamera) {
            debugCamera = std::make_unique<QSSGRenderCamera>(QSSGRenderGraphObject::Type::OrthographicCamera);
        }
    }
}

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderpass.cpp, line 237, as _ZN13ShadowMapPass13resetForFrameEv
inline void ShadowMapPass::resetForFrame()
{
    enabled = false;
    camera = nullptr;
    castingObjectsBox = {};
    receivingObjectsBox = {};
    ps = {};
    shadowPassObjects.clear();
    globalLights.clear();
}
//  -----------------------------------------------------------------------

//  void ShadowMapPass::renderPrep(QSSGRenderer &renderer,
//      QSSGLayerRenderData &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN13ShadowMapPass10renderPrepER12QSSGRendererR19QSSGLayerRenderData(
    ShadowMapPass *self,
    QSSGRenderer *renderer,
    QSSGLayerRenderData *data) {
  self->renderPrep(*renderer, *data);
}

//  Type ShadowMapPass::passType() const
extern "C" Q_DECL_EXPORT
QSSGRenderPass::Type ritual_ZNK13ShadowMapPass8passTypeEv(
    const ShadowMapPass *self) {
  return self->passType();
}

//  void ShadowMapPass::resetForFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN13ShadowMapPass13resetForFrameEv(ShadowMapPass *self) {
  self->resetForFrame();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h>
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrhicontext.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#include <QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgbounds3_p.h>
#include <QtCore/qlist.h>

//  reads the data member QSSGRenderableObjectList
//      ShadowMapPass::shadowPassObjects
extern "C" Q_DECL_EXPORT
QList<QSSGRenderableObjectHandle> *ritual_get_13ShadowMapPass17shadowPassObjects(
    ShadowMapPass *self) {
  return &self->shadowPassObjects;
}

//  writes the data member QSSGRenderableObjectList
//      ShadowMapPass::shadowPassObjects
extern "C" Q_DECL_EXPORT
void ritual_set_13ShadowMapPass17shadowPassObjects(
    ShadowMapPass *self,
    const QList<QSSGRenderableObjectHandle> *value) {
  self->shadowPassObjects = *value;
}

//  reads the data member QSSGRenderCamera * ShadowMapPass::camera
extern "C" Q_DECL_EXPORT
QSSGRenderCamera *ritual_get_13ShadowMapPass6camera(ShadowMapPass *self) {
  return self->camera;
}

//  writes the data member QSSGRenderCamera * ShadowMapPass::camera
extern "C" Q_DECL_EXPORT
void ritual_set_13ShadowMapPass6camera(
    ShadowMapPass *self,
    QSSGRenderCamera *value) {
  self->camera = value;
}

//  reads the data member QSSGRhiGraphicsPipelineState ShadowMapPass::ps
extern "C" Q_DECL_EXPORT
QSSGRhiGraphicsPipelineState *ritual_get_13ShadowMapPass2ps(
    ShadowMapPass *self) {
  return &self->ps;
}

//  writes the data member QSSGRhiGraphicsPipelineState ShadowMapPass::ps
extern "C" Q_DECL_EXPORT
void ritual_set_13ShadowMapPass2ps(
    ShadowMapPass *self,
    const QSSGRhiGraphicsPipelineState *value) {
  self->ps = *value;
}

//  reads the data member QSSGBounds3 ShadowMapPass::castingObjectsBox
extern "C" Q_DECL_EXPORT
QSSGBounds3 *ritual_get_13ShadowMapPass17castingObjectsBox(
    ShadowMapPass *self) {
  return &self->castingObjectsBox;
}

//  writes the data member QSSGBounds3 ShadowMapPass::castingObjectsBox
extern "C" Q_DECL_EXPORT
void ritual_set_13ShadowMapPass17castingObjectsBox(
    ShadowMapPass *self,
    const QSSGBounds3 *value) {
  self->castingObjectsBox = *value;
}

//  reads the data member QSSGBounds3 ShadowMapPass::receivingObjectsBox
extern "C" Q_DECL_EXPORT
QSSGBounds3 *ritual_get_13ShadowMapPass19receivingObjectsBox(
    ShadowMapPass *self) {
  return &self->receivingObjectsBox;
}

//  writes the data member QSSGBounds3 ShadowMapPass::receivingObjectsBox
extern "C" Q_DECL_EXPORT
void ritual_set_13ShadowMapPass19receivingObjectsBox(
    ShadowMapPass *self,
    const QSSGBounds3 *value) {
  self->receivingObjectsBox = *value;
}

//  reads the data member bool ShadowMapPass::enabled
extern "C" Q_DECL_EXPORT
bool ritual_get_13ShadowMapPass7enabled(ShadowMapPass *self) {
  return self->enabled;
}

//  writes the data member bool ShadowMapPass::enabled
extern "C" Q_DECL_EXPORT
void ritual_set_13ShadowMapPass7enabled(ShadowMapPass *self, bool value) {
  self->enabled = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadowmap_p.h>

//  reads the data member std::shared_ptr<QSSGRenderShadowMap>
//      ShadowMapPass::shadowMapManager
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRenderShadowMap> *ritual_get_13ShadowMapPass16shadowMapManager(
    ShadowMapPass *self) {
  return new std::shared_ptr<QSSGRenderShadowMap>(self->shadowMapManager);
}

//  writes the data member std::shared_ptr<QSSGRenderShadowMap>
//      ShadowMapPass::shadowMapManager
extern "C" Q_DECL_EXPORT
void ritual_set_13ShadowMapPass16shadowMapManager(
    ShadowMapPass *self,
    const std::shared_ptr<QSSGRenderShadowMap> *value) {
  self->shadowMapManager = value ? *value : std::shared_ptr<QSSGRenderShadowMap>();
}

//  a std::shared_ptr<QSSGRenderShadowMap> Python holds (get)
extern "C" Q_DECL_EXPORT
QSSGRenderShadowMap *ritual_get_ShadowMapPass__ssp_QSSGRenderShadowMap(
    std::shared_ptr<QSSGRenderShadowMap> *self) {
  return self->get();
}

//  a std::shared_ptr<QSSGRenderShadowMap> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRenderShadowMap> *ritual_share_ShadowMapPass__ssp_QSSGRenderShadowMap(
    QSSGRenderShadowMap *self) {
  return new std::shared_ptr<QSSGRenderShadowMap>(self);
}

//  a std::shared_ptr<QSSGRenderShadowMap> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_ShadowMapPass__ssp_QSSGRenderShadowMap(
    std::shared_ptr<QSSGRenderShadowMap> *self) {
  delete self;
}
