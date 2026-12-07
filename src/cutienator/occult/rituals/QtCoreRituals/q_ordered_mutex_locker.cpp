//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qorderedmutexlocker_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(thread)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qorderedmutexlocker_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QOrderedMutexLocker::QOrderedMutexLocker(QBasicMutex *m1, QBasicMutex
//      *m2)
extern "C" Q_DECL_EXPORT
QOrderedMutexLocker *ritual_ZN19QOrderedMutexLockerC1EP11QBasicMutexS1_(
    QBasicMutex *m1,
    QBasicMutex *m2) {
  return new QOrderedMutexLocker(m1, m2);
}

//  void QOrderedMutexLocker::swap(QOrderedMutexLocker &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QOrderedMutexLocker4swapERS_(
    QOrderedMutexLocker *self,
    QOrderedMutexLocker *other) {
  self->swap(*other);
}

//  QOrderedMutexLocker &QOrderedMutexLocker::operator=(QOrderedMutexLocker
//      &&other)
extern "C" Q_DECL_EXPORT
QOrderedMutexLocker *ritual_ZN19QOrderedMutexLockeraSEOS_(
    QOrderedMutexLocker *self,
    QOrderedMutexLocker *other) {
  return &(self->operator=(std::move(*other)));
}

//  QOrderedMutexLocker::QOrderedMutexLocker(QOrderedMutexLocker &&other)
extern "C" Q_DECL_EXPORT
QOrderedMutexLocker *ritual_ZN19QOrderedMutexLockerC1EOS_(
    QOrderedMutexLocker *other) {
  return new QOrderedMutexLocker(std::move(*other));
}

//  QOrderedMutexLocker::~QOrderedMutexLocker()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QOrderedMutexLockerD1Ev(QOrderedMutexLocker *self) {
  delete self;
}

//  void QOrderedMutexLocker::relock()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QOrderedMutexLocker6relockEv(QOrderedMutexLocker *self) {
  self->relock();
}

//  void QOrderedMutexLocker::dismiss()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QOrderedMutexLocker7dismissEv(QOrderedMutexLocker *self) {
  self->dismiss();
}

//  void QOrderedMutexLocker::unlock()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QOrderedMutexLocker6unlockEv(QOrderedMutexLocker *self) {
  self->unlock();
}

//  bool QOrderedMutexLocker::relock(QBasicMutex *mtx1, QBasicMutex *mtx2)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QOrderedMutexLocker6relockEP11QBasicMutexS1_(
    QBasicMutex *mtx1,
    QBasicMutex *mtx2) {
  return QOrderedMutexLocker::relock(mtx1, mtx2);
}

#endif  // QT_CONFIG(thread)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(thread)

//  reads the data member QBasicMutex * QOrderedMutexLocker::mtx1
extern "C" Q_DECL_EXPORT
QBasicMutex *ritual_get_19QOrderedMutexLocker4mtx1(
    QOrderedMutexLocker *self) {
  return self->mtx1;
}

//  writes the data member QBasicMutex * QOrderedMutexLocker::mtx1
extern "C" Q_DECL_EXPORT
void ritual_set_19QOrderedMutexLocker4mtx1(
    QOrderedMutexLocker *self,
    QBasicMutex *value) {
  self->mtx1 = value;
}

//  reads the data member QBasicMutex * QOrderedMutexLocker::mtx2
extern "C" Q_DECL_EXPORT
QBasicMutex *ritual_get_19QOrderedMutexLocker4mtx2(
    QOrderedMutexLocker *self) {
  return self->mtx2;
}

//  writes the data member QBasicMutex * QOrderedMutexLocker::mtx2
extern "C" Q_DECL_EXPORT
void ritual_set_19QOrderedMutexLocker4mtx2(
    QOrderedMutexLocker *self,
    QBasicMutex *value) {
  self->mtx2 = value;
}

//  reads the data member bool QOrderedMutexLocker::locked
extern "C" Q_DECL_EXPORT
bool ritual_get_19QOrderedMutexLocker6locked(QOrderedMutexLocker *self) {
  return self->locked;
}

//  writes the data member bool QOrderedMutexLocker::locked
extern "C" Q_DECL_EXPORT
void ritual_set_19QOrderedMutexLocker6locked(
    QOrderedMutexLocker *self,
    bool value) {
  self->locked = value;
}

#endif  // QT_CONFIG(thread)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(thread)

//  the QMetaType of QOrderedMutexLocker, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOrderedMutexLocker() {
  return new QMetaType(QMetaType::fromType<QOrderedMutexLocker>());
}

#endif  // QT_CONFIG(thread)
