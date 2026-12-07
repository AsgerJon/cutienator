//  Written by dev_tooling.RitualGenerator from the records of
//  QtHttpServer/6.12.0/QtHttpServer/private/qhttpserverresponse_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtHttpServer/QtHttpServer>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHttpServer/private/qhttpserverresponse_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHttpServer/QHttpServerResponse>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHttpServer/qhttpserverresponse.h>
#include <QtHttpServer/private/qhttpserverliterals_p.h>
#include <QtHttpServer/private/qhttpserverresponse_p.h>
#include <QtHttpServer/private/qhttpserverresponder_p.h>
#include <QtCore/qfile.h>
#include <QtCore/qjsondocument.h>
#include <QtCore/qjsonobject.h>
#include <QtCore/qmimedatabase.h>
#include <QtNetwork/qtcpsocket.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qthttpserver/src/httpserver/qhttpserverresponse.cpp, line 36, as _ZN26QHttpServerResponsePrivateC1EO10QByteArrayN20QHttpServerResponder10StatusCodeE
inline QHttpServerResponsePrivate::QHttpServerResponsePrivate(
        QByteArray &&d, const QHttpServerResponse::StatusCode sc)
    : data(std::move(d)),
      statusCode(sc)
{ }

//  from ../qthttpserver/src/httpserver/qhttpserverresponse.cpp, line 45, as _ZN26QHttpServerResponsePrivateC1EN20QHttpServerResponder10StatusCodeE
inline QHttpServerResponsePrivate::QHttpServerResponsePrivate(const QHttpServerResponse::StatusCode sc)
    : statusCode(sc)
{ }
//  -----------------------------------------------------------------------

//  QHttpServerResponsePrivate::QHttpServerResponsePrivate(QByteArray &&d,
//      const QHttpServerResponse::StatusCode sc)
extern "C" Q_DECL_EXPORT
QHttpServerResponsePrivate *ritual_ZN26QHttpServerResponsePrivateC1EO10QByteArrayN20QHttpServerResponder10StatusCodeE(
    QByteArray *d,
    const QHttpServerResponse::StatusCode *sc) {
  return new QHttpServerResponsePrivate(std::move(*d), *sc);
}

//  QHttpServerResponsePrivate::QHttpServerResponsePrivate(const
//      QHttpServerResponse::StatusCode sc)
extern "C" Q_DECL_EXPORT
QHttpServerResponsePrivate *ritual_ZN26QHttpServerResponsePrivateC1EN20QHttpServerResponder10StatusCodeE(
    const QHttpServerResponse::StatusCode *sc) {
  return new QHttpServerResponsePrivate(*sc);
}

//  QHttpServerResponsePrivate::~QHttpServerResponsePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QHttpServerResponsePrivateD1Ev(
    QHttpServerResponsePrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtNetwork/qhttpheaders.h>

//  QHttpServerResponsePrivate::QHttpServerResponsePrivate(const
//      QHttpServerResponsePrivate &other)
extern "C" Q_DECL_EXPORT
QHttpServerResponsePrivate *ritual_ZN26QHttpServerResponsePrivateC1ERKS_(
    const QHttpServerResponsePrivate *other) {
  return new QHttpServerResponsePrivate(*other);
}

//  reads the data member QByteArray QHttpServerResponsePrivate::data
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_26QHttpServerResponsePrivate4data(
    QHttpServerResponsePrivate *self) {
  return &self->data;
}

//  writes the data member QByteArray QHttpServerResponsePrivate::data
extern "C" Q_DECL_EXPORT
void ritual_set_26QHttpServerResponsePrivate4data(
    QHttpServerResponsePrivate *self,
    const QByteArray *value) {
  self->data = *value;
}

//  reads the data member QHttpServerResponse::StatusCode
//      QHttpServerResponsePrivate::statusCode
extern "C" Q_DECL_EXPORT
QHttpServerResponse::StatusCode ritual_get_26QHttpServerResponsePrivate10statusCode(
    QHttpServerResponsePrivate *self) {
  return self->statusCode;
}

//  writes the data member QHttpServerResponse::StatusCode
//      QHttpServerResponsePrivate::statusCode
extern "C" Q_DECL_EXPORT
void ritual_set_26QHttpServerResponsePrivate10statusCode(
    QHttpServerResponsePrivate *self,
    QHttpServerResponse::StatusCode value) {
  self->statusCode = value;
}

//  reads the data member QHttpHeaders QHttpServerResponsePrivate::headers
extern "C" Q_DECL_EXPORT
QHttpHeaders *ritual_get_26QHttpServerResponsePrivate7headers(
    QHttpServerResponsePrivate *self) {
  return &self->headers;
}

//  writes the data member QHttpHeaders QHttpServerResponsePrivate::headers
extern "C" Q_DECL_EXPORT
void ritual_set_26QHttpServerResponsePrivate7headers(
    QHttpServerResponsePrivate *self,
    const QHttpHeaders *value) {
  self->headers = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHttpServerResponsePrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHttpServerResponsePrivate() {
  return new QMetaType(QMetaType::fromType<QHttpServerResponsePrivate>());
}
