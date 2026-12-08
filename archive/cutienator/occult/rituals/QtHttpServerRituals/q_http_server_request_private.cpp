//  Written by dev_tooling.RitualGenerator from the records of
//  QtHttpServer/6.12.0/QtHttpServer/private/qhttpserverrequest_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtCore/private/qglobal_p.h>
#include <QtHttpServer/QtHttpServer>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHttpServer/private/qhttpserverrequest_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/qhostaddress.h>
#include <QtNetwork/qsslconfiguration.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHttpServer/private/qhttpserverrequest_p.h>
#include <QtHttpServer/private/qhttpserverparser_p.h>
#include <QtHttpServer/qhttpserverrequest.h>
#include <QtNetwork/qhttpheaders.h>
#include <QtCore/qdebug.h>
#include <QtCore/qloggingcategory.h>
#include <QtNetwork/qtcpsocket.h>
#if QT_CONFIG(ssl)
#include <QtNetwork/qsslsocket.h>
#endif
#if QT_CONFIG(http)
#include <QtNetwork/private/qhttp2connection_p.h>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from ../qthttpserver/src/httpserver/qhttpserverrequest.cpp, line 53, as _ZN25QHttpServerRequestPrivateC1ERK12QHostAddresstS2_t
inline QHttpServerRequestPrivate::QHttpServerRequestPrivate(const QHostAddress &remoteAddress,
                                                     quint16 remotePort,
                                                     const QHostAddress &localAddress,
                                                     quint16 localPort)
    : remoteAddress(remoteAddress),
      remotePort(remotePort),
      localAddress(localAddress),
      localPort(localPort)
{
}

//  from ../qthttpserver/src/httpserver/qhttpserverrequest.cpp, line 68, as _ZN25QHttpServerRequestPrivateC1ERK12QHostAddresstS2_tRK17QSslConfiguration
#if QT_CONFIG(ssl)
inline QHttpServerRequestPrivate::QHttpServerRequestPrivate(const QHostAddress &remoteAddress,
                                                     quint16 remotePort,
                                                     const QHostAddress &localAddress,
                                                     quint16 localPort,
                                                     const QSslConfiguration &sslConfiguration)
    : remoteAddress(remoteAddress),
      remotePort(remotePort),
      localAddress(localAddress),
      localPort(localPort),
      sslConfiguration(sslConfiguration)
{
}
#endif  // QT_CONFIG(ssl)
//  -----------------------------------------------------------------------

//  QHttpServerRequestPrivate::QHttpServerRequestPrivate(const QHostAddress
//      &remoteAddress, quint16 remotePort, const QHostAddress &localAddress,
//      quint16 localPort)
extern "C" Q_DECL_EXPORT
QHttpServerRequestPrivate *ritual_ZN25QHttpServerRequestPrivateC1ERK12QHostAddresstS2_t(
    const QHostAddress *remoteAddress,
    quint16 remotePort,
    const QHostAddress *localAddress,
    quint16 localPort) {
  return new QHttpServerRequestPrivate(
      *remoteAddress,
      remotePort,
      *localAddress,
      localPort);
}

#if QT_CONFIG(ssl)
//  QHttpServerRequestPrivate::QHttpServerRequestPrivate(const QHostAddress
//      &remoteAddress, quint16 remotePort, const QHostAddress &localAddress,
//      quint16 localPort, const QSslConfiguration &sslConfiguration)
extern "C" Q_DECL_EXPORT
QHttpServerRequestPrivate *ritual_ZN25QHttpServerRequestPrivateC1ERK12QHostAddresstS2_tRK17QSslConfiguration(
    const QHostAddress *remoteAddress,
    quint16 remotePort,
    const QHostAddress *localAddress,
    quint16 localPort,
    const QSslConfiguration *sslConfiguration) {
  return new QHttpServerRequestPrivate(
      *remoteAddress,
      remotePort,
      *localAddress,
      localPort,
      *sslConfiguration);
}
#endif  // QT_CONFIG(ssl)

//  QHttpServerRequestPrivate::QHttpServerRequestPrivate()
extern "C" Q_DECL_EXPORT
QHttpServerRequestPrivate *ritual_ZN25QHttpServerRequestPrivateC1Ev() {
  return new QHttpServerRequestPrivate();
}

//  QHttpServerRequestPrivate::QHttpServerRequestPrivate(const
//      QHttpServerRequestPrivate &other)
extern "C" Q_DECL_EXPORT
QHttpServerRequestPrivate *ritual_ZN25QHttpServerRequestPrivateC1ERKS_(
    const QHttpServerRequestPrivate *other) {
  return new QHttpServerRequestPrivate(*other);
}

//  QHttpServerRequestPrivate::~QHttpServerRequestPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QHttpServerRequestPrivateD1Ev(
    QHttpServerRequestPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qurl.h>
#include <QtCore/qbytearray.h>

//  reads the data member QUrl QHttpServerRequestPrivate::url
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_25QHttpServerRequestPrivate3url(
    QHttpServerRequestPrivate *self) {
  return &self->url;
}

//  writes the data member QUrl QHttpServerRequestPrivate::url
extern "C" Q_DECL_EXPORT
void ritual_set_25QHttpServerRequestPrivate3url(
    QHttpServerRequestPrivate *self,
    const QUrl *value) {
  self->url = *value;
}

//  reads the data member QHttpServerRequest::Method
//      QHttpServerRequestPrivate::method
extern "C" Q_DECL_EXPORT
QHttpServerRequest::Method ritual_get_25QHttpServerRequestPrivate6method(
    QHttpServerRequestPrivate *self) {
  return self->method;
}

