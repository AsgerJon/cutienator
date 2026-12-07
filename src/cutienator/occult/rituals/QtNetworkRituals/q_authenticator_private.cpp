//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qauthenticator_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qauthenticator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearrayview.h>
#include <QtCore/qstringview.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtNetwork/qauthenticator.h>
#include <QtNetwork/qhttpheaders.h>
#include <QtCore/QHash>
#include <QtCore/QByteArray>
#include <QtCore/QByteArrayView>

//  QAuthenticatorPrivate::QAuthenticatorPrivate()
extern "C" Q_DECL_EXPORT
QAuthenticatorPrivate *ritual_ZN21QAuthenticatorPrivateC1Ev() {
  return new QAuthenticatorPrivate();
}

//  QAuthenticatorPrivate
//      &QAuthenticatorPrivate::operator=(QAuthenticatorPrivate &&other)
extern "C" Q_DECL_EXPORT
QAuthenticatorPrivate *ritual_ZN21QAuthenticatorPrivateaSEOS_(
    QAuthenticatorPrivate *self,
    QAuthenticatorPrivate *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QAuthenticatorPrivate::swap(QAuthenticatorPrivate &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QAuthenticatorPrivate4swapERS_(
    QAuthenticatorPrivate *self,
    QAuthenticatorPrivate *other) {
  self->swap(*other);
}

//  QAuthenticatorPrivate::~QAuthenticatorPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QAuthenticatorPrivateD1Ev(QAuthenticatorPrivate *self) {
  delete self;
}

//  QByteArray QAuthenticatorPrivate::calculateResponse(QByteArrayView
//      method, QByteArrayView path, QStringView host)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN21QAuthenticatorPrivate17calculateResponseE14QByteArrayViewS0_11QStringView(
    QAuthenticatorPrivate *self,
    const QByteArrayView *method,
    const QByteArrayView *path,
    const QString *host) {
  return new QByteArray(
      self->calculateResponse(
          *method,
          *path,
          QStringView(*host)));
}

//  QAuthenticatorPrivate *QAuthenticatorPrivate::getPrivate(QAuthenticator
//      &auth)
extern "C" Q_DECL_EXPORT
QAuthenticatorPrivate *ritual_ZN21QAuthenticatorPrivate10getPrivateER14QAuthenticator(
    QAuthenticator *auth) {
  return QAuthenticatorPrivate::getPrivate(*auth);
}

//  const QAuthenticatorPrivate *QAuthenticatorPrivate::getPrivate(const
//      QAuthenticator &auth)
extern "C" Q_DECL_EXPORT
const QAuthenticatorPrivate *ritual_ZN21QAuthenticatorPrivate10getPrivateERK14QAuthenticator(
    const QAuthenticator *auth) {
  return QAuthenticatorPrivate::getPrivate(*auth);
}

//  QByteArray QAuthenticatorPrivate::digestMd5Response(QByteArrayView
//      challenge, QByteArrayView method, QByteArrayView path)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN21QAuthenticatorPrivate17digestMd5ResponseE14QByteArrayViewS0_S0_(
    QAuthenticatorPrivate *self,
    const QByteArrayView *challenge,
    const QByteArrayView *method,
    const QByteArrayView *path) {
  return new QByteArray(self->digestMd5Response(*challenge, *method, *path));
}

//  QHash<QByteArray, QByteArray>
//      QAuthenticatorPrivate::parseDigestAuthenticationChallenge(QByteArrayV
//      iew challenge)
extern "C" Q_DECL_EXPORT
QHash<QByteArray, QByteArray> *ritual_ZN21QAuthenticatorPrivate34parseDigestAuthenticationChallengeE14QByteArrayView(
    const QByteArrayView *challenge) {
  return new QHash<QByteArray, QByteArray>(
      QAuthenticatorPrivate::parseDigestAuthenticationChallenge(
          *challenge));
}

