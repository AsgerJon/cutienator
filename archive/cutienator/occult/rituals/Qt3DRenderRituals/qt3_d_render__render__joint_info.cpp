//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/skeletondata_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/skeletondata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Render::JointInfo::JointInfo()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::JointInfo *ritual_ZN10Qt3DRender6Render9JointInfoC1Ev() {
  return new Qt3DRender::Render::JointInfo();
}

//  Qt3DRender::Render::JointInfo::JointInfo(Joint *joint, int
//      parentJointIndex)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::JointInfo *ritual_ZN10Qt3DRender6Render9JointInfoC1EPNS0_5JointEi(
    Qt3DRender::Render::Joint *joint,
    int parentJointIndex) {
  return new Qt3DRender::Render::JointInfo(joint, parentJointIndex);
}

//  Qt3DRender::Render::JointInfo::~JointInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render9JointInfoD1Ev(
    Qt3DRender::Render::JointInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qmatrix4x4.h>

//  Qt3DRender::Render::JointInfo::JointInfo(const
//      Qt3DRender::Render::JointInfo &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::JointInfo *ritual_ZN10Qt3DRender6Render9JointInfoC1ERKS1_(
    const Qt3DRender::Render::JointInfo *other) {
  return new Qt3DRender::Render::JointInfo(*other);
}

//  reads the data member QMatrix4x4
//      Qt3DRender::Render::JointInfo::inverseBindPose
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_10Qt3DRender6Render9JointInfo15inverseBindPose(
    Qt3DRender::Render::JointInfo *self) {
  return &self->inverseBindPose;
}

//  writes the data member QMatrix4x4
//      Qt3DRender::Render::JointInfo::inverseBindPose
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render9JointInfo15inverseBindPose(
    Qt3DRender::Render::JointInfo *self,
    const QMatrix4x4 *value) {
  self->inverseBindPose = *value;
}

//  reads the data member QMatrix4x4
//      Qt3DRender::Render::JointInfo::globalPose
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_10Qt3DRender6Render9JointInfo10globalPose(
    Qt3DRender::Render::JointInfo *self) {
  return &self->globalPose;
}

//  writes the data member QMatrix4x4
//      Qt3DRender::Render::JointInfo::globalPose
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render9JointInfo10globalPose(
    Qt3DRender::Render::JointInfo *self,
    const QMatrix4x4 *value) {
  self->globalPose = *value;
}

//  reads the data member int Qt3DRender::Render::JointInfo::parentIndex
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render9JointInfo11parentIndex(
    Qt3DRender::Render::JointInfo *self) {
  return self->parentIndex;
}

//  writes the data member int Qt3DRender::Render::JointInfo::parentIndex
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render9JointInfo11parentIndex(
    Qt3DRender::Render::JointInfo *self,
    int value) {
  self->parentIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<Qt3DRender::Render::JointInfo>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::Render::JointInfo> *ritual_list_make_Qt3DRender__Render__JointInfo() {
  return new QList<Qt3DRender::Render::JointInfo>();
}

//  void QList<Qt3DRender::Render::JointInfo>::append(const
//      Qt3DRender::Render::JointInfo &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DRender__Render__JointInfo(
    QList<Qt3DRender::Render::JointInfo> *self,
    const Qt3DRender::Render::JointInfo *element) {
  self->append(*element);
}

//  qsizetype QList<Qt3DRender::Render::JointInfo>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DRender__Render__JointInfo(
    const QList<Qt3DRender::Render::JointInfo> *self) {
  return self->size();
}

//  const Qt3DRender::Render::JointInfo
//      &QList<Qt3DRender::Render::JointInfo>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::JointInfo *ritual_list_at_Qt3DRender__Render__JointInfo(
    const QList<Qt3DRender::Render::JointInfo> *self,
    long long index) {
  return new Qt3DRender::Render::JointInfo(self->at(index));
}

//  QList<Qt3DRender::Render::JointInfo>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DRender__Render__JointInfo(
    QList<Qt3DRender::Render::JointInfo> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::JointInfo, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_JointInfo() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::JointInfo>());
}

//  the QMetaType of QList<Qt3DRender::Render::JointInfo>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DRender__Render__JointInfo() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DRender::Render::JointInfo>>());
}

//  the QMetaSequence of QList<Qt3DRender::Render::JointInfo>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DRender__Render__JointInfo() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DRender::Render::JointInfo>>());
}
