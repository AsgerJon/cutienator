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

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderpass.cpp, line 1403, as _ZN17SkyboxCubeMapPass13resetForFrameEv
inline void SkyboxCubeMapPass::resetForFrame()
{
    ps = {};
    layer = nullptr;
}
//  -----------------------------------------------------------------------

//  Type SkyboxCubeMapPass::passType() const
extern "C" Q_DECL_EXPORT
QSSGRenderPass::Type ritual_ZNK17SkyboxCubeMapPass8passTypeEv(
    const SkyboxCubeMapPass *self) {
  return self->passType();
}

//  void SkyboxCubeMapPass::resetForFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN17SkyboxCubeMapPass13resetForFrameEv(SkyboxCubeMapPass *self) {
  self->resetForFrame();
}

//  SkyboxCubeMapPass::~SkyboxCubeMapPass()
extern "C" Q_DECL_EXPORT
void ritual_ZN17SkyboxCubeMapPassD1Ev(SkyboxCubeMapPass *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrhicontext.h>

//  reads the data member QSSGRenderLayer * SkyboxCubeMapPass::layer
extern "C" Q_DECL_EXPORT
QSSGRenderLayer *ritual_get_17SkyboxCubeMapPass5layer(
    SkyboxCubeMapPass *self) {
  return self->layer;
}

//  writes the data member QSSGRenderLayer * SkyboxCubeMapPass::layer
extern "C" Q_DECL_EXPORT
void ritual_set_17SkyboxCubeMapPass5layer(
    SkyboxCubeMapPass *self,
    QSSGRenderLayer *value) {
  self->layer = value;
}

//  reads the data member QRhiRenderPassDescriptor *
//      SkyboxCubeMapPass::rpDesc
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_get_17SkyboxCubeMapPass6rpDesc(
    SkyboxCubeMapPass *self) {
  return self->rpDesc;
}

//  writes the data member QRhiRenderPassDescriptor *
//      SkyboxCubeMapPass::rpDesc
extern "C" Q_DECL_EXPORT
void ritual_set_17SkyboxCubeMapPass6rpDesc(
    SkyboxCubeMapPass *self,
    QRhiRenderPassDescriptor *value) {
  self->rpDesc = value;
}

//  reads the data member QSSGRhiGraphicsPipelineState SkyboxCubeMapPass::ps
extern "C" Q_DECL_EXPORT
QSSGRhiGraphicsPipelineState *ritual_get_17SkyboxCubeMapPass2ps(
    SkyboxCubeMapPass *self) {
  return &self->ps;
}

//  writes the data member QSSGRhiGraphicsPipelineState SkyboxCubeMapPass::ps
extern "C" Q_DECL_EXPORT
void ritual_set_17SkyboxCubeMapPass2ps(
    SkyboxCubeMapPass *self,
    const QSSGRhiGraphicsPipelineState *value) {
  self->ps = *value;
}

//  reads the data member bool SkyboxCubeMapPass::skipTonemapping
extern "C" Q_DECL_EXPORT
bool ritual_get_17SkyboxCubeMapPass15skipTonemapping(
    SkyboxCubeMapPass *self) {
  return self->skipTonemapping;
}

//  writes the data member bool SkyboxCubeMapPass::skipTonemapping
extern "C" Q_DECL_EXPORT
void ritual_set_17SkyboxCubeMapPass15skipTonemapping(
    SkyboxCubeMapPass *self,
    bool value) {
  self->skipTonemapping = value;
}
