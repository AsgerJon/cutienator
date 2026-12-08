//  Written by dev_tooling.RitualGenerator from the records of QtRemoteObject
//  s/6.12.0/QtRemoteObjects/private/qremoteobjectpendingcall_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/private/qremoteobjectpendingcall_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/qremoteobjectpendingcall.h>
#include <QtRemoteObjects/private/qremoteobjectpendingcall_p.h>
#include <QtRemoteObjects/private/qremoteobjectreplica_p.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/private/qobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectpendingcall.cpp, line 18, as _ZN28QRemoteObjectPendingCallDataC1EiP34QRemoteObjectReplicaImplementation
inline QRemoteObjectPendingCallData::QRemoteObjectPendingCallData(int serialId, QRemoteObjectReplicaImplementation *replica)
    : replica(replica)
    , serialId(serialId)
    , error(QRemoteObjectPendingCall::InvalidMessage)
    , watcherHelper(nullptr)
{
}

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectpendingcall.cpp, line 26, as _ZN28QRemoteObjectPendingCallDataD1Ev
inline QRemoteObjectPendingCallData::~QRemoteObjectPendingCallData()
{
}
//  -----------------------------------------------------------------------

//  QRemoteObjectPendingCallData::QRemoteObjectPendingCallData(int serialId,
//      QRemoteObjectReplicaImplementation *replica)
extern "C" Q_DECL_EXPORT
QRemoteObjectPendingCallData *ritual_ZN28QRemoteObjectPendingCallDataC1EiP34QRemoteObjectReplicaImplementation(
    int serialId,
    QRemoteObjectReplicaImplementation *replica) {
  return new QRemoteObjectPendingCallData(serialId, replica);
}

//  QRemoteObjectPendingCallData::~QRemoteObjectPendingCallData()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QRemoteObjectPendingCallDataD1Ev(
    QRemoteObjectPendingCallData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qvariant.h>

//  reads the data member QRemoteObjectReplicaImplementation *
//      QRemoteObjectPendingCallData::replica
extern "C" Q_DECL_EXPORT
QRemoteObjectReplicaImplementation *ritual_get_28QRemoteObjectPendingCallData7replica(
    QRemoteObjectPendingCallData *self) {
  return self->replica;
}

//  writes the data member QRemoteObjectReplicaImplementation *
//      QRemoteObjectPendingCallData::replica
extern "C" Q_DECL_EXPORT
void ritual_set_28QRemoteObjectPendingCallData7replica(
    QRemoteObjectPendingCallData *self,
    QRemoteObjectReplicaImplementation *value) {
  self->replica = value;
}

//  reads the data member int QRemoteObjectPendingCallData::serialId
extern "C" Q_DECL_EXPORT
int ritual_get_28QRemoteObjectPendingCallData8serialId(
    QRemoteObjectPendingCallData *self) {
  return self->serialId;
}

//  writes the data member int QRemoteObjectPendingCallData::serialId
extern "C" Q_DECL_EXPORT
void ritual_set_28QRemoteObjectPendingCallData8serialId(
    QRemoteObjectPendingCallData *self,
    int value) {
  self->serialId = value;
}

//  reads the data member QVariant QRemoteObjectPendingCallData::returnValue
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_28QRemoteObjectPendingCallData11returnValue(
    QRemoteObjectPendingCallData *self) {
  return &self->returnValue;
}

//  writes the data member QVariant QRemoteObjectPendingCallData::returnValue
extern "C" Q_DECL_EXPORT
void ritual_set_28QRemoteObjectPendingCallData11returnValue(
    QRemoteObjectPendingCallData *self,
    const QVariant *value) {
  self->returnValue = *value;
}

//  reads the data member QRemoteObjectPendingCall::Error
//      QRemoteObjectPendingCallData::error
extern "C" Q_DECL_EXPORT
QRemoteObjectPendingCall::Error ritual_get_28QRemoteObjectPendingCallData5error(
    QRemoteObjectPendingCallData *self) {
  return self->error;
}

//  writes the data member QRemoteObjectPendingCall::Error
//      QRemoteObjectPendingCallData::error
extern "C" Q_DECL_EXPORT
void ritual_set_28QRemoteObjectPendingCallData5error(
    QRemoteObjectPendingCallData *self,
    QRemoteObjectPendingCall::Error value) {
  self->error = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRemoteObjectPendingCallData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRemoteObjectPendingCallData() {
  return new QMetaType(QMetaType::fromType<QRemoteObjectPendingCallData>());
}
