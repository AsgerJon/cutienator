//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h>
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrhicontext.h>
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h>
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadercache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qcolor.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  UserRenderPass::UserPassData::UserPassData()
extern "C" Q_DECL_EXPORT
UserRenderPass::UserPassData *ritual_ZN14UserRenderPass12UserPassDataC1Ev() {
  return new UserRenderPass::UserPassData();
}

//  reads the data member QSSGRhiGraphicsPipelineState
//      UserRenderPass::UserPassData::ps
extern "C" Q_DECL_EXPORT
QSSGRhiGraphicsPipelineState *ritual_get_14UserRenderPass12UserPassData2ps(
    UserRenderPass::UserPassData *self) {
  return &self->ps;
}

//  writes the data member QSSGRhiGraphicsPipelineState
//      UserRenderPass::UserPassData::ps
extern "C" Q_DECL_EXPORT
void ritual_set_14UserRenderPass12UserPassData2ps(
    UserRenderPass::UserPassData *self,
    const QSSGRhiGraphicsPipelineState *value) {
  self->ps = *value;
}

//  reads the data member QSSGRenderableObjectList
//      UserRenderPass::UserPassData::renderables
extern "C" Q_DECL_EXPORT
QList<QSSGRenderableObjectHandle> *ritual_get_14UserRenderPass12UserPassData11renderables(
    UserRenderPass::UserPassData *self) {
  return &self->renderables;
}

//  writes the data member QSSGRenderableObjectList
//      UserRenderPass::UserPassData::renderables
extern "C" Q_DECL_EXPORT
void ritual_set_14UserRenderPass12UserPassData11renderables(
    UserRenderPass::UserPassData *self,
    const QList<QSSGRenderableObjectHandle> *value) {
  self->renderables = *value;
}

//  reads the data member QSSGShaderDefineList
//      UserRenderPass::UserPassData::shaderDefines
extern "C" Q_DECL_EXPORT
QList<QSSGShaderDefine> *ritual_get_14UserRenderPass12UserPassData13shaderDefines(
    UserRenderPass::UserPassData *self) {
  return &self->shaderDefines;
}

//  writes the data member QSSGShaderDefineList
//      UserRenderPass::UserPassData::shaderDefines
extern "C" Q_DECL_EXPORT
void ritual_set_14UserRenderPass12UserPassData13shaderDefines(
    UserRenderPass::UserPassData *self,
    const QList<QSSGShaderDefine> *value) {
  self->shaderDefines = *value;
}

//  reads the data member QColor UserRenderPass::UserPassData::clearColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_14UserRenderPass12UserPassData10clearColor(
    UserRenderPass::UserPassData *self) {
  return &self->clearColor;
}

//  writes the data member QColor UserRenderPass::UserPassData::clearColor
extern "C" Q_DECL_EXPORT
void ritual_set_14UserRenderPass12UserPassData10clearColor(
    UserRenderPass::UserPassData *self,
    const QColor *value) {
  self->clearColor = *value;
}

//  reads the data member QRhiDepthStencilClearValue
//      UserRenderPass::UserPassData::depthStencilClearValue
extern "C" Q_DECL_EXPORT
QRhiDepthStencilClearValue *ritual_get_14UserRenderPass12UserPassData22depthStencilClearValue(
    UserRenderPass::UserPassData *self) {
  return &self->depthStencilClearValue;
}

//  writes the data member QRhiDepthStencilClearValue
//      UserRenderPass::UserPassData::depthStencilClearValue
extern "C" Q_DECL_EXPORT
void ritual_set_14UserRenderPass12UserPassData22depthStencilClearValue(
    UserRenderPass::UserPassData *self,
    const QRhiDepthStencilClearValue *value) {
  self->depthStencilClearValue = *value;
}

//  reads the data member qsizetype UserRenderPass::UserPassData::index
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_14UserRenderPass12UserPassData5index(
    UserRenderPass::UserPassData *self) {
  return self->index;
}

//  writes the data member qsizetype UserRenderPass::UserPassData::index
extern "C" Q_DECL_EXPORT
void ritual_set_14UserRenderPass12UserPassData5index(
    UserRenderPass::UserPassData *self,
    qsizetype value) {
  self->index = value;
}
