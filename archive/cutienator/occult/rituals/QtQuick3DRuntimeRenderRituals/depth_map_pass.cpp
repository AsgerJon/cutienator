//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderpass_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void DepthMapPass::renderPrep(QSSGRenderer &renderer, QSSGLayerRenderData
//      &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN12DepthMapPass10renderPrepER12QSSGRendererR19QSSGLayerRenderData(
    DepthMapPass *self,
    QSSGRenderer *renderer,
    QSSGLayerRenderData *data) {
  self->renderPrep(*renderer, *data);
}

//  void DepthMapPass::renderPass(QSSGRenderer &renderer)
extern "C" Q_DECL_EXPORT
void ritual_ZN12DepthMapPass10renderPassER12QSSGRenderer(
    DepthMapPass *self,
    QSSGRenderer *renderer) {
  self->renderPass(*renderer);
}

//  Type DepthMapPass::passType() const
extern "C" Q_DECL_EXPORT
QSSGRenderPass::Type ritual_ZNK12DepthMapPass8passTypeEv(
    const DepthMapPass *self) {
  return self->passType();
}

//  void DepthMapPass::resetForFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN12DepthMapPass13resetForFrameEv(DepthMapPass *self) {
  self->resetForFrame();
}

//  void DepthMapPass::setMultisamplingEnabled(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN12DepthMapPass23setMultisamplingEnabledEb(
    DepthMapPass *self,
    bool enabled) {
  self->setMultisamplingEnabled(enabled);
}

//  bool DepthMapPass::isMultisamplingEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12DepthMapPass22isMultisamplingEnabledEv(
    const DepthMapPass *self) {
  return self->isMultisamplingEnabled();
}

//  DepthMapPass::~DepthMapPass()
extern "C" Q_DECL_EXPORT
void ritual_ZN12DepthMapPassD1Ev(DepthMapPass *self) {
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

//  DepthMapPass::DepthMapPass()
extern "C" Q_DECL_EXPORT
DepthMapPass *ritual_ZN12DepthMapPassC1Ev() {
  return new DepthMapPass();
}

//  DepthMapPass::DepthMapPass(const DepthMapPass &other)
extern "C" Q_DECL_EXPORT
DepthMapPass *ritual_ZN12DepthMapPassC1ERKS_(const DepthMapPass *other) {
  return new DepthMapPass(*other);
}

//  reads the data member QSSGRenderableObjectList
//      DepthMapPass::sortedOpaqueObjects
extern "C" Q_DECL_EXPORT
QList<QSSGRenderableObjectHandle> *ritual_get_12DepthMapPass19sortedOpaqueObjects(
    DepthMapPass *self) {
  return &self->sortedOpaqueObjects;
}

//  writes the data member QSSGRenderableObjectList
//      DepthMapPass::sortedOpaqueObjects
extern "C" Q_DECL_EXPORT
void ritual_set_12DepthMapPass19sortedOpaqueObjects(
    DepthMapPass *self,
    const QList<QSSGRenderableObjectHandle> *value) {
  self->sortedOpaqueObjects = *value;
}

//  reads the data member QSSGRenderableObjectList
//      DepthMapPass::sortedTransparentObjects
extern "C" Q_DECL_EXPORT
QList<QSSGRenderableObjectHandle> *ritual_get_12DepthMapPass24sortedTransparentObjects(
    DepthMapPass *self) {
  return &self->sortedTransparentObjects;
}

//  writes the data member QSSGRenderableObjectList
//      DepthMapPass::sortedTransparentObjects
extern "C" Q_DECL_EXPORT
void ritual_set_12DepthMapPass24sortedTransparentObjects(
    DepthMapPass *self,
    const QList<QSSGRenderableObjectHandle> *value) {
  self->sortedTransparentObjects = *value;
}

//  reads the data member QSSGRhiGraphicsPipelineState DepthMapPass::ps
extern "C" Q_DECL_EXPORT
QSSGRhiGraphicsPipelineState *ritual_get_12DepthMapPass2ps(
    DepthMapPass *self) {
  return &self->ps;
}

//  writes the data member QSSGRhiGraphicsPipelineState DepthMapPass::ps
extern "C" Q_DECL_EXPORT
void ritual_set_12DepthMapPass2ps(
    DepthMapPass *self,
    const QSSGRhiGraphicsPipelineState *value) {
  self->ps = *value;
}

//  reads the data member QSSGRhiRenderableTexture *
//      DepthMapPass::rhiDepthTexture
extern "C" Q_DECL_EXPORT
QSSGRhiRenderableTexture *ritual_get_12DepthMapPass15rhiDepthTexture(
    DepthMapPass *self) {
  return self->rhiDepthTexture;
}

//  writes the data member QSSGRhiRenderableTexture *
//      DepthMapPass::rhiDepthTexture
extern "C" Q_DECL_EXPORT
void ritual_set_12DepthMapPass15rhiDepthTexture(
    DepthMapPass *self,
    QSSGRhiRenderableTexture *value) {
  self->rhiDepthTexture = value;
}

//  reads the data member bool DepthMapPass::m_multisampling
extern "C" Q_DECL_EXPORT
bool ritual_get_12DepthMapPass15m_multisampling(DepthMapPass *self) {
  return self->m_multisampling;
}

//  writes the data member bool DepthMapPass::m_multisampling
extern "C" Q_DECL_EXPORT
void ritual_set_12DepthMapPass15m_multisampling(
    DepthMapPass *self,
    bool value) {
  self->m_multisampling = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DepthMapPass, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DepthMapPass() {
  return new QMetaType(QMetaType::fromType<DepthMapPass>());
}