//  writes the data member QHttpServerRequest::Method
//      QHttpServerRequestPrivate::method
extern "C" Q_DECL_EXPORT
void ritual_set_25QHttpServerRequestPrivate6method(
    QHttpServerRequestPrivate *self,
    QHttpServerRequest::Method value) {
  self->method = value;
}

//  reads the data member QHttpHeaders QHttpServerRequestPrivate::headers
extern "C" Q_DECL_EXPORT
QHttpHeaders *ritual_get_25QHttpServerRequestPrivate7headers(
    QHttpServerRequestPrivate *self) {
  return &self->headers;
}

//  writes the data member QHttpHeaders QHttpServerRequestPrivate::headers
extern "C" Q_DECL_EXPORT
void ritual_set_25QHttpServerRequestPrivate7headers(
    QHttpServerRequestPrivate *self,
    const QHttpHeaders *value) {
  self->headers = *value;
}

//  reads the data member QHostAddress
//      QHttpServerRequestPrivate::remoteAddress
extern "C" Q_DECL_EXPORT
QHostAddress *ritual_get_25QHttpServerRequestPrivate13remoteAddress(
    QHttpServerRequestPrivate *self) {
  return &self->remoteAddress;
}

//  writes the data member QHostAddress
//      QHttpServerRequestPrivate::remoteAddress
extern "C" Q_DECL_EXPORT
void ritual_set_25QHttpServerRequestPrivate13remoteAddress(
    QHttpServerRequestPrivate *self,
    const QHostAddress *value) {
  self->remoteAddress = *value;
}

//  reads the data member quint16 QHttpServerRequestPrivate::remotePort
extern "C" Q_DECL_EXPORT
quint16 ritual_get_25QHttpServerRequestPrivate10remotePort(
    QHttpServerRequestPrivate *self) {
  return self->remotePort;
}

//  writes the data member quint16 QHttpServerRequestPrivate::remotePort
extern "C" Q_DECL_EXPORT
void ritual_set_25QHttpServerRequestPrivate10remotePort(
    QHttpServerRequestPrivate *self,
    quint16 value) {
  self->remotePort = value;
}

//  reads the data member QHostAddress
//      QHttpServerRequestPrivate::localAddress
extern "C" Q_DECL_EXPORT
QHostAddress *ritual_get_25QHttpServerRequestPrivate12localAddress(
    QHttpServerRequestPrivate *self) {
  return &self->localAddress;
}

//  writes the data member QHostAddress
//      QHttpServerRequestPrivate::localAddress
extern "C" Q_DECL_EXPORT
void ritual_set_25QHttpServerRequestPrivate12localAddress(
    QHttpServerRequestPrivate *self,
    const QHostAddress *value) {
  self->localAddress = *value;
}

//  reads the data member quint16 QHttpServerRequestPrivate::localPort
extern "C" Q_DECL_EXPORT
quint16 ritual_get_25QHttpServerRequestPrivate9localPort(
    QHttpServerRequestPrivate *self) {
  return self->localPort;
}

//  writes the data member quint16 QHttpServerRequestPrivate::localPort
extern "C" Q_DECL_EXPORT
void ritual_set_25QHttpServerRequestPrivate9localPort(
    QHttpServerRequestPrivate *self,
    quint16 value) {
  self->localPort = value;
}

//  reads the data member int QHttpServerRequestPrivate::majorVersion
extern "C" Q_DECL_EXPORT
int ritual_get_25QHttpServerRequestPrivate12majorVersion(
    QHttpServerRequestPrivate *self) {
  return self->majorVersion;
}

//  writes the data member int QHttpServerRequestPrivate::majorVersion
extern "C" Q_DECL_EXPORT
void ritual_set_25QHttpServerRequestPrivate12majorVersion(
    QHttpServerRequestPrivate *self,
    int value) {
  self->majorVersion = value;
}

//  reads the data member int QHttpServerRequestPrivate::minorVersion
extern "C" Q_DECL_EXPORT
int ritual_get_25QHttpServerRequestPrivate12minorVersion(
    QHttpServerRequestPrivate *self) {
  return self->minorVersion;
}

//  writes the data member int QHttpServerRequestPrivate::minorVersion
extern "C" Q_DECL_EXPORT
void ritual_set_25QHttpServerRequestPrivate12minorVersion(
    QHttpServerRequestPrivate *self,
    int value) {
  self->minorVersion = value;
}

#if QT_CONFIG(ssl)
//  reads the data member QSslConfiguration
//      QHttpServerRequestPrivate::sslConfiguration
extern "C" Q_DECL_EXPORT
QSslConfiguration *ritual_get_25QHttpServerRequestPrivate16sslConfiguration(
    QHttpServerRequestPrivate *self) {
  return &self->sslConfiguration;
}
#endif  // QT_CONFIG(ssl)

#if QT_CONFIG(ssl)
//  writes the data member QSslConfiguration
//      QHttpServerRequestPrivate::sslConfiguration
extern "C" Q_DECL_EXPORT
void ritual_set_25QHttpServerRequestPrivate16sslConfiguration(
    QHttpServerRequestPrivate *self,
    const QSslConfiguration *value) {
  self->sslConfiguration = *value;
}
#endif  // QT_CONFIG(ssl)

//  reads the data member QByteArray QHttpServerRequestPrivate::body
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_25QHttpServerRequestPrivate4body(
    QHttpServerRequestPrivate *self) {
  return &self->body;
}

//  writes the data member QByteArray QHttpServerRequestPrivate::body
extern "C" Q_DECL_EXPORT
void ritual_set_25QHttpServerRequestPrivate4body(
    QHttpServerRequestPrivate *self,
    const QByteArray *value) {
  self->body = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHttpServerRequestPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHttpServerRequestPrivate() {
  return new QMetaType(QMetaType::fromType<QHttpServerRequestPrivate>());
}
