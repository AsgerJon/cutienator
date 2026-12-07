//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qreadwritelock.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(thread)
#include <QtCore/qreadwritelock.h>

//  QReadWriteLock::QReadWriteLock(RecursionMode recursionMode)
extern "C" Q_DECL_EXPORT
QReadWriteLock *ritual_ZN14QReadWriteLockC1ENS_13RecursionModeE(
    QReadWriteLock::RecursionMode recursionMode) {
  return new QReadWriteLock(recursionMode);
}

//  QReadWriteLock::~QReadWriteLock()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QReadWriteLockD1Ev(QReadWriteLock *self) {
  delete self;
}

//  bool QReadWriteLock::tryLockForRead(int timeout)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QReadWriteLock14tryLockForReadEi(
    QReadWriteLock *self,
    int timeout) {
  return self->tryLockForRead(timeout);
}

//  bool QReadWriteLock::tryLockForWrite(int timeout)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QReadWriteLock15tryLockForWriteEi(
    QReadWriteLock *self,
    int timeout) {
  return self->tryLockForWrite(timeout);
}

//  void *QReadWriteLock::initRecursiveHelper()
extern "C" Q_DECL_EXPORT
void *ritual_ZN14QReadWriteLock19initRecursiveHelperEv() {
  return QReadWriteLock::initRecursiveHelper();
}

//  void QReadWriteLock::destroyRecursiveHelper(void *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QReadWriteLock22destroyRecursiveHelperEPv(void *a0) {
  QReadWriteLock::destroyRecursiveHelper(a0);
}

//  QReadWriteLockPrivate *QReadWriteLock::initRecursiveInline()
extern "C" Q_DECL_EXPORT
QReadWriteLockPrivate *ritual_ZN14QReadWriteLock19initRecursiveInlineEv() {
  return QReadWriteLock::initRecursiveInline();
}

//  void QReadWriteLock::destroyRecursiveInline(QReadWriteLockPrivate *d)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QReadWriteLock22destroyRecursiveInlineEP21QReadWriteLockPrivate(
    QReadWriteLockPrivate *d) {
  QReadWriteLock::destroyRecursiveInline(d);
}

#endif  // QT_CONFIG(thread)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(thread)

//  the QMetaType of QReadWriteLock, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QReadWriteLock() {
  return new QMetaType(QMetaType::fromType<QReadWriteLock>());
}

#endif  // QT_CONFIG(thread)
