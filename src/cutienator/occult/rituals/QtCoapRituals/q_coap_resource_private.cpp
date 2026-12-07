//  Written by dev_tooling.RitualGenerator from the records of
//  QtCoap/6.12.0/QtCoap/private/qcoapresource_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCoap/QtCoap>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCoap/private/qcoapresource_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCoapResourcePrivate::QCoapResourcePrivate()
extern "C" Q_DECL_EXPORT
QCoapResourcePrivate *ritual_ZN20QCoapResourcePrivateC1Ev() {
  return new QCoapResourcePrivate();
}

//  QCoapResourcePrivate::QCoapResourcePrivate(const QCoapResourcePrivate
//      &other)
extern "C" Q_DECL_EXPORT
QCoapResourcePrivate *ritual_ZN20QCoapResourcePrivateC1ERKS_(
    const QCoapResourcePrivate *other) {
  return new QCoapResourcePrivate(*other);
}

//  QCoapResourcePrivate::~QCoapResourcePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QCoapResourcePrivateD1Ev(QCoapResourcePrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtNetwork/qhostaddress.h>

//  reads the data member int QCoapResourcePrivate::maximumSize
extern "C" Q_DECL_EXPORT
int ritual_get_20QCoapResourcePrivate11maximumSize(
    QCoapResourcePrivate *self) {
  return self->maximumSize;
}

//  writes the data member int QCoapResourcePrivate::maximumSize
extern "C" Q_DECL_EXPORT
void ritual_set_20QCoapResourcePrivate11maximumSize(
    QCoapResourcePrivate *self,
    int value) {
  self->maximumSize = value;
}

//  reads the data member uint QCoapResourcePrivate::contentFormat
extern "C" Q_DECL_EXPORT
uint ritual_get_20QCoapResourcePrivate13contentFormat(
    QCoapResourcePrivate *self) {
  return self->contentFormat;
}

//  writes the data member uint QCoapResourcePrivate::contentFormat
extern "C" Q_DECL_EXPORT
void ritual_set_20QCoapResourcePrivate13contentFormat(
    QCoapResourcePrivate *self,
    uint value) {
  self->contentFormat = value;
}

//  reads the data member QString QCoapResourcePrivate::resourceType
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QCoapResourcePrivate12resourceType(
    QCoapResourcePrivate *self) {
  return new QString(self->resourceType);
}

//  writes the data member QString QCoapResourcePrivate::resourceType
extern "C" Q_DECL_EXPORT
void ritual_set_20QCoapResourcePrivate12resourceType(
    QCoapResourcePrivate *self,
    const QString *value) {
  self->resourceType = *value;
}

//  reads the data member QString QCoapResourcePrivate::interface
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QCoapResourcePrivate9interface(
    QCoapResourcePrivate *self) {
  return new QString(self->interface);
}

//  writes the data member QString QCoapResourcePrivate::interface
extern "C" Q_DECL_EXPORT
void ritual_set_20QCoapResourcePrivate9interface(
    QCoapResourcePrivate *self,
    const QString *value) {
  self->interface = *value;
}

//  reads the data member QHostAddress QCoapResourcePrivate::host
extern "C" Q_DECL_EXPORT
QHostAddress *ritual_get_20QCoapResourcePrivate4host(
    QCoapResourcePrivate *self) {
  return &self->host;
}

//  writes the data member QHostAddress QCoapResourcePrivate::host
extern "C" Q_DECL_EXPORT
void ritual_set_20QCoapResourcePrivate4host(
    QCoapResourcePrivate *self,
    const QHostAddress *value) {
  self->host = *value;
}

//  reads the data member QString QCoapResourcePrivate::path
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QCoapResourcePrivate4path(QCoapResourcePrivate *self) {
  return new QString(self->path);
}

//  writes the data member QString QCoapResourcePrivate::path
extern "C" Q_DECL_EXPORT
void ritual_set_20QCoapResourcePrivate4path(
    QCoapResourcePrivate *self,
    const QString *value) {
  self->path = *value;
}

//  reads the data member QString QCoapResourcePrivate::title
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QCoapResourcePrivate5title(
    QCoapResourcePrivate *self) {
  return new QString(self->title);
}

//  writes the data member QString QCoapResourcePrivate::title
extern "C" Q_DECL_EXPORT
void ritual_set_20QCoapResourcePrivate5title(
    QCoapResourcePrivate *self,
    const QString *value) {
  self->title = *value;
}

//  reads the data member bool QCoapResourcePrivate::observable
extern "C" Q_DECL_EXPORT
bool ritual_get_20QCoapResourcePrivate10observable(
    QCoapResourcePrivate *self) {
  return self->observable;
}

//  writes the data member bool QCoapResourcePrivate::observable
extern "C" Q_DECL_EXPORT
void ritual_set_20QCoapResourcePrivate10observable(
    QCoapResourcePrivate *self,
    bool value) {
  self->observable = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCoapResourcePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCoapResourcePrivate() {
  return new QMetaType(QMetaType::fromType<QCoapResourcePrivate>());
}
