//  Written by dev_tooling.RitualGenerator from the records of QtHttpServer/6
//  .12.0/QtHttpServer/private/qhttpserverhttp2protocolhandler_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtHttpServer/qthttpserverglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if QT_CONFIG(http) && QT_CONFIG(ssl)
#if QT_CONFIG(http)
#if QT_CONFIG(ssl)
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtHttpServer/QtHttpServer>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHttpServer/6.12.0/QtHttpServer/private/qhttpserverhttp2protocolhandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QHttpServerHttp2Data::~QHttpServerHttp2Data()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QHttpServerHttp2DataD1Ev(QHttpServerHttp2Data *self) {
  delete self;
}

#endif  // QT_CONFIG(ssl)
#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http) && QT_CONFIG(ssl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(http) && QT_CONFIG(ssl)
#if QT_CONFIG(http)
#if QT_CONFIG(ssl)

//  QHttpServerHttp2Data::QHttpServerHttp2Data()
extern "C" Q_DECL_EXPORT
QHttpServerHttp2Data *ritual_ZN20QHttpServerHttp2DataC1Ev() {
  return new QHttpServerHttp2Data();
}

//  QHttpServerHttp2Data::QHttpServerHttp2Data(const QHttpServerHttp2Data
//      &other)
extern "C" Q_DECL_EXPORT
QHttpServerHttp2Data *ritual_ZN20QHttpServerHttp2DataC1ERKS_(
    const QHttpServerHttp2Data *other) {
  return new QHttpServerHttp2Data(*other);
}

//  reads the data member qsizetype QHttpServerHttp2Data::numberOfHeaders
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_20QHttpServerHttp2Data15numberOfHeaders(
    QHttpServerHttp2Data *self) {
  return self->numberOfHeaders;
}

//  writes the data member qsizetype QHttpServerHttp2Data::numberOfHeaders
extern "C" Q_DECL_EXPORT
void ritual_set_20QHttpServerHttp2Data15numberOfHeaders(
    QHttpServerHttp2Data *self,
    qsizetype value) {
  self->numberOfHeaders = value;
}

//  reads the data member qsizetype QHttpServerHttp2Data::headersSize
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_20QHttpServerHttp2Data11headersSize(
    QHttpServerHttp2Data *self) {
  return self->headersSize;
}

//  writes the data member qsizetype QHttpServerHttp2Data::headersSize
extern "C" Q_DECL_EXPORT
void ritual_set_20QHttpServerHttp2Data11headersSize(
    QHttpServerHttp2Data *self,
    qsizetype value) {
  self->headersSize = value;
}

//  reads the data member qsizetype QHttpServerHttp2Data::dataSize
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_20QHttpServerHttp2Data8dataSize(
    QHttpServerHttp2Data *self) {
  return self->dataSize;
}

//  writes the data member qsizetype QHttpServerHttp2Data::dataSize
extern "C" Q_DECL_EXPORT
void ritual_set_20QHttpServerHttp2Data8dataSize(
    QHttpServerHttp2Data *self,
    qsizetype value) {
  self->dataSize = value;
}

//  reads the data member bool QHttpServerHttp2Data::done
extern "C" Q_DECL_EXPORT
bool ritual_get_20QHttpServerHttp2Data4done(QHttpServerHttp2Data *self) {
  return self->done;
}

//  writes the data member bool QHttpServerHttp2Data::done
extern "C" Q_DECL_EXPORT
void ritual_set_20QHttpServerHttp2Data4done(
    QHttpServerHttp2Data *self,
    bool value) {
  self->done = value;
}

#endif  // QT_CONFIG(ssl)
#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http) && QT_CONFIG(ssl)
