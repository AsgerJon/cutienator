//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qsystemsemaphore_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if QT_CONFIG(systemsemaphore)
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qsystemsemaphore_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSystemSemaphorePrivate::Backend::Backend()
extern "C" Q_DECL_EXPORT
QSystemSemaphorePrivate::Backend *ritual_ZN23QSystemSemaphorePrivate7BackendC1Ev() {
  return new QSystemSemaphorePrivate::Backend();
}

//  QSystemSemaphorePrivate::Backend::~Backend()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSystemSemaphorePrivate7BackendD1Ev(
    QSystemSemaphorePrivate::Backend *self) {
  delete self;
}

#endif  // QT_CONFIG(systemsemaphore)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(systemsemaphore)

//  reads the data member QSystemSemaphorePosix
//      QSystemSemaphorePrivate::Backend::posix
extern "C" Q_DECL_EXPORT
QSystemSemaphorePosix *ritual_get_23QSystemSemaphorePrivate7Backend5posix(
    QSystemSemaphorePrivate::Backend *self) {
  return &self->posix;
}

//  writes the data member QSystemSemaphorePosix
//      QSystemSemaphorePrivate::Backend::posix
extern "C" Q_DECL_EXPORT
void ritual_set_23QSystemSemaphorePrivate7Backend5posix(
    QSystemSemaphorePrivate::Backend *self,
    const QSystemSemaphorePosix *value) {
  self->posix = *value;
}

//  reads the data member QSystemSemaphoreSystemV
//      QSystemSemaphorePrivate::Backend::sysv
extern "C" Q_DECL_EXPORT
QSystemSemaphoreSystemV *ritual_get_23QSystemSemaphorePrivate7Backend4sysv(
    QSystemSemaphorePrivate::Backend *self) {
  return &self->sysv;
}

//  writes the data member QSystemSemaphoreSystemV
//      QSystemSemaphorePrivate::Backend::sysv
extern "C" Q_DECL_EXPORT
void ritual_set_23QSystemSemaphorePrivate7Backend4sysv(
    QSystemSemaphorePrivate::Backend *self,
    const QSystemSemaphoreSystemV *value) {
  self->sysv = *value;
}

//  reads the data member QSystemSemaphoreWin32
//      QSystemSemaphorePrivate::Backend::win32
extern "C" Q_DECL_EXPORT
QSystemSemaphoreWin32 *ritual_get_23QSystemSemaphorePrivate7Backend5win32(
    QSystemSemaphorePrivate::Backend *self) {
  return &self->win32;
}

//  writes the data member QSystemSemaphoreWin32
//      QSystemSemaphorePrivate::Backend::win32
extern "C" Q_DECL_EXPORT
void ritual_set_23QSystemSemaphorePrivate7Backend5win32(
    QSystemSemaphorePrivate::Backend *self,
    const QSystemSemaphoreWin32 *value) {
  self->win32 = *value;
}

#endif  // QT_CONFIG(systemsemaphore)
