//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrendercontextcore.h>
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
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

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderpass.cpp, line 2022, as _ZNK13OITRenderPass8passTypeEv
inline QSSGRenderPass::Type OITRenderPass::passType() const
{
    if (method == QSSGRenderLayer::OITMethod::WeightedBlended)
        return Type::Standalone;
    return Type::Main;
}

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderpass.cpp, line 2030, as _ZN13OITRenderPass13resetForFrameEv
inline void OITRenderPass::resetForFrame()
{
    sortedTransparentObjects.clear();
    ps = {};
    shaderFeatures = {};
    rhiAccumTexture = nullptr;
    rhiRevealageTexture = nullptr;
    rhiDepthTexture = nullptr;
    rhiCounterImage = nullptr;
}

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderpass.cpp, line 1657, as _ZN13OITRenderPass24linkedListRequiresResizeE5QSize
inline bool OITRenderPass::linkedListRequiresResize(QSize dim)
{
    quint32 reported = reportedNodeCount;
    quint32 current = currentNodeCount;
    quint32 fullCount = dim.width() * dim.height();

    // resize if reported is greater than current or if there are less than 50% of screen size nodes free
    if (reported > current)
        return true;
    quint32 freeCount = current - reported;
    if (freeCount < fullCount / 2)
        return true;
    // resize if we have more than 100% screen size free nodes
    if (freeCount > fullCount)
        return true;
    return false;
}
//  -----------------------------------------------------------------------

//  Type OITRenderPass::passType() const
extern "C" Q_DECL_EXPORT
QSSGRenderPass::Type ritual_ZNK13OITRenderPass8passTypeEv(
    const OITRenderPass *self) {
  return self->passType();
}

//  void OITRenderPass::resetForFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN13OITRenderPass13resetForFrameEv(OITRenderPass *self) {
  self->resetForFrame();
}

//  void OITRenderPass::setMethod(QSSGRenderLayer::OITMethod m)
extern "C" Q_DECL_EXPORT
void ritual_ZN13OITRenderPass9setMethodEN15QSSGRenderLayer9OITMethodE(
    OITRenderPass *self,
    QSSGRenderLayer::OITMethod m) {
  self->setMethod(m);
}

//  bool OITRenderPass::linkedListRequiresResize(QSize dim)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13OITRenderPass24linkedListRequiresResizeE5QSize(
    OITRenderPass *self,
    const QSize *dim) {
  return self->linkedListRequiresResize(*dim);
}

//  OITRenderPass::~OITRenderPass()
extern "C" Q_DECL_EXPORT
void ritual_ZN13OITRenderPassD1Ev(OITRenderPass *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h>
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrhicontext.h>
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadercache_p.h>
#include <QtGui/QtGui>
#include <QtGui/6.12.0/QtGui/rhi/qrhi.h>
#include <QtCore/qlist.h>

//  reads the data member QSSGRenderLayer::OITMethod OITRenderPass::method
extern "C" Q_DECL_EXPORT
QSSGRenderLayer::OITMethod ritual_get_13OITRenderPass6method(
    OITRenderPass *self) {
  return self->method;
}

//  writes the data member QSSGRenderLayer::OITMethod OITRenderPass::method
extern "C" Q_DECL_EXPORT
void ritual_set_13OITRenderPass6method(
    OITRenderPass *self,
    QSSGRenderLayer::OITMethod value) {
  self->method = value;
}

//  reads the data member QRhiShaderResourceBindings *
//      OITRenderPass::clearSrb
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_get_13OITRenderPass8clearSrb(
    OITRenderPass *self) {
  return self->clearSrb;
}

//  writes the data member QRhiShaderResourceBindings *
//      OITRenderPass::clearSrb
extern "C" Q_DECL_EXPORT
void ritual_set_13OITRenderPass8clearSrb(
    OITRenderPass *self,
    QRhiShaderResourceBindings *value) {
  self->clearSrb = value;
}

//  reads the data member QSSGRenderableObjectList
//      OITRenderPass::sortedTransparentObjects
extern "C" Q_DECL_EXPORT
QList<QSSGRenderableObjectHandle> *ritual_get_13OITRenderPass24sortedTransparentObjects(
    OITRenderPass *self) {
  return &self->sortedTransparentObjects;
}

//  writes the data member QSSGRenderableObjectList
//      OITRenderPass::sortedTransparentObjects
extern "C" Q_DECL_EXPORT
void ritual_set_13OITRenderPass24sortedTransparentObjects(
    OITRenderPass *self,
    const QList<QSSGRenderableObjectHandle> *value) {
  self->sortedTransparentObjects = *value;
}

//  reads the data member QSSGRhiGraphicsPipelineState OITRenderPass::ps
extern "C" Q_DECL_EXPORT
QSSGRhiGraphicsPipelineState *ritual_get_13OITRenderPass2ps(
    OITRenderPass *self) {
  return &self->ps;
}

//  writes the data member QSSGRhiGraphicsPipelineState OITRenderPass::ps
extern "C" Q_DECL_EXPORT
void ritual_set_13OITRenderPass2ps(
    OITRenderPass *self,
    const QSSGRhiGraphicsPipelineState *value) {
  self->ps = *value;
}

//  reads the data member QSSGShaderFeatures OITRenderPass::shaderFeatures
extern "C" Q_DECL_EXPORT
QSSGShaderFeatures *ritual_get_13OITRenderPass14shaderFeatures(
    OITRenderPass *self) {
  return &self->shaderFeatures;
}

//  writes the data member QSSGShaderFeatures OITRenderPass::shaderFeatures
extern "C" Q_DECL_EXPORT
void ritual_set_13OITRenderPass14shaderFeatures(
    OITRenderPass *self,
    const QSSGShaderFeatures *value) {
  self->shaderFeatures = *value;
}

//  reads the data member QSSGRhiRenderableTexture *
//      OITRenderPass::rhiCounterImage
extern "C" Q_DECL_EXPORT
QSSGRhiRenderableTexture *ritual_get_13OITRenderPass15rhiCounterImage(
    OITRenderPass *self) {
  return self->rhiCounterImage;
}

//  writes the data member QSSGRhiRenderableTexture *
//      OITRenderPass::rhiCounterImage
extern "C" Q_DECL_EXPORT
void ritual_set_13OITRenderPass15rhiCounterImage(
    OITRenderPass *self,
    QSSGRhiRenderableTexture *value) {
  self->rhiCounterImage = value;
}

//  reads the data member QRhiBuffer * OITRenderPass::rhiCounterBuffer
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_13OITRenderPass16rhiCounterBuffer(
    OITRenderPass *self) {
  return self->rhiCounterBuffer;
}

//  writes the data member QRhiBuffer * OITRenderPass::rhiCounterBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_13OITRenderPass16rhiCounterBuffer(
    OITRenderPass *self,
    QRhiBuffer *value) {
  self->rhiCounterBuffer = value;
}

