//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrendercontextcore.h>
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h>
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadercache_p.h>
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>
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

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderpass.cpp, line 1011, as _ZN15TransparentPass4prepERK26QSSGRenderContextInterfaceR19QSSGLayerRenderDataPvR28QSSGRhiGraphicsPipelineState18QSSGShaderFeaturesP24QRhiRenderPassDescriptorRK5QListI26QSSGRenderableObjectHandleEb
inline void TransparentPass::prep(const QSSGRenderContextInterface &ctx,
                           QSSGLayerRenderData &data,
                           QSSGPassKey passKey,
                           QSSGRhiGraphicsPipelineState &ps,
                           QSSGShaderFeatures shaderFeatures,
                           QRhiRenderPassDescriptor *rpDesc,
                           const QSSGRenderableObjectList &sortedTransparentObjects,
                           bool oit)
{
    const auto &rhiCtx = ctx.rhiContext();
    QSSG_ASSERT(rpDesc && rhiCtx->rhi()->isRecordingFrame(), return);

    const bool zPrePassActive = data.isZPrePassActive();
    for (const auto &handle : std::as_const(sortedTransparentObjects)) {
        QSSGRenderableObject *theObject = handle.obj;
        const auto depthWriteMode = theObject->depthWriteMode;
        const bool curDepthWriteEnabled = (depthWriteMode == QSSGDepthDrawMode::Always && !zPrePassActive);
        ps.flags.setFlag(QSSGRhiGraphicsPipelineState::Flag::DepthWriteEnabled, curDepthWriteEnabled);
        if (!(theObject->renderableFlags.isCompletelyTransparent())) {
            RenderHelpers::rhiPrepareRenderable(rhiCtx.get(), passKey, data, *theObject, rpDesc, &ps, shaderFeatures,
                                                ps.samples, ps.viewCount, nullptr, nullptr, QSSGRenderTextureCubeFaceNone, nullptr, oit);
        }
    }
}

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderpass.cpp, line 1093, as _ZN15TransparentPass13resetForFrameEv
inline void TransparentPass::resetForFrame()
{
    sortedTransparentObjects.clear();
    ps = {};
    shaderFeatures = {};
}

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderpass.cpp, line 1036, as _ZN15TransparentPass6renderERK26QSSGRenderContextInterfaceRK28QSSGRhiGraphicsPipelineStateRK5QListI26QSSGRenderableObjectHandleE
inline void TransparentPass::render(const QSSGRenderContextInterface &ctx,
                             const QSSGRhiGraphicsPipelineState &ps,
                             const QSSGRenderableObjectList &sortedTransparentObjects)
{
    const auto &rhiCtx = ctx.rhiContext();
    QSSG_ASSERT(rhiCtx->rhi()->isRecordingFrame(), return);
    // If scissorRect is set, Item2Ds will be drawn by a workaround of modifying
    // viewport, not using actual 3D scissor test.
    // It means non-opaque objects may be affected by this viewport setting.
    bool needsSetViewport = true;
    for (const auto &handle : std::as_const(sortedTransparentObjects)) {
        QSSGRenderableObject *theObject = handle.obj;
        if (!theObject->renderableFlags.isCompletelyTransparent())
            RenderHelpers::rhiRenderRenderable(rhiCtx.get(), ps, *theObject, &needsSetViewport);
    }
}

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderpass.cpp, line 1053, as _ZN15TransparentPass10renderPrepER12QSSGRendererR19QSSGLayerRenderData
inline void TransparentPass::renderPrep(QSSGRenderer &renderer, QSSGLayerRenderData &data)
{
    auto *ctx = renderer.contextInterface();
    const auto &rhiCtx = ctx->rhiContext();

    QSSG_ASSERT(!data.renderedCameras.isEmpty() && data.renderedCameraData.has_value() , return);
    QSSGRenderCamera *camera = data.renderedCameras[0];

    QRhiRenderPassDescriptor *mainRpDesc = rhiCtx->mainRenderPassDescriptor();

    ps = data.getPipelineState();
    ps.samples = rhiCtx->mainPassSampleCount();
    ps.viewCount = data.layer.viewCount;

    // transparent objects (or, without LayerEnableDepthTest, all objects)
    ps.flags.setFlag(QSSGRhiGraphicsPipelineState::Flag::BlendEnabled, true);
    ps.flags.setFlag(QSSGRhiGraphicsPipelineState::Flag::DepthWriteEnabled, false);

    shaderFeatures = data.getShaderFeatures();
    sortedTransparentObjects = data.getSortedTransparentRenderableObjects(*camera);

    prep(*ctx, data, this, ps, shaderFeatures, mainRpDesc, sortedTransparentObjects);
}
//  -----------------------------------------------------------------------

