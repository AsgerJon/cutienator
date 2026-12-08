//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlevent_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlevent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlexecutablecontent_p.h>
#include <QtScxml/private/qscxmlevent_p.h>
#include <QtScxml/private/qscxmlstatemachine_p.h>
#include <QtCore/qjsondocument.h>
#include <QtCore/qjsonobject.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtscxml/src/scxml/qscxmlevent.cpp, line 549, as _ZN18QScxmlEventPrivate11debugStringEP11QScxmlEvent
inline QByteArray QScxmlEventPrivate::debugString(QScxmlEvent *event)
{
    if (event == nullptr) {
        return "<null>";
    }

    QJsonObject o;
    if (!event->name().isNull())
        o[QStringLiteral("name")] = event->name();
    if (!event->scxmlType().isNull())
        o[QStringLiteral("type")] = event->scxmlType();
    if (!event->sendId().isNull())
        o[QStringLiteral("sendid")] = event->sendId();
    if (!event->origin().isNull())
        o[QStringLiteral("origin")] = event->origin();
    if (!event->originType().isNull())
        o[QStringLiteral("origintype")] = event->originType();
    if (!event->invokeId().isNull())
        o[QStringLiteral("invokeid")] = event->invokeId();
    if (!event->data().isNull())
        o[QStringLiteral("data")] = QJsonValue::fromVariant(event->data());

    return QJsonDocument(o).toJson(QJsonDocument::Compact);
}
//  -----------------------------------------------------------------------

//  QScxmlEventPrivate::QScxmlEventPrivate()
extern "C" Q_DECL_EXPORT
QScxmlEventPrivate *ritual_ZN18QScxmlEventPrivateC1Ev() {
  return new QScxmlEventPrivate();
}

//  QByteArray QScxmlEventPrivate::debugString(QScxmlEvent *event)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN18QScxmlEventPrivate11debugStringEP11QScxmlEvent(
    QScxmlEvent *event) {
  return new QByteArray(QScxmlEventPrivate::debugString(event));
}

//  QScxmlEventPrivate::~QScxmlEventPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlEventPrivateD1Ev(QScxmlEventPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>

//  QScxmlEventPrivate::QScxmlEventPrivate(const QScxmlEventPrivate &other)
extern "C" Q_DECL_EXPORT
QScxmlEventPrivate *ritual_ZN18QScxmlEventPrivateC1ERKS_(
    const QScxmlEventPrivate *other) {
  return new QScxmlEventPrivate(*other);
}

//  reads the data member QString QScxmlEventPrivate::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QScxmlEventPrivate4name(QScxmlEventPrivate *self) {
  return new QString(self->name);
}

//  writes the data member QString QScxmlEventPrivate::name
extern "C" Q_DECL_EXPORT
void ritual_set_18QScxmlEventPrivate4name(
    QScxmlEventPrivate *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QScxmlEvent::EventType
//      QScxmlEventPrivate::eventType
extern "C" Q_DECL_EXPORT
QScxmlEvent::EventType ritual_get_18QScxmlEventPrivate9eventType(
    QScxmlEventPrivate *self) {
  return self->eventType;
}

//  writes the data member QScxmlEvent::EventType
//      QScxmlEventPrivate::eventType
extern "C" Q_DECL_EXPORT
void ritual_set_18QScxmlEventPrivate9eventType(
    QScxmlEventPrivate *self,
    QScxmlEvent::EventType value) {
  self->eventType = value;
}

//  reads the data member QVariant QScxmlEventPrivate::data
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_18QScxmlEventPrivate4data(QScxmlEventPrivate *self) {
  return &self->data;
}

//  writes the data member QVariant QScxmlEventPrivate::data
extern "C" Q_DECL_EXPORT
void ritual_set_18QScxmlEventPrivate4data(
    QScxmlEventPrivate *self,
    const QVariant *value) {
  self->data = *value;
}

//  reads the data member QString QScxmlEventPrivate::sendid
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QScxmlEventPrivate6sendid(QScxmlEventPrivate *self) {
  return new QString(self->sendid);
}

//  writes the data member QString QScxmlEventPrivate::sendid
extern "C" Q_DECL_EXPORT
void ritual_set_18QScxmlEventPrivate6sendid(
    QScxmlEventPrivate *self,
    const QString *value) {
  self->sendid = *value;
}

//  reads the data member QString QScxmlEventPrivate::origin
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QScxmlEventPrivate6origin(QScxmlEventPrivate *self) {
  return new QString(self->origin);
}

//  writes the data member QString QScxmlEventPrivate::origin
extern "C" Q_DECL_EXPORT
void ritual_set_18QScxmlEventPrivate6origin(
    QScxmlEventPrivate *self,
    const QString *value) {
  self->origin = *value;
}

//  reads the data member QString QScxmlEventPrivate::originType
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QScxmlEventPrivate10originType(
    QScxmlEventPrivate *self) {
  return new QString(self->originType);
}

//  writes the data member QString QScxmlEventPrivate::originType
extern "C" Q_DECL_EXPORT
void ritual_set_18QScxmlEventPrivate10originType(
    QScxmlEventPrivate *self,
    const QString *value) {
  self->originType = *value;
}

//  reads the data member QString QScxmlEventPrivate::invokeId
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QScxmlEventPrivate8invokeId(QScxmlEventPrivate *self) {
  return new QString(self->invokeId);
}

//  writes the data member QString QScxmlEventPrivate::invokeId
extern "C" Q_DECL_EXPORT
void ritual_set_18QScxmlEventPrivate8invokeId(
    QScxmlEventPrivate *self,
    const QString *value) {
  self->invokeId = *value;
}

//  reads the data member int QScxmlEventPrivate::delayInMiliSecs
extern "C" Q_DECL_EXPORT
int ritual_get_18QScxmlEventPrivate15delayInMiliSecs(
    QScxmlEventPrivate *self) {
  return self->delayInMiliSecs;
}

//  writes the data member int QScxmlEventPrivate::delayInMiliSecs
extern "C" Q_DECL_EXPORT
void ritual_set_18QScxmlEventPrivate15delayInMiliSecs(
    QScxmlEventPrivate *self,
    int value) {
  self->delayInMiliSecs = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlEventPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlEventPrivate() {
  return new QMetaType(QMetaType::fromType<QScxmlEventPrivate>());
}
