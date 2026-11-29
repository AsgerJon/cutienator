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

//  QDnsRecordPrivate::QDnsRecordPrivate()
extern "C" Q_DECL_EXPORT
QDnsRecordPrivate *ritual_ZN17QDnsRecordPrivateC1Ev() {
  return new QDnsRecordPrivate();
}

//  QDnsRecordPrivate::~QDnsRecordPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDnsRecordPrivateD1Ev(QDnsRecordPrivate *self) {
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

//  QDnsRecordPrivate::QDnsRecordPrivate(const QDnsRecordPrivate &other)
extern "C" Q_DECL_EXPORT
QDnsRecordPrivate *ritual_ZN17QDnsRecordPrivateC1ERKS_(
    const QDnsRecordPrivate *other) {
  return new QDnsRecordPrivate(*other);
}

//  reads the data member QString QDnsRecordPrivate::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QDnsRecordPrivate4name(QDnsRecordPrivate *self) {
  return new QString(self->name);
}

//  writes the data member QString QDnsRecordPrivate::name
extern "C" Q_DECL_EXPORT
void ritual_set_17QDnsRecordPrivate4name(
    QDnsRecordPrivate *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member quint32 QDnsRecordPrivate::timeToLive
extern "C" Q_DECL_EXPORT
quint32 ritual_get_17QDnsRecordPrivate10timeToLive(QDnsRecordPrivate *self) {
  return self->timeToLive;
}

//  writes the data member quint32 QDnsRecordPrivate::timeToLive
extern "C" Q_DECL_EXPORT
void ritual_set_17QDnsRecordPrivate10timeToLive(
    QDnsRecordPrivate *self,
    quint32 value) {
  self->timeToLive = value;
}

#endif  // QT_CONFIG(dnslookup)
#endif  // QT_CONFIG(dnslookup)
