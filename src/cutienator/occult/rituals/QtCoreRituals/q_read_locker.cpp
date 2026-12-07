//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qreadwritelock.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(thread)
#include <QtCore/qreadwritelock.h>

//  QReadLocker::QReadLocker(QReadWriteLock *readWriteLock)
extern "C" Q_DECL_EXPORT
QReadLocker *ritual_ZN11QReadLockerC1EP14QReadWriteLock(
    QReadWriteLock *readWriteLock) {
  return new QReadLocker(readWriteLock);
}

//  QReadLocker::~QReadLocker()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QReadLockerD1Ev(QReadLocker *self) {
  delete self;
}

//  void QReadLocker::unlock()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QReadLocker6unlockEv(QReadLocker *self) {
  self->unlock();
}

//  void QReadLocker::relock()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QReadLocker6relockEv(QReadLocker *self) {
  self->relock();
}

//  QReadWriteLock *QReadLocker::readWriteLock() const
extern "C" Q_DECL_EXPORT
QReadWriteLock *ritual_ZNK11QReadLocker13readWriteLockEv(
    const QReadLocker *self) {
  return self->readWriteLock();
}

#endif  // QT_CONFIG(thread)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(thread)

//  reads the data member quintptr QReadLocker::q_val
extern "C" Q_DECL_EXPORT
quintptr ritual_get_11QReadLocker5q_val(QReadLocker *self) {
  return self->q_val;
}

//  writes the data member quintptr QReadLocker::q_val
extern "C" Q_DECL_EXPORT
void ritual_set_11QReadLocker5q_val(QReadLocker *self, quintptr value) {
  self->q_val = value;
}

#endif  // QT_CONFIG(thread)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(thread)

//  the QMetaType of QReadLocker, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QReadLocker() {
  return new QMetaType(QMetaType::fromType<QReadLocker>());
}

#endif  // QT_CONFIG(thread)