//  reads the data member QRhiTexture * OITRenderPass::readbackImage
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_13OITRenderPass13readbackImage(OITRenderPass *self) {
  return self->readbackImage;
}

//  writes the data member QRhiTexture * OITRenderPass::readbackImage
extern "C" Q_DECL_EXPORT
void ritual_set_13OITRenderPass13readbackImage(
    OITRenderPass *self,
    QRhiTexture *value) {
  self->readbackImage = value;
}

//  reads the data member QSSGRhiRenderableTexture *
//      OITRenderPass::rhiDepthTexture
extern "C" Q_DECL_EXPORT
QSSGRhiRenderableTexture *ritual_get_13OITRenderPass15rhiDepthTexture(
    OITRenderPass *self) {
  return self->rhiDepthTexture;
}

//  writes the data member QSSGRhiRenderableTexture *
//      OITRenderPass::rhiDepthTexture
extern "C" Q_DECL_EXPORT
void ritual_set_13OITRenderPass15rhiDepthTexture(
    OITRenderPass *self,
    QSSGRhiRenderableTexture *value) {
  self->rhiDepthTexture = value;
}

//  reads the data member QRhiTextureRenderTarget *
//      OITRenderPass::renderTarget
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTarget *ritual_get_13OITRenderPass12renderTarget(
    OITRenderPass *self) {
  return self->renderTarget;
}

//  writes the data member QRhiTextureRenderTarget *
//      OITRenderPass::renderTarget
extern "C" Q_DECL_EXPORT
void ritual_set_13OITRenderPass12renderTarget(
    OITRenderPass *self,
    QRhiTextureRenderTarget *value) {
  self->renderTarget = value;
}

//  reads the data member quint32 OITRenderPass::reportedNodeCount
extern "C" Q_DECL_EXPORT
quint32 ritual_get_13OITRenderPass17reportedNodeCount(OITRenderPass *self) {
  return self->reportedNodeCount;
}

//  writes the data member quint32 OITRenderPass::reportedNodeCount
extern "C" Q_DECL_EXPORT
void ritual_set_13OITRenderPass17reportedNodeCount(
    OITRenderPass *self,
    quint32 value) {
  self->reportedNodeCount = value;
}

//  reads the data member quint32 OITRenderPass::currentNodeCount
extern "C" Q_DECL_EXPORT
quint32 ritual_get_13OITRenderPass16currentNodeCount(OITRenderPass *self) {
  return self->currentNodeCount;
}

//  writes the data member quint32 OITRenderPass::currentNodeCount
extern "C" Q_DECL_EXPORT
void ritual_set_13OITRenderPass16currentNodeCount(
    OITRenderPass *self,
    quint32 value) {
  self->currentNodeCount = value;
}

//  reads the data member QList<QRhiReadbackResult *> OITRenderPass::results
extern "C" Q_DECL_EXPORT
QList<QRhiReadbackResult *> *ritual_get_13OITRenderPass7results(
    OITRenderPass *self) {
  return &self->results;
}

//  writes the data member QList<QRhiReadbackResult *> OITRenderPass::results
extern "C" Q_DECL_EXPORT
void ritual_set_13OITRenderPass7results(
    OITRenderPass *self,
    const QList<QRhiReadbackResult *> *value) {
  self->results = *value;
}

//  reads the data member QRhiResourceUpdateBatch * OITRenderPass::rub
extern "C" Q_DECL_EXPORT
QRhiResourceUpdateBatch *ritual_get_13OITRenderPass3rub(
    OITRenderPass *self) {
  return self->rub;
}

//  writes the data member QRhiResourceUpdateBatch * OITRenderPass::rub
extern "C" Q_DECL_EXPORT
void ritual_set_13OITRenderPass3rub(
    OITRenderPass *self,
    QRhiResourceUpdateBatch *value) {
  self->rub = value;
}
