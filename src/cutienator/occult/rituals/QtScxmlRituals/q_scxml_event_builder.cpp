//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlevent_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtScxml/qscxmlglobals.h>
#include <QtScxml/private/qscxmlglobals_p.h>
#if !defined(BUILD_QSCXMLC)
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlevent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlexecutablecontent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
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

//  from ../qtscxml/src/scxml/qscxmlevent.cpp, line 191, as _ZN18QScxmlEventBuilder11submitErrorERK7QStringS2_S2_
inline void QScxmlEventBuilder::submitError(const QString &type, const QString &msg, const QString &sendid)
{
    QScxmlStateMachinePrivate::get(stateMachine)->submitError(type, msg, sendid);
}
//  -----------------------------------------------------------------------

//  QScxmlEventBuilder::QScxmlEventBuilder()
extern "C" Q_DECL_EXPORT
QScxmlEventBuilder *ritual_ZN18QScxmlEventBuilderC1Ev() {
  return new QScxmlEventBuilder();
}

//  void QScxmlEventBuilder::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlEventBuilder4initEv(QScxmlEventBuilder *self) {
  self->init();
}

//  QScxmlEventBuilder::QScxmlEventBuilder(QScxmlStateMachine *stateMachine,
//      const QString &eventName, const QScxmlExecutableContent::DoneData
//      *doneData)
extern "C" Q_DECL_EXPORT
QScxmlEventBuilder *ritual_ZN18QScxmlEventBuilderC1EP18QScxmlStateMachineRK7QStringPKN23QScxmlExecutableContent8DoneDataE(
    QScxmlStateMachine *stateMachine,
    const QString *eventName,
    const QScxmlExecutableContent::DoneData *doneData) {
  return new QScxmlEventBuilder(stateMachine, *eventName, doneData);
}

//  QScxmlEventBuilder::QScxmlEventBuilder(QScxmlStateMachine *stateMachine,
//      const QScxmlExecutableContent::Send &send)
extern "C" Q_DECL_EXPORT
QScxmlEventBuilder *ritual_ZN18QScxmlEventBuilderC1EP18QScxmlStateMachineRKN23QScxmlExecutableContent4SendE(
    QScxmlStateMachine *stateMachine,
    const QScxmlExecutableContent::Send *send) {
  return new QScxmlEventBuilder(stateMachine, *send);
}

//  void QScxmlEventBuilder::submitError(const QString &type, const QString
//      &msg, const QString &sendid)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlEventBuilder11submitErrorERK7QStringS2_S2_(
    QScxmlEventBuilder *self,
    const QString *type,
    const QString *msg,
    const QString *sendid) {
  self->submitError(*type, *msg, *sendid);
}

//  QScxmlEventBuilder::~QScxmlEventBuilder()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlEventBuilderD1Ev(QScxmlEventBuilder *self) {
  delete self;
}

#endif  // !defined(BUILD_QSCXMLC)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(BUILD_QSCXMLC)

//  QScxmlEventBuilder::QScxmlEventBuilder(const QScxmlEventBuilder &other)
extern "C" Q_DECL_EXPORT
QScxmlEventBuilder *ritual_ZN18QScxmlEventBuilderC1ERKS_(
    const QScxmlEventBuilder *other) {
  return new QScxmlEventBuilder(*other);
}

//  reads the data member QScxmlStateMachine *
//      QScxmlEventBuilder::stateMachine
extern "C" Q_DECL_EXPORT
QScxmlStateMachine *ritual_get_18QScxmlEventBuilder12stateMachine(
    QScxmlEventBuilder *self) {
  return self->stateMachine;
}

//  writes the data member QScxmlStateMachine *
//      QScxmlEventBuilder::stateMachine
extern "C" Q_DECL_EXPORT
void ritual_set_18QScxmlEventBuilder12stateMachine(
    QScxmlEventBuilder *self,
    QScxmlStateMachine *value) {
  self->stateMachine = value;
}

//  reads the data member QScxmlExecutableContent::StringId
//      QScxmlEventBuilder::instructionLocation
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_18QScxmlEventBuilder19instructionLocation(
    QScxmlEventBuilder *self) {
  return self->instructionLocation;
}

