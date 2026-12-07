//  Written by dev_tooling.RitualGenerator from the records of QtNetwork/6.12
//  .0/QtNetwork/private/qnetworkaccessauthenticationmanager_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qnetworkaccessauthenticationmanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QNetworkAuthenticationCredential::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK32QNetworkAuthenticationCredential6isNullEv(
    const QNetworkAuthenticationCredential *self) {
  return self->isNull();
}

//  QNetworkAuthenticationCredential::~QNetworkAuthenticationCredential()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QNetworkAuthenticationCredentialD1Ev(
    QNetworkAuthenticationCredential *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QNetworkAuthenticationCredential::QNetworkAuthenticationCredential()
extern "C" Q_DECL_EXPORT
QNetworkAuthenticationCredential *ritual_ZN32QNetworkAuthenticationCredentialC1Ev() {
  return new QNetworkAuthenticationCredential();
}

//  QNetworkAuthenticationCredential::QNetworkAuthenticationCredential(const
//      QNetworkAuthenticationCredential &other)
extern "C" Q_DECL_EXPORT
QNetworkAuthenticationCredential *ritual_ZN32QNetworkAuthenticationCredentialC1ERKS_(
    const QNetworkAuthenticationCredential *other) {
  return new QNetworkAuthenticationCredential(*other);
}

//  reads the data member QString QNetworkAuthenticationCredential::domain
extern "C" Q_DECL_EXPORT
QString *ritual_get_32QNetworkAuthenticationCredential6domain(
    QNetworkAuthenticationCredential *self) {
  return new QString(self->domain);
}

//  writes the data member QString QNetworkAuthenticationCredential::domain
extern "C" Q_DECL_EXPORT
void ritual_set_32QNetworkAuthenticationCredential6domain(
    QNetworkAuthenticationCredential *self,
    const QString *value) {
  self->domain = *value;
}

//  reads the data member QString QNetworkAuthenticationCredential::user
extern "C" Q_DECL_EXPORT
QString *ritual_get_32QNetworkAuthenticationCredential4user(
    QNetworkAuthenticationCredential *self) {
  return new QString(self->user);
}

//  writes the data member QString QNetworkAuthenticationCredential::user
extern "C" Q_DECL_EXPORT
void ritual_set_32QNetworkAuthenticationCredential4user(
    QNetworkAuthenticationCredential *self,
    const QString *value) {
  self->user = *value;
}

//  reads the data member QString QNetworkAuthenticationCredential::password
extern "C" Q_DECL_EXPORT
QString *ritual_get_32QNetworkAuthenticationCredential8password(
    QNetworkAuthenticationCredential *self) {
  return new QString(self->password);
}

//  writes the data member QString QNetworkAuthenticationCredential::password
extern "C" Q_DECL_EXPORT
void ritual_set_32QNetworkAuthenticationCredential8password(
    QNetworkAuthenticationCredential *self,
    const QString *value) {
  self->password = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QNetworkAuthenticationCredential, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNetworkAuthenticationCredential() {
  return new QMetaType(QMetaType::fromType<QNetworkAuthenticationCredential>());
}
