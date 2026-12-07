//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qcore_unix_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if defined(Q_OS_UNIX)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qcore_unix_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  qt_semun::~qt_semun()
extern "C" Q_DECL_EXPORT
void ritual_ZN8qt_semunD1Ev(qt_semun *self) {
  delete self;
}

#endif  // defined(Q_OS_UNIX)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if defined(Q_OS_UNIX)

//  qt_semun::qt_semun()
extern "C" Q_DECL_EXPORT
qt_semun *ritual_ZN8qt_semunC1Ev() {
  return new qt_semun();
}

//  qt_semun::qt_semun(const qt_semun &other)
extern "C" Q_DECL_EXPORT
qt_semun *ritual_ZN8qt_semunC1ERKS_(const qt_semun *other) {
  return new qt_semun(*other);
}

//  reads the data member int qt_semun::val
extern "C" Q_DECL_EXPORT
int ritual_get_8qt_semun3val(qt_semun *self) {
  return self->val;
}

//  writes the data member int qt_semun::val
extern "C" Q_DECL_EXPORT
void ritual_set_8qt_semun3val(qt_semun *self, int value) {
  self->val = value;
}

//  reads the data member struct semid_ds * qt_semun::buf
extern "C" Q_DECL_EXPORT
struct semid_ds *ritual_get_8qt_semun3buf(qt_semun *self) {
  return self->buf;
}

//  writes the data member struct semid_ds * qt_semun::buf
extern "C" Q_DECL_EXPORT
void ritual_set_8qt_semun3buf(qt_semun *self, struct semid_ds *value) {
  self->buf = value;
}

#endif  // defined(Q_OS_UNIX)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if defined(Q_OS_UNIX)

//  the QMetaType of qt_semun, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qt_semun() {
  return new QMetaType(QMetaType::fromType<qt_semun>());
}

#endif  // defined(Q_OS_UNIX)