//  writes the data member QScxmlExecutableContent::StringId
//      QScxmlEventBuilder::instructionLocation
extern "C" Q_DECL_EXPORT
void ritual_set_18QScxmlEventBuilder19instructionLocation(
    QScxmlEventBuilder *self,
    QScxmlExecutableContent::StringId value) {
  self->instructionLocation = value;
}

//  reads the data member QString QScxmlEventBuilder::event
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QScxmlEventBuilder5event(QScxmlEventBuilder *self) {
  return new QString(self->event);
}

//  writes the data member QString QScxmlEventBuilder::event
extern "C" Q_DECL_EXPORT
void ritual_set_18QScxmlEventBuilder5event(
    QScxmlEventBuilder *self,
    const QString *value) {
  self->event = *value;
}

//  reads the data member QScxmlExecutableContent::EvaluatorId
//      QScxmlEventBuilder::eventexpr
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::EvaluatorId ritual_get_18QScxmlEventBuilder9eventexpr(
    QScxmlEventBuilder *self) {
  return self->eventexpr;
}

//  writes the data member QScxmlExecutableContent::EvaluatorId
//      QScxmlEventBuilder::eventexpr
extern "C" Q_DECL_EXPORT
void ritual_set_18QScxmlEventBuilder9eventexpr(
    QScxmlEventBuilder *self,
    QScxmlExecutableContent::EvaluatorId value) {
  self->eventexpr = value;
}

//  reads the data member QString QScxmlEventBuilder::contents
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QScxmlEventBuilder8contents(QScxmlEventBuilder *self) {
  return new QString(self->contents);
}

//  writes the data member QString QScxmlEventBuilder::contents
extern "C" Q_DECL_EXPORT
void ritual_set_18QScxmlEventBuilder8contents(
    QScxmlEventBuilder *self,
    const QString *value) {
  self->contents = *value;
}

//  reads the data member QScxmlExecutableContent::EvaluatorId
//      QScxmlEventBuilder::contentExpr
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::EvaluatorId ritual_get_18QScxmlEventBuilder11contentExpr(
    QScxmlEventBuilder *self) {
  return self->contentExpr;
}

//  writes the data member QScxmlExecutableContent::EvaluatorId
//      QScxmlEventBuilder::contentExpr
extern "C" Q_DECL_EXPORT
void ritual_set_18QScxmlEventBuilder11contentExpr(
    QScxmlEventBuilder *self,
    QScxmlExecutableContent::EvaluatorId value) {
  self->contentExpr = value;
}

//  reads the data member const
//      QScxmlExecutableContent::Array<QScxmlExecutableContent::ParameterInfo
//      > * QScxmlEventBuilder::params
extern "C" Q_DECL_EXPORT
const QScxmlExecutableContent::Array<QScxmlExecutableContent::ParameterInfo> *ritual_get_18QScxmlEventBuilder6params(
    QScxmlEventBuilder *self) {
  return self->params;
}

//  writes the data member const
//      QScxmlExecutableContent::Array<QScxmlExecutableContent::ParameterInfo
//      > * QScxmlEventBuilder::params
extern "C" Q_DECL_EXPORT
void ritual_set_18QScxmlEventBuilder6params(
    QScxmlEventBuilder *self,
    const QScxmlExecutableContent::Array<QScxmlExecutableContent::ParameterInfo> *value) {
  self->params = value;
}

//  reads the data member QScxmlEvent::EventType
//      QScxmlEventBuilder::eventType
extern "C" Q_DECL_EXPORT
QScxmlEvent::EventType ritual_get_18QScxmlEventBuilder9eventType(
    QScxmlEventBuilder *self) {
  return self->eventType;
}

//  writes the data member QScxmlEvent::EventType
//      QScxmlEventBuilder::eventType
extern "C" Q_DECL_EXPORT
void ritual_set_18QScxmlEventBuilder9eventType(
    QScxmlEventBuilder *self,
    QScxmlEvent::EventType value) {
  self->eventType = value;
}