//  void QAuthenticatorPrivate::parseHttpResponse(const QHttpHeaders
//      &headers, bool isProxy, QStringView host)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QAuthenticatorPrivate17parseHttpResponseERK12QHttpHeadersb11QStringView(
    QAuthenticatorPrivate *self,
    const QHttpHeaders *headers,
    bool isProxy,
    const QString *host) {
  self->parseHttpResponse(*headers, isProxy, QStringView(*host));
}

//  void QAuthenticatorPrivate::updateCredentials()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QAuthenticatorPrivate17updateCredentialsEv(
    QAuthenticatorPrivate *self) {
  self->updateCredentials();
}

//  bool QAuthenticatorPrivate::isMethodSupported(QByteArrayView method)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QAuthenticatorPrivate17isMethodSupportedE14QByteArrayView(
    const QByteArrayView *method) {
  return QAuthenticatorPrivate::isMethodSupported(*method);
}

//  a QHash<QByteArray, QByteArray> a ritual of QAuthenticatorPrivate gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QAuthenticatorPrivate__QHash_QByteArray_QByteArray(
    QHash<QByteArray, QByteArray> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qvariant.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QString QAuthenticatorPrivate::user
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QAuthenticatorPrivate4user(
    QAuthenticatorPrivate *self) {
  return new QString(self->user);
}

//  writes the data member QString QAuthenticatorPrivate::user
extern "C" Q_DECL_EXPORT
void ritual_set_21QAuthenticatorPrivate4user(
    QAuthenticatorPrivate *self,
    const QString *value) {
  self->user = *value;
}

//  reads the data member QString QAuthenticatorPrivate::extractedUser
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QAuthenticatorPrivate13extractedUser(
    QAuthenticatorPrivate *self) {
  return new QString(self->extractedUser);
}

//  writes the data member QString QAuthenticatorPrivate::extractedUser
extern "C" Q_DECL_EXPORT
void ritual_set_21QAuthenticatorPrivate13extractedUser(
    QAuthenticatorPrivate *self,
    const QString *value) {
  self->extractedUser = *value;
}

//  reads the data member QString QAuthenticatorPrivate::password
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QAuthenticatorPrivate8password(
    QAuthenticatorPrivate *self) {
  return new QString(self->password);
}

//  writes the data member QString QAuthenticatorPrivate::password
extern "C" Q_DECL_EXPORT
void ritual_set_21QAuthenticatorPrivate8password(
    QAuthenticatorPrivate *self,
    const QString *value) {
  self->password = *value;
}

//  reads the data member QVariantHash QAuthenticatorPrivate::options
extern "C" Q_DECL_EXPORT
QHash<QString, QVariant> *ritual_get_21QAuthenticatorPrivate7options(
    QAuthenticatorPrivate *self) {
  return &self->options;
}

//  writes the data member QVariantHash QAuthenticatorPrivate::options
extern "C" Q_DECL_EXPORT
void ritual_set_21QAuthenticatorPrivate7options(
    QAuthenticatorPrivate *self,
    const QHash<QString, QVariant> *value) {
  self->options = *value;
}

//  reads the data member Method QAuthenticatorPrivate::method
extern "C" Q_DECL_EXPORT
QAuthenticatorPrivate::Method ritual_get_21QAuthenticatorPrivate6method(
    QAuthenticatorPrivate *self) {
  return self->method;
}

//  writes the data member Method QAuthenticatorPrivate::method
extern "C" Q_DECL_EXPORT
void ritual_set_21QAuthenticatorPrivate6method(
    QAuthenticatorPrivate *self,
    QAuthenticatorPrivate::Method value) {
  self->method = value;
}

//  reads the data member QString QAuthenticatorPrivate::realm
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QAuthenticatorPrivate5realm(
    QAuthenticatorPrivate *self) {
  return new QString(self->realm);
}

