//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qmutex.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(thread) || defined(Q_QDOC)
#include <QtCore/qmutex.h>
#include <QtCore/qmetatype.h>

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

//  the QMetaType of QBasicMutex, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBasicMutex() {
  return new QMetaType(QMetaType::fromType<QBasicMutex>());
}

#endif  // QT_CONFIG(thread) || defined(Q_QDOC)
