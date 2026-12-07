//  Written by dev_tooling.RitualGenerator from the records of
//  QtDBus/6.12.0/QtDBus/private/qdbusmessage_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtDBus/qtdbusglobal.h>
#include <QtDBus/private/qtdbusglobal_p.h>
#if !defined(QT_NO_DBUS)
#include <QtDBus/private/qtdbusglobal_p.h>
#include <QtDBus/QtDBus>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDBus/private/qdbusmessage_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDBus/qdbusmessage.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDBus/qdbusmessage.h>
#include <QtDBus/private/qdbusmessage_p.h>
#include <QtCore/qdebug.h>
#include <QtCore/qstringlist.h>
#include <QtDBus/private/qdbus_symbols_p.h>
#include <QtDBus/private/qdbusargument_p.h>
#include <QtDBus/qdbuserror.h>
#include <QtDBus/qdbusmetatype.h>
#include <QtDBus/private/qdbusconnection_p.h>
#include <QtDBus/private/qdbusutil_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/dbus/qdbusmessage.cpp, line 34, as local:qdbusmessage.cpp:data
#if !defined(QT_NO_DBUS)
static inline const char *data(const QByteArray &arr)
{
    return arr.isEmpty() ? nullptr : arr.constData();
}
#endif  // !defined(QT_NO_DBUS)

//  from src/dbus/qdbusmessage.cpp, line 39, as _ZN19QDBusMessagePrivateC1Ev
#if !defined(QT_NO_DBUS)
inline QDBusMessagePrivate::QDBusMessagePrivate()
    : localReply(nullptr), ref(1), type(QDBusMessage::InvalidMessage),
      delayedReply(false), parametersValidated(false),
      localMessage(false), autoStartService(true),
      interactiveAuthorizationAllowed(false), isReplyRequired(false)
{
}
#endif  // !defined(QT_NO_DBUS)

//  from src/dbus/qdbusmessage.cpp, line 47, as _ZN19QDBusMessagePrivateD1Ev
#if !defined(QT_NO_DBUS)
inline QDBusMessagePrivate::~QDBusMessagePrivate()
{
    delete localReply;
}
#endif  // !defined(QT_NO_DBUS)

//  from src/dbus/qdbusmessage.cpp, line 52, as _ZN19QDBusMessagePrivate18createResponseLinkEPKS_
#if !defined(QT_NO_DBUS)
inline void QDBusMessagePrivate::createResponseLink(const QDBusMessagePrivate *call)
{
    if (Q_UNLIKELY(call->type != QDBusMessage::MethodCallMessage)) {
        qWarning("QDBusMessage: replying to a message that isn't a method call");
        return;
    }

    if (call->localMessage) {
        localMessage = true;
        call->localReply = new QDBusMessage(*this); // keep an internal copy
    } else {
        serial = call->serial;
        service = call->service;
    }

    // the reply must have a serial or be a local-loop optimization
    Q_ASSERT(serial || localMessage);
}
#endif  // !defined(QT_NO_DBUS)

//  from src/dbus/qdbusmessage.cpp, line 245, as _ZN19QDBusMessagePrivate7isLocalERK12QDBusMessage
#if !defined(QT_NO_DBUS)
inline bool QDBusMessagePrivate::isLocal(const QDBusMessage &message)
{
    return message.d_ptr->localMessage;
}
#endif  // !defined(QT_NO_DBUS)
//  -----------------------------------------------------------------------

//  QDBusMessagePrivate::QDBusMessagePrivate()
extern "C" Q_DECL_EXPORT
QDBusMessagePrivate *ritual_ZN19QDBusMessagePrivateC1Ev() {
  return new QDBusMessagePrivate();
}

//  QDBusMessagePrivate::~QDBusMessagePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QDBusMessagePrivateD1Ev(QDBusMessagePrivate *self) {
  delete self;
}

#if !defined(QT_NO_DBUS)
//  void QDBusMessagePrivate::createResponseLink(const QDBusMessagePrivate
//      *call)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QDBusMessagePrivate18createResponseLinkEPKS_(
    QDBusMessagePrivate *self,
    const QDBusMessagePrivate *call) {
  self->createResponseLink(call);
}
#endif  // !defined(QT_NO_DBUS)

//  void QDBusMessagePrivate::setParametersValidated(QDBusMessage &msg, bool
//      enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QDBusMessagePrivate22setParametersValidatedER12QDBusMessageb(
    QDBusMessage *msg,
    bool enable) {
  QDBusMessagePrivate::setParametersValidated(*msg, enable);
}

