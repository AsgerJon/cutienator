//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qsharedmemory_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(sharedmemory)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qsharedmemory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSharedMemoryPrivate::Backend::Backend()
extern "C" Q_DECL_EXPORT
QSharedMemoryPrivate::Backend *ritual_ZN20QSharedMemoryPrivate7BackendC1Ev() {
  return new QSharedMemoryPrivate::Backend();
}

//  QSharedMemoryPrivate::Backend::~Backend()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSharedMemoryPrivate7BackendD1Ev(
    QSharedMemoryPrivate::Backend *self) {
  delete self;
}

#endif  // QT_CONFIG(sharedmemory)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(sharedmemory)

//  reads the data member QSharedMemoryPosix
//      QSharedMemoryPrivate::Backend::posix
extern "C" Q_DECL_EXPORT
QSharedMemoryPosix *ritual_get_20QSharedMemoryPrivate7Backend5posix(
    QSharedMemoryPrivate::Backend *self) {
  return &self->posix;
}

//  writes the data member QSharedMemoryPosix
//      QSharedMemoryPrivate::Backend::posix
extern "C" Q_DECL_EXPORT
void ritual_set_20QSharedMemoryPrivate7Backend5posix(
    QSharedMemoryPrivate::Backend *self,
    const QSharedMemoryPosix *value) {
  self->posix = *value;
}

//  reads the data member QSharedMemorySystemV
//      QSharedMemoryPrivate::Backend::sysv
extern "C" Q_DECL_EXPORT
QSharedMemorySystemV *ritual_get_20QSharedMemoryPrivate7Backend4sysv(
    QSharedMemoryPrivate::Backend *self) {
  return &self->sysv;
}

//  writes the data member QSharedMemorySystemV
//      QSharedMemoryPrivate::Backend::sysv
extern "C" Q_DECL_EXPORT
void ritual_set_20QSharedMemoryPrivate7Backend4sysv(
    QSharedMemoryPrivate::Backend *self,
    const QSharedMemorySystemV *value) {
  self->sysv = *value;
}

//  reads the data member QSharedMemoryWin32
//      QSharedMemoryPrivate::Backend::win32
extern "C" Q_DECL_EXPORT
QSharedMemoryWin32 *ritual_get_20QSharedMemoryPrivate7Backend5win32(
    QSharedMemoryPrivate::Backend *self) {
  return &self->win32;
}

//  writes the data member QSharedMemoryWin32
//      QSharedMemoryPrivate::Backend::win32
extern "C" Q_DECL_EXPORT
void ritual_set_20QSharedMemoryPrivate7Backend5win32(
    QSharedMemoryPrivate::Backend *self,
    const QSharedMemoryWin32 *value) {
  self->win32 = *value;
}

#endif  // QT_CONFIG(sharedmemory)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(sharedmemory)

//  the QMetaType of QSharedMemoryPrivate::Backend, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSharedMemoryPrivate_Backend() {
  return new QMetaType(QMetaType::fromType<QSharedMemoryPrivate::Backend>());
}

#endif  // QT_CONFIG(sharedmemory)
