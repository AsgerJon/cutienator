//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qrandomaccessasyncfile_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(async_io)
#if QT_CONFIG(future) && QT_CONFIG(thread)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qrandomaccessasyncfile_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRandomAccessAsyncFileThreadPoolBackend::OperationResult::~OperationResul
//      t()
extern "C" Q_DECL_EXPORT
void ritual_ZN39QRandomAccessAsyncFileThreadPoolBackend15OperationResultD1Ev(
    QRandomAccessAsyncFileThreadPoolBackend::OperationResult *self) {
  delete self;
}

#endif  // QT_CONFIG(future) && QT_CONFIG(thread)
#endif  // QT_CONFIG(async_io)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(async_io)
#if QT_CONFIG(future) && QT_CONFIG(thread)

//  QRandomAccessAsyncFileThreadPoolBackend::OperationResult::OperationResult
//      ()
extern "C" Q_DECL_EXPORT
QRandomAccessAsyncFileThreadPoolBackend::OperationResult *ritual_ZN39QRandomAccessAsyncFileThreadPoolBackend15OperationResultC1Ev() {
  return new QRandomAccessAsyncFileThreadPoolBackend::OperationResult();
}

//  QRandomAccessAsyncFileThreadPoolBackend::OperationResult::OperationResult
//      (const QRandomAccessAsyncFileThreadPoolBackend::OperationResult
//      &other)
extern "C" Q_DECL_EXPORT
QRandomAccessAsyncFileThreadPoolBackend::OperationResult *ritual_ZN39QRandomAccessAsyncFileThreadPoolBackend15OperationResultC1ERKS0_(
    const QRandomAccessAsyncFileThreadPoolBackend::OperationResult *other) {
  return new QRandomAccessAsyncFileThreadPoolBackend::OperationResult(
      *other);
}

//  reads the data member qint64
//      QRandomAccessAsyncFileThreadPoolBackend::OperationResult::bytesProces
//      sed
extern "C" Q_DECL_EXPORT
qint64 ritual_get_39QRandomAccessAsyncFileThreadPoolBackend15OperationResult14bytesProcessed(
    QRandomAccessAsyncFileThreadPoolBackend::OperationResult *self) {
  return self->bytesProcessed;
}

//  writes the data member qint64
//      QRandomAccessAsyncFileThreadPoolBackend::OperationResult::bytesProces
//      sed
extern "C" Q_DECL_EXPORT
void ritual_set_39QRandomAccessAsyncFileThreadPoolBackend15OperationResult14bytesProcessed(
    QRandomAccessAsyncFileThreadPoolBackend::OperationResult *self,
    qint64 value) {
  self->bytesProcessed = value;
}

//  reads the data member QIOOperation::Error
//      QRandomAccessAsyncFileThreadPoolBackend::OperationResult::error
extern "C" Q_DECL_EXPORT
QIOOperation::Error ritual_get_39QRandomAccessAsyncFileThreadPoolBackend15OperationResult5error(
    QRandomAccessAsyncFileThreadPoolBackend::OperationResult *self) {
  return self->error;
}

//  writes the data member QIOOperation::Error
//      QRandomAccessAsyncFileThreadPoolBackend::OperationResult::error
extern "C" Q_DECL_EXPORT
void ritual_set_39QRandomAccessAsyncFileThreadPoolBackend15OperationResult5error(
    QRandomAccessAsyncFileThreadPoolBackend::OperationResult *self,
    QIOOperation::Error value) {
  self->error = value;
}

#endif  // QT_CONFIG(future) && QT_CONFIG(thread)
#endif  // QT_CONFIG(async_io)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(async_io)
#if QT_CONFIG(future) && QT_CONFIG(thread)

//  the QMetaType of
//      QRandomAccessAsyncFileThreadPoolBackend::OperationResult, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRandomAccessAsyncFileThreadPoolBackend_OperationResult() {
  return new QMetaType(QMetaType::fromType<QRandomAccessAsyncFileThreadPoolBackend::OperationResult>());
}

#endif  // QT_CONFIG(future) && QT_CONFIG(thread)
#endif  // QT_CONFIG(async_io)
