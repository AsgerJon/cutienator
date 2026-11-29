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

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderpass.cpp, line 499, as _ZN11SSAOMapPass13resetForFrameEv
inline void SSAOMapPass::resetForFrame()
{
    rhiDepthTexture = nullptr;
    rhiAoTexture = nullptr;
    camera = nullptr;
    ps = {};
    aoSettings = {};
}
//  -----------------------------------------------------------------------

//  Type SSAOMapPass::passType() const
extern "C" Q_DECL_EXPORT
QSSGRenderPass::Type ritual_ZNK11SSAOMapPass8passTypeEv(
    const SSAOMapPass *self) {
  return self->passType();
}

//  void SSAOMapPass::resetForFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN11SSAOMapPass13resetForFrameEv(SSAOMapPass *self) {
  self->resetForFrame();
}

//  SSAOMapPass::~SSAOMapPass()
extern "C" Q_DECL_EXPORT
void ritual_ZN11SSAOMapPassD1Ev(SSAOMapPass *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DUtils/QtQuick3DUtils>
#include <QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgaosettings_p.h>
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrhicontext.h>

//  reads the data member const QSSGRhiRenderableTexture *
//      SSAOMapPass::rhiDepthTexture
extern "C" Q_DECL_EXPORT
const QSSGRhiRenderableTexture *ritual_get_11SSAOMapPass15rhiDepthTexture(
    SSAOMapPass *self) {
  return self->rhiDepthTexture;
}

//  writes the data member const QSSGRhiRenderableTexture *
//      SSAOMapPass::rhiDepthTexture
extern "C" Q_DECL_EXPORT
void ritual_set_11SSAOMapPass15rhiDepthTexture(
    SSAOMapPass *self,
    const QSSGRhiRenderableTexture *value) {
  self->rhiDepthTexture = value;
}

//  reads the data member const QSSGRenderCamera * SSAOMapPass::camera
extern "C" Q_DECL_EXPORT
const QSSGRenderCamera *ritual_get_11SSAOMapPass6camera(SSAOMapPass *self) {
  return self->camera;
}

//  writes the data member const QSSGRenderCamera * SSAOMapPass::camera
extern "C" Q_DECL_EXPORT
void ritual_set_11SSAOMapPass6camera(
    SSAOMapPass *self,
    const QSSGRenderCamera *value) {
  self->camera = value;
}

//  reads the data member QSSGAmbientOcclusionSettings
//      SSAOMapPass::aoSettings
extern "C" Q_DECL_EXPORT
QSSGAmbientOcclusionSettings *ritual_get_11SSAOMapPass10aoSettings(
    SSAOMapPass *self) {
  return &self->aoSettings;
}

//  writes the data member QSSGAmbientOcclusionSettings
//      SSAOMapPass::aoSettings
extern "C" Q_DECL_EXPORT
void ritual_set_11SSAOMapPass10aoSettings(
    SSAOMapPass *self,
    const QSSGAmbientOcclusionSettings *value) {
  self->aoSettings = *value;
}

//  reads the data member QSSGRhiGraphicsPipelineState SSAOMapPass::ps
extern "C" Q_DECL_EXPORT
QSSGRhiGraphicsPipelineState *ritual_get_11SSAOMapPass2ps(
    SSAOMapPass *self) {
  return &self->ps;
}

//  writes the data member QSSGRhiGraphicsPipelineState SSAOMapPass::ps
extern "C" Q_DECL_EXPORT
void ritual_set_11SSAOMapPass2ps(
    SSAOMapPass *self,
    const QSSGRhiGraphicsPipelineState *value) {
  self->ps = *value;
}

//  reads the data member QSSGRhiRenderableTexture *
//      SSAOMapPass::rhiAoTexture
extern "C" Q_DECL_EXPORT
QSSGRhiRenderableTexture *ritual_get_11SSAOMapPass12rhiAoTexture(
    SSAOMapPass *self) {
  return self->rhiAoTexture;
}

//  writes the data member QSSGRhiRenderableTexture *
//      SSAOMapPass::rhiAoTexture
extern "C" Q_DECL_EXPORT
void ritual_set_11SSAOMapPass12rhiAoTexture(
    SSAOMapPass *self,
    QSSGRhiRenderableTexture *value) {
  self->rhiAoTexture = value;
}
