//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderpass_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void NormalPass::renderPrep(QSSGRenderer &renderer, QSSGLayerRenderData
//      &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN10NormalPass10renderPrepER12QSSGRendererR19QSSGLayerRenderData(
    NormalPass *self,
    QSSGRenderer *renderer,
    QSSGLayerRenderData *data) {
  self->renderPrep(*renderer, *data);
}

//  void NormalPass::renderPass(QSSGRenderer &renderer)
extern "C" Q_DECL_EXPORT
void ritual_ZN10NormalPass10renderPassER12QSSGRenderer(
    NormalPass *self,
    QSSGRenderer *renderer) {
  self->renderPass(*renderer);
}

//  Type NormalPass::passType() const
extern "C" Q_DECL_EXPORT
QSSGRenderPass::Type ritual_ZNK10NormalPass8passTypeEv(
    const NormalPass *self) {
  return self->passType();
}

//  void NormalPass::resetForFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN10NormalPass13resetForFrameEv(NormalPass *self) {
  self->resetForFrame();
}

//  NormalPass::~NormalPass()
extern "C" Q_DECL_EXPORT
void ritual_ZN10NormalPassD1Ev(NormalPass *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h>
#include <QtQuick3DRuntimeRender/ssg/qssgrhicontext.h>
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

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderpass.cpp, line 52, as _ZN14QSSGRenderPassD1Ev
inline QSSGRenderPass::~QSSGRenderPass()
{

}

//  -----------------------------------------------------------------------

//  NormalPass::NormalPass()
extern "C" Q_DECL_EXPORT
NormalPass *ritual_ZN10NormalPassC1Ev() {
  return new NormalPass();
}

//  NormalPass::NormalPass(const NormalPass &other)
extern "C" Q_DECL_EXPORT
NormalPass *ritual_ZN10NormalPassC1ERKS_(const NormalPass *other) {
  return new NormalPass(*other);
}

//  reads the data member QSSGRenderableObjectList
//      NormalPass::sortedOpaqueObjects
extern "C" Q_DECL_EXPORT
QList<QSSGRenderableObjectHandle> *ritual_get_10NormalPass19sortedOpaqueObjects(
    NormalPass *self) {
  return &self->sortedOpaqueObjects;
}

//  writes the data member QSSGRenderableObjectList
//      NormalPass::sortedOpaqueObjects
extern "C" Q_DECL_EXPORT
void ritual_set_10NormalPass19sortedOpaqueObjects(
    NormalPass *self,
    const QList<QSSGRenderableObjectHandle> *value) {
  self->sortedOpaqueObjects = *value;
}

//  reads the data member QSSGRhiGraphicsPipelineState NormalPass::ps
extern "C" Q_DECL_EXPORT
QSSGRhiGraphicsPipelineState *ritual_get_10NormalPass2ps(NormalPass *self) {
  return &self->ps;
}

//  writes the data member QSSGRhiGraphicsPipelineState NormalPass::ps
extern "C" Q_DECL_EXPORT
void ritual_set_10NormalPass2ps(
    NormalPass *self,
    const QSSGRhiGraphicsPipelineState *value) {
  self->ps = *value;
}

//  reads the data member QSSGRhiRenderableTexture *
//      NormalPass::normalTexture
extern "C" Q_DECL_EXPORT
QSSGRhiRenderableTexture *ritual_get_10NormalPass13normalTexture(
    NormalPass *self) {
  return self->normalTexture;
}

//  writes the data member QSSGRhiRenderableTexture *
//      NormalPass::normalTexture
extern "C" Q_DECL_EXPORT
void ritual_set_10NormalPass13normalTexture(
    NormalPass *self,
    QSSGRhiRenderableTexture *value) {
  self->normalTexture = value;
}

//  reads the data member QSSGRhiRenderableTexture * NormalPass::depthBuffer
extern "C" Q_DECL_EXPORT
QSSGRhiRenderableTexture *ritual_get_10NormalPass11depthBuffer(
    NormalPass *self) {
  return self->depthBuffer;
}

//  writes the data member QSSGRhiRenderableTexture * NormalPass::depthBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_10NormalPass11depthBuffer(
    NormalPass *self,
    QSSGRhiRenderableTexture *value) {
  self->depthBuffer = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of NormalPass, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_NormalPass() {
  return new QMetaType(QMetaType::fromType<NormalPass>());
}
