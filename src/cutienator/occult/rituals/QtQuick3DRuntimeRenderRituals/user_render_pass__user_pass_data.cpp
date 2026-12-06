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
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#include <QtCore/qvariant.h>
#include <QtGui/private/qrhi_p.h>
#include <QtQuick3DUtils/private/qquick3dprofiler_p.h>
#include <QtQuick3DUtils/private/qssgmesh_p.h>
#include <QtQuick3DUtils/private/qssgassert_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderableimage_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrendermesh_p.h>
#include <QtQuick3DRuntimeRender/private/qssguserrenderpassmanager_p.h>
#include <QtQuick3DUtils/private/qssgutils_p.h>
#include <QtQuick3DUtils/private/qssgassert_p.h>
#include <QtGui/qquaternion.h>
#include <memory>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtquick3d/src/runtimerender/qssgrhicontext.cpp, line 1841, as _ZN26QSSGRhiRenderableTextureV2D1Ev
inline QSSGRhiRenderableTextureV2::~QSSGRhiRenderableTextureV2()
{
    for (auto &tex : textures)
        tex->invalidate();
}
//  -----------------------------------------------------------------------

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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>

//  reads the data member QSSGRhiRenderableTextureV2Ptr
//      UserRenderPass::UserPassData::renderableTexture
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRhiRenderableTextureV2> *ritual_get_14UserRenderPass12UserPassData17renderableTexture(
    UserRenderPass::UserPassData *self) {
  return new std::shared_ptr<QSSGRhiRenderableTextureV2>(self->renderableTexture);
}

//  writes the data member QSSGRhiRenderableTextureV2Ptr
//      UserRenderPass::UserPassData::renderableTexture
extern "C" Q_DECL_EXPORT
void ritual_set_14UserRenderPass12UserPassData17renderableTexture(
    UserRenderPass::UserPassData *self,
    const std::shared_ptr<QSSGRhiRenderableTextureV2> *value) {
  self->renderableTexture = value ? *value : std::shared_ptr<QSSGRhiRenderableTextureV2>();
}

//  a std::shared_ptr<QSSGRhiRenderableTextureV2> Python holds (get)
extern "C" Q_DECL_EXPORT
QSSGRhiRenderableTextureV2 *ritual_get_UserRenderPass_UserPassData__ssp_QSSGRhiRenderableTextureV2(
    std::shared_ptr<QSSGRhiRenderableTextureV2> *self) {
  return self->get();
}

//  a std::shared_ptr<QSSGRhiRenderableTextureV2> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRhiRenderableTextureV2> *ritual_share_UserRenderPass_UserPassData__ssp_QSSGRhiRenderableTextureV2(
    QSSGRhiRenderableTextureV2 *self) {
  return new std::shared_ptr<QSSGRhiRenderableTextureV2>(self);
}

//  a std::shared_ptr<QSSGRhiRenderableTextureV2> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_UserRenderPass_UserPassData__ssp_QSSGRhiRenderableTextureV2(
    std::shared_ptr<QSSGRhiRenderableTextureV2> *self) {
  delete self;
}
