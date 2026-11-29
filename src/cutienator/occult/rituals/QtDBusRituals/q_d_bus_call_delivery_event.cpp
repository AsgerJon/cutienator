//  Written by dev_tooling.RitualGenerator from the records of
//  QtDBus/6.12.0/QtDBus/private/qdbusintegrator_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtDBus/qtdbusglobal.h>
#include <QtDBus/6.12.0/QtDBus/private/qtdbusglobal_p.h>
#if !defined(QT_NO_DBUS)
#include <QtDBus/6.12.0/QtDBus/private/qtdbusglobal_p.h>
#include <QtDBus/QtDBus>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDBus/6.12.0/QtDBus/private/qdbusintegrator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QDBusCallDeliveryEvent::placeMetaCall(QObject *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QDBusCallDeliveryEvent13placeMetaCallEP7QObject(
    QDBusCallDeliveryEvent *self,
    QObject *object) {
  self->placeMetaCall(object);
}

//  QDBusCallDeliveryEvent::~QDBusCallDeliveryEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QDBusCallDeliveryEventD1Ev(QDBusCallDeliveryEvent *self) {
  delete self;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DBUS)
#include <QtDBus/qdbusconnection.h>
#include <QtDBus/qdbusmessage.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qlist.h>

//  reads the data member QDBusConnection QDBusCallDeliveryEvent::connection
extern "C" Q_DECL_EXPORT
QDBusConnection *ritual_get_22QDBusCallDeliveryEvent10connection(
    QDBusCallDeliveryEvent *self) {
  return &self->connection;
}

//  writes the data member QDBusConnection QDBusCallDeliveryEvent::connection
extern "C" Q_DECL_EXPORT
void ritual_set_22QDBusCallDeliveryEvent10connection(
    QDBusCallDeliveryEvent *self,
    const QDBusConnection *value) {
  self->connection = *value;
}

//  reads the data member QDBusMessage QDBusCallDeliveryEvent::message
extern "C" Q_DECL_EXPORT
QDBusMessage *ritual_get_22QDBusCallDeliveryEvent7message(
    QDBusCallDeliveryEvent *self) {
  return &self->message;
}

//  writes the data member QDBusMessage QDBusCallDeliveryEvent::message
extern "C" Q_DECL_EXPORT
void ritual_set_22QDBusCallDeliveryEvent7message(
    QDBusCallDeliveryEvent *self,
    const QDBusMessage *value) {
  self->message = *value;
}

//  reads the data member QList<QMetaType> QDBusCallDeliveryEvent::metaTypes
extern "C" Q_DECL_EXPORT
QList<QMetaType> *ritual_get_22QDBusCallDeliveryEvent9metaTypes(
    QDBusCallDeliveryEvent *self) {
  return &self->metaTypes;
}

//  writes the data member QList<QMetaType> QDBusCallDeliveryEvent::metaTypes
extern "C" Q_DECL_EXPORT
void ritual_set_22QDBusCallDeliveryEvent9metaTypes(
    QDBusCallDeliveryEvent *self,
    const QList<QMetaType> *value) {
  self->metaTypes = *value;
}

//  reads the data member int QDBusCallDeliveryEvent::id
extern "C" Q_DECL_EXPORT
int ritual_get_22QDBusCallDeliveryEvent2id(QDBusCallDeliveryEvent *self) {
  return self->id;
}

//  writes the data member int QDBusCallDeliveryEvent::id
extern "C" Q_DECL_EXPORT
void ritual_set_22QDBusCallDeliveryEvent2id(
    QDBusCallDeliveryEvent *self,
    int value) {
  self->id = value;
}

#endif  // !defined(QT_NO_DBUS)
