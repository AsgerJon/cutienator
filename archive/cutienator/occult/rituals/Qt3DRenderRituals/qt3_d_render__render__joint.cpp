//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/joint_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/joint_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/sqt_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qmatrix4x4.h>
#include <QtCore/qstring.h>
#include <QtGui/qvectornd.h>
#include <QtGui/qquaternion.h>
#include <QtCore/QList>

//  Qt3DRender::Render::Joint::Joint()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Joint *ritual_ZN10Qt3DRender6Render5JointC1Ev() {
  return new Qt3DRender::Render::Joint();
}

//  void Qt3DRender::Render::Joint::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render5Joint7cleanupEv(
    Qt3DRender::Render::Joint *self) {
  self->cleanup();
}

//  void Qt3DRender::Render::Joint::syncFromFrontEnd(const Qt3DCore::QNode
//      *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render5Joint16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::Joint *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->syncFromFrontEnd(frontEnd, firstTime);
}

//  Qt3DCore::Sqt Qt3DRender::Render::Joint::localPose() const
extern "C" Q_DECL_EXPORT
Qt3DCore::Sqt *ritual_ZNK10Qt3DRender6Render5Joint9localPoseEv(
    const Qt3DRender::Render::Joint *self) {
  return new Qt3DCore::Sqt(self->localPose());
}

//  QMatrix4x4 Qt3DRender::Render::Joint::inverseBindMatrix() const
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_ZNK10Qt3DRender6Render5Joint17inverseBindMatrixEv(
    const Qt3DRender::Render::Joint *self) {
  return new QMatrix4x4(self->inverseBindMatrix());
}

//  QString Qt3DRender::Render::Joint::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10Qt3DRender6Render5Joint4nameEv(
    const Qt3DRender::Render::Joint *self) {
  return new QString(self->name());
}

//  QList<Qt3DCore::QNodeId> Qt3DRender::Render::Joint::childJointIds() const
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_ZNK10Qt3DRender6Render5Joint13childJointIdsEv(
    const Qt3DRender::Render::Joint *self) {
  return new QList<Qt3DCore::QNodeId>(self->childJointIds());
}

//  QVector3D Qt3DRender::Render::Joint::translation() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK10Qt3DRender6Render5Joint11translationEv(
    const Qt3DRender::Render::Joint *self) {
  return new QVector3D(self->translation());
}

//  QQuaternion Qt3DRender::Render::Joint::rotation() const
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_ZNK10Qt3DRender6Render5Joint8rotationEv(
    const Qt3DRender::Render::Joint *self) {
  return new QQuaternion(self->rotation());
}

//  QVector3D Qt3DRender::Render::Joint::scale() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK10Qt3DRender6Render5Joint5scaleEv(
    const Qt3DRender::Render::Joint *self) {
  return new QVector3D(self->scale());
}

//  void Qt3DRender::Render::Joint::setOwningSkeleton(HSkeleton
//      skeletonHandle)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render5Joint17setOwningSkeletonEN8Qt3DCore7QHandleINS0_8SkeletonEEE(
    Qt3DRender::Render::Joint *self,
    const Qt3DRender::Render::HSkeleton *skeletonHandle) {
  self->setOwningSkeleton(*skeletonHandle);
}

//  HSkeleton Qt3DRender::Render::Joint::owningSkeleton() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::HSkeleton *ritual_ZNK10Qt3DRender6Render5Joint14owningSkeletonEv(
    const Qt3DRender::Render::Joint *self) {
  return new Qt3DRender::Render::HSkeleton(self->owningSkeleton());
}

//  void Qt3DRender::Render::Joint::setJointManager(JointManager
//      *jointManager)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render5Joint15setJointManagerEPNS0_12JointManagerE(
    Qt3DRender::Render::Joint *self,
    Qt3DRender::Render::JointManager *jointManager) {
  self->setJointManager(jointManager);
}

//  JointManager *Qt3DRender::Render::Joint::jointManager() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::JointManager *ritual_ZNK10Qt3DRender6Render5Joint12jointManagerEv(
    const Qt3DRender::Render::Joint *self) {
  return self->jointManager();
}

//  void Qt3DRender::Render::Joint::setSkeletonManager(SkeletonManager
//      *skeletonManager)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render5Joint18setSkeletonManagerEPNS0_15SkeletonManagerE(
    Qt3DRender::Render::Joint *self,
    Qt3DRender::Render::SkeletonManager *skeletonManager) {
  self->setSkeletonManager(skeletonManager);
}

