//  Written by dev_tooling.RitualGenerator from the records of
//  QtCoap/6.12.0/QtCoap/private/qcoapinternalrequest_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCoap/QtCoap>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCoap/private/qcoapinternalrequest_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCoap/private/qcoapinternalmessage_p.h>
#include <QtCoap/private/qcoaprequest_p.h>
#include <QtCoap/qcoaprequest.h>
#include <QtCore/qloggingcategory.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtcoap/src/coap/qcoapinternalmessage.cpp, line 21, as _ZN27QCoapInternalMessagePrivateD2Ev
inline QCoapInternalMessagePrivate::~QCoapInternalMessagePrivate()
{
}
//  -----------------------------------------------------------------------

//  A QCoapInternalRequestPrivate that Python can take functions over in. Every QCoapInternalRequestPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQCoapInternalRequestPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQCoapInternalRequestPrivate : public QCoapInternalRequestPrivate {
public:
  using QCoapInternalRequestPrivate::QCoapInternalRequestPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQCoapInternalRequestPrivateCall0 cuteCall = reinterpret_cast<CuteQCoapInternalRequestPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QCoapInternalRequestPrivate::QCoapInternalRequestPrivate()
extern "C" Q_DECL_EXPORT
QCoapInternalRequestPrivate *ritual_ZN27QCoapInternalRequestPrivateC1Ev() {
  return new CuteQCoapInternalRequestPrivate();
}

//  QCoapInternalRequest *QCoapInternalRequestPrivate::q_func()
extern "C" Q_DECL_EXPORT
QCoapInternalRequest *ritual_ZN27QCoapInternalRequestPrivate6q_funcEv(
    QCoapInternalRequestPrivate *self) {
  return self->q_func();
}

//  const QCoapInternalRequest *QCoapInternalRequestPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QCoapInternalRequest *ritual_ZNK27QCoapInternalRequestPrivate6q_funcEv(
    const QCoapInternalRequestPrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qurl.h>
#include <QtCore/qbytearray.h>

//  reads the data member QUrl QCoapInternalRequestPrivate::targetUri
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_27QCoapInternalRequestPrivate9targetUri(
    QCoapInternalRequestPrivate *self) {
  return &self->targetUri;
}

//  writes the data member QUrl QCoapInternalRequestPrivate::targetUri
extern "C" Q_DECL_EXPORT
void ritual_set_27QCoapInternalRequestPrivate9targetUri(
    QCoapInternalRequestPrivate *self,
    const QUrl *value) {
  self->targetUri = *value;
}

//  reads the data member QtCoap::Method QCoapInternalRequestPrivate::method
extern "C" Q_DECL_EXPORT
QtCoap::Method ritual_get_27QCoapInternalRequestPrivate6method(
    QCoapInternalRequestPrivate *self) {
  return self->method;
}

//  writes the data member QtCoap::Method QCoapInternalRequestPrivate::method
extern "C" Q_DECL_EXPORT
void ritual_set_27QCoapInternalRequestPrivate6method(
    QCoapInternalRequestPrivate *self,
    QtCoap::Method value) {
  self->method = value;
}

//  reads the data member QCoapConnection *
//      QCoapInternalRequestPrivate::connection
extern "C" Q_DECL_EXPORT
QCoapConnection *ritual_get_27QCoapInternalRequestPrivate10connection(
    QCoapInternalRequestPrivate *self) {
  return self->connection;
}

//  writes the data member QCoapConnection *
//      QCoapInternalRequestPrivate::connection
extern "C" Q_DECL_EXPORT
void ritual_set_27QCoapInternalRequestPrivate10connection(
    QCoapInternalRequestPrivate *self,
    QCoapConnection *value) {
  self->connection = value;
}

//  reads the data member QByteArray QCoapInternalRequestPrivate::fullPayload
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_27QCoapInternalRequestPrivate11fullPayload(
    QCoapInternalRequestPrivate *self) {
  return &self->fullPayload;
}

//  writes the data member QByteArray
//      QCoapInternalRequestPrivate::fullPayload
extern "C" Q_DECL_EXPORT
void ritual_set_27QCoapInternalRequestPrivate11fullPayload(
    QCoapInternalRequestPrivate *self,
    const QByteArray *value) {
  self->fullPayload = *value;
}

//  reads the data member uint QCoapInternalRequestPrivate::timeout
extern "C" Q_DECL_EXPORT
uint ritual_get_27QCoapInternalRequestPrivate7timeout(
    QCoapInternalRequestPrivate *self) {
  return self->timeout;
}

