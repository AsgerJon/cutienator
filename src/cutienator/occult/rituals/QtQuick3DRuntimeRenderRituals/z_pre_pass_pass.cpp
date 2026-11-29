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

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderpass.cpp, line 422, as _ZN12ZPrePassPass13resetForFrameEv
inline void ZPrePassPass::resetForFrame()
{
    renderedDepthWriteObjects.clear();
    renderedOpaqueDepthPrepassObjects.clear();
    ps = {};
    active = false;
}
//  -----------------------------------------------------------------------

//  Type ZPrePassPass::passType() const
extern "C" Q_DECL_EXPORT
QSSGRenderPass::Type ritual_ZNK12ZPrePassPass8passTypeEv(
    const ZPrePassPass *self) {
  return self->passType();
}

//  void ZPrePassPass::resetForFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN12ZPrePassPass13resetForFrameEv(ZPrePassPass *self) {
  self->resetForFrame();
}

//  ZPrePassPass::~ZPrePassPass()
extern "C" Q_DECL_EXPORT
void ritual_ZN12ZPrePassPassD1Ev(ZPrePassPass *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h>
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrhicontext.h>
#include <QtCore/qlist.h>

//  reads the data member QSSGRenderableObjectList
//      ZPrePassPass::renderedDepthWriteObjects
extern "C" Q_DECL_EXPORT
QList<QSSGRenderableObjectHandle> *ritual_get_12ZPrePassPass25renderedDepthWriteObjects(
    ZPrePassPass *self) {
  return &self->renderedDepthWriteObjects;
}

//  writes the data member QSSGRenderableObjectList
//      ZPrePassPass::renderedDepthWriteObjects
extern "C" Q_DECL_EXPORT
void ritual_set_12ZPrePassPass25renderedDepthWriteObjects(
    ZPrePassPass *self,
    const QList<QSSGRenderableObjectHandle> *value) {
  self->renderedDepthWriteObjects = *value;
}

//  reads the data member QSSGRenderableObjectList
//      ZPrePassPass::renderedOpaqueDepthPrepassObjects
extern "C" Q_DECL_EXPORT
QList<QSSGRenderableObjectHandle> *ritual_get_12ZPrePassPass33renderedOpaqueDepthPrepassObjects(
    ZPrePassPass *self) {
  return &self->renderedOpaqueDepthPrepassObjects;
}

//  writes the data member QSSGRenderableObjectList
//      ZPrePassPass::renderedOpaqueDepthPrepassObjects
extern "C" Q_DECL_EXPORT
void ritual_set_12ZPrePassPass33renderedOpaqueDepthPrepassObjects(
    ZPrePassPass *self,
    const QList<QSSGRenderableObjectHandle> *value) {
  self->renderedOpaqueDepthPrepassObjects = *value;
}

//  reads the data member QSSGRhiGraphicsPipelineState ZPrePassPass::ps
extern "C" Q_DECL_EXPORT
QSSGRhiGraphicsPipelineState *ritual_get_12ZPrePassPass2ps(
    ZPrePassPass *self) {
  return &self->ps;
}

//  writes the data member QSSGRhiGraphicsPipelineState ZPrePassPass::ps
extern "C" Q_DECL_EXPORT
void ritual_set_12ZPrePassPass2ps(
    ZPrePassPass *self,
    const QSSGRhiGraphicsPipelineState *value) {
  self->ps = *value;
}

//  reads the data member bool ZPrePassPass::active
extern "C" Q_DECL_EXPORT
bool ritual_get_12ZPrePassPass6active(ZPrePassPass *self) {
  return self->active;
}

//  writes the data member bool ZPrePassPass::active
extern "C" Q_DECL_EXPORT
void ritual_set_12ZPrePassPass6active(ZPrePassPass *self, bool value) {
  self->active = value;
}