//  SkeletonManager *Qt3DRender::Render::Joint::skeletonManager() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::SkeletonManager *ritual_ZNK10Qt3DRender6Render5Joint15skeletonManagerEv(
    const Qt3DRender::Render::Joint *self) {
  return self->skeletonManager();
}

//  void Qt3DRender::Render::Joint::syncFromFrontEnd(const Qt3DCore::QNode
//      *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render5Joint16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::Joint *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->Qt3DRender::Render::Joint::syncFromFrontEnd(frontEnd, firstTime);
}

//  a QList<Qt3DCore::QNodeId> a ritual of Qt3DRender::Render::Joint gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Render_Joint__QList_Qt3DCore_QNodeId(
    QList<Qt3DCore::QNodeId> *self) {
  delete self;
}

//  a Qt3DRender::Render::HSkeleton a ritual of Qt3DRender::Render::Joint
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Render_Joint__Qt3DRender_Render_HSkeleton(
    Qt3DRender::Render::HSkeleton *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>

//  reads the data member QMatrix4x4
//      Qt3DRender::Render::Joint::m_inverseBindMatrix
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_10Qt3DRender6Render5Joint19m_inverseBindMatrix(
    Qt3DRender::Render::Joint *self) {
  return &self->m_inverseBindMatrix;
}

//  writes the data member QMatrix4x4
//      Qt3DRender::Render::Joint::m_inverseBindMatrix
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render5Joint19m_inverseBindMatrix(
    Qt3DRender::Render::Joint *self,
    const QMatrix4x4 *value) {
  self->m_inverseBindMatrix = *value;
}

//  reads the data member Qt3DCore::Sqt
//      Qt3DRender::Render::Joint::m_localPose
extern "C" Q_DECL_EXPORT
Qt3DCore::Sqt *ritual_get_10Qt3DRender6Render5Joint11m_localPose(
    Qt3DRender::Render::Joint *self) {
  return &self->m_localPose;
}

//  writes the data member Qt3DCore::Sqt
//      Qt3DRender::Render::Joint::m_localPose
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render5Joint11m_localPose(
    Qt3DRender::Render::Joint *self,
    const Qt3DCore::Sqt *value) {
  self->m_localPose = *value;
}

//  reads the data member QList<Qt3DCore::QNodeId>
//      Qt3DRender::Render::Joint::m_childJointIds
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_get_10Qt3DRender6Render5Joint15m_childJointIds(
    Qt3DRender::Render::Joint *self) {
  return &self->m_childJointIds;
}

//  writes the data member QList<Qt3DCore::QNodeId>
//      Qt3DRender::Render::Joint::m_childJointIds
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render5Joint15m_childJointIds(
    Qt3DRender::Render::Joint *self,
    const QList<Qt3DCore::QNodeId> *value) {
  self->m_childJointIds = *value;
}

//  reads the data member QString Qt3DRender::Render::Joint::m_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_10Qt3DRender6Render5Joint6m_name(
    Qt3DRender::Render::Joint *self) {
  return new QString(self->m_name);
}

//  writes the data member QString Qt3DRender::Render::Joint::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render5Joint6m_name(
    Qt3DRender::Render::Joint *self,
    const QString *value) {
  self->m_name = *value;
}

//  reads the data member JointManager *
//      Qt3DRender::Render::Joint::m_jointManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::JointManager *ritual_get_10Qt3DRender6Render5Joint14m_jointManager(
    Qt3DRender::Render::Joint *self) {
  return self->m_jointManager;
}

//  writes the data member JointManager *
//      Qt3DRender::Render::Joint::m_jointManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render5Joint14m_jointManager(
    Qt3DRender::Render::Joint *self,
    Qt3DRender::Render::JointManager *value) {
  self->m_jointManager = value;
}

//  reads the data member SkeletonManager *
//      Qt3DRender::Render::Joint::m_skeletonManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::SkeletonManager *ritual_get_10Qt3DRender6Render5Joint17m_skeletonManager(
    Qt3DRender::Render::Joint *self) {
  return self->m_skeletonManager;
}

//  writes the data member SkeletonManager *
//      Qt3DRender::Render::Joint::m_skeletonManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render5Joint17m_skeletonManager(
    Qt3DRender::Render::Joint *self,
    Qt3DRender::Render::SkeletonManager *value) {
  self->m_skeletonManager = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::Joint, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_Joint() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::Joint>());
}
