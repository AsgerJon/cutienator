//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/animationutils_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/animationutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#include <QtCore/qvariant.h>

//  Qt3DAnimation::Animation::AnimationRecord::TargetChange::TargetChange(Qt3
//      DCore::QNodeId id, const char *name, QVariant v)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::AnimationRecord::TargetChange *ritual_ZN13Qt3DAnimation9Animation15AnimationRecord12TargetChangeC1EN8Qt3DCore7QNodeIdEPKc8QVariant(
    const Qt3DCore::QNodeId *id,
    const char *name,
    const QVariant *v) {
  return new Qt3DAnimation::Animation::AnimationRecord::TargetChange(
      *id,
      name,
      *v);
}

//  Qt3DAnimation::Animation::AnimationRecord::TargetChange::~TargetChange()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation15AnimationRecord12TargetChangeD1Ev(
    Qt3DAnimation::Animation::AnimationRecord::TargetChange *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  Qt3DAnimation::Animation::AnimationRecord::TargetChange::TargetChange(con
//      st Qt3DAnimation::Animation::AnimationRecord::TargetChange &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::AnimationRecord::TargetChange *ritual_ZN13Qt3DAnimation9Animation15AnimationRecord12TargetChangeC1ERKS2_(
    const Qt3DAnimation::Animation::AnimationRecord::TargetChange *other) {
  return new Qt3DAnimation::Animation::AnimationRecord::TargetChange(*other);
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DAnimation::Animation::AnimationRecord::TargetChange::targetId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_13Qt3DAnimation9Animation15AnimationRecord12TargetChange8targetId(
    Qt3DAnimation::Animation::AnimationRecord::TargetChange *self) {
  return &self->targetId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DAnimation::Animation::AnimationRecord::TargetChange::targetId
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation15AnimationRecord12TargetChange8targetId(
    Qt3DAnimation::Animation::AnimationRecord::TargetChange *self,
    const Qt3DCore::QNodeId *value) {
  self->targetId = *value;
}

//  reads the data member const char *
//      Qt3DAnimation::Animation::AnimationRecord::TargetChange::propertyName
extern "C" Q_DECL_EXPORT
const char *ritual_get_13Qt3DAnimation9Animation15AnimationRecord12TargetChange12propertyName(
    Qt3DAnimation::Animation::AnimationRecord::TargetChange *self) {
  return self->propertyName;
}

//  writes the data member const char *
//      Qt3DAnimation::Animation::AnimationRecord::TargetChange::propertyName
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation15AnimationRecord12TargetChange12propertyName(
    Qt3DAnimation::Animation::AnimationRecord::TargetChange *self,
    const char *value) {
  self->propertyName = value;
}

//  reads the data member QVariant
//      Qt3DAnimation::Animation::AnimationRecord::TargetChange::value
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_13Qt3DAnimation9Animation15AnimationRecord12TargetChange5value(
    Qt3DAnimation::Animation::AnimationRecord::TargetChange *self) {
  return &self->value;
}

//  writes the data member QVariant
//      Qt3DAnimation::Animation::AnimationRecord::TargetChange::value
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation15AnimationRecord12TargetChange5value(
    Qt3DAnimation::Animation::AnimationRecord::TargetChange *self,
    const QVariant *value) {
  self->value = *value;
}

//  QList<Qt3DAnimation::Animation::AnimationRecord::TargetChange>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::Animation::AnimationRecord::TargetChange> *ritual_list_make_Qt3DAnimation__Animation__AnimationRecord__TargetChange() {
  return new QList<Qt3DAnimation::Animation::AnimationRecord::TargetChange>();
}

//  void QList<Qt3DAnimation::Animation::AnimationRecord::TargetChange>::appe
//      nd(const Qt3DAnimation::Animation::AnimationRecord::TargetChange
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DAnimation__Animation__AnimationRecord__TargetChange(
    QList<Qt3DAnimation::Animation::AnimationRecord::TargetChange> *self,
    const Qt3DAnimation::Animation::AnimationRecord::TargetChange *element) {
  self->append(*element);
}

//  qsizetype
//      QList<Qt3DAnimation::Animation::AnimationRecord::TargetChange>::size(
//      ) const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DAnimation__Animation__AnimationRecord__TargetChange(
    const QList<Qt3DAnimation::Animation::AnimationRecord::TargetChange> *self) {
  return self->size();
}

//  const Qt3DAnimation::Animation::AnimationRecord::TargetChange &QList<Qt3D
//      Animation::Animation::AnimationRecord::TargetChange>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::AnimationRecord::TargetChange *ritual_list_at_Qt3DAnimation__Animation__AnimationRecord__TargetChange(
    const QList<Qt3DAnimation::Animation::AnimationRecord::TargetChange> *self,
    long long index) {
  return new Qt3DAnimation::Animation::AnimationRecord::TargetChange(self->at(index));
}

//  QList<Qt3DAnimation::Animation::AnimationRecord::TargetChange>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DAnimation__Animation__AnimationRecord__TargetChange(
    QList<Qt3DAnimation::Animation::AnimationRecord::TargetChange> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::Animation::AnimationRecord::TargetChange,
//      as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_Animation_AnimationRecord_TargetChange() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::Animation::AnimationRecord::TargetChange>());
}

//  the QMetaType of
//      QList<Qt3DAnimation::Animation::AnimationRecord::TargetChange>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DAnimation__Animation__AnimationRecord__TargetChange() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DAnimation::Animation::AnimationRecord::TargetChange>>());
}

//  the QMetaSequence of
//      QList<Qt3DAnimation::Animation::AnimationRecord::TargetChange>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DAnimation__Animation__AnimationRecord__TargetChange() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DAnimation::Animation::AnimationRecord::TargetChange>>());
}