//  void TransparentPass::prep(const QSSGRenderContextInterface &ctx,
//      QSSGLayerRenderData &data, QSSGPassKey passKey,
//      QSSGRhiGraphicsPipelineState &ps, QSSGShaderFeatures shaderFeatures,
//      QRhiRenderPassDescriptor *rpDesc, const QSSGRenderableObjectList
//      &sortedTransparentObjects, bool oit)
extern "C" Q_DECL_EXPORT
void ritual_ZN15TransparentPass4prepERK26QSSGRenderContextInterfaceR19QSSGLayerRenderDataPvR28QSSGRhiGraphicsPipelineState18QSSGShaderFeaturesP24QRhiRenderPassDescriptorRK5QListI26QSSGRenderableObjectHandleEb(
    const QSSGRenderContextInterface *ctx,
    QSSGLayerRenderData *data,
    QSSGPassKey passKey,
    QSSGRhiGraphicsPipelineState *ps,
    const QSSGShaderFeatures *shaderFeatures,
    QRhiRenderPassDescriptor *rpDesc,
    const QList<QSSGRenderableObjectHandle> *sortedTransparentObjects,
    bool oit) {
  TransparentPass::prep(
      *ctx,
      *data,
      passKey,
      *ps,
      *shaderFeatures,
      rpDesc,
      *sortedTransparentObjects,
      oit);
}

//  Type TransparentPass::passType() const
extern "C" Q_DECL_EXPORT
QSSGRenderPass::Type ritual_ZNK15TransparentPass8passTypeEv(
    const TransparentPass *self) {
  return self->passType();
}

//  void TransparentPass::resetForFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN15TransparentPass13resetForFrameEv(TransparentPass *self) {
  self->resetForFrame();
}

//  TransparentPass::~TransparentPass()
extern "C" Q_DECL_EXPORT
void ritual_ZN15TransparentPassD1Ev(TransparentPass *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrhicontext.h>

//  reads the data member QSSGRenderableObjectList
//      TransparentPass::sortedTransparentObjects
extern "C" Q_DECL_EXPORT
QList<QSSGRenderableObjectHandle> *ritual_get_15TransparentPass24sortedTransparentObjects(
    TransparentPass *self) {
  return &self->sortedTransparentObjects;
}

//  writes the data member QSSGRenderableObjectList
//      TransparentPass::sortedTransparentObjects
extern "C" Q_DECL_EXPORT
void ritual_set_15TransparentPass24sortedTransparentObjects(
    TransparentPass *self,
    const QList<QSSGRenderableObjectHandle> *value) {
  self->sortedTransparentObjects = *value;
}

//  reads the data member QSSGRhiGraphicsPipelineState TransparentPass::ps
extern "C" Q_DECL_EXPORT
QSSGRhiGraphicsPipelineState *ritual_get_15TransparentPass2ps(
    TransparentPass *self) {
  return &self->ps;
}

//  writes the data member QSSGRhiGraphicsPipelineState TransparentPass::ps
extern "C" Q_DECL_EXPORT
void ritual_set_15TransparentPass2ps(
    TransparentPass *self,
    const QSSGRhiGraphicsPipelineState *value) {
  self->ps = *value;
}

//  reads the data member QSSGShaderFeatures TransparentPass::shaderFeatures
extern "C" Q_DECL_EXPORT
QSSGShaderFeatures *ritual_get_15TransparentPass14shaderFeatures(
    TransparentPass *self) {
  return &self->shaderFeatures;
}

//  writes the data member QSSGShaderFeatures TransparentPass::shaderFeatures
extern "C" Q_DECL_EXPORT
void ritual_set_15TransparentPass14shaderFeatures(
    TransparentPass *self,
    const QSSGShaderFeatures *value) {
  self->shaderFeatures = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void TransparentPass::render(const QSSGRenderContextInterface &ctx, const
//      QSSGRhiGraphicsPipelineState &ps, const QSSGRenderableObjectList
//      &sortedTransparentObjects)
extern "C" Q_DECL_EXPORT
void ritual_ZN15TransparentPass6renderERK26QSSGRenderContextInterfaceRK28QSSGRhiGraphicsPipelineStateRK5QListI26QSSGRenderableObjectHandleE(
    const QSSGRenderContextInterface *ctx,
    const QSSGRhiGraphicsPipelineState *ps,
    const QList<QSSGRenderableObjectHandle> *sortedTransparentObjects) {
  TransparentPass::render(*ctx, *ps, *sortedTransparentObjects);
}

//  void TransparentPass::renderPrep(QSSGRenderer &renderer,
//      QSSGLayerRenderData &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN15TransparentPass10renderPrepER12QSSGRendererR19QSSGLayerRenderData(
    TransparentPass *self,
    QSSGRenderer *renderer,
    QSSGLayerRenderData *data) {
  self->renderPrep(*renderer, *data);
}
