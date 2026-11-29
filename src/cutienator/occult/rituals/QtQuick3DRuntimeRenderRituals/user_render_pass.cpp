//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrendercontextcore.h>
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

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
