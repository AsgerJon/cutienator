//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qhttp2connection_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/6.12.0/QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(http)
#include <QtNetwork/6.12.0/QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/6.12.0/QtNetwork/private/qhttp2connection_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QHttp2Stream::Configuration::~Configuration()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2Stream13ConfigurationD1Ev(
    QHttp2Stream::Configuration *self) {
  delete self;
}

#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(http)

//  QHttp2Stream::Configuration::Configuration()
extern "C" Q_DECL_EXPORT
QHttp2Stream::Configuration *ritual_ZN12QHttp2Stream13ConfigurationC1Ev() {
  return new QHttp2Stream::Configuration();
}

//  QHttp2Stream::Configuration::Configuration(const
//      QHttp2Stream::Configuration &other)
extern "C" Q_DECL_EXPORT
QHttp2Stream::Configuration *ritual_ZN12QHttp2Stream13ConfigurationC1ERKS0_(
    const QHttp2Stream::Configuration *other) {
  return new QHttp2Stream::Configuration(*other);
}

//  reads the data member bool QHttp2Stream::Configuration::useDownloadBuffer
extern "C" Q_DECL_EXPORT
bool ritual_get_12QHttp2Stream13Configuration17useDownloadBuffer(
    QHttp2Stream::Configuration *self) {
  return self->useDownloadBuffer;
}

//  writes the data member bool
//      QHttp2Stream::Configuration::useDownloadBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_12QHttp2Stream13Configuration17useDownloadBuffer(
    QHttp2Stream::Configuration *self,
    bool value) {
  self->useDownloadBuffer = value;
}

//  reads the data member bool QHttp2Stream::Configuration::useHeaderBuffer
extern "C" Q_DECL_EXPORT
bool ritual_get_12QHttp2Stream13Configuration15useHeaderBuffer(
    QHttp2Stream::Configuration *self) {
  return self->useHeaderBuffer;
}

//  writes the data member bool QHttp2Stream::Configuration::useHeaderBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_12QHttp2Stream13Configuration15useHeaderBuffer(
    QHttp2Stream::Configuration *self,
    bool value) {
  self->useHeaderBuffer = value;
}

#endif  // QT_CONFIG(http)
