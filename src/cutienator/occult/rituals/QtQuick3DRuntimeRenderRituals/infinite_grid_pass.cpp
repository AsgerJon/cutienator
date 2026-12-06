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
#include <QtQuick3DRuntimeRender/private/qssgdebugdrawsystem_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderhelpers_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderer_p.h>
#include <QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderskymaterial_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrhiparticles_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrhiquadrenderer_p.h>
#include <QtQuick3DUtils/private/qssgassert_p.h>
#include <QtGui/qquaternion.h>
#include <QtCore/qbitarray.h>
#include <cmath>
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

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderpass.cpp, line 1536, as _ZN16InfiniteGridPass13resetForFrameEv
inline void InfiniteGridPass::resetForFrame()
{
    ps = {};
    layer = nullptr;
}

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderhelpers.cpp, line 32, as local:qssgrenderhelpers.cpp:RENDERER_VISIBILITY_ALL
static const QRhiShaderResourceBinding::StageFlags RENDERER_VISIBILITY_ALL =
        QRhiShaderResourceBinding::VertexStage | QRhiShaderResourceBinding::FragmentStage;

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderhelpers.cpp, line 2187, as _ZN13RenderHelpers14rhiPrepareGridEP14QSSGRhiContextPvR15QSSGRenderLayerR15QVarLengthArrayIP16QSSGRenderCameraLx2EER12QSSGRenderer
inline void RenderHelpers::rhiPrepareGrid(QSSGRhiContext *rhiCtx, QSSGPassKey passKey, QSSGRenderLayer &layer, QSSGRenderCameraList &cameras, QSSGRenderer &renderer)
{
    QSSG_ASSERT(layer.renderData, return);

    const auto *renderData = layer.renderData;

    QSSGRhiContextPrivate *rhiCtxD = QSSGRhiContextPrivate::get(rhiCtx);
    QRhiCommandBuffer *cb = rhiCtx->commandBuffer();
    cb->debugMarkBegin(QByteArrayLiteral("Quick3D prepare grid"));

    QSSGRhiShaderResourceBindingList bindings;

    int uniformBinding = 0;
    const int ubufSize = cameras.count() >= 2 ? 276 : 148;

    QSSGRhiDrawCallData &dcd(rhiCtxD->drawCallData({ passKey, nullptr, nullptr, 0 })); // Change to Grid?

    QRhi *rhi = rhiCtx->rhi();
    if (!dcd.ubuf) {
        dcd.ubuf = rhi->newBuffer(QRhiBuffer::Dynamic, QRhiBuffer::UniformBuffer, ubufSize);
        dcd.ubuf->create();
    }

    // Param
    const auto clipPlanes = cameras[0]->clipPlanes;
    const float scale = layer.gridScale;
    const quint32 gridFlags = layer.gridFlags;

    const float yFactor = rhi->isYUpInNDC() ? 1.0f : -1.0f;

    quint32 ubufOffset = 0;
    char *ubufData = dcd.ubuf->beginFullDynamicBufferUpdateForCurrentFrame();

    QMatrix4x4 cameraGlobalTransform(Qt::Uninitialized);
    QMatrix4x4 viewProj(Qt::Uninitialized);
    for (qsizetype viewIdx = 0; viewIdx < cameras.count(); ++viewIdx) {
        cameraGlobalTransform = renderData->getGlobalTransform(*cameras[viewIdx]);
        cameras[viewIdx]->calculateViewProjectionMatrix(cameraGlobalTransform, viewProj);
        QMatrix4x4 invViewProj = viewProj.inverted();
        quint32 viewDataOffset = ubufOffset;
        memcpy(ubufData + viewDataOffset + viewIdx * 64, viewProj.constData(), 64);
        viewDataOffset += 64 * cameras.count();
        memcpy(ubufData + viewDataOffset + viewIdx * 64, invViewProj.constData(), 64);
    }
    ubufOffset += (64 + 64) * cameras.count();

    memcpy(ubufData + ubufOffset, &clipPlanes, 8);
    ubufOffset += 8;
    memcpy(ubufData + ubufOffset, &scale, 4);
    ubufOffset += 4;
    memcpy(ubufData + ubufOffset, &yFactor, 4);
    ubufOffset += 4;
    memcpy(ubufData + ubufOffset, &gridFlags, 4);

    dcd.ubuf->endFullDynamicBufferUpdateForCurrentFrame();

    bindings.addUniformBuffer(uniformBinding, RENDERER_VISIBILITY_ALL, dcd.ubuf);

    layer.gridSrb = rhiCtxD->srb(bindings);
    renderer.rhiQuadRenderer()->prepareQuad(rhiCtx, nullptr);

    cb->debugMarkEnd();
}

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderpass.cpp, line 1499, as _ZN16InfiniteGridPass10renderPrepER12QSSGRendererR19QSSGLayerRenderData
inline void InfiniteGridPass::renderPrep(QSSGRenderer &renderer, QSSGLayerRenderData &data)
{
    const auto &rhiCtx = renderer.contextInterface()->rhiContext();
    QSSG_ASSERT(rhiCtx->rhi()->isRecordingFrame(), return);
    QSSG_ASSERT(!data.renderedCameras.isEmpty(), return);
    QSSG_ASSERT(data.renderedCameras.count() == data.layer.viewCount, return);
    layer = &data.layer;
    QSSG_ASSERT(layer, return);

    const auto &shaderCache = renderer.contextInterface()->shaderCache();
    gridShader = shaderCache->getBuiltInRhiShaders().getRhiGridShader(data.layer.viewCount);

    ps = data.getPipelineState();
    ps.samples = rhiCtx->mainPassSampleCount();
    ps.viewCount = data.layer.viewCount;
    ps.flags.setFlag(QSSGRhiGraphicsPipelineState::Flag::BlendEnabled, true);
    ps.polygonMode = QRhiGraphicsPipeline::Fill;

    RenderHelpers::rhiPrepareGrid(rhiCtx.get(), this, *layer, data.renderedCameras, renderer);
}
//  -----------------------------------------------------------------------

