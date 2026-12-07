//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qreadwritelock.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(thread)
#include <QtCore/qreadwritelock.h>

//  QWriteLocker::QWriteLocker(QReadWriteLock *readWriteLock)
extern "C" Q_DECL_EXPORT
QWriteLocker *ritual_ZN12QWriteLockerC1EP14QReadWriteLock(
    QReadWriteLock *readWriteLock) {
  return new QWriteLocker(readWriteLock);
}

//  QWriteLocker::~QWriteLocker()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWriteLockerD1Ev(QWriteLocker *self) {
  delete self;
}

//  void QWriteLocker::unlock()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWriteLocker6unlockEv(QWriteLocker *self) {
  self->unlock();
}

//  void QWriteLocker::relock()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWriteLocker6relockEv(QWriteLocker *self) {
  self->relock();
}

//  QReadWriteLock *QWriteLocker::readWriteLock() const
extern "C" Q_DECL_EXPORT
QReadWriteLock *ritual_ZNK12QWriteLocker13readWriteLockEv(
    const QWriteLocker *self) {
  return self->readWriteLock();
}

#endif  // QT_CONFIG(thread)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(thread)

//  reads the data member quintptr QWriteLocker::q_val
extern "C" Q_DECL_EXPORT
quintptr ritual_get_12QWriteLocker5q_val(QWriteLocker *self) {
  return self->q_val;
}

//  writes the data member quintptr QWriteLocker::q_val
extern "C" Q_DECL_EXPORT
void ritual_set_12QWriteLocker5q_val(QWriteLocker *self, quintptr value) {
  self->q_val = value;
}

#endif  // QT_CONFIG(thread)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(thread)

//  the QMetaType of QWriteLocker, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWriteLocker() {
  return new QMetaType(QMetaType::fromType<QWriteLocker>());
}

#endif  // QT_CONFIG(thread)
