//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qcoreapplication_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if !defined(QT_NO_QOBJECT)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qcoreapplication_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QCoreApplicationPrivate::QPostEventListLocker::unlock()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QCoreApplicationPrivate20QPostEventListLocker6unlockEv(
    QCoreApplicationPrivate::QPostEventListLocker *self) {
  self->unlock();
}

#endif  // !defined(QT_NO_QOBJECT)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_QOBJECT)

//  QCoreApplicationPrivate::QPostEventListLocker::QPostEventListLocker()
extern "C" Q_DECL_EXPORT
QCoreApplicationPrivate::QPostEventListLocker *ritual_ZN23QCoreApplicationPrivate20QPostEventListLockerC1Ev() {
  return new QCoreApplicationPrivate::QPostEventListLocker();
}

//  reads the data member QThreadData *
//      QCoreApplicationPrivate::QPostEventListLocker::threadData
extern "C" Q_DECL_EXPORT
QThreadData *ritual_get_23QCoreApplicationPrivate20QPostEventListLocker10threadData(
    QCoreApplicationPrivate::QPostEventListLocker *self) {
  return self->threadData;
}

//  writes the data member QThreadData *
//      QCoreApplicationPrivate::QPostEventListLocker::threadData
extern "C" Q_DECL_EXPORT
void ritual_set_23QCoreApplicationPrivate20QPostEventListLocker10threadData(
    QCoreApplicationPrivate::QPostEventListLocker *self,
    QThreadData *value) {
  self->threadData = value;
}

#endif  // !defined(QT_NO_QOBJECT)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_QOBJECT)

//  the QMetaType of QCoreApplicationPrivate::QPostEventListLocker, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCoreApplicationPrivate_QPostEventListLocker() {
  return new QMetaType(QMetaType::fromType<QCoreApplicationPrivate::QPostEventListLocker>());
}

#endif  // !defined(QT_NO_QOBJECT)
