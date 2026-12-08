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

//  QDnsTlsAssociationRecordPrivate::~QDnsTlsAssociationRecordPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QDnsTlsAssociationRecordPrivateD1Ev(
    QDnsTlsAssociationRecordPrivate *self) {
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

//  QDnsTlsAssociationRecordPrivate::QDnsTlsAssociationRecordPrivate()
extern "C" Q_DECL_EXPORT
QDnsTlsAssociationRecordPrivate *ritual_ZN31QDnsTlsAssociationRecordPrivateC1Ev() {
  return new QDnsTlsAssociationRecordPrivate();
}

//  QDnsTlsAssociationRecordPrivate::QDnsTlsAssociationRecordPrivate(const
//      QDnsTlsAssociationRecordPrivate &other)
extern "C" Q_DECL_EXPORT
QDnsTlsAssociationRecordPrivate *ritual_ZN31QDnsTlsAssociationRecordPrivateC1ERKS_(
    const QDnsTlsAssociationRecordPrivate *other) {
  return new QDnsTlsAssociationRecordPrivate(*other);
}

//  reads the data member QDnsTlsAssociationRecord::CertificateUsage
//      QDnsTlsAssociationRecordPrivate::usage
extern "C" Q_DECL_EXPORT
QDnsTlsAssociationRecord::CertificateUsage ritual_get_31QDnsTlsAssociationRecordPrivate5usage(
    QDnsTlsAssociationRecordPrivate *self) {
  return self->usage;
}

//  writes the data member QDnsTlsAssociationRecord::CertificateUsage
//      QDnsTlsAssociationRecordPrivate::usage
extern "C" Q_DECL_EXPORT
void ritual_set_31QDnsTlsAssociationRecordPrivate5usage(
    QDnsTlsAssociationRecordPrivate *self,
    QDnsTlsAssociationRecord::CertificateUsage value) {
  self->usage = value;
}

//  reads the data member QDnsTlsAssociationRecord::Selector
//      QDnsTlsAssociationRecordPrivate::selector
extern "C" Q_DECL_EXPORT
QDnsTlsAssociationRecord::Selector ritual_get_31QDnsTlsAssociationRecordPrivate8selector(
    QDnsTlsAssociationRecordPrivate *self) {
  return self->selector;
}

//  writes the data member QDnsTlsAssociationRecord::Selector
//      QDnsTlsAssociationRecordPrivate::selector
extern "C" Q_DECL_EXPORT
void ritual_set_31QDnsTlsAssociationRecordPrivate8selector(
    QDnsTlsAssociationRecordPrivate *self,
    QDnsTlsAssociationRecord::Selector value) {
  self->selector = value;
}

//  reads the data member QDnsTlsAssociationRecord::MatchingType
//      QDnsTlsAssociationRecordPrivate::matchType
extern "C" Q_DECL_EXPORT
QDnsTlsAssociationRecord::MatchingType ritual_get_31QDnsTlsAssociationRecordPrivate9matchType(
    QDnsTlsAssociationRecordPrivate *self) {
  return self->matchType;
}

//  writes the data member QDnsTlsAssociationRecord::MatchingType
//      QDnsTlsAssociationRecordPrivate::matchType
extern "C" Q_DECL_EXPORT
void ritual_set_31QDnsTlsAssociationRecordPrivate9matchType(
    QDnsTlsAssociationRecordPrivate *self,
    QDnsTlsAssociationRecord::MatchingType value) {
  self->matchType = value;
}

//  reads the data member QByteArray QDnsTlsAssociationRecordPrivate::value
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_31QDnsTlsAssociationRecordPrivate5value(
    QDnsTlsAssociationRecordPrivate *self) {
  return &self->value;
}

//  writes the data member QByteArray QDnsTlsAssociationRecordPrivate::value
extern "C" Q_DECL_EXPORT
void ritual_set_31QDnsTlsAssociationRecordPrivate5value(
    QDnsTlsAssociationRecordPrivate *self,
    const QByteArray *value) {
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

//  the QMetaType of QDnsTlsAssociationRecordPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDnsTlsAssociationRecordPrivate() {
  return new QMetaType(QMetaType::fromType<QDnsTlsAssociationRecordPrivate>());
}

#endif  // QT_CONFIG(dnslookup)
#endif  // QT_CONFIG(dnslookup)
