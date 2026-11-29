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

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderpass.cpp, line 2169, as _ZN16OITCompositePass13resetForFrameEv
inline void OITCompositePass::resetForFrame()
{
    ps = {};
    shaderFeatures = {};
    rhiAccumTexture = nullptr;
    rhiRevealageTexture = nullptr;
}
//  -----------------------------------------------------------------------

//  Type OITCompositePass::passType() const
extern "C" Q_DECL_EXPORT
QSSGRenderPass::Type ritual_ZNK16OITCompositePass8passTypeEv(
    const OITCompositePass *self) {
  return self->passType();
}

//  void OITCompositePass::resetForFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN16OITCompositePass13resetForFrameEv(OITCompositePass *self) {
  self->resetForFrame();
}

//  void OITCompositePass::setMethod(QSSGRenderLayer::OITMethod m)
extern "C" Q_DECL_EXPORT
void ritual_ZN16OITCompositePass9setMethodEN15QSSGRenderLayer9OITMethodE(
    OITCompositePass *self,
    QSSGRenderLayer::OITMethod m) {
  self->setMethod(m);
}

//  OITCompositePass::~OITCompositePass()
extern "C" Q_DECL_EXPORT
void ritual_ZN16OITCompositePassD1Ev(OITCompositePass *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrhicontext.h>
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadercache_p.h>

//  reads the data member QSSGRenderLayer::OITMethod OITCompositePass::method
extern "C" Q_DECL_EXPORT
QSSGRenderLayer::OITMethod ritual_get_16OITCompositePass6method(
    OITCompositePass *self) {
  return self->method;
}

//  writes the data member QSSGRenderLayer::OITMethod
//      OITCompositePass::method
extern "C" Q_DECL_EXPORT
void ritual_set_16OITCompositePass6method(
    OITCompositePass *self,
    QSSGRenderLayer::OITMethod value) {
  self->method = value;
}

//  reads the data member QRhiShaderResourceBindings *
//      OITCompositePass::compositeSrb
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_get_16OITCompositePass12compositeSrb(
    OITCompositePass *self) {
  return self->compositeSrb;
}

//  writes the data member QRhiShaderResourceBindings *
//      OITCompositePass::compositeSrb
extern "C" Q_DECL_EXPORT
void ritual_set_16OITCompositePass12compositeSrb(
    OITCompositePass *self,
    QRhiShaderResourceBindings *value) {
  self->compositeSrb = value;
}

//  reads the data member QSSGRhiGraphicsPipelineState OITCompositePass::ps
extern "C" Q_DECL_EXPORT
QSSGRhiGraphicsPipelineState *ritual_get_16OITCompositePass2ps(
    OITCompositePass *self) {
  return &self->ps;
}

//  writes the data member QSSGRhiGraphicsPipelineState OITCompositePass::ps
extern "C" Q_DECL_EXPORT
void ritual_set_16OITCompositePass2ps(
    OITCompositePass *self,
    const QSSGRhiGraphicsPipelineState *value) {
  self->ps = *value;
}

//  reads the data member QSSGShaderFeatures OITCompositePass::shaderFeatures
extern "C" Q_DECL_EXPORT
QSSGShaderFeatures *ritual_get_16OITCompositePass14shaderFeatures(
    OITCompositePass *self) {
  return &self->shaderFeatures;
}

//  writes the data member QSSGShaderFeatures
//      OITCompositePass::shaderFeatures
extern "C" Q_DECL_EXPORT
void ritual_set_16OITCompositePass14shaderFeatures(
    OITCompositePass *self,
    const QSSGShaderFeatures *value) {
  self->shaderFeatures = *value;
}
