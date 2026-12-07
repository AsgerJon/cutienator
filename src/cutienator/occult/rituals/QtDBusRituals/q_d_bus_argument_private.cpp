//  Written by dev_tooling.RitualGenerator from the records of
//  QtDBus/6.12.0/QtDBus/private/qdbusargument_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtDBus/qtdbusglobal.h>
#include <QtDBus/private/qtdbusglobal_p.h>
#if !defined(QT_NO_DBUS)
#include <QtDBus/private/qtdbusglobal_p.h>
#include <QtDBus/QtDBus>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDBus/private/qdbusargument_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDBus/qdbusargument.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDBus/qdbusargument.h>
#include <QtDBus/private/qdbusargument_p.h>
#include <QtCore/qatomic.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qline.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qrect.h>
#include <QtCore/qtimezone.h>
#include <QtCore/qvariant.h>
#include <QtDBus/private/qdbusmetatype_p.h>
#include <QtDBus/private/qdbusutil_p.h>
#ifndef QT_NO_DBUS
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/dbus/qdbusargument.cpp, line 29, as _ZN20QDBusArgumentPrivateD1Ev
#if !defined(QT_NO_DBUS)
inline QDBusArgumentPrivate::~QDBusArgumentPrivate()
{
    if (message)
        q_dbus_message_unref(message);
}
#endif  // !defined(QT_NO_DBUS)

//  from src/dbus/qdbusargument.cpp, line 99, as _ZN20QDBusArgumentPrivate9checkReadEPS_
#if !defined(QT_NO_DBUS)
inline bool QDBusArgumentPrivate::checkRead(QDBusArgumentPrivate *d)
{
    if (!d)
        return false;
    if (d->direction == Direction::Demarshalling)
        return true;

#ifdef QT_DEBUG
    qFatal("QDBusArgument: read from a write-only object");
#else
    qWarning("QDBusArgument: read from a write-only object");
#endif

    return false;
}
#endif  // !defined(QT_NO_DBUS)
//  -----------------------------------------------------------------------

//  QDBusArgumentPrivate::~QDBusArgumentPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDBusArgumentPrivateD1Ev(QDBusArgumentPrivate *self) {
  delete self;
}

#if !defined(QT_NO_DBUS)
//  bool QDBusArgumentPrivate::checkRead(QDBusArgumentPrivate *d)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QDBusArgumentPrivate9checkReadEPS_(QDBusArgumentPrivate *d) {
  return QDBusArgumentPrivate::checkRead(d);
}
#endif  // !defined(QT_NO_DBUS)

//  QDBusMarshaller *QDBusArgumentPrivate::marshaller()
extern "C" Q_DECL_EXPORT
QDBusMarshaller *ritual_ZN20QDBusArgumentPrivate10marshallerEv(
    QDBusArgumentPrivate *self) {
  return self->marshaller();
}

//  QDBusDemarshaller *QDBusArgumentPrivate::demarshaller()
extern "C" Q_DECL_EXPORT
QDBusDemarshaller *ritual_ZN20QDBusArgumentPrivate12demarshallerEv(
    QDBusArgumentPrivate *self) {
  return self->demarshaller();
}

//  QDBusArgument QDBusArgumentPrivate::create(QDBusArgumentPrivate *d)
extern "C" Q_DECL_EXPORT
QDBusArgument *ritual_ZN20QDBusArgumentPrivate6createEPS_(
    QDBusArgumentPrivate *d) {
  return new QDBusArgument(QDBusArgumentPrivate::create(d));
}

//  QDBusArgumentPrivate *QDBusArgumentPrivate::d(QDBusArgument &q)
extern "C" Q_DECL_EXPORT
QDBusArgumentPrivate *ritual_ZN20QDBusArgumentPrivate1dER13QDBusArgument(
    QDBusArgument *q) {
  return QDBusArgumentPrivate::d(*q);
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DBUS)

//  reads the data member DBusMessage * QDBusArgumentPrivate::message
extern "C" Q_DECL_EXPORT
DBusMessage *ritual_get_20QDBusArgumentPrivate7message(
    QDBusArgumentPrivate *self) {
  return self->message;
}

//  writes the data member DBusMessage * QDBusArgumentPrivate::message
extern "C" Q_DECL_EXPORT
void ritual_set_20QDBusArgumentPrivate7message(
    QDBusArgumentPrivate *self,
    DBusMessage *value) {
  self->message = value;
}

//  reads the data member QAtomicInt QDBusArgumentPrivate::ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_20QDBusArgumentPrivate3ref(
    QDBusArgumentPrivate *self) {
  return &self->ref;
}

//  writes the data member QAtomicInt QDBusArgumentPrivate::ref
extern "C" Q_DECL_EXPORT
void ritual_set_20QDBusArgumentPrivate3ref(
    QDBusArgumentPrivate *self,
    const QAtomicInt *value) {
  self->ref = *value;
}

//  reads the data member QDBusConnection::ConnectionCapabilities
//      QDBusArgumentPrivate::capabilities
extern "C" Q_DECL_EXPORT
int ritual_get_20QDBusArgumentPrivate12capabilities(
    QDBusArgumentPrivate *self) {
  return static_cast<int>(self->capabilities.toInt());
}

//  writes the data member QDBusConnection::ConnectionCapabilities
//      QDBusArgumentPrivate::capabilities
extern "C" Q_DECL_EXPORT
void ritual_set_20QDBusArgumentPrivate12capabilities(
    QDBusArgumentPrivate *self,
    int value) {
  self->capabilities = QFlags<QDBusConnection::ConnectionCapability>::fromInt(value);
}

//  reads the data member Direction QDBusArgumentPrivate::direction
extern "C" Q_DECL_EXPORT
QDBusArgumentPrivate::Direction ritual_get_20QDBusArgumentPrivate9direction(
    QDBusArgumentPrivate *self) {
  return self->direction;
}

//  writes the data member Direction QDBusArgumentPrivate::direction
extern "C" Q_DECL_EXPORT
void ritual_set_20QDBusArgumentPrivate9direction(
    QDBusArgumentPrivate *self,
    QDBusArgumentPrivate::Direction value) {
  self->direction = value;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_DBUS)

//  the QMetaType of QDBusArgumentPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusArgumentPrivate() {
  return new QMetaType(QMetaType::fromType<QDBusArgumentPrivate>());
}

#endif  // !defined(QT_NO_DBUS)
