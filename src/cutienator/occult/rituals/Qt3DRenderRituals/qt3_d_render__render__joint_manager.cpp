//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/managers_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/managers_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#include <QtCore/QList>

//  void Qt3DRender::Render::JointManager::addDirtyJoint(Qt3DCore::QNodeId
//      jointId)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12JointManager13addDirtyJointEN8Qt3DCore7QNodeIdE(
    Qt3DRender::Render::JointManager *self,
    const Qt3DCore::QNodeId *jointId) {
  self->addDirtyJoint(*jointId);
}

//  void Qt3DRender::Render::JointManager::removeDirtyJoint(Qt3DCore::QNodeId
//      jointId)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12JointManager16removeDirtyJointEN8Qt3DCore7QNodeIdE(
    Qt3DRender::Render::JointManager *self,
    const Qt3DCore::QNodeId *jointId) {
  self->removeDirtyJoint(*jointId);
}

//  QList<HJoint> Qt3DRender::Render::JointManager::dirtyJoints()
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::Render::HJoint> *ritual_ZN10Qt3DRender6Render12JointManager11dirtyJointsEv(
    Qt3DRender::Render::JointManager *self) {
  return new QList<Qt3DRender::Render::HJoint>(self->dirtyJoints());
}

//  a QList<Qt3DRender::Render::HJoint> a ritual of
//      Qt3DRender::Render::JointManager gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Render_JointManager__QList_Qt3DRender_Render_HJoint(
    QList<Qt3DRender::Render::HJoint> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::Render::JointManager::JointManager()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::JointManager *ritual_ZN10Qt3DRender6Render12JointManagerC1Ev() {
  return new Qt3DRender::Render::JointManager();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::JointManager, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_JointManager() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::JointManager>());
}
