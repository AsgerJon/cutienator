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

//  QDnsHostAddressRecordPrivate::QDnsHostAddressRecordPrivate()
extern "C" Q_DECL_EXPORT
QDnsHostAddressRecordPrivate *ritual_ZN28QDnsHostAddressRecordPrivateC1Ev() {
  return new QDnsHostAddressRecordPrivate();
}

//  QDnsHostAddressRecordPrivate::~QDnsHostAddressRecordPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QDnsHostAddressRecordPrivateD1Ev(
    QDnsHostAddressRecordPrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(dnslookup)
#endif  // QT_CONFIG(dnslookup)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(dnslookup)
#if QT_CONFIG(dnslookup)
#include <QtNetwork/qhostaddress.h>

//  QDnsHostAddressRecordPrivate::QDnsHostAddressRecordPrivate(const
//      QDnsHostAddressRecordPrivate &other)
extern "C" Q_DECL_EXPORT
QDnsHostAddressRecordPrivate *ritual_ZN28QDnsHostAddressRecordPrivateC1ERKS_(
    const QDnsHostAddressRecordPrivate *other) {
  return new QDnsHostAddressRecordPrivate(*other);
}

//  reads the data member QHostAddress QDnsHostAddressRecordPrivate::value
extern "C" Q_DECL_EXPORT
QHostAddress *ritual_get_28QDnsHostAddressRecordPrivate5value(
    QDnsHostAddressRecordPrivate *self) {
  return &self->value;
}

//  writes the data member QHostAddress QDnsHostAddressRecordPrivate::value
extern "C" Q_DECL_EXPORT
void ritual_set_28QDnsHostAddressRecordPrivate5value(
    QDnsHostAddressRecordPrivate *self,
    const QHostAddress *value) {
  self->value = *value;
}

#endif  // QT_CONFIG(dnslookup)
#endif  // QT_CONFIG(dnslookup)