#if !defined(QT_NO_DBUS)
//  bool QDBusMessagePrivate::isLocal(const QDBusMessage &msg)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QDBusMessagePrivate7isLocalERK12QDBusMessage(
    const QDBusMessage *msg) {
  return QDBusMessagePrivate::isLocal(*msg);
}
#endif  // !defined(QT_NO_DBUS)

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DBUS)
#include <QtCore/qvariant.h>
#include <QtCore/qstring.h>
#include <QtCore/qatomic.h>
#include <QtCore/qlist.h>

//  QDBusMessagePrivate::QDBusMessagePrivate(const QDBusMessagePrivate
//      &other)
extern "C" Q_DECL_EXPORT
QDBusMessagePrivate *ritual_ZN19QDBusMessagePrivateC1ERKS_(
    const QDBusMessagePrivate *other) {
  return new QDBusMessagePrivate(*other);
}

//  reads the data member QList<QVariant> QDBusMessagePrivate::arguments
extern "C" Q_DECL_EXPORT
QList<QVariant> *ritual_get_19QDBusMessagePrivate9arguments(
    QDBusMessagePrivate *self) {
  return &self->arguments;
}

//  writes the data member QList<QVariant> QDBusMessagePrivate::arguments
extern "C" Q_DECL_EXPORT
void ritual_set_19QDBusMessagePrivate9arguments(
    QDBusMessagePrivate *self,
    const QList<QVariant> *value) {
  self->arguments = *value;
}

//  reads the data member QString QDBusMessagePrivate::service
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QDBusMessagePrivate7service(
    QDBusMessagePrivate *self) {
  return new QString(self->service);
}

//  writes the data member QString QDBusMessagePrivate::service
extern "C" Q_DECL_EXPORT
void ritual_set_19QDBusMessagePrivate7service(
    QDBusMessagePrivate *self,
    const QString *value) {
  self->service = *value;
}

//  reads the data member QString QDBusMessagePrivate::path
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QDBusMessagePrivate4path(QDBusMessagePrivate *self) {
  return new QString(self->path);
}

//  writes the data member QString QDBusMessagePrivate::path
extern "C" Q_DECL_EXPORT
void ritual_set_19QDBusMessagePrivate4path(
    QDBusMessagePrivate *self,
    const QString *value) {
  self->path = *value;
}

//  reads the data member QString QDBusMessagePrivate::interface
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QDBusMessagePrivate9interface(
    QDBusMessagePrivate *self) {
  return new QString(self->interface);
}

//  writes the data member QString QDBusMessagePrivate::interface
extern "C" Q_DECL_EXPORT
void ritual_set_19QDBusMessagePrivate9interface(
    QDBusMessagePrivate *self,
    const QString *value) {
  self->interface = *value;
}

//  reads the data member QString QDBusMessagePrivate::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QDBusMessagePrivate4name(QDBusMessagePrivate *self) {
  return new QString(self->name);
}

//  writes the data member QString QDBusMessagePrivate::name
extern "C" Q_DECL_EXPORT
void ritual_set_19QDBusMessagePrivate4name(
    QDBusMessagePrivate *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QString QDBusMessagePrivate::message
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QDBusMessagePrivate7message(
    QDBusMessagePrivate *self) {
  return new QString(self->message);
}

//  writes the data member QString QDBusMessagePrivate::message
extern "C" Q_DECL_EXPORT
void ritual_set_19QDBusMessagePrivate7message(
    QDBusMessagePrivate *self,
    const QString *value) {
  self->message = *value;
}

//  reads the data member QString QDBusMessagePrivate::signature
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QDBusMessagePrivate9signature(
    QDBusMessagePrivate *self) {
  return new QString(self->signature);
}

//  writes the data member QString QDBusMessagePrivate::signature
extern "C" Q_DECL_EXPORT
void ritual_set_19QDBusMessagePrivate9signature(
    QDBusMessagePrivate *self,
    const QString *value) {
  self->signature = *value;
}

//  reads the data member QDBusMessage * QDBusMessagePrivate::localReply
extern "C" Q_DECL_EXPORT
QDBusMessage *ritual_get_19QDBusMessagePrivate10localReply(
    QDBusMessagePrivate *self) {
  return self->localReply;
}

//  writes the data member QDBusMessage * QDBusMessagePrivate::localReply
extern "C" Q_DECL_EXPORT
void ritual_set_19QDBusMessagePrivate10localReply(
    QDBusMessagePrivate *self,
    QDBusMessage *value) {
  self->localReply = value;
}

//  reads the data member QAtomicInt QDBusMessagePrivate::ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_19QDBusMessagePrivate3ref(QDBusMessagePrivate *self) {
  return &self->ref;
}

//  writes the data member QAtomicInt QDBusMessagePrivate::ref
extern "C" Q_DECL_EXPORT
void ritual_set_19QDBusMessagePrivate3ref(
    QDBusMessagePrivate *self,
    const QAtomicInt *value) {
  self->ref = *value;
}

