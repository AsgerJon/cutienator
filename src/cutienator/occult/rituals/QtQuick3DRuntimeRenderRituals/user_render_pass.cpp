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

//  Type UserRenderPass::passType() const
extern "C" Q_DECL_EXPORT
QSSGRenderPass::Type ritual_ZNK14UserRenderPass8passTypeEv(
    const UserRenderPass *self) {
  return self->passType();
}

//  bool UserRenderPass::hasData() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14UserRenderPass7hasDataEv(const UserRenderPass *self) {
  return self->hasData();
}

//  UserRenderPass::~UserRenderPass()
extern "C" Q_DECL_EXPORT
void ritual_ZN14UserRenderPassD1Ev(UserRenderPass *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderuserpass_p.h>
#include <QtCore/qlist.h>

//  reads the data member QList<QSSGRenderUserPass *>
//      UserRenderPass::userPasses
extern "C" Q_DECL_EXPORT
QList<QSSGRenderUserPass *> *ritual_get_14UserRenderPass10userPasses(
    UserRenderPass *self) {
  return &self->userPasses;
}

//  writes the data member QList<QSSGRenderUserPass *>
//      UserRenderPass::userPasses
extern "C" Q_DECL_EXPORT
void ritual_set_14UserRenderPass10userPasses(
    UserRenderPass *self,
    const QList<QSSGRenderUserPass *> *value) {
  self->userPasses = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>

//  a std::shared_ptr<QSSGRhiRenderableTextureV2> Python holds (get)
extern "C" Q_DECL_EXPORT
QSSGRhiRenderableTextureV2 *ritual_get_UserRenderPass__ssp_QSSGRhiRenderableTextureV2(
    std::shared_ptr<QSSGRhiRenderableTextureV2> *self) {
  return self->get();
}

//  a std::shared_ptr<QSSGRhiRenderableTextureV2> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRhiRenderableTextureV2> *ritual_share_UserRenderPass__ssp_QSSGRhiRenderableTextureV2(
    QSSGRhiRenderableTextureV2 *self) {
  return new std::shared_ptr<QSSGRhiRenderableTextureV2>(self);
}

//  a std::shared_ptr<QSSGRhiRenderableTextureV2> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_UserRenderPass__ssp_QSSGRhiRenderableTextureV2(
    std::shared_ptr<QSSGRhiRenderableTextureV2> *self) {
  delete self;
}