//  reads the data member QString QScxmlEventBuilder::id
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QScxmlEventBuilder2id(QScxmlEventBuilder *self) {
  return new QString(self->id);
}

//  writes the data member QString QScxmlEventBuilder::id
extern "C" Q_DECL_EXPORT
void ritual_set_18QScxmlEventBuilder2id(
    QScxmlEventBuilder *self,
    const QString *value) {
  self->id = *value;
}

//  reads the data member QString QScxmlEventBuilder::idLocation
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QScxmlEventBuilder10idLocation(
    QScxmlEventBuilder *self) {
  return new QString(self->idLocation);
}

//  writes the data member QString QScxmlEventBuilder::idLocation
extern "C" Q_DECL_EXPORT
void ritual_set_18QScxmlEventBuilder10idLocation(
    QScxmlEventBuilder *self,
    const QString *value) {
  self->idLocation = *value;
}

//  reads the data member QString QScxmlEventBuilder::target
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QScxmlEventBuilder6target(QScxmlEventBuilder *self) {
  return new QString(self->target);
}

//  writes the data member QString QScxmlEventBuilder::target
extern "C" Q_DECL_EXPORT
void ritual_set_18QScxmlEventBuilder6target(
    QScxmlEventBuilder *self,
    const QString *value) {
  self->target = *value;
}

//  reads the data member QScxmlExecutableContent::EvaluatorId
//      QScxmlEventBuilder::targetexpr
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::EvaluatorId ritual_get_18QScxmlEventBuilder10targetexpr(
    QScxmlEventBuilder *self) {
  return self->targetexpr;
}

//  writes the data member QScxmlExecutableContent::EvaluatorId
//      QScxmlEventBuilder::targetexpr
extern "C" Q_DECL_EXPORT
void ritual_set_18QScxmlEventBuilder10targetexpr(
    QScxmlEventBuilder *self,
    QScxmlExecutableContent::EvaluatorId value) {
  self->targetexpr = value;
}

//  reads the data member QString QScxmlEventBuilder::type
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QScxmlEventBuilder4type(QScxmlEventBuilder *self) {
  return new QString(self->type);
}

//  writes the data member QString QScxmlEventBuilder::type
extern "C" Q_DECL_EXPORT
void ritual_set_18QScxmlEventBuilder4type(
    QScxmlEventBuilder *self,
    const QString *value) {
  self->type = *value;
}

//  reads the data member QScxmlExecutableContent::EvaluatorId
//      QScxmlEventBuilder::typeexpr
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::EvaluatorId ritual_get_18QScxmlEventBuilder8typeexpr(
    QScxmlEventBuilder *self) {
  return self->typeexpr;
}

//  writes the data member QScxmlExecutableContent::EvaluatorId
//      QScxmlEventBuilder::typeexpr
extern "C" Q_DECL_EXPORT
void ritual_set_18QScxmlEventBuilder8typeexpr(
    QScxmlEventBuilder *self,
    QScxmlExecutableContent::EvaluatorId value) {
  self->typeexpr = value;
}

//  reads the data member const
//      QScxmlExecutableContent::Array<QScxmlExecutableContent::StringId> *
//      QScxmlEventBuilder::namelist
extern "C" Q_DECL_EXPORT
const QScxmlExecutableContent::Array<QScxmlExecutableContent::StringId> *ritual_get_18QScxmlEventBuilder8namelist(
    QScxmlEventBuilder *self) {
  return self->namelist;
}

//  writes the data member const
//      QScxmlExecutableContent::Array<QScxmlExecutableContent::StringId> *
//      QScxmlEventBuilder::namelist
extern "C" Q_DECL_EXPORT
void ritual_set_18QScxmlEventBuilder8namelist(
    QScxmlEventBuilder *self,
    const QScxmlExecutableContent::Array<QScxmlExecutableContent::StringId> *value) {
  self->namelist = value;
}

#endif  // !defined(BUILD_QSCXMLC)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(BUILD_QSCXMLC)

//  the QMetaType of QScxmlEventBuilder, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlEventBuilder() {
  return new QMetaType(QMetaType::fromType<QScxmlEventBuilder>());
}

#endif  // !defined(BUILD_QSCXMLC)
