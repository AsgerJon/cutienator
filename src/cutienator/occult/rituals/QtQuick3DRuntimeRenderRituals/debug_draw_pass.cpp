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

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderpass.cpp, line 1608, as _ZN13DebugDrawPass13resetForFrameEv
inline void DebugDrawPass::resetForFrame()
{
    ps = {};
}

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderpass.cpp, line 1542, as _ZN13DebugDrawPass10renderPrepER12QSSGRendererR19QSSGLayerRenderData
inline void DebugDrawPass::renderPrep(QSSGRenderer &renderer, QSSGLayerRenderData &data)
{
    const auto &rhiCtx = renderer.contextInterface()->rhiContext();
    QSSG_ASSERT(rhiCtx->rhi()->isRecordingFrame(), return);
    QSSGRhiContextPrivate *rhiCtxD = QSSGRhiContextPrivate::get(rhiCtx.get());
    QSSG_ASSERT(!data.renderedCameras.isEmpty(), return);
    QSSG_ASSERT(data.renderedCameras.count() == data.layer.viewCount, return);

    const auto &shaderCache = renderer.contextInterface()->shaderCache();
    debugObjectShader = shaderCache->getBuiltInRhiShaders().getRhiDebugObjectShader(data.layer.viewCount);
    ps = data.getPipelineState();
    ps.samples = rhiCtx->mainPassSampleCount();
    ps.viewCount = data.layer.viewCount;

    // debug objects
    const auto &debugDraw = renderer.contextInterface()->debugDrawSystem();
    if (debugDraw && debugDraw->hasContent()) {
        QRhi *rhi = rhiCtx->rhi();
        QRhiResourceUpdateBatch *rub = rhi->nextResourceUpdateBatch();
        debugDraw->prepareGeometry(rhiCtx.get(), rub);
        QSSGRhiDrawCallData &dcd = rhiCtxD->drawCallData({ this, nullptr, nullptr, 0 });
        if (!dcd.ubuf) {
            dcd.ubuf = rhi->newBuffer(QRhiBuffer::Dynamic, QRhiBuffer::UniformBuffer, 64 * data.renderedCameras.count());
            dcd.ubuf->create();
        }
        char *ubufData = dcd.ubuf->beginFullDynamicBufferUpdateForCurrentFrame();
        QMatrix4x4 viewProjection(Qt::Uninitialized);
        QMatrix4x4 cameraGlobalTransform(Qt::Uninitialized);
        for (qsizetype viewIdx = 0; viewIdx < data.renderedCameras.count(); ++viewIdx) {
            cameraGlobalTransform = data.getGlobalTransform(*data.renderedCameras[viewIdx]);
            data.renderedCameras[viewIdx]->calculateViewProjectionMatrix(cameraGlobalTransform, viewProjection);
            viewProjection = rhi->clipSpaceCorrMatrix() * viewProjection;
            memcpy(ubufData, viewProjection.constData() + viewIdx * 64, 64);
        }
        dcd.ubuf->endFullDynamicBufferUpdateForCurrentFrame();

        QSSGRhiShaderResourceBindingList bindings;
        bindings.addUniformBuffer(0, QRhiShaderResourceBinding::VertexStage, dcd.ubuf);
        dcd.srb = rhiCtxD->srb(bindings);

        rhiCtx->commandBuffer()->resourceUpdate(rub);
    }
}
//  -----------------------------------------------------------------------

//  Type DebugDrawPass::passType() const
extern "C" Q_DECL_EXPORT
QSSGRenderPass::Type ritual_ZNK13DebugDrawPass8passTypeEv(
    const DebugDrawPass *self) {
  return self->passType();
}

//  void DebugDrawPass::resetForFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN13DebugDrawPass13resetForFrameEv(DebugDrawPass *self) {
  self->resetForFrame();
}

//  DebugDrawPass::~DebugDrawPass()
extern "C" Q_DECL_EXPORT
void ritual_ZN13DebugDrawPassD1Ev(DebugDrawPass *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrhicontext.h>

//  reads the data member QSSGRhiGraphicsPipelineState DebugDrawPass::ps
extern "C" Q_DECL_EXPORT
QSSGRhiGraphicsPipelineState *ritual_get_13DebugDrawPass2ps(
    DebugDrawPass *self) {
  return &self->ps;
}

//  writes the data member QSSGRhiGraphicsPipelineState DebugDrawPass::ps
extern "C" Q_DECL_EXPORT
void ritual_set_13DebugDrawPass2ps(
    DebugDrawPass *self,
    const QSSGRhiGraphicsPipelineState *value) {
  self->ps = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void DebugDrawPass::renderPrep(QSSGRenderer &renderer,
//      QSSGLayerRenderData &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN13DebugDrawPass10renderPrepER12QSSGRendererR19QSSGLayerRenderData(
    DebugDrawPass *self,
    QSSGRenderer *renderer,
    QSSGLayerRenderData *data) {
  self->renderPrep(*renderer, *data);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>

//  reads the data member QSSGRhiShaderPipelinePtr
//      DebugDrawPass::debugObjectShader
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRhiShaderPipeline> *ritual_get_13DebugDrawPass17debugObjectShader(
    DebugDrawPass *self) {
  return new std::shared_ptr<QSSGRhiShaderPipeline>(self->debugObjectShader);
}

//  writes the data member QSSGRhiShaderPipelinePtr
//      DebugDrawPass::debugObjectShader
extern "C" Q_DECL_EXPORT
void ritual_set_13DebugDrawPass17debugObjectShader(
    DebugDrawPass *self,
    const std::shared_ptr<QSSGRhiShaderPipeline> *value) {
  self->debugObjectShader = value ? *value : std::shared_ptr<QSSGRhiShaderPipeline>();
}

//  a std::shared_ptr<QSSGRhiShaderPipeline> Python holds (get)
extern "C" Q_DECL_EXPORT
QSSGRhiShaderPipeline *ritual_get_DebugDrawPass__ssp_QSSGRhiShaderPipeline(
    std::shared_ptr<QSSGRhiShaderPipeline> *self) {
  return self->get();
}

//  a std::shared_ptr<QSSGRhiShaderPipeline> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRhiShaderPipeline> *ritual_share_DebugDrawPass__ssp_QSSGRhiShaderPipeline(
    QSSGRhiShaderPipeline *self) {
  return new std::shared_ptr<QSSGRhiShaderPipeline>(self);
}

//  a std::shared_ptr<QSSGRhiShaderPipeline> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_DebugDrawPass__ssp_QSSGRhiShaderPipeline(
    std::shared_ptr<QSSGRhiShaderPipeline> *self) {
  delete self;
}
