//  Written by dev_tooling.RitualGenerator from the records of
//  QtHttpServer/qhttpserverwebsocketupgraderesponse.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtHttpServer/qhttpserverwebsocketupgraderesponse.h>
#include <QtCore/qbytearray.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHttpServer/qhttpserverwebsocketupgraderesponse.h>
#include <QtCore/QString>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::Literals::StringLiterals;

//  from ../qthttpserver/src/httpserver/qhttpserverwebsocketupgraderesponse.cpp, line 44, as _ZN35QHttpServerWebSocketUpgradeResponseC1ENS_12ResponseTypeE
inline QHttpServerWebSocketUpgradeResponse::QHttpServerWebSocketUpgradeResponse(ResponseType type)
    : responseType(type), errorMessage("Forbidden"_ba), reserved(nullptr)
{
}

//  from ../qthttpserver/src/httpserver/qhttpserverwebsocketupgraderesponse.cpp, line 52, as _ZN35QHttpServerWebSocketUpgradeResponseC1ENS_12ResponseTypeEi10QByteArray
inline QHttpServerWebSocketUpgradeResponse::QHttpServerWebSocketUpgradeResponse(ResponseType type,
                                                                         int status,
                                                                         QByteArray message)
    : responseType(type), errorStatus(status), errorMessage(message), reserved(nullptr)
{
}
//  -----------------------------------------------------------------------

//  QHttpServerWebSocketUpgradeResponse::QHttpServerWebSocketUpgradeResponse(
//      const QHttpServerWebSocketUpgradeResponse &other)
extern "C" Q_DECL_EXPORT
QHttpServerWebSocketUpgradeResponse *ritual_ZN35QHttpServerWebSocketUpgradeResponseC1ERKS_(
    const QHttpServerWebSocketUpgradeResponse *other) {
  return new QHttpServerWebSocketUpgradeResponse(*other);
}

//  QHttpServerWebSocketUpgradeResponse::QHttpServerWebSocketUpgradeResponse(
//      QHttpServerWebSocketUpgradeResponse &&other)
extern "C" Q_DECL_EXPORT
QHttpServerWebSocketUpgradeResponse *ritual_ZN35QHttpServerWebSocketUpgradeResponseC1EOS_(
    QHttpServerWebSocketUpgradeResponse *other) {
  return new QHttpServerWebSocketUpgradeResponse(std::move(*other));
}

//  QHttpServerWebSocketUpgradeResponse::~QHttpServerWebSocketUpgradeResponse
//      ()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QHttpServerWebSocketUpgradeResponseD1Ev(
    QHttpServerWebSocketUpgradeResponse *self) {
  delete self;
}

//  QHttpServerWebSocketUpgradeResponse
//      &QHttpServerWebSocketUpgradeResponse::operator=(const
//      QHttpServerWebSocketUpgradeResponse &other)
extern "C" Q_DECL_EXPORT
QHttpServerWebSocketUpgradeResponse *ritual_ZN35QHttpServerWebSocketUpgradeResponseaSERKS_(
    QHttpServerWebSocketUpgradeResponse *self,
    const QHttpServerWebSocketUpgradeResponse *other) {
  return &(self->operator=(*other));
}

//  QHttpServerWebSocketUpgradeResponse &QHttpServerWebSocketUpgradeResponse:
//      :operator=(QHttpServerWebSocketUpgradeResponse &&other)
extern "C" Q_DECL_EXPORT
QHttpServerWebSocketUpgradeResponse *ritual_ZN35QHttpServerWebSocketUpgradeResponseaSEOS_(
    QHttpServerWebSocketUpgradeResponse *self,
    QHttpServerWebSocketUpgradeResponse *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QHttpServerWebSocketUpgradeResponse::swap(QHttpServerWebSocketUpgrad
//      eResponse &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QHttpServerWebSocketUpgradeResponse4swapERS_(
    QHttpServerWebSocketUpgradeResponse *self,
    QHttpServerWebSocketUpgradeResponse *other) {
  self->swap(*other);
}

//  ResponseType QHttpServerWebSocketUpgradeResponse::type() const
extern "C" Q_DECL_EXPORT
QHttpServerWebSocketUpgradeResponse::ResponseType ritual_ZNK35QHttpServerWebSocketUpgradeResponse4typeEv(
    const QHttpServerWebSocketUpgradeResponse *self) {
  return self->type();
}

//  int QHttpServerWebSocketUpgradeResponse::denyStatus() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK35QHttpServerWebSocketUpgradeResponse10denyStatusEv(
    const QHttpServerWebSocketUpgradeResponse *self) {
  return self->denyStatus();
}

//  const QByteArray &QHttpServerWebSocketUpgradeResponse::denyMessage()
//      const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNKR35QHttpServerWebSocketUpgradeResponse11denyMessageEv(
    const QHttpServerWebSocketUpgradeResponse *self) {
  return new QByteArray(self->denyMessage());
}

//  QHttpServerWebSocketUpgradeResponse
//      QHttpServerWebSocketUpgradeResponse::accept()
extern "C" Q_DECL_EXPORT
QHttpServerWebSocketUpgradeResponse *ritual_ZN35QHttpServerWebSocketUpgradeResponse6acceptEv() {
  return new QHttpServerWebSocketUpgradeResponse(
      QHttpServerWebSocketUpgradeResponse::accept());
}

