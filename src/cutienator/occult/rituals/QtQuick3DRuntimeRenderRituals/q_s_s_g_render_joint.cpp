//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderjoint_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderjoint_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderJoint::QSSGRenderJoint()
extern "C" Q_DECL_EXPORT
QSSGRenderJoint *ritual_ZN15QSSGRenderJointC1Ev() {
  return new QSSGRenderJoint();
}

//  QSSGRenderJoint::~QSSGRenderJoint()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSSGRenderJointD1Ev(QSSGRenderJoint *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int QSSGRenderJoint::index
extern "C" Q_DECL_EXPORT
int ritual_get_15QSSGRenderJoint5index(QSSGRenderJoint *self) {
  return self->index;
}

//  writes the data member int QSSGRenderJoint::index
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderJoint5index(QSSGRenderJoint *self, int value) {
  self->index = value;
}

//  reads the data member QSSGRenderSkeleton * QSSGRenderJoint::skeletonRoot
extern "C" Q_DECL_EXPORT
QSSGRenderSkeleton *ritual_get_15QSSGRenderJoint12skeletonRoot(
    QSSGRenderJoint *self) {
  return self->skeletonRoot;
}

//  writes the data member QSSGRenderSkeleton * QSSGRenderJoint::skeletonRoot
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderJoint12skeletonRoot(
    QSSGRenderJoint *self,
    QSSGRenderSkeleton *value) {
  self->skeletonRoot = value;
}