//  writes the data member uint QCoapInternalRequestPrivate::timeout
extern "C" Q_DECL_EXPORT
void ritual_set_27QCoapInternalRequestPrivate7timeout(
    QCoapInternalRequestPrivate *self,
    uint value) {
  self->timeout = value;
}

//  reads the data member uint
//      QCoapInternalRequestPrivate::retransmissionCounter
extern "C" Q_DECL_EXPORT
uint ritual_get_27QCoapInternalRequestPrivate21retransmissionCounter(
    QCoapInternalRequestPrivate *self) {
  return self->retransmissionCounter;
}

//  writes the data member uint
//      QCoapInternalRequestPrivate::retransmissionCounter
extern "C" Q_DECL_EXPORT
void ritual_set_27QCoapInternalRequestPrivate21retransmissionCounter(
    QCoapInternalRequestPrivate *self,
    uint value) {
  self->retransmissionCounter = value;
}

//  reads the data member QTimer * QCoapInternalRequestPrivate::timeoutTimer
extern "C" Q_DECL_EXPORT
QTimer *ritual_get_27QCoapInternalRequestPrivate12timeoutTimer(
    QCoapInternalRequestPrivate *self) {
  return self->timeoutTimer;
}

//  writes the data member QTimer * QCoapInternalRequestPrivate::timeoutTimer
extern "C" Q_DECL_EXPORT
void ritual_set_27QCoapInternalRequestPrivate12timeoutTimer(
    QCoapInternalRequestPrivate *self,
    QTimer *value) {
  self->timeoutTimer = value;
}

//  reads the data member QTimer *
//      QCoapInternalRequestPrivate::maxTransmitWaitTimer
extern "C" Q_DECL_EXPORT
QTimer *ritual_get_27QCoapInternalRequestPrivate20maxTransmitWaitTimer(
    QCoapInternalRequestPrivate *self) {
  return self->maxTransmitWaitTimer;
}

//  writes the data member QTimer *
//      QCoapInternalRequestPrivate::maxTransmitWaitTimer
extern "C" Q_DECL_EXPORT
void ritual_set_27QCoapInternalRequestPrivate20maxTransmitWaitTimer(
    QCoapInternalRequestPrivate *self,
    QTimer *value) {
  self->maxTransmitWaitTimer = value;
}

//  reads the data member QTimer *
//      QCoapInternalRequestPrivate::multicastExpireTimer
extern "C" Q_DECL_EXPORT
QTimer *ritual_get_27QCoapInternalRequestPrivate20multicastExpireTimer(
    QCoapInternalRequestPrivate *self) {
  return self->multicastExpireTimer;
}

//  writes the data member QTimer *
//      QCoapInternalRequestPrivate::multicastExpireTimer
extern "C" Q_DECL_EXPORT
void ritual_set_27QCoapInternalRequestPrivate20multicastExpireTimer(
    QCoapInternalRequestPrivate *self,
    QTimer *value) {
  self->multicastExpireTimer = value;
}

//  reads the data member bool QCoapInternalRequestPrivate::observeCancelled
extern "C" Q_DECL_EXPORT
bool ritual_get_27QCoapInternalRequestPrivate16observeCancelled(
    QCoapInternalRequestPrivate *self) {
  return self->observeCancelled;
}

//  writes the data member bool QCoapInternalRequestPrivate::observeCancelled
extern "C" Q_DECL_EXPORT
void ritual_set_27QCoapInternalRequestPrivate16observeCancelled(
    QCoapInternalRequestPrivate *self,
    bool value) {
  self->observeCancelled = value;
}

//  reads the data member bool
//      QCoapInternalRequestPrivate::transmissionInProgress
extern "C" Q_DECL_EXPORT
bool ritual_get_27QCoapInternalRequestPrivate22transmissionInProgress(
    QCoapInternalRequestPrivate *self) {
  return self->transmissionInProgress;
}

//  writes the data member bool
//      QCoapInternalRequestPrivate::transmissionInProgress
extern "C" Q_DECL_EXPORT
void ritual_set_27QCoapInternalRequestPrivate22transmissionInProgress(
    QCoapInternalRequestPrivate *self,
    bool value) {
  self->transmissionInProgress = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQCoapInternalRequestPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCoapInternalRequestPrivate(
    QCoapInternalRequestPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCoapInternalRequestPrivate *>(self)->take(key, call);
}

//  the QMetaType of QCoapInternalRequestPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCoapInternalRequestPrivate() {
  return new QMetaType(QMetaType::fromType<QCoapInternalRequestPrivate>());
}