//  Type InfiniteGridPass::passType() const
extern "C" Q_DECL_EXPORT
QSSGRenderPass::Type ritual_ZNK16InfiniteGridPass8passTypeEv(
    const InfiniteGridPass *self) {
  return self->passType();
}

//  void InfiniteGridPass::resetForFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN16InfiniteGridPass13resetForFrameEv(InfiniteGridPass *self) {
  self->resetForFrame();
}

//  InfiniteGridPass::~InfiniteGridPass()
extern "C" Q_DECL_EXPORT
void ritual_ZN16InfiniteGridPassD1Ev(InfiniteGridPass *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrhicontext.h>

//  reads the data member QSSGRhiGraphicsPipelineState InfiniteGridPass::ps
extern "C" Q_DECL_EXPORT
QSSGRhiGraphicsPipelineState *ritual_get_16InfiniteGridPass2ps(
    InfiniteGridPass *self) {
  return &self->ps;
}

//  writes the data member QSSGRhiGraphicsPipelineState InfiniteGridPass::ps
extern "C" Q_DECL_EXPORT
void ritual_set_16InfiniteGridPass2ps(
    InfiniteGridPass *self,
    const QSSGRhiGraphicsPipelineState *value) {
  self->ps = *value;
}

//  reads the data member QSSGRenderLayer * InfiniteGridPass::layer
extern "C" Q_DECL_EXPORT
QSSGRenderLayer *ritual_get_16InfiniteGridPass5layer(
    InfiniteGridPass *self) {
  return self->layer;
}

//  writes the data member QSSGRenderLayer * InfiniteGridPass::layer
extern "C" Q_DECL_EXPORT
void ritual_set_16InfiniteGridPass5layer(
    InfiniteGridPass *self,
    QSSGRenderLayer *value) {
  self->layer = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void InfiniteGridPass::renderPrep(QSSGRenderer &renderer,
//      QSSGLayerRenderData &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN16InfiniteGridPass10renderPrepER12QSSGRendererR19QSSGLayerRenderData(
    InfiniteGridPass *self,
    QSSGRenderer *renderer,
    QSSGLayerRenderData *data) {
  self->renderPrep(*renderer, *data);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>

//  reads the data member QSSGRhiShaderPipelinePtr
//      InfiniteGridPass::gridShader
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRhiShaderPipeline> *ritual_get_16InfiniteGridPass10gridShader(
    InfiniteGridPass *self) {
  return new std::shared_ptr<QSSGRhiShaderPipeline>(self->gridShader);
}

//  writes the data member QSSGRhiShaderPipelinePtr
//      InfiniteGridPass::gridShader
extern "C" Q_DECL_EXPORT
void ritual_set_16InfiniteGridPass10gridShader(
    InfiniteGridPass *self,
    const std::shared_ptr<QSSGRhiShaderPipeline> *value) {
  self->gridShader = value ? *value : std::shared_ptr<QSSGRhiShaderPipeline>();
}

//  a std::shared_ptr<QSSGRhiShaderPipeline> Python holds (get)
extern "C" Q_DECL_EXPORT
QSSGRhiShaderPipeline *ritual_get_InfiniteGridPass__ssp_QSSGRhiShaderPipeline(
    std::shared_ptr<QSSGRhiShaderPipeline> *self) {
  return self->get();
}

//  a std::shared_ptr<QSSGRhiShaderPipeline> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRhiShaderPipeline> *ritual_share_InfiniteGridPass__ssp_QSSGRhiShaderPipeline(
    QSSGRhiShaderPipeline *self) {
  return new std::shared_ptr<QSSGRhiShaderPipeline>(self);
}

//  a std::shared_ptr<QSSGRhiShaderPipeline> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_InfiniteGridPass__ssp_QSSGRhiShaderPipeline(
    std::shared_ptr<QSSGRhiShaderPipeline> *self) {
  delete self;
}