//  reads the data member QDBusMessage::MessageType QDBusMessagePrivate::type
extern "C" Q_DECL_EXPORT
QDBusMessage::MessageType ritual_get_19QDBusMessagePrivate4type(
    QDBusMessagePrivate *self) {
  return self->type;
}

//  writes the data member QDBusMessage::MessageType
//      QDBusMessagePrivate::type
extern "C" Q_DECL_EXPORT
void ritual_set_19QDBusMessagePrivate4type(
    QDBusMessagePrivate *self,
    QDBusMessage::MessageType value) {
  self->type = value;
}

//  reads the data member uint32_t QDBusMessagePrivate::serial
extern "C" Q_DECL_EXPORT
uint32_t ritual_get_19QDBusMessagePrivate6serial(QDBusMessagePrivate *self) {
  return self->serial;
}

//  writes the data member uint32_t QDBusMessagePrivate::serial
extern "C" Q_DECL_EXPORT
void ritual_set_19QDBusMessagePrivate6serial(
    QDBusMessagePrivate *self,
    uint32_t value) {
  self->serial = value;
}

//  reads the data member uint QDBusMessagePrivate::delayedReply
extern "C" Q_DECL_EXPORT
uint ritual_get_19QDBusMessagePrivate12delayedReply(
    QDBusMessagePrivate *self) {
  return self->delayedReply;
}

//  writes the data member uint QDBusMessagePrivate::delayedReply
extern "C" Q_DECL_EXPORT
void ritual_set_19QDBusMessagePrivate12delayedReply(
    QDBusMessagePrivate *self,
    uint value) {
  self->delayedReply = value;
}

//  reads the data member uint QDBusMessagePrivate::parametersValidated
extern "C" Q_DECL_EXPORT
uint ritual_get_19QDBusMessagePrivate19parametersValidated(
    QDBusMessagePrivate *self) {
  return self->parametersValidated;
}

//  writes the data member uint QDBusMessagePrivate::parametersValidated
extern "C" Q_DECL_EXPORT
void ritual_set_19QDBusMessagePrivate19parametersValidated(
    QDBusMessagePrivate *self,
    uint value) {
  self->parametersValidated = value;
}

//  reads the data member uint QDBusMessagePrivate::localMessage
extern "C" Q_DECL_EXPORT
uint ritual_get_19QDBusMessagePrivate12localMessage(
    QDBusMessagePrivate *self) {
  return self->localMessage;
}

//  writes the data member uint QDBusMessagePrivate::localMessage
extern "C" Q_DECL_EXPORT
void ritual_set_19QDBusMessagePrivate12localMessage(
    QDBusMessagePrivate *self,
    uint value) {
  self->localMessage = value;
}

//  reads the data member uint QDBusMessagePrivate::autoStartService
extern "C" Q_DECL_EXPORT
uint ritual_get_19QDBusMessagePrivate16autoStartService(
    QDBusMessagePrivate *self) {
  return self->autoStartService;
}

//  writes the data member uint QDBusMessagePrivate::autoStartService
extern "C" Q_DECL_EXPORT
void ritual_set_19QDBusMessagePrivate16autoStartService(
    QDBusMessagePrivate *self,
    uint value) {
  self->autoStartService = value;
}

//  reads the data member uint
//      QDBusMessagePrivate::interactiveAuthorizationAllowed
extern "C" Q_DECL_EXPORT
uint ritual_get_19QDBusMessagePrivate31interactiveAuthorizationAllowed(
    QDBusMessagePrivate *self) {
  return self->interactiveAuthorizationAllowed;
}

//  writes the data member uint
//      QDBusMessagePrivate::interactiveAuthorizationAllowed
extern "C" Q_DECL_EXPORT
void ritual_set_19QDBusMessagePrivate31interactiveAuthorizationAllowed(
    QDBusMessagePrivate *self,
    uint value) {
  self->interactiveAuthorizationAllowed = value;
}

//  reads the data member uint QDBusMessagePrivate::isReplyRequired
extern "C" Q_DECL_EXPORT
uint ritual_get_19QDBusMessagePrivate15isReplyRequired(
    QDBusMessagePrivate *self) {
  return self->isReplyRequired;
}

//  writes the data member uint QDBusMessagePrivate::isReplyRequired
extern "C" Q_DECL_EXPORT
void ritual_set_19QDBusMessagePrivate15isReplyRequired(
    QDBusMessagePrivate *self,
    uint value) {
  self->isReplyRequired = value;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_DBUS)

//  the QMetaType of QDBusMessagePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusMessagePrivate() {
  return new QMetaType(QMetaType::fromType<QDBusMessagePrivate>());
}

#endif  // !defined(QT_NO_DBUS)
