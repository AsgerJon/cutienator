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
#include <QtCore/qstring.h>

//  QDBusConnectionPrivate::WatchedServiceData::WatchedServiceData()
extern "C" Q_DECL_EXPORT
QDBusConnectionPrivate::WatchedServiceData *ritual_ZN22QDBusConnectionPrivate18WatchedServiceDataC1Ev() {
  return new QDBusConnectionPrivate::WatchedServiceData();
}

//  QDBusConnectionPrivate::WatchedServiceData::WatchedServiceData(const
//      QString &owner, int refcount)
extern "C" Q_DECL_EXPORT
QDBusConnectionPrivate::WatchedServiceData *ritual_ZN22QDBusConnectionPrivate18WatchedServiceDataC1ERK7QStringi(
    const QString *owner,
    int refcount) {
  return new QDBusConnectionPrivate::WatchedServiceData(*owner, refcount);
}

//  QDBusConnectionPrivate::WatchedServiceData::~WatchedServiceData()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QDBusConnectionPrivate18WatchedServiceDataD1Ev(
    QDBusConnectionPrivate::WatchedServiceData *self) {
  delete self;
}

#endif  // !defined(QT_BOOTSTRAPPED)
#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DBUS)
#if !defined(QT_BOOTSTRAPPED)

//  QDBusConnectionPrivate::WatchedServiceData::WatchedServiceData(const
//      QDBusConnectionPrivate::WatchedServiceData &other)
extern "C" Q_DECL_EXPORT
QDBusConnectionPrivate::WatchedServiceData *ritual_ZN22QDBusConnectionPrivate18WatchedServiceDataC1ERKS0_(
    const QDBusConnectionPrivate::WatchedServiceData *other) {
  return new QDBusConnectionPrivate::WatchedServiceData(*other);
}

//  reads the data member QString
//      QDBusConnectionPrivate::WatchedServiceData::owner
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QDBusConnectionPrivate18WatchedServiceData5owner(
    QDBusConnectionPrivate::WatchedServiceData *self) {
  return new QString(self->owner);
}

//  writes the data member QString
//      QDBusConnectionPrivate::WatchedServiceData::owner
extern "C" Q_DECL_EXPORT
void ritual_set_22QDBusConnectionPrivate18WatchedServiceData5owner(
    QDBusConnectionPrivate::WatchedServiceData *self,
    const QString *value) {
  self->owner = *value;
}

//  reads the data member int
//      QDBusConnectionPrivate::WatchedServiceData::refcount
extern "C" Q_DECL_EXPORT
int ritual_get_22QDBusConnectionPrivate18WatchedServiceData8refcount(
    QDBusConnectionPrivate::WatchedServiceData *self) {
  return self->refcount;
}

//  writes the data member int
//      QDBusConnectionPrivate::WatchedServiceData::refcount
extern "C" Q_DECL_EXPORT
void ritual_set_22QDBusConnectionPrivate18WatchedServiceData8refcount(
    QDBusConnectionPrivate::WatchedServiceData *self,
    int value) {
  self->refcount = value;
}

#endif  // !defined(QT_BOOTSTRAPPED)
#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_DBUS)
#if !defined(QT_BOOTSTRAPPED)

//  the QMetaType of QDBusConnectionPrivate::WatchedServiceData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusConnectionPrivate_WatchedServiceData() {
  return new QMetaType(QMetaType::fromType<QDBusConnectionPrivate::WatchedServiceData>());
}

#endif  // !defined(QT_BOOTSTRAPPED)
#endif  // !defined(QT_NO_DBUS)
