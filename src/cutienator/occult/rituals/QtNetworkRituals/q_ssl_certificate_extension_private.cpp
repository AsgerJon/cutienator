//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qsslcertificateextension_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qsslcertificateextension_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSslCertificateExtensionPrivate::QSslCertificateExtensionPrivate()
extern "C" Q_DECL_EXPORT
QSslCertificateExtensionPrivate *ritual_ZN31QSslCertificateExtensionPrivateC1Ev() {
  return new QSslCertificateExtensionPrivate();
}

//  QSslCertificateExtensionPrivate::~QSslCertificateExtensionPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QSslCertificateExtensionPrivateD1Ev(
    QSslCertificateExtensionPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>

//  QSslCertificateExtensionPrivate::QSslCertificateExtensionPrivate(const
//      QSslCertificateExtensionPrivate &other)
extern "C" Q_DECL_EXPORT
QSslCertificateExtensionPrivate *ritual_ZN31QSslCertificateExtensionPrivateC1ERKS_(
    const QSslCertificateExtensionPrivate *other) {
  return new QSslCertificateExtensionPrivate(*other);
}

//  reads the data member QString QSslCertificateExtensionPrivate::oid
extern "C" Q_DECL_EXPORT
QString *ritual_get_31QSslCertificateExtensionPrivate3oid(
    QSslCertificateExtensionPrivate *self) {
  return new QString(self->oid);
}

//  writes the data member QString QSslCertificateExtensionPrivate::oid
extern "C" Q_DECL_EXPORT
void ritual_set_31QSslCertificateExtensionPrivate3oid(
    QSslCertificateExtensionPrivate *self,
    const QString *value) {
  self->oid = *value;
}

//  reads the data member QString QSslCertificateExtensionPrivate::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_31QSslCertificateExtensionPrivate4name(
    QSslCertificateExtensionPrivate *self) {
  return new QString(self->name);
}

//  writes the data member QString QSslCertificateExtensionPrivate::name
extern "C" Q_DECL_EXPORT
void ritual_set_31QSslCertificateExtensionPrivate4name(
    QSslCertificateExtensionPrivate *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QVariant QSslCertificateExtensionPrivate::value
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_31QSslCertificateExtensionPrivate5value(
    QSslCertificateExtensionPrivate *self) {
  return &self->value;
}

//  writes the data member QVariant QSslCertificateExtensionPrivate::value
extern "C" Q_DECL_EXPORT
void ritual_set_31QSslCertificateExtensionPrivate5value(
    QSslCertificateExtensionPrivate *self,
    const QVariant *value) {
  self->value = *value;
}

//  reads the data member bool QSslCertificateExtensionPrivate::critical
extern "C" Q_DECL_EXPORT
bool ritual_get_31QSslCertificateExtensionPrivate8critical(
    QSslCertificateExtensionPrivate *self) {
  return self->critical;
}

//  writes the data member bool QSslCertificateExtensionPrivate::critical
extern "C" Q_DECL_EXPORT
void ritual_set_31QSslCertificateExtensionPrivate8critical(
    QSslCertificateExtensionPrivate *self,
    bool value) {
  self->critical = value;
}

//  reads the data member bool QSslCertificateExtensionPrivate::supported
extern "C" Q_DECL_EXPORT
bool ritual_get_31QSslCertificateExtensionPrivate9supported(
    QSslCertificateExtensionPrivate *self) {
  return self->supported;
}

//  writes the data member bool QSslCertificateExtensionPrivate::supported
extern "C" Q_DECL_EXPORT
void ritual_set_31QSslCertificateExtensionPrivate9supported(
    QSslCertificateExtensionPrivate *self,
    bool value) {
  self->supported = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSslCertificateExtensionPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSslCertificateExtensionPrivate() {
  return new QMetaType(QMetaType::fromType<QSslCertificateExtensionPrivate>());
}
