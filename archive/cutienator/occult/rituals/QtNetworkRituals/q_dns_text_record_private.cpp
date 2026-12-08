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

//  QDnsTextRecordPrivate::QDnsTextRecordPrivate()
extern "C" Q_DECL_EXPORT
QDnsTextRecordPrivate *ritual_ZN21QDnsTextRecordPrivateC1Ev() {
  return new QDnsTextRecordPrivate();
}

//  QDnsTextRecordPrivate::~QDnsTextRecordPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QDnsTextRecordPrivateD1Ev(QDnsTextRecordPrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(dnslookup)
#endif  // QT_CONFIG(dnslookup)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(dnslookup)
#if QT_CONFIG(dnslookup)
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QDnsTextRecordPrivate::QDnsTextRecordPrivate(const QDnsTextRecordPrivate
//      &other)
extern "C" Q_DECL_EXPORT
QDnsTextRecordPrivate *ritual_ZN21QDnsTextRecordPrivateC1ERKS_(
    const QDnsTextRecordPrivate *other) {
  return new QDnsTextRecordPrivate(*other);
}

//  reads the data member QList<QByteArray> QDnsTextRecordPrivate::values
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_get_21QDnsTextRecordPrivate6values(
    QDnsTextRecordPrivate *self) {
  return &self->values;
}

//  writes the data member QList<QByteArray> QDnsTextRecordPrivate::values
extern "C" Q_DECL_EXPORT
void ritual_set_21QDnsTextRecordPrivate6values(
    QDnsTextRecordPrivate *self,
    const QList<QByteArray> *value) {
  self->values = *value;
}

#endif  // QT_CONFIG(dnslookup)
#endif  // QT_CONFIG(dnslookup)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(dnslookup)
#if QT_CONFIG(dnslookup)

//  the QMetaType of QDnsTextRecordPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDnsTextRecordPrivate() {
  return new QMetaType(QMetaType::fromType<QDnsTextRecordPrivate>());
}

#endif  // QT_CONFIG(dnslookup)
#endif  // QT_CONFIG(dnslookup)
