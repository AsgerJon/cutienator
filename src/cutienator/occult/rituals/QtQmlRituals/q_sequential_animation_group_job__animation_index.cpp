//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qsequentialanimationgroupjob_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#if QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qsequentialanimationgroupjob_p.h>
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