//  writes the data member QString QAuthenticatorPrivate::realm
extern "C" Q_DECL_EXPORT
void ritual_set_21QAuthenticatorPrivate5realm(
    QAuthenticatorPrivate *self,
    const QString *value) {
  self->realm = *value;
}

//  reads the data member QByteArray QAuthenticatorPrivate::challenge
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_21QAuthenticatorPrivate9challenge(
    QAuthenticatorPrivate *self) {
  return &self->challenge;
}

//  writes the data member QByteArray QAuthenticatorPrivate::challenge
extern "C" Q_DECL_EXPORT
void ritual_set_21QAuthenticatorPrivate9challenge(
    QAuthenticatorPrivate *self,
    const QByteArray *value) {
  self->challenge = *value;
}

//  reads the data member bool QAuthenticatorPrivate::hasFailed
extern "C" Q_DECL_EXPORT
bool ritual_get_21QAuthenticatorPrivate9hasFailed(
    QAuthenticatorPrivate *self) {
  return self->hasFailed;
}

//  writes the data member bool QAuthenticatorPrivate::hasFailed
extern "C" Q_DECL_EXPORT
void ritual_set_21QAuthenticatorPrivate9hasFailed(
    QAuthenticatorPrivate *self,
    bool value) {
  self->hasFailed = value;
}

//  reads the data member Phase QAuthenticatorPrivate::phase
extern "C" Q_DECL_EXPORT
QAuthenticatorPrivate::Phase ritual_get_21QAuthenticatorPrivate5phase(
    QAuthenticatorPrivate *self) {
  return self->phase;
}

//  writes the data member Phase QAuthenticatorPrivate::phase
extern "C" Q_DECL_EXPORT
void ritual_set_21QAuthenticatorPrivate5phase(
    QAuthenticatorPrivate *self,
    QAuthenticatorPrivate::Phase value) {
  self->phase = value;
}

//  reads the data member QByteArray QAuthenticatorPrivate::cnonce
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_21QAuthenticatorPrivate6cnonce(
    QAuthenticatorPrivate *self) {
  return &self->cnonce;
}

//  writes the data member QByteArray QAuthenticatorPrivate::cnonce
extern "C" Q_DECL_EXPORT
void ritual_set_21QAuthenticatorPrivate6cnonce(
    QAuthenticatorPrivate *self,
    const QByteArray *value) {
  self->cnonce = *value;
}

//  reads the data member int QAuthenticatorPrivate::nonceCount
extern "C" Q_DECL_EXPORT
int ritual_get_21QAuthenticatorPrivate10nonceCount(
    QAuthenticatorPrivate *self) {
  return self->nonceCount;
}

//  writes the data member int QAuthenticatorPrivate::nonceCount
extern "C" Q_DECL_EXPORT
void ritual_set_21QAuthenticatorPrivate10nonceCount(
    QAuthenticatorPrivate *self,
    int value) {
  self->nonceCount = value;
}

//  reads the data member QString QAuthenticatorPrivate::workstation
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QAuthenticatorPrivate11workstation(
    QAuthenticatorPrivate *self) {
  return new QString(self->workstation);
}

//  writes the data member QString QAuthenticatorPrivate::workstation
extern "C" Q_DECL_EXPORT
void ritual_set_21QAuthenticatorPrivate11workstation(
    QAuthenticatorPrivate *self,
    const QString *value) {
  self->workstation = *value;
}

//  reads the data member QString QAuthenticatorPrivate::userDomain
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QAuthenticatorPrivate10userDomain(
    QAuthenticatorPrivate *self) {
  return new QString(self->userDomain);
}

//  writes the data member QString QAuthenticatorPrivate::userDomain
extern "C" Q_DECL_EXPORT
void ritual_set_21QAuthenticatorPrivate10userDomain(
    QAuthenticatorPrivate *self,
    const QString *value) {
  self->userDomain = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAuthenticatorPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAuthenticatorPrivate() {
  return new QMetaType(QMetaType::fromType<QAuthenticatorPrivate>());
}
