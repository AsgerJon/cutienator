//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qdnslookup_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/6.12.0/QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(dnslookup)
#if QT_CONFIG(dnslookup)
#include <QtNetwork/6.12.0/QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/6.12.0/QtNetwork/private/qdnslookup_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QDnsServiceRecordPrivate::QDnsServiceRecordPrivate()
extern "C" Q_DECL_EXPORT
QDnsServiceRecordPrivate *ritual_ZN24QDnsServiceRecordPrivateC1Ev() {
  return new QDnsServiceRecordPrivate();
}

//  QDnsServiceRecordPrivate::~QDnsServiceRecordPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QDnsServiceRecordPrivateD1Ev(
    QDnsServiceRecordPrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(dnslookup)
#endif  // QT_CONFIG(dnslookup)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(dnslookup)
#if QT_CONFIG(dnslookup)
#include <QtCore/qstring.h>

//  QDnsServiceRecordPrivate::QDnsServiceRecordPrivate(const
//      QDnsServiceRecordPrivate &other)
extern "C" Q_DECL_EXPORT
QDnsServiceRecordPrivate *ritual_ZN24QDnsServiceRecordPrivateC1ERKS_(
    const QDnsServiceRecordPrivate *other) {
  return new QDnsServiceRecordPrivate(*other);
}

//  reads the data member QString QDnsServiceRecordPrivate::target
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QDnsServiceRecordPrivate6target(
    QDnsServiceRecordPrivate *self) {
  return new QString(self->target);
}

//  writes the data member QString QDnsServiceRecordPrivate::target
extern "C" Q_DECL_EXPORT
void ritual_set_24QDnsServiceRecordPrivate6target(
    QDnsServiceRecordPrivate *self,
    const QString *value) {
  self->target = *value;
}

//  reads the data member quint16 QDnsServiceRecordPrivate::port
extern "C" Q_DECL_EXPORT
quint16 ritual_get_24QDnsServiceRecordPrivate4port(
    QDnsServiceRecordPrivate *self) {
  return self->port;
}

//  writes the data member quint16 QDnsServiceRecordPrivate::port
extern "C" Q_DECL_EXPORT
void ritual_set_24QDnsServiceRecordPrivate4port(
    QDnsServiceRecordPrivate *self,
    quint16 value) {
  self->port = value;
}

//  reads the data member quint16 QDnsServiceRecordPrivate::priority
extern "C" Q_DECL_EXPORT
quint16 ritual_get_24QDnsServiceRecordPrivate8priority(
    QDnsServiceRecordPrivate *self) {
  return self->priority;
}

//  writes the data member quint16 QDnsServiceRecordPrivate::priority
extern "C" Q_DECL_EXPORT
void ritual_set_24QDnsServiceRecordPrivate8priority(
    QDnsServiceRecordPrivate *self,
    quint16 value) {
  self->priority = value;
}

//  reads the data member quint16 QDnsServiceRecordPrivate::weight
extern "C" Q_DECL_EXPORT
quint16 ritual_get_24QDnsServiceRecordPrivate6weight(
    QDnsServiceRecordPrivate *self) {
  return self->weight;
}

//  writes the data member quint16 QDnsServiceRecordPrivate::weight
extern "C" Q_DECL_EXPORT
void ritual_set_24QDnsServiceRecordPrivate6weight(
    QDnsServiceRecordPrivate *self,
    quint16 value) {
  self->weight = value;
}

#endif  // QT_CONFIG(dnslookup)
#endif  // QT_CONFIG(dnslookup)
