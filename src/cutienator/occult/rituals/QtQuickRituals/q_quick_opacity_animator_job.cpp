//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickanimatorjob_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickanimatorjob_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickOpacityAnimatorJob::QQuickOpacityAnimatorJob()
extern "C" Q_DECL_EXPORT
QQuickOpacityAnimatorJob *ritual_ZN24QQuickOpacityAnimatorJobC1Ev() {
  return new QQuickOpacityAnimatorJob();
}

//  void QQuickOpacityAnimatorJob::invalidate()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickOpacityAnimatorJob10invalidateEv(
    QQuickOpacityAnimatorJob *self) {
  self->invalidate();
}

//  void QQuickOpacityAnimatorJob::updateCurrentTime(int time)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickOpacityAnimatorJob17updateCurrentTimeEi(
    QQuickOpacityAnimatorJob *self,
    int time) {
  self->updateCurrentTime(time);
}

//  void QQuickOpacityAnimatorJob::writeBack()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickOpacityAnimatorJob9writeBackEv(
    QQuickOpacityAnimatorJob *self) {
  self->writeBack();
}

//  void QQuickOpacityAnimatorJob::postSync()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickOpacityAnimatorJob8postSyncEv(
    QQuickOpacityAnimatorJob *self) {
  self->postSync();
}

//  void QQuickOpacityAnimatorJob::invalidate()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QQuickOpacityAnimatorJob10invalidateEv(
    QQuickOpacityAnimatorJob *self) {
  self->QQuickOpacityAnimatorJob::invalidate();
}

//  void QQuickOpacityAnimatorJob::updateCurrentTime(int time)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QQuickOpacityAnimatorJob17updateCurrentTimeEi(
    QQuickOpacityAnimatorJob *self,
    int time) {
  self->QQuickOpacityAnimatorJob::updateCurrentTime(time);
}

//  void QQuickOpacityAnimatorJob::writeBack()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QQuickOpacityAnimatorJob9writeBackEv(
    QQuickOpacityAnimatorJob *self) {
  self->QQuickOpacityAnimatorJob::writeBack();
}

//  void QQuickOpacityAnimatorJob::postSync()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QQuickOpacityAnimatorJob8postSyncEv(
    QQuickOpacityAnimatorJob *self) {
  self->QQuickOpacityAnimatorJob::postSync();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QSGOpacityNode *
//      QQuickOpacityAnimatorJob::m_opacityNode
extern "C" Q_DECL_EXPORT
QSGOpacityNode *ritual_get_24QQuickOpacityAnimatorJob13m_opacityNode(
    QQuickOpacityAnimatorJob *self) {
  return self->m_opacityNode;
}

//  writes the data member QSGOpacityNode *
//      QQuickOpacityAnimatorJob::m_opacityNode
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickOpacityAnimatorJob13m_opacityNode(
    QQuickOpacityAnimatorJob *self,
    QSGOpacityNode *value) {
  self->m_opacityNode = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickOpacityAnimatorJob, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickOpacityAnimatorJob() {
  return new QMetaType(QMetaType::fromType<QQuickOpacityAnimatorJob>());
}
