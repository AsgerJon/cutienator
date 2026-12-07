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

//  QDnsDomainNameRecordPrivate::QDnsDomainNameRecordPrivate()
extern "C" Q_DECL_EXPORT
QDnsDomainNameRecordPrivate *ritual_ZN27QDnsDomainNameRecordPrivateC1Ev() {
  return new QDnsDomainNameRecordPrivate();
}

//  QDnsDomainNameRecordPrivate::~QDnsDomainNameRecordPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QDnsDomainNameRecordPrivateD1Ev(
    QDnsDomainNameRecordPrivate *self) {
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

//  QDnsDomainNameRecordPrivate::QDnsDomainNameRecordPrivate(const
//      QDnsDomainNameRecordPrivate &other)
extern "C" Q_DECL_EXPORT
QDnsDomainNameRecordPrivate *ritual_ZN27QDnsDomainNameRecordPrivateC1ERKS_(
    const QDnsDomainNameRecordPrivate *other) {
  return new QDnsDomainNameRecordPrivate(*other);
}

//  reads the data member QString QDnsDomainNameRecordPrivate::value
extern "C" Q_DECL_EXPORT
QString *ritual_get_27QDnsDomainNameRecordPrivate5value(
    QDnsDomainNameRecordPrivate *self) {
  return new QString(self->value);
}

//  writes the data member QString QDnsDomainNameRecordPrivate::value
extern "C" Q_DECL_EXPORT
void ritual_set_27QDnsDomainNameRecordPrivate5value(
    QDnsDomainNameRecordPrivate *self,
    const QString *value) {
  self->value = *value;
}

#endif  // QT_CONFIG(dnslookup)
#endif  // QT_CONFIG(dnslookup)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(dnslookup)
#if QT_CONFIG(dnslookup)

//  the QMetaType of QDnsDomainNameRecordPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDnsDomainNameRecordPrivate() {
  return new QMetaType(QMetaType::fromType<QDnsDomainNameRecordPrivate>());
}

#endif  // QT_CONFIG(dnslookup)
#endif  // QT_CONFIG(dnslookup)
