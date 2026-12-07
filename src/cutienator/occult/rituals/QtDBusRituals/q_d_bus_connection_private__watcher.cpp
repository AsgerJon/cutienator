//  Written by dev_tooling.RitualGenerator from the records of
//  QtDBus/6.12.0/QtDBus/private/qdbusconnection_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtDBus/qtdbusglobal.h>
#include <QtDBus/private/qtdbusglobal_p.h>
#if !defined(QT_NO_DBUS)
#if !defined(QT_BOOTSTRAPPED)
#include <QtDBus/private/qtdbusglobal_p.h>
#include <QtDBus/QtDBus>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDBus/private/qdbusconnection_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QDBusConnectionPrivate::Watcher::Watcher()
extern "C" Q_DECL_EXPORT
QDBusConnectionPrivate::Watcher *ritual_ZN22QDBusConnectionPrivate7WatcherC1Ev() {
  return new QDBusConnectionPrivate::Watcher();
}

//  QDBusConnectionPrivate::Watcher::~Watcher()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QDBusConnectionPrivate7WatcherD1Ev(
    QDBusConnectionPrivate::Watcher *self) {
  delete self;
}

#endif  // !defined(QT_BOOTSTRAPPED)
#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DBUS)
#if !defined(QT_BOOTSTRAPPED)

//  QDBusConnectionPrivate::Watcher::Watcher(const
//      QDBusConnectionPrivate::Watcher &other)
extern "C" Q_DECL_EXPORT
QDBusConnectionPrivate::Watcher *ritual_ZN22QDBusConnectionPrivate7WatcherC1ERKS0_(
    const QDBusConnectionPrivate::Watcher *other) {
  return new QDBusConnectionPrivate::Watcher(*other);
}

//  reads the data member DBusWatch * QDBusConnectionPrivate::Watcher::watch
extern "C" Q_DECL_EXPORT
DBusWatch *ritual_get_22QDBusConnectionPrivate7Watcher5watch(
    QDBusConnectionPrivate::Watcher *self) {
  return self->watch;
}

//  writes the data member DBusWatch * QDBusConnectionPrivate::Watcher::watch
extern "C" Q_DECL_EXPORT
void ritual_set_22QDBusConnectionPrivate7Watcher5watch(
    QDBusConnectionPrivate::Watcher *self,
    DBusWatch *value) {
  self->watch = value;
}

//  reads the data member QSocketNotifier *
//      QDBusConnectionPrivate::Watcher::read
extern "C" Q_DECL_EXPORT
QSocketNotifier *ritual_get_22QDBusConnectionPrivate7Watcher4read(
    QDBusConnectionPrivate::Watcher *self) {
  return self->read;
}

//  writes the data member QSocketNotifier *
//      QDBusConnectionPrivate::Watcher::read
extern "C" Q_DECL_EXPORT
void ritual_set_22QDBusConnectionPrivate7Watcher4read(
    QDBusConnectionPrivate::Watcher *self,
    QSocketNotifier *value) {
  self->read = value;
}

//  reads the data member QSocketNotifier *
//      QDBusConnectionPrivate::Watcher::write
extern "C" Q_DECL_EXPORT
QSocketNotifier *ritual_get_22QDBusConnectionPrivate7Watcher5write(
    QDBusConnectionPrivate::Watcher *self) {
  return self->write;
}

//  writes the data member QSocketNotifier *
//      QDBusConnectionPrivate::Watcher::write
extern "C" Q_DECL_EXPORT
void ritual_set_22QDBusConnectionPrivate7Watcher5write(
    QDBusConnectionPrivate::Watcher *self,
    QSocketNotifier *value) {
  self->write = value;
}

#endif  // !defined(QT_BOOTSTRAPPED)
#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_DBUS)
#if !defined(QT_BOOTSTRAPPED)

//  the QMetaType of QDBusConnectionPrivate::Watcher, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusConnectionPrivate_Watcher() {
  return new QMetaType(QMetaType::fromType<QDBusConnectionPrivate::Watcher>());
}

#endif  // !defined(QT_BOOTSTRAPPED)
#endif  // !defined(QT_NO_DBUS)
