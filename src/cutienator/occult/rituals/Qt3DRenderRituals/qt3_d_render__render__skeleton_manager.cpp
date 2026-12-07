//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/managers_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/managers_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/QList>

//  void Qt3DRender::Render::SkeletonManager::addDirtySkeleton(DirtyFlag
//      dirtyFlag, HSkeleton skeletonHandle)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render15SkeletonManager16addDirtySkeletonENS1_9DirtyFlagEN8Qt3DCore7QHandleINS0_8SkeletonEEE(
    Qt3DRender::Render::SkeletonManager *self,
    Qt3DRender::Render::SkeletonManager::DirtyFlag dirtyFlag,
    const Qt3DRender::Render::HSkeleton *skeletonHandle) {
  self->addDirtySkeleton(dirtyFlag, *skeletonHandle);
}

//  QList<HSkeleton>
//      Qt3DRender::Render::SkeletonManager::takeDirtySkeletons(DirtyFlag
//      dirtyFlag)
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::Render::HSkeleton> *ritual_ZN10Qt3DRender6Render15SkeletonManager18takeDirtySkeletonsENS1_9DirtyFlagE(
    Qt3DRender::Render::SkeletonManager *self,
    Qt3DRender::Render::SkeletonManager::DirtyFlag dirtyFlag) {
  return new QList<Qt3DRender::Render::HSkeleton>(
      self->takeDirtySkeletons(
          dirtyFlag));
}

//  a QList<Qt3DRender::Render::HSkeleton> a ritual of
//      Qt3DRender::Render::SkeletonManager gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Render_SkeletonManager__QList_Qt3DRender_Render_HSkeleton(
    QList<Qt3DRender::Render::HSkeleton> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::Render::SkeletonManager::SkeletonManager()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::SkeletonManager *ritual_ZN10Qt3DRender6Render15SkeletonManagerC1Ev() {
  return new Qt3DRender::Render::SkeletonManager();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::SkeletonManager, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_SkeletonManager() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::SkeletonManager>());
}
