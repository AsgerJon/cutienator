//  Edited by hand on 2026-11-25: the header 'qdbusconnection_p.h',
//  which declares 'QDBusConnectionPrivate' in full, is included before
//  'qdbusthreaddebug_p.h': its inline functions reach into that class,
//  and the compiler had only the name of it. Kept as it is when the
//  generator runs again.
//  Written by dev_tooling.RitualGenerator from the records of
//  QtDBus/6.12.0/QtDBus/private/qdbusthreaddebug_p.h, Qt 6.12.0.
#include <QtDBus/qtdbusglobal.h>
#include <QtDBus/private/qtdbusglobal_p.h>
#if !defined(QT_NO_DBUS)
#include <QtDBus/private/qtdbusglobal_p.h>
#include <QtDBus/QtDBus>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDBus/private/qdbusconnection_p.h>
#include <QtDBus/private/qdbusthreaddebug_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QDBusReadLocker::QDBusReadLocker(ThreadAction a, QDBusConnectionPrivate
//      *s)
extern "C" Q_DECL_EXPORT
QDBusReadLocker *ritual_ZN15QDBusReadLockerC1E12ThreadActionP22QDBusConnectionPrivate(
    ThreadAction a,
    QDBusConnectionPrivate *s) {
  return new QDBusReadLocker(a, s);
}

//  QDBusReadLocker::~QDBusReadLocker()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QDBusReadLockerD1Ev(QDBusReadLocker *self) {
  delete self;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DBUS)

//  QDBusReadLocker::QDBusReadLocker(const QDBusReadLocker &other)
extern "C" Q_DECL_EXPORT
QDBusReadLocker *ritual_ZN15QDBusReadLockerC1ERKS_(
    const QDBusReadLocker *other) {
  return new QDBusReadLocker(*other);
}

//  reads the data member QDBusConnectionPrivate * QDBusReadLocker::self
extern "C" Q_DECL_EXPORT
QDBusConnectionPrivate *ritual_get_15QDBusReadLocker4self(
    QDBusReadLocker *self) {
  return self->self;
}

//  writes the data member QDBusConnectionPrivate * QDBusReadLocker::self
extern "C" Q_DECL_EXPORT
void ritual_set_15QDBusReadLocker4self(
    QDBusReadLocker *self,
    QDBusConnectionPrivate *value) {
  self->self = value;
}

//  reads the data member ThreadAction QDBusReadLocker::action
extern "C" Q_DECL_EXPORT
ThreadAction ritual_get_15QDBusReadLocker6action(QDBusReadLocker *self) {
  return self->action;
}

//  writes the data member ThreadAction QDBusReadLocker::action
extern "C" Q_DECL_EXPORT
void ritual_set_15QDBusReadLocker6action(
    QDBusReadLocker *self,
    ThreadAction value) {
  self->action = value;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_DBUS)

//  the QMetaType of QDBusReadLocker, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusReadLocker() {
  return new QMetaType(QMetaType::fromType<QDBusReadLocker>());
}

#endif  // !defined(QT_NO_DBUS)
