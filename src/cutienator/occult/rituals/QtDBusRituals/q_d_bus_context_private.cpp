//  Written by dev_tooling.RitualGenerator from the records of
//  QtDBus/6.12.0/QtDBus/private/qdbuscontext_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtDBus/qtdbusglobal.h>
#include <QtDBus/private/qtdbusglobal_p.h>
#if !defined(QT_NO_DBUS)
#include <QtDBus/private/qtdbusglobal_p.h>
#include <QtDBus/QtDBus>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDBus/private/qdbuscontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDBus/qdbusconnection.h>
#include <QtDBus/qdbusmessage.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDBus/qdbusmessage.h>
#include <QtDBus/qdbusconnection.h>
#include <QtDBus/qdbusabstractadaptor.h>
#include <QtDBus/qdbuscontext.h>
#include <QtDBus/private/qdbuscontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/dbus/qdbuscontext.cpp, line 16, as _ZN19QDBusContextPrivate3setEP7QObjectPS_
#if !defined(QT_NO_DBUS)
inline QDBusContextPrivate *QDBusContextPrivate::set(QObject *obj, QDBusContextPrivate *newContext)
{
    // determine if this is an adaptor or not
    if (qobject_cast<QDBusAbstractAdaptor *>(obj))
        obj = obj->parent();

    Q_ASSERT(obj);

    void *ptr = obj->qt_metacast("QDBusContext");
    QDBusContext *q_ptr = reinterpret_cast<QDBusContext *>(ptr);
    if (q_ptr) {
        QDBusContextPrivate *old = q_ptr->d_ptr;
        q_ptr->d_ptr = newContext;
        return old;
    }

    return nullptr;
}
#endif  // !defined(QT_NO_DBUS)
//  -----------------------------------------------------------------------

//  QDBusContextPrivate::QDBusContextPrivate(const QDBusConnection &conn,
//      const QDBusMessage &msg)
extern "C" Q_DECL_EXPORT
QDBusContextPrivate *ritual_ZN19QDBusContextPrivateC1ERK15QDBusConnectionRK12QDBusMessage(
    const QDBusConnection *conn,
    const QDBusMessage *msg) {
  return new QDBusContextPrivate(*conn, *msg);
}

#if !defined(QT_NO_DBUS)
//  QDBusContextPrivate *QDBusContextPrivate::set(QObject *obj,
//      QDBusContextPrivate *newContext)
extern "C" Q_DECL_EXPORT
QDBusContextPrivate *ritual_ZN19QDBusContextPrivate3setEP7QObjectPS_(
    QObject *obj,
    QDBusContextPrivate *newContext) {
  return QDBusContextPrivate::set(obj, newContext);
}
#endif  // !defined(QT_NO_DBUS)

//  QDBusContextPrivate::~QDBusContextPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QDBusContextPrivateD1Ev(QDBusContextPrivate *self) {
  delete self;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DBUS)

//  QDBusContextPrivate::QDBusContextPrivate(const QDBusContextPrivate
//      &other)
extern "C" Q_DECL_EXPORT
QDBusContextPrivate *ritual_ZN19QDBusContextPrivateC1ERKS_(
    const QDBusContextPrivate *other) {
  return new QDBusContextPrivate(*other);
}

//  reads the data member QDBusConnection QDBusContextPrivate::connection
extern "C" Q_DECL_EXPORT
QDBusConnection *ritual_get_19QDBusContextPrivate10connection(
    QDBusContextPrivate *self) {
  return &self->connection;
}

//  writes the data member QDBusConnection QDBusContextPrivate::connection
extern "C" Q_DECL_EXPORT
void ritual_set_19QDBusContextPrivate10connection(
    QDBusContextPrivate *self,
    const QDBusConnection *value) {
  self->connection = *value;
}

//  reads the data member const QDBusMessage & QDBusContextPrivate::message
extern "C" Q_DECL_EXPORT
QDBusMessage *ritual_get_19QDBusContextPrivate7message(
    QDBusContextPrivate *self) {
  return new QDBusMessage(self->message);
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_DBUS)

//  the QMetaType of QDBusContextPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusContextPrivate() {
  return new QMetaType(QMetaType::fromType<QDBusContextPrivate>());
}

#endif  // !defined(QT_NO_DBUS)
