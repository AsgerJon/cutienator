//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qsequentialanimationgroupjob_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQml/private/qtqmlglobal_p.h>
#if QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qsequentialanimationgroupjob_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSequentialAnimationGroupJob::AnimationIndex::AnimationIndex()
extern "C" Q_DECL_EXPORT
QSequentialAnimationGroupJob::AnimationIndex *ritual_ZN28QSequentialAnimationGroupJob14AnimationIndexC1Ev() {
  return new QSequentialAnimationGroupJob::AnimationIndex();
}

//  reads the data member bool
//      QSequentialAnimationGroupJob::AnimationIndex::afterCurrent
extern "C" Q_DECL_EXPORT
bool ritual_get_28QSequentialAnimationGroupJob14AnimationIndex12afterCurrent(
    QSequentialAnimationGroupJob::AnimationIndex *self) {
  return self->afterCurrent;
}

//  writes the data member bool
//      QSequentialAnimationGroupJob::AnimationIndex::afterCurrent
extern "C" Q_DECL_EXPORT
void ritual_set_28QSequentialAnimationGroupJob14AnimationIndex12afterCurrent(
    QSequentialAnimationGroupJob::AnimationIndex *self,
    bool value) {
  self->afterCurrent = value;
}

//  reads the data member int
//      QSequentialAnimationGroupJob::AnimationIndex::timeOffset
extern "C" Q_DECL_EXPORT
int ritual_get_28QSequentialAnimationGroupJob14AnimationIndex10timeOffset(
    QSequentialAnimationGroupJob::AnimationIndex *self) {
  return self->timeOffset;
}

//  writes the data member int
//      QSequentialAnimationGroupJob::AnimationIndex::timeOffset
extern "C" Q_DECL_EXPORT
void ritual_set_28QSequentialAnimationGroupJob14AnimationIndex10timeOffset(
    QSequentialAnimationGroupJob::AnimationIndex *self,
    int value) {
  self->timeOffset = value;
}

//  reads the data member const QAbstractAnimationJob *
//      QSequentialAnimationGroupJob::AnimationIndex::animation
extern "C" Q_DECL_EXPORT
const QAbstractAnimationJob *ritual_get_28QSequentialAnimationGroupJob14AnimationIndex9animation(
    QSequentialAnimationGroupJob::AnimationIndex *self) {
  return self->animation;
}

//  writes the data member const QAbstractAnimationJob *
//      QSequentialAnimationGroupJob::AnimationIndex::animation
extern "C" Q_DECL_EXPORT
void ritual_set_28QSequentialAnimationGroupJob14AnimationIndex9animation(
    QSequentialAnimationGroupJob::AnimationIndex *self,
    const QAbstractAnimationJob *value) {
  self->animation = value;
}

#endif  // QT_CONFIG(qml_animation)
#endif  // QT_CONFIG(qml_animation)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)

//  QSequentialAnimationGroupJob::AnimationIndex::~AnimationIndex()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QSequentialAnimationGroupJob14AnimationIndexD1Ev(
    QSequentialAnimationGroupJob::AnimationIndex *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_animation)
#endif  // QT_CONFIG(qml_animation)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)

//  the QMetaType of QSequentialAnimationGroupJob::AnimationIndex, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSequentialAnimationGroupJob_AnimationIndex() {
  return new QMetaType(QMetaType::fromType<QSequentialAnimationGroupJob::AnimationIndex>());
}

#endif  // QT_CONFIG(qml_animation)
#endif  // QT_CONFIG(qml_animation)
