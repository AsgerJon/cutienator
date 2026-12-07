//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qdnslookup_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(dnslookup)
#if QT_CONFIG(dnslookup)
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qdnslookup_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QDnsMailExchangeRecordPrivate::QDnsMailExchangeRecordPrivate()
extern "C" Q_DECL_EXPORT
QDnsMailExchangeRecordPrivate *ritual_ZN29QDnsMailExchangeRecordPrivateC1Ev() {
  return new QDnsMailExchangeRecordPrivate();
}

//  QDnsMailExchangeRecordPrivate::~QDnsMailExchangeRecordPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDnsMailExchangeRecordPrivateD1Ev(
    QDnsMailExchangeRecordPrivate *self) {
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

//  QDnsMailExchangeRecordPrivate::QDnsMailExchangeRecordPrivate(const
//      QDnsMailExchangeRecordPrivate &other)
extern "C" Q_DECL_EXPORT
QDnsMailExchangeRecordPrivate *ritual_ZN29QDnsMailExchangeRecordPrivateC1ERKS_(
    const QDnsMailExchangeRecordPrivate *other) {
  return new QDnsMailExchangeRecordPrivate(*other);
}

//  reads the data member QString QDnsMailExchangeRecordPrivate::exchange
extern "C" Q_DECL_EXPORT
QString *ritual_get_29QDnsMailExchangeRecordPrivate8exchange(
    QDnsMailExchangeRecordPrivate *self) {
  return new QString(self->exchange);
}

//  writes the data member QString QDnsMailExchangeRecordPrivate::exchange
extern "C" Q_DECL_EXPORT
void ritual_set_29QDnsMailExchangeRecordPrivate8exchange(
    QDnsMailExchangeRecordPrivate *self,
    const QString *value) {
  self->exchange = *value;
}

//  reads the data member quint16 QDnsMailExchangeRecordPrivate::preference
extern "C" Q_DECL_EXPORT
quint16 ritual_get_29QDnsMailExchangeRecordPrivate10preference(
    QDnsMailExchangeRecordPrivate *self) {
  return self->preference;
}

//  writes the data member quint16 QDnsMailExchangeRecordPrivate::preference
extern "C" Q_DECL_EXPORT
void ritual_set_29QDnsMailExchangeRecordPrivate10preference(
    QDnsMailExchangeRecordPrivate *self,
    quint16 value) {
  self->preference = value;
}

#endif  // QT_CONFIG(dnslookup)
#endif  // QT_CONFIG(dnslookup)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(dnslookup)
#if QT_CONFIG(dnslookup)

//  the QMetaType of QDnsMailExchangeRecordPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDnsMailExchangeRecordPrivate() {
  return new QMetaType(QMetaType::fromType<QDnsMailExchangeRecordPrivate>());
}

#endif  // QT_CONFIG(dnslookup)
#endif  // QT_CONFIG(dnslookup)
