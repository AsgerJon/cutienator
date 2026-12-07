//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qmutex.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(thread) || defined(Q_QDOC)
#include <QtCore/qmutex.h>
#include <QtCore/qdeadlinetimer.h>

//  QBasicMutex::QBasicMutex()
extern "C" Q_DECL_EXPORT
QBasicMutex *ritual_ZN11QBasicMutexC1Ev() {
  return new QBasicMutex();
}

//  void QBasicMutex::lock()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QBasicMutex4lockEv(QBasicMutex *self) {
  self->lock();
}

//  void QBasicMutex::unlock()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QBasicMutex6unlockEv(QBasicMutex *self) {
  self->unlock();
}

//  bool QBasicMutex::tryLock()
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QBasicMutex7tryLockEv(QBasicMutex *self) {
  return self->tryLock();
}

//  bool QBasicMutex::try_lock()
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QBasicMutex8try_lockEv(QBasicMutex *self) {
  return self->try_lock();
}

//  bool QBasicMutex::fastTryLock()
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QBasicMutex11fastTryLockEv(QBasicMutex *self) {
  return self->fastTryLock();
}

//  void QBasicMutex::lockInternal()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QBasicMutex12lockInternalEv(QBasicMutex *self) {
  self->lockInternal();
}

//  bool QBasicMutex::lockInternal(QDeadlineTimer timeout)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QBasicMutex12lockInternalE14QDeadlineTimer(
    QBasicMutex *self,
    const QDeadlineTimer *timeout) {
  return self->lockInternal(*timeout);
}

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  bool QBasicMutex::lockInternal(int timeout)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QBasicMutex12lockInternalEi(QBasicMutex *self, int timeout) {
  return self->lockInternal(timeout);
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  void QBasicMutex::unlockInternal()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QBasicMutex14unlockInternalEv(QBasicMutex *self) {
  self->unlockInternal();
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

//  void QBasicMutex::unlockInternalFutex(void *d)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QBasicMutex19unlockInternalFutexEPv(
    QBasicMutex *self,
    void *d) {
  self->unlockInternalFutex(d);
}

//  void QBasicMutex::unlockInternal(void *d)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QBasicMutex14unlockInternalEPv(QBasicMutex *self, void *d) {
  self->unlockInternal(d);
}

//  void QBasicMutex::destroyInternal(void *d)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QBasicMutex15destroyInternalEPv(QBasicMutex *self, void *d) {
  self->destroyInternal(d);
}

//  QMutexPrivate *QBasicMutex::dummyLocked()
extern "C" Q_DECL_EXPORT
QMutexPrivate *ritual_ZN11QBasicMutex11dummyLockedEv() {
  return QBasicMutex::dummyLocked();
}

#endif  // QT_CONFIG(thread) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(thread) || defined(Q_QDOC)

//  the QMetaType of QBasicMutex, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBasicMutex() {
  return new QMetaType(QMetaType::fromType<QBasicMutex>());
}

#endif  // QT_CONFIG(thread) || defined(Q_QDOC)
