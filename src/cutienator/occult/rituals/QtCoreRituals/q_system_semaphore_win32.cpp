//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qsystemsemaphore_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(systemsemaphore)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qsystemsemaphore_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QSystemSemaphoreWin32::supports(QNativeIpcKey::Type type)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QSystemSemaphoreWin328supportsEN13QNativeIpcKey4TypeE(
    QNativeIpcKey::Type type) {
  return QSystemSemaphoreWin32::supports(type);
}

//  bool QSystemSemaphoreWin32::runtimeSupportCheck()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QSystemSemaphoreWin3219runtimeSupportCheckEv() {
  return QSystemSemaphoreWin32::runtimeSupportCheck();
}

//  QSystemSemaphoreWin32::~QSystemSemaphoreWin32()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSystemSemaphoreWin32D1Ev(QSystemSemaphoreWin32 *self) {
  delete self;
}

#endif  // QT_CONFIG(systemsemaphore)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(systemsemaphore)

//  QSystemSemaphoreWin32::QSystemSemaphoreWin32()
extern "C" Q_DECL_EXPORT
QSystemSemaphoreWin32 *ritual_ZN21QSystemSemaphoreWin32C1Ev() {
  return new QSystemSemaphoreWin32();
}

//  QSystemSemaphoreWin32::QSystemSemaphoreWin32(const QSystemSemaphoreWin32
//      &other)
extern "C" Q_DECL_EXPORT
QSystemSemaphoreWin32 *ritual_ZN21QSystemSemaphoreWin32C1ERKS_(
    const QSystemSemaphoreWin32 *other) {
  return new QSystemSemaphoreWin32(*other);
}

//  reads the data member Qt::HANDLE QSystemSemaphoreWin32::semaphore
extern "C" Q_DECL_EXPORT
Qt::HANDLE ritual_get_21QSystemSemaphoreWin329semaphore(
    QSystemSemaphoreWin32 *self) {
  return self->semaphore;
}

//  writes the data member Qt::HANDLE QSystemSemaphoreWin32::semaphore
extern "C" Q_DECL_EXPORT
void ritual_set_21QSystemSemaphoreWin329semaphore(
    QSystemSemaphoreWin32 *self,
    Qt::HANDLE value) {
  self->semaphore = value;
}

#endif  // QT_CONFIG(systemsemaphore)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(systemsemaphore)

//  the QMetaType of QSystemSemaphoreWin32, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSystemSemaphoreWin32() {
  return new QMetaType(QMetaType::fromType<QSystemSemaphoreWin32>());
}

#endif  // QT_CONFIG(systemsemaphore)
