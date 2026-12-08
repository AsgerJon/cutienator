//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeocodereply_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeocodereply_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QGeoCodeReplyPrivate::QGeoCodeReplyPrivate()
extern "C" Q_DECL_EXPORT
QGeoCodeReplyPrivate *ritual_ZN20QGeoCodeReplyPrivateC1Ev() {
  return new QGeoCodeReplyPrivate();
}

//  QGeoCodeReplyPrivate::QGeoCodeReplyPrivate(QGeoCodeReply::Error error,
//      const QString &errorString)
extern "C" Q_DECL_EXPORT
QGeoCodeReplyPrivate *ritual_ZN20QGeoCodeReplyPrivateC1EN13QGeoCodeReply5ErrorERK7QString(
    QGeoCodeReply::Error error,
    const QString *errorString) {
  return new QGeoCodeReplyPrivate(error, *errorString);
}

//  const QGeoCodeReplyPrivate *QGeoCodeReplyPrivate::get(const QGeoCodeReply
//      &reply)
extern "C" Q_DECL_EXPORT
const QGeoCodeReplyPrivate *ritual_ZN20QGeoCodeReplyPrivate3getERK13QGeoCodeReply(
    const QGeoCodeReply *reply) {
  return QGeoCodeReplyPrivate::get(*reply);
}

//  QGeoCodeReplyPrivate *QGeoCodeReplyPrivate::get(QGeoCodeReply &reply)
extern "C" Q_DECL_EXPORT
QGeoCodeReplyPrivate *ritual_ZN20QGeoCodeReplyPrivate3getER13QGeoCodeReply(
    QGeoCodeReply *reply) {
  return QGeoCodeReplyPrivate::get(*reply);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtPositioning/qgeoshape.h>
#include <QtPositioning/qgeolocation.h>
#include <QtCore/qlist.h>

//  reads the data member QGeoCodeReply::Error QGeoCodeReplyPrivate::error
extern "C" Q_DECL_EXPORT
QGeoCodeReply::Error ritual_get_20QGeoCodeReplyPrivate5error(
    QGeoCodeReplyPrivate *self) {
  return self->error;
}

//  writes the data member QGeoCodeReply::Error QGeoCodeReplyPrivate::error
extern "C" Q_DECL_EXPORT
void ritual_set_20QGeoCodeReplyPrivate5error(
    QGeoCodeReplyPrivate *self,
    QGeoCodeReply::Error value) {
  self->error = value;
}

//  reads the data member QString QGeoCodeReplyPrivate::errorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QGeoCodeReplyPrivate11errorString(
    QGeoCodeReplyPrivate *self) {
  return new QString(self->errorString);
}

//  writes the data member QString QGeoCodeReplyPrivate::errorString
extern "C" Q_DECL_EXPORT
void ritual_set_20QGeoCodeReplyPrivate11errorString(
    QGeoCodeReplyPrivate *self,
    const QString *value) {
  self->errorString = *value;
}

//  reads the data member bool QGeoCodeReplyPrivate::isFinished
extern "C" Q_DECL_EXPORT
bool ritual_get_20QGeoCodeReplyPrivate10isFinished(
    QGeoCodeReplyPrivate *self) {
  return self->isFinished;
}

//  writes the data member bool QGeoCodeReplyPrivate::isFinished
extern "C" Q_DECL_EXPORT
void ritual_set_20QGeoCodeReplyPrivate10isFinished(
    QGeoCodeReplyPrivate *self,
    bool value) {
  self->isFinished = value;
}

//  reads the data member QGeoShape QGeoCodeReplyPrivate::viewport
extern "C" Q_DECL_EXPORT
QGeoShape *ritual_get_20QGeoCodeReplyPrivate8viewport(
    QGeoCodeReplyPrivate *self) {
  return &self->viewport;
}

//  writes the data member QGeoShape QGeoCodeReplyPrivate::viewport
extern "C" Q_DECL_EXPORT
void ritual_set_20QGeoCodeReplyPrivate8viewport(
    QGeoCodeReplyPrivate *self,
    const QGeoShape *value) {
  self->viewport = *value;
}

//  reads the data member QList<QGeoLocation> QGeoCodeReplyPrivate::locations
extern "C" Q_DECL_EXPORT
QList<QGeoLocation> *ritual_get_20QGeoCodeReplyPrivate9locations(
    QGeoCodeReplyPrivate *self) {
  return &self->locations;
}

//  writes the data member QList<QGeoLocation>
//      QGeoCodeReplyPrivate::locations
extern "C" Q_DECL_EXPORT
void ritual_set_20QGeoCodeReplyPrivate9locations(
    QGeoCodeReplyPrivate *self,
    const QList<QGeoLocation> *value) {
  self->locations = *value;
}

//  reads the data member qsizetype QGeoCodeReplyPrivate::limit
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_20QGeoCodeReplyPrivate5limit(
    QGeoCodeReplyPrivate *self) {
  return self->limit;
}

//  writes the data member qsizetype QGeoCodeReplyPrivate::limit
extern "C" Q_DECL_EXPORT
void ritual_set_20QGeoCodeReplyPrivate5limit(
    QGeoCodeReplyPrivate *self,
    qsizetype value) {
  self->limit = value;
}

//  reads the data member qsizetype QGeoCodeReplyPrivate::offset
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_20QGeoCodeReplyPrivate6offset(
    QGeoCodeReplyPrivate *self) {
  return self->offset;
}

//  writes the data member qsizetype QGeoCodeReplyPrivate::offset
extern "C" Q_DECL_EXPORT
void ritual_set_20QGeoCodeReplyPrivate6offset(
    QGeoCodeReplyPrivate *self,
    qsizetype value) {
  self->offset = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoCodeReplyPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoCodeReplyPrivate() {
  return new QMetaType(QMetaType::fromType<QGeoCodeReplyPrivate>());
}
