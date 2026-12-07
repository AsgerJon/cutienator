//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetworkAuth/6.12.0/QtNetworkAuth/private/qoauth1signature_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtNetworkAuth/QtNetworkAuth>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetworkAuth/private/qoauth1signature_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetworkAuth/qoauth1signature.h>
#include <QtNetworkAuth/private/qoauth1signature_p.h>
#include <QtCore/qurlquery.h>
#include <QtCore/qloggingcategory.h>
#include <QtCore/qmessageauthenticationcode.h>
#include <QtNetwork/qnetworkaccessmanager.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtnetworkauth/src/oauth/qoauth1signature.cpp, line 71, as _ZN23QOAuth1SignaturePrivateC1ERK4QUrlN16QOAuth1Signature17HttpRequestMethodERK9QMultiMapI7QString8QVariantERKS6_SC_
inline QOAuth1SignaturePrivate::QOAuth1SignaturePrivate(const QUrl &url,
                                                 QOAuth1Signature::HttpRequestMethod method,
                                                 const QMultiMap<QString, QVariant> &parameters,
                                                 const QString &clientSharedKey,
                                                 const QString &tokenSecret) :
    method(method), url(url), clientSharedKey(clientSharedKey), tokenSecret(tokenSecret),
    parameters(parameters)
{}

//  from ../qtnetworkauth/src/oauth/qoauth1signature.cpp, line 127, as _ZNK23QOAuth1SignaturePrivate6secretEv
inline QByteArray QOAuth1SignaturePrivate::secret() const
{
    QByteArray secret;
    secret.append(QUrl::toPercentEncoding(clientSharedKey));
    secret.append('&');
    secret.append(QUrl::toPercentEncoding(tokenSecret));
    return secret;
}
//  -----------------------------------------------------------------------

//  QOAuth1SignaturePrivate::QOAuth1SignaturePrivate()
extern "C" Q_DECL_EXPORT
QOAuth1SignaturePrivate *ritual_ZN23QOAuth1SignaturePrivateC1Ev() {
  return new QOAuth1SignaturePrivate();
}

//  QOAuth1SignaturePrivate::QOAuth1SignaturePrivate(const QUrl &url,
//      QOAuth1Signature::HttpRequestMethod method, const QMultiMap<QString,
//      QVariant> &parameters, const QString &clientSharedKey, const QString
//      &tokenSecret)
extern "C" Q_DECL_EXPORT
QOAuth1SignaturePrivate *ritual_ZN23QOAuth1SignaturePrivateC1ERK4QUrlN16QOAuth1Signature17HttpRequestMethodERK9QMultiMapI7QString8QVariantERKS6_SC_(
    const QUrl *url,
    QOAuth1Signature::HttpRequestMethod method,
    const QMultiMap<QString, QVariant> *parameters,
    const QString *clientSharedKey,
    const QString *tokenSecret) {
  return new QOAuth1SignaturePrivate(
      *url,
      method,
      *parameters,
      *clientSharedKey,
      *tokenSecret);
}

//  QByteArray QOAuth1SignaturePrivate::secret() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK23QOAuth1SignaturePrivate6secretEv(
    const QOAuth1SignaturePrivate *self) {
  return new QByteArray(self->secret());
}

//  QOAuth1SignaturePrivate::~QOAuth1SignaturePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QOAuth1SignaturePrivateD1Ev(QOAuth1SignaturePrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QOAuth1SignaturePrivate::QOAuth1SignaturePrivate(const
//      QOAuth1SignaturePrivate &other)
extern "C" Q_DECL_EXPORT
QOAuth1SignaturePrivate *ritual_ZN23QOAuth1SignaturePrivateC1ERKS_(
    const QOAuth1SignaturePrivate *other) {
  return new QOAuth1SignaturePrivate(*other);
}

//  reads the data member QOAuth1Signature::HttpRequestMethod
//      QOAuth1SignaturePrivate::method
extern "C" Q_DECL_EXPORT
QOAuth1Signature::HttpRequestMethod ritual_get_23QOAuth1SignaturePrivate6method(
    QOAuth1SignaturePrivate *self) {
  return self->method;
}

//  writes the data member QOAuth1Signature::HttpRequestMethod
//      QOAuth1SignaturePrivate::method
extern "C" Q_DECL_EXPORT
void ritual_set_23QOAuth1SignaturePrivate6method(
    QOAuth1SignaturePrivate *self,
    QOAuth1Signature::HttpRequestMethod value) {
  self->method = value;
}

//  reads the data member QByteArray QOAuth1SignaturePrivate::customVerb
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_23QOAuth1SignaturePrivate10customVerb(
    QOAuth1SignaturePrivate *self) {
  return &self->customVerb;
}

//  writes the data member QByteArray QOAuth1SignaturePrivate::customVerb
extern "C" Q_DECL_EXPORT
void ritual_set_23QOAuth1SignaturePrivate10customVerb(
    QOAuth1SignaturePrivate *self,
    const QByteArray *value) {
  self->customVerb = *value;
}

//  reads the data member QUrl QOAuth1SignaturePrivate::url
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_23QOAuth1SignaturePrivate3url(
    QOAuth1SignaturePrivate *self) {
  return &self->url;
}

//  writes the data member QUrl QOAuth1SignaturePrivate::url
extern "C" Q_DECL_EXPORT
void ritual_set_23QOAuth1SignaturePrivate3url(
    QOAuth1SignaturePrivate *self,
    const QUrl *value) {
  self->url = *value;
}

//  reads the data member QString QOAuth1SignaturePrivate::clientSharedKey
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QOAuth1SignaturePrivate15clientSharedKey(
    QOAuth1SignaturePrivate *self) {
  return new QString(self->clientSharedKey);
}

//  writes the data member QString QOAuth1SignaturePrivate::clientSharedKey
extern "C" Q_DECL_EXPORT
void ritual_set_23QOAuth1SignaturePrivate15clientSharedKey(
    QOAuth1SignaturePrivate *self,
    const QString *value) {
  self->clientSharedKey = *value;
}

//  reads the data member QString QOAuth1SignaturePrivate::tokenSecret
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QOAuth1SignaturePrivate11tokenSecret(
    QOAuth1SignaturePrivate *self) {
  return new QString(self->tokenSecret);
}

//  writes the data member QString QOAuth1SignaturePrivate::tokenSecret
extern "C" Q_DECL_EXPORT
void ritual_set_23QOAuth1SignaturePrivate11tokenSecret(
    QOAuth1SignaturePrivate *self,
    const QString *value) {
  self->tokenSecret = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qvariant.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QMultiMap<QString, QVariant>
//      QOAuth1SignaturePrivate::parameters
extern "C" Q_DECL_EXPORT
QMultiMap<QString, QVariant> *ritual_get_23QOAuth1SignaturePrivate10parameters(
    QOAuth1SignaturePrivate *self) {
  return &self->parameters;
}

//  writes the data member QMultiMap<QString, QVariant>
//      QOAuth1SignaturePrivate::parameters
extern "C" Q_DECL_EXPORT
void ritual_set_23QOAuth1SignaturePrivate10parameters(
    QOAuth1SignaturePrivate *self,
    const QMultiMap<QString, QVariant> *value) {
  self->parameters = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOAuth1SignaturePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOAuth1SignaturePrivate() {
  return new QMetaType(QMetaType::fromType<QOAuth1SignaturePrivate>());
}
