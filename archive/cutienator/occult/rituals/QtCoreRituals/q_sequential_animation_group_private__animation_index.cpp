//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qsequentialanimationgroup_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-30 (the hand fix): the rituals the cute class
//  calls that this file lacked are added at its end, under the heading of
//  that day: written by dev_tooling.RitualGenerator, with its probe compiled
//  as the summon compiles the file, which its probe of every part at once
//  refused. Kept as it is when the generator runs again.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(animation)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qsequentialanimationgroup_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSequentialAnimationGroupPrivate::AnimationIndex::AnimationIndex()
extern "C" Q_DECL_EXPORT
QSequentialAnimationGroupPrivate::AnimationIndex *ritual_ZN32QSequentialAnimationGroupPrivate14AnimationIndexC1Ev() {
  return new QSequentialAnimationGroupPrivate::AnimationIndex();
}

//  QSequentialAnimationGroupPrivate::AnimationIndex::~AnimationIndex()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QSequentialAnimationGroupPrivate14AnimationIndexD1Ev(
    QSequentialAnimationGroupPrivate::AnimationIndex *self) {
  delete self;
}

#endif  // QT_CONFIG(animation)

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

#if QT_CONFIG(animation)
#if QT_CONFIG(animation)

//  reads the data member int
//      QSequentialAnimationGroupPrivate::AnimationIndex::index
extern "C" Q_DECL_EXPORT
int ritual_get_32QSequentialAnimationGroupPrivate14AnimationIndex5index(
    QSequentialAnimationGroupPrivate::AnimationIndex *self) {
  return self->index;
}

//  writes the data member int
//      QSequentialAnimationGroupPrivate::AnimationIndex::index
extern "C" Q_DECL_EXPORT
void ritual_set_32QSequentialAnimationGroupPrivate14AnimationIndex5index(
    QSequentialAnimationGroupPrivate::AnimationIndex *self,
    int value) {
  self->index = value;
}

//  reads the data member int
//      QSequentialAnimationGroupPrivate::AnimationIndex::timeOffset
extern "C" Q_DECL_EXPORT
int ritual_get_32QSequentialAnimationGroupPrivate14AnimationIndex10timeOffset(
    QSequentialAnimationGroupPrivate::AnimationIndex *self) {
  return self->timeOffset;
}

//  writes the data member int
//      QSequentialAnimationGroupPrivate::AnimationIndex::timeOffset
extern "C" Q_DECL_EXPORT
void ritual_set_32QSequentialAnimationGroupPrivate14AnimationIndex10timeOffset(
    QSequentialAnimationGroupPrivate::AnimationIndex *self,
    int value) {
  self->timeOffset = value;
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(animation)
#if QT_CONFIG(animation)

//  the QMetaType of QSequentialAnimationGroupPrivate::AnimationIndex, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSequentialAnimationGroupPrivate_AnimationIndex() {
  return new QMetaType(QMetaType::fromType<QSequentialAnimationGroupPrivate::AnimationIndex>());
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)