//  QHttpServerWebSocketUpgradeResponse
//      QHttpServerWebSocketUpgradeResponse::deny()
extern "C" Q_DECL_EXPORT
QHttpServerWebSocketUpgradeResponse *ritual_ZN35QHttpServerWebSocketUpgradeResponse4denyEv() {
  return new QHttpServerWebSocketUpgradeResponse(
      QHttpServerWebSocketUpgradeResponse::deny());
}

//  QHttpServerWebSocketUpgradeResponse
//      QHttpServerWebSocketUpgradeResponse::deny(int status, QByteArray
//      message)
extern "C" Q_DECL_EXPORT
QHttpServerWebSocketUpgradeResponse *ritual_ZN35QHttpServerWebSocketUpgradeResponse4denyEi10QByteArray(
    int status,
    const QByteArray *message) {
  return new QHttpServerWebSocketUpgradeResponse(
      QHttpServerWebSocketUpgradeResponse::deny(
          status,
          *message));
}

//  QHttpServerWebSocketUpgradeResponse
//      QHttpServerWebSocketUpgradeResponse::passToNext()
extern "C" Q_DECL_EXPORT
QHttpServerWebSocketUpgradeResponse *ritual_ZN35QHttpServerWebSocketUpgradeResponse10passToNextEv() {
  return new QHttpServerWebSocketUpgradeResponse(
      QHttpServerWebSocketUpgradeResponse::passToNext());
}

//  QHttpServerWebSocketUpgradeResponse::QHttpServerWebSocketUpgradeResponse(
//      ResponseType type)
extern "C" Q_DECL_EXPORT
QHttpServerWebSocketUpgradeResponse *ritual_ZN35QHttpServerWebSocketUpgradeResponseC1ENS_12ResponseTypeE(
    QHttpServerWebSocketUpgradeResponse::ResponseType type) {
  return new QHttpServerWebSocketUpgradeResponse(type);
}

//  QHttpServerWebSocketUpgradeResponse::QHttpServerWebSocketUpgradeResponse(
//      ResponseType type, int status, QByteArray message)
extern "C" Q_DECL_EXPORT
QHttpServerWebSocketUpgradeResponse *ritual_ZN35QHttpServerWebSocketUpgradeResponseC1ENS_12ResponseTypeEi10QByteArray(
    QHttpServerWebSocketUpgradeResponse::ResponseType type,
    int status,
    const QByteArray *message) {
  return new QHttpServerWebSocketUpgradeResponse(type, status, *message);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member ResponseType
//      QHttpServerWebSocketUpgradeResponse::responseType
extern "C" Q_DECL_EXPORT
QHttpServerWebSocketUpgradeResponse::ResponseType ritual_get_35QHttpServerWebSocketUpgradeResponse12responseType(
    QHttpServerWebSocketUpgradeResponse *self) {
  return self->responseType;
}

//  writes the data member ResponseType
//      QHttpServerWebSocketUpgradeResponse::responseType
extern "C" Q_DECL_EXPORT
void ritual_set_35QHttpServerWebSocketUpgradeResponse12responseType(
    QHttpServerWebSocketUpgradeResponse *self,
    QHttpServerWebSocketUpgradeResponse::ResponseType value) {
  self->responseType = value;
}

//  reads the data member int
//      QHttpServerWebSocketUpgradeResponse::errorStatus
extern "C" Q_DECL_EXPORT
int ritual_get_35QHttpServerWebSocketUpgradeResponse11errorStatus(
    QHttpServerWebSocketUpgradeResponse *self) {
  return self->errorStatus;
}

//  writes the data member int
//      QHttpServerWebSocketUpgradeResponse::errorStatus
extern "C" Q_DECL_EXPORT
void ritual_set_35QHttpServerWebSocketUpgradeResponse11errorStatus(
    QHttpServerWebSocketUpgradeResponse *self,
    int value) {
  self->errorStatus = value;
}

//  reads the data member QByteArray
//      QHttpServerWebSocketUpgradeResponse::errorMessage
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_35QHttpServerWebSocketUpgradeResponse12errorMessage(
    QHttpServerWebSocketUpgradeResponse *self) {
  return &self->errorMessage;
}

//  writes the data member QByteArray
//      QHttpServerWebSocketUpgradeResponse::errorMessage
extern "C" Q_DECL_EXPORT
void ritual_set_35QHttpServerWebSocketUpgradeResponse12errorMessage(
    QHttpServerWebSocketUpgradeResponse *self,
    const QByteArray *value) {
  self->errorMessage = *value;
}

//  reads the data member void *
//      QHttpServerWebSocketUpgradeResponse::reserved
extern "C" Q_DECL_EXPORT
void *ritual_get_35QHttpServerWebSocketUpgradeResponse8reserved(
    QHttpServerWebSocketUpgradeResponse *self) {
  return self->reserved;
}

//  writes the data member void *
//      QHttpServerWebSocketUpgradeResponse::reserved
extern "C" Q_DECL_EXPORT
void ritual_set_35QHttpServerWebSocketUpgradeResponse8reserved(
    QHttpServerWebSocketUpgradeResponse *self,
    void *value) {
  self->reserved = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHttpServerWebSocketUpgradeResponse, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHttpServerWebSocketUpgradeResponse() {
  return new QMetaType(QMetaType::fromType<QHttpServerWebSocketUpgradeResponse>());
}
