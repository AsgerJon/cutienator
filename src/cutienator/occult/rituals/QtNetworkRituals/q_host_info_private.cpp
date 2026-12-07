//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qhostinfo_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qhostinfo_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QHostInfoPrivate::QHostInfoPrivate()
extern "C" Q_DECL_EXPORT
QHostInfoPrivate *ritual_ZN16QHostInfoPrivateC1Ev() {
  return new QHostInfoPrivate();
}

//  QHostInfoPrivate::~QHostInfoPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHostInfoPrivateD1Ev(QHostInfoPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtNetwork/qhostaddress.h>
#include <QtCore/qlist.h>

//  QHostInfoPrivate::QHostInfoPrivate(const QHostInfoPrivate &other)
extern "C" Q_DECL_EXPORT
QHostInfoPrivate *ritual_ZN16QHostInfoPrivateC1ERKS_(
    const QHostInfoPrivate *other) {
  return new QHostInfoPrivate(*other);
}

//  reads the data member QHostInfo::HostInfoError QHostInfoPrivate::err
extern "C" Q_DECL_EXPORT
QHostInfo::HostInfoError ritual_get_16QHostInfoPrivate3err(
    QHostInfoPrivate *self) {
  return self->err;
}

//  writes the data member QHostInfo::HostInfoError QHostInfoPrivate::err
extern "C" Q_DECL_EXPORT
void ritual_set_16QHostInfoPrivate3err(
    QHostInfoPrivate *self,
    QHostInfo::HostInfoError value) {
  self->err = value;
}

//  reads the data member QString QHostInfoPrivate::errorStr
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QHostInfoPrivate8errorStr(QHostInfoPrivate *self) {
  return new QString(self->errorStr);
}

//  writes the data member QString QHostInfoPrivate::errorStr
extern "C" Q_DECL_EXPORT
void ritual_set_16QHostInfoPrivate8errorStr(
    QHostInfoPrivate *self,
    const QString *value) {
  self->errorStr = *value;
}

//  reads the data member QList<QHostAddress> QHostInfoPrivate::addrs
extern "C" Q_DECL_EXPORT
QList<QHostAddress> *ritual_get_16QHostInfoPrivate5addrs(
    QHostInfoPrivate *self) {
  return &self->addrs;
}

//  writes the data member QList<QHostAddress> QHostInfoPrivate::addrs
extern "C" Q_DECL_EXPORT
void ritual_set_16QHostInfoPrivate5addrs(
    QHostInfoPrivate *self,
    const QList<QHostAddress> *value) {
  self->addrs = *value;
}

//  reads the data member QString QHostInfoPrivate::hostName
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QHostInfoPrivate8hostName(QHostInfoPrivate *self) {
  return new QString(self->hostName);
}

//  writes the data member QString QHostInfoPrivate::hostName
extern "C" Q_DECL_EXPORT
void ritual_set_16QHostInfoPrivate8hostName(
    QHostInfoPrivate *self,
    const QString *value) {
  self->hostName = *value;
}

//  reads the data member int QHostInfoPrivate::lookupId
extern "C" Q_DECL_EXPORT
int ritual_get_16QHostInfoPrivate8lookupId(QHostInfoPrivate *self) {
  return self->lookupId;
}

//  writes the data member int QHostInfoPrivate::lookupId
extern "C" Q_DECL_EXPORT
void ritual_set_16QHostInfoPrivate8lookupId(
    QHostInfoPrivate *self,
    int value) {
  self->lookupId = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHostInfoPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHostInfoPrivate() {
  return new QMetaType(QMetaType::fromType<QHostInfoPrivate>());
}
