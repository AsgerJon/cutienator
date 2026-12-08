//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeotiledmapreply_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeotiledmapreply_p_p.h>
#include <QtLocation/private/qgeotilespec_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeotiledmapreply_p.h>
#include <QtLocation/private/qgeotiledmapreply_p_p.h>
#include <QtCore/qdebug.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtlocation/src/location/maps/qgeotiledmapreply.cpp, line 249, as _ZN24QGeoTiledMapReplyPrivateC1ERK12QGeoTileSpec
inline QGeoTiledMapReplyPrivate::QGeoTiledMapReplyPrivate(const QGeoTileSpec &spec)
    : spec(spec)
{}

//  from ../qtlocation/src/location/maps/qgeotiledmapreply.cpp, line 253, as _ZN24QGeoTiledMapReplyPrivateC1EN17QGeoTiledMapReply5ErrorERK7QString
inline QGeoTiledMapReplyPrivate::QGeoTiledMapReplyPrivate(QGeoTiledMapReply::Error error, const QString &errorString)
    : error(error),
      errorString(errorString),
      isFinished(true)
{}
//  -----------------------------------------------------------------------

//  QGeoTiledMapReplyPrivate::QGeoTiledMapReplyPrivate(const QGeoTileSpec
//      &spec)
extern "C" Q_DECL_EXPORT
QGeoTiledMapReplyPrivate *ritual_ZN24QGeoTiledMapReplyPrivateC1ERK12QGeoTileSpec(
    const QGeoTileSpec *spec) {
  return new QGeoTiledMapReplyPrivate(*spec);
}

//  QGeoTiledMapReplyPrivate::QGeoTiledMapReplyPrivate(QGeoTiledMapReply::Err
//      or error, const QString &errorString)
extern "C" Q_DECL_EXPORT
QGeoTiledMapReplyPrivate *ritual_ZN24QGeoTiledMapReplyPrivateC1EN17QGeoTiledMapReply5ErrorERK7QString(
    QGeoTiledMapReply::Error error,
    const QString *errorString) {
  return new QGeoTiledMapReplyPrivate(error, *errorString);
}

//  QGeoTiledMapReplyPrivate::~QGeoTiledMapReplyPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QGeoTiledMapReplyPrivateD1Ev(
    QGeoTiledMapReplyPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  QGeoTiledMapReplyPrivate::QGeoTiledMapReplyPrivate(const
//      QGeoTiledMapReplyPrivate &other)
extern "C" Q_DECL_EXPORT
QGeoTiledMapReplyPrivate *ritual_ZN24QGeoTiledMapReplyPrivateC1ERKS_(
    const QGeoTiledMapReplyPrivate *other) {
  return new QGeoTiledMapReplyPrivate(*other);
}

//  reads the data member QGeoTiledMapReply::Error
//      QGeoTiledMapReplyPrivate::error
extern "C" Q_DECL_EXPORT
QGeoTiledMapReply::Error ritual_get_24QGeoTiledMapReplyPrivate5error(
    QGeoTiledMapReplyPrivate *self) {
  return self->error;
}

//  writes the data member QGeoTiledMapReply::Error
//      QGeoTiledMapReplyPrivate::error
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoTiledMapReplyPrivate5error(
    QGeoTiledMapReplyPrivate *self,
    QGeoTiledMapReply::Error value) {
  self->error = value;
}

//  reads the data member QString QGeoTiledMapReplyPrivate::errorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QGeoTiledMapReplyPrivate11errorString(
    QGeoTiledMapReplyPrivate *self) {
  return new QString(self->errorString);
}

//  writes the data member QString QGeoTiledMapReplyPrivate::errorString
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoTiledMapReplyPrivate11errorString(
    QGeoTiledMapReplyPrivate *self,
    const QString *value) {
  self->errorString = *value;
}

//  reads the data member bool QGeoTiledMapReplyPrivate::isFinished
extern "C" Q_DECL_EXPORT
bool ritual_get_24QGeoTiledMapReplyPrivate10isFinished(
    QGeoTiledMapReplyPrivate *self) {
  return self->isFinished;
}

//  writes the data member bool QGeoTiledMapReplyPrivate::isFinished
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoTiledMapReplyPrivate10isFinished(
    QGeoTiledMapReplyPrivate *self,
    bool value) {
  self->isFinished = value;
}

//  reads the data member bool QGeoTiledMapReplyPrivate::isCached
extern "C" Q_DECL_EXPORT
bool ritual_get_24QGeoTiledMapReplyPrivate8isCached(
    QGeoTiledMapReplyPrivate *self) {
  return self->isCached;
}

//  writes the data member bool QGeoTiledMapReplyPrivate::isCached
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoTiledMapReplyPrivate8isCached(
    QGeoTiledMapReplyPrivate *self,
    bool value) {
  self->isCached = value;
}

//  reads the data member QGeoTileSpec QGeoTiledMapReplyPrivate::spec
extern "C" Q_DECL_EXPORT
QGeoTileSpec *ritual_get_24QGeoTiledMapReplyPrivate4spec(
    QGeoTiledMapReplyPrivate *self) {
  return &self->spec;
}

//  writes the data member QGeoTileSpec QGeoTiledMapReplyPrivate::spec
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoTiledMapReplyPrivate4spec(
    QGeoTiledMapReplyPrivate *self,
    const QGeoTileSpec *value) {
  self->spec = *value;
}

//  reads the data member QByteArray QGeoTiledMapReplyPrivate::mapImageData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_24QGeoTiledMapReplyPrivate12mapImageData(
    QGeoTiledMapReplyPrivate *self) {
  return &self->mapImageData;
}

//  writes the data member QByteArray QGeoTiledMapReplyPrivate::mapImageData
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoTiledMapReplyPrivate12mapImageData(
    QGeoTiledMapReplyPrivate *self,
    const QByteArray *value) {
  self->mapImageData = *value;
}

//  reads the data member QString QGeoTiledMapReplyPrivate::mapImageFormat
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QGeoTiledMapReplyPrivate14mapImageFormat(
    QGeoTiledMapReplyPrivate *self) {
  return new QString(self->mapImageFormat);
}

//  writes the data member QString QGeoTiledMapReplyPrivate::mapImageFormat
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoTiledMapReplyPrivate14mapImageFormat(
    QGeoTiledMapReplyPrivate *self,
    const QString *value) {
  self->mapImageFormat = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoTiledMapReplyPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoTiledMapReplyPrivate() {
  return new QMetaType(QMetaType::fromType<QGeoTiledMapReplyPrivate>());
}
