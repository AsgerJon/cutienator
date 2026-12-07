//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeoroutereply_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeoroutereply_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/qgeorouterequest.h>
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/qgeoroutereply.h>
#include <QtLocation/private/qgeoroutereply_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtlocation/src/location/maps/qgeoroutereply.cpp, line 233, as _ZN21QGeoRouteReplyPrivateC1ERK16QGeoRouteRequest
inline QGeoRouteReplyPrivate::QGeoRouteReplyPrivate(const QGeoRouteRequest &request)
    : request(request)
{}

//  from ../qtlocation/src/location/maps/qgeoroutereply.cpp, line 237, as _ZN21QGeoRouteReplyPrivateC1EN14QGeoRouteReply5ErrorE7QString
inline QGeoRouteReplyPrivate::QGeoRouteReplyPrivate(QGeoRouteReply::Error error, QString errorString)
    : error(error),
      errorString(errorString),
      isFinished(true)
{}
//  -----------------------------------------------------------------------

//  QGeoRouteReplyPrivate::QGeoRouteReplyPrivate(const QGeoRouteRequest
//      &request)
extern "C" Q_DECL_EXPORT
QGeoRouteReplyPrivate *ritual_ZN21QGeoRouteReplyPrivateC1ERK16QGeoRouteRequest(
    const QGeoRouteRequest *request) {
  return new QGeoRouteReplyPrivate(*request);
}

//  QGeoRouteReplyPrivate::QGeoRouteReplyPrivate(QGeoRouteReply::Error error,
//      QString errorString)
extern "C" Q_DECL_EXPORT
QGeoRouteReplyPrivate *ritual_ZN21QGeoRouteReplyPrivateC1EN14QGeoRouteReply5ErrorE7QString(
    QGeoRouteReply::Error error,
    const QString *errorString) {
  return new QGeoRouteReplyPrivate(error, *errorString);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtLocation/qgeoroute.h>
#include <QtCore/qlist.h>

//  reads the data member QGeoRouteReply::Error QGeoRouteReplyPrivate::error
extern "C" Q_DECL_EXPORT
QGeoRouteReply::Error ritual_get_21QGeoRouteReplyPrivate5error(
    QGeoRouteReplyPrivate *self) {
  return self->error;
}

//  writes the data member QGeoRouteReply::Error QGeoRouteReplyPrivate::error
extern "C" Q_DECL_EXPORT
void ritual_set_21QGeoRouteReplyPrivate5error(
    QGeoRouteReplyPrivate *self,
    QGeoRouteReply::Error value) {
  self->error = value;
}

//  reads the data member QString QGeoRouteReplyPrivate::errorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QGeoRouteReplyPrivate11errorString(
    QGeoRouteReplyPrivate *self) {
  return new QString(self->errorString);
}

//  writes the data member QString QGeoRouteReplyPrivate::errorString
extern "C" Q_DECL_EXPORT
void ritual_set_21QGeoRouteReplyPrivate11errorString(
    QGeoRouteReplyPrivate *self,
    const QString *value) {
  self->errorString = *value;
}

//  reads the data member bool QGeoRouteReplyPrivate::isFinished
extern "C" Q_DECL_EXPORT
bool ritual_get_21QGeoRouteReplyPrivate10isFinished(
    QGeoRouteReplyPrivate *self) {
  return self->isFinished;
}

//  writes the data member bool QGeoRouteReplyPrivate::isFinished
extern "C" Q_DECL_EXPORT
void ritual_set_21QGeoRouteReplyPrivate10isFinished(
    QGeoRouteReplyPrivate *self,
    bool value) {
  self->isFinished = value;
}

//  reads the data member QGeoRouteRequest QGeoRouteReplyPrivate::request
extern "C" Q_DECL_EXPORT
QGeoRouteRequest *ritual_get_21QGeoRouteReplyPrivate7request(
    QGeoRouteReplyPrivate *self) {
  return &self->request;
}

//  writes the data member QGeoRouteRequest QGeoRouteReplyPrivate::request
extern "C" Q_DECL_EXPORT
void ritual_set_21QGeoRouteReplyPrivate7request(
    QGeoRouteReplyPrivate *self,
    const QGeoRouteRequest *value) {
  self->request = *value;
}

//  reads the data member QList<QGeoRoute> QGeoRouteReplyPrivate::routes
extern "C" Q_DECL_EXPORT
QList<QGeoRoute> *ritual_get_21QGeoRouteReplyPrivate6routes(
    QGeoRouteReplyPrivate *self) {
  return &self->routes;
}

//  writes the data member QList<QGeoRoute> QGeoRouteReplyPrivate::routes
extern "C" Q_DECL_EXPORT
void ritual_set_21QGeoRouteReplyPrivate6routes(
    QGeoRouteReplyPrivate *self,
    const QList<QGeoRoute> *value) {
  self->routes = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoRouteReplyPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoRouteReplyPrivate() {
  return new QMetaType(QMetaType::fromType<QGeoRouteReplyPrivate>());
}
