//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qocspresponse_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(ssl)
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qocspresponse_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QOcspResponsePrivate::~QOcspResponsePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QOcspResponsePrivateD1Ev(QOcspResponsePrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(ssl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(ssl)
#include <QtNetwork/qsslcertificate.h>

//  QOcspResponsePrivate::QOcspResponsePrivate()
extern "C" Q_DECL_EXPORT
QOcspResponsePrivate *ritual_ZN20QOcspResponsePrivateC1Ev() {
  return new QOcspResponsePrivate();
}

//  QOcspResponsePrivate::QOcspResponsePrivate(const QOcspResponsePrivate
//      &other)
extern "C" Q_DECL_EXPORT
QOcspResponsePrivate *ritual_ZN20QOcspResponsePrivateC1ERKS_(
    const QOcspResponsePrivate *other) {
  return new QOcspResponsePrivate(*other);
}

//  reads the data member QOcspCertificateStatus
//      QOcspResponsePrivate::certificateStatus
extern "C" Q_DECL_EXPORT
QOcspCertificateStatus ritual_get_20QOcspResponsePrivate17certificateStatus(
    QOcspResponsePrivate *self) {
  return self->certificateStatus;
}

//  writes the data member QOcspCertificateStatus
//      QOcspResponsePrivate::certificateStatus
extern "C" Q_DECL_EXPORT
void ritual_set_20QOcspResponsePrivate17certificateStatus(
    QOcspResponsePrivate *self,
    QOcspCertificateStatus value) {
  self->certificateStatus = value;
}

//  reads the data member QOcspRevocationReason
//      QOcspResponsePrivate::revocationReason
extern "C" Q_DECL_EXPORT
QOcspRevocationReason ritual_get_20QOcspResponsePrivate16revocationReason(
    QOcspResponsePrivate *self) {
  return self->revocationReason;
}

//  writes the data member QOcspRevocationReason
//      QOcspResponsePrivate::revocationReason
extern "C" Q_DECL_EXPORT
void ritual_set_20QOcspResponsePrivate16revocationReason(
    QOcspResponsePrivate *self,
    QOcspRevocationReason value) {
  self->revocationReason = value;
}

//  reads the data member QSslCertificate QOcspResponsePrivate::signerCert
extern "C" Q_DECL_EXPORT
QSslCertificate *ritual_get_20QOcspResponsePrivate10signerCert(
    QOcspResponsePrivate *self) {
  return &self->signerCert;
}

//  writes the data member QSslCertificate QOcspResponsePrivate::signerCert
extern "C" Q_DECL_EXPORT
void ritual_set_20QOcspResponsePrivate10signerCert(
    QOcspResponsePrivate *self,
    const QSslCertificate *value) {
  self->signerCert = *value;
}

//  reads the data member QSslCertificate QOcspResponsePrivate::subjectCert
extern "C" Q_DECL_EXPORT
QSslCertificate *ritual_get_20QOcspResponsePrivate11subjectCert(
    QOcspResponsePrivate *self) {
  return &self->subjectCert;
}

//  writes the data member QSslCertificate QOcspResponsePrivate::subjectCert
extern "C" Q_DECL_EXPORT
void ritual_set_20QOcspResponsePrivate11subjectCert(
    QOcspResponsePrivate *self,
    const QSslCertificate *value) {
  self->subjectCert = *value;
}

#endif  // QT_CONFIG(ssl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(ssl)

//  the QMetaType of QOcspResponsePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOcspResponsePrivate() {
  return new QMetaType(QMetaType::fromType<QOcspResponsePrivate>());
}

#endif  // QT_CONFIG(ssl)
