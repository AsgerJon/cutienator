//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qnetworkrequestfactory_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(http)
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qnetworkrequestfactory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>
#include <QtNetwork/qnetworkrequest.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/qnetworkrequestfactory.h>
#include <QtNetwork/private/qnetworkrequestfactory_p.h>
#if QT_CONFIG(ssl)
#include <QtNetwork/qsslconfiguration.h>
#endif
#include <QtCore/qloggingcategory.h>
#include <QtCore/qmap.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/network/access/qnetworkrequestfactory.cpp, line 596, as _ZN29QNetworkRequestFactoryPrivateC1Ev
inline QNetworkRequestFactoryPrivate::QNetworkRequestFactoryPrivate()
    = default;

//  from src/network/access/qnetworkrequestfactory.cpp, line 599, as _ZN29QNetworkRequestFactoryPrivateC1ERK4QUrl
inline QNetworkRequestFactoryPrivate::QNetworkRequestFactoryPrivate(const QUrl &baseUrl)
    : baseUrl(baseUrl)
{
}

//  from src/network/access/qnetworkrequestfactory.cpp, line 604, as _ZNK29QNetworkRequestFactoryPrivate10newRequestERK4QUrl
inline QNetworkRequest QNetworkRequestFactoryPrivate::newRequest(const QUrl &url) const
{
    QNetworkRequest request;
    request.setUrl(url);
#if QT_CONFIG(ssl)
    if (!sslConfig.isNull())
        request.setSslConfiguration(sslConfig);
#endif
    auto h = headers;
    constexpr char Bearer[] = "Bearer ";
    if (!bearerToken.isEmpty())
        h.replaceOrAppend(QHttpHeaders::WellKnownHeader::Authorization, Bearer + bearerToken);
    request.setHeaders(std::move(h));

    request.setTransferTimeout(transferTimeout);
    request.setPriority(priority);

    for (const auto &[attribute, value] : attributes.asKeyValueRange())
        request.setAttribute(attribute, value);

    return request;
}
//  -----------------------------------------------------------------------

//  QNetworkRequestFactoryPrivate::QNetworkRequestFactoryPrivate()
extern "C" Q_DECL_EXPORT
QNetworkRequestFactoryPrivate *ritual_ZN29QNetworkRequestFactoryPrivateC1Ev() {
  return new QNetworkRequestFactoryPrivate();
}

//  QNetworkRequestFactoryPrivate::QNetworkRequestFactoryPrivate(const QUrl
//      &baseUrl)
extern "C" Q_DECL_EXPORT
QNetworkRequestFactoryPrivate *ritual_ZN29QNetworkRequestFactoryPrivateC1ERK4QUrl(
    const QUrl *baseUrl) {
  return new QNetworkRequestFactoryPrivate(*baseUrl);
}

//  QNetworkRequest QNetworkRequestFactoryPrivate::newRequest(const QUrl
//      &url) const
extern "C" Q_DECL_EXPORT
QNetworkRequest *ritual_ZNK29QNetworkRequestFactoryPrivate10newRequestERK4QUrl(
    const QNetworkRequestFactoryPrivate *self,
    const QUrl *url) {
  return new QNetworkRequest(self->newRequest(*url));
}

//  QNetworkRequestFactoryPrivate::~QNetworkRequestFactoryPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QNetworkRequestFactoryPrivateD1Ev(
    QNetworkRequestFactoryPrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(http)
#include <QtNetwork/qhttpheaders.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>
#include <QtCore/qurlquery.h>

//  QNetworkRequestFactoryPrivate::QNetworkRequestFactoryPrivate(const
//      QNetworkRequestFactoryPrivate &other)
extern "C" Q_DECL_EXPORT
QNetworkRequestFactoryPrivate *ritual_ZN29QNetworkRequestFactoryPrivateC1ERKS_(
    const QNetworkRequestFactoryPrivate *other) {
  return new QNetworkRequestFactoryPrivate(*other);
}

#if QT_CONFIG(ssl)
//  reads the data member QSslConfiguration
//      QNetworkRequestFactoryPrivate::sslConfig
extern "C" Q_DECL_EXPORT
QSslConfiguration *ritual_get_29QNetworkRequestFactoryPrivate9sslConfig(
    QNetworkRequestFactoryPrivate *self) {
  return &self->sslConfig;
}
#endif  // QT_CONFIG(ssl)

#if QT_CONFIG(ssl)
//  writes the data member QSslConfiguration
//      QNetworkRequestFactoryPrivate::sslConfig
extern "C" Q_DECL_EXPORT
void ritual_set_29QNetworkRequestFactoryPrivate9sslConfig(
    QNetworkRequestFactoryPrivate *self,
    const QSslConfiguration *value) {
  self->sslConfig = *value;
}
#endif  // QT_CONFIG(ssl)

//  reads the data member QUrl QNetworkRequestFactoryPrivate::baseUrl
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_29QNetworkRequestFactoryPrivate7baseUrl(
    QNetworkRequestFactoryPrivate *self) {
  return &self->baseUrl;
}

//  writes the data member QUrl QNetworkRequestFactoryPrivate::baseUrl
extern "C" Q_DECL_EXPORT
void ritual_set_29QNetworkRequestFactoryPrivate7baseUrl(
    QNetworkRequestFactoryPrivate *self,
    const QUrl *value) {
  self->baseUrl = *value;
}

//  reads the data member QHttpHeaders QNetworkRequestFactoryPrivate::headers
extern "C" Q_DECL_EXPORT
QHttpHeaders *ritual_get_29QNetworkRequestFactoryPrivate7headers(
    QNetworkRequestFactoryPrivate *self) {
  return &self->headers;
}

//  writes the data member QHttpHeaders
//      QNetworkRequestFactoryPrivate::headers
extern "C" Q_DECL_EXPORT
void ritual_set_29QNetworkRequestFactoryPrivate7headers(
    QNetworkRequestFactoryPrivate *self,
    const QHttpHeaders *value) {
  self->headers = *value;
}

//  reads the data member QByteArray
//      QNetworkRequestFactoryPrivate::bearerToken
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_29QNetworkRequestFactoryPrivate11bearerToken(
    QNetworkRequestFactoryPrivate *self) {
  return &self->bearerToken;
}

//  writes the data member QByteArray
//      QNetworkRequestFactoryPrivate::bearerToken
extern "C" Q_DECL_EXPORT
void ritual_set_29QNetworkRequestFactoryPrivate11bearerToken(
    QNetworkRequestFactoryPrivate *self,
    const QByteArray *value) {
  self->bearerToken = *value;
}

//  reads the data member QString QNetworkRequestFactoryPrivate::userName
extern "C" Q_DECL_EXPORT
QString *ritual_get_29QNetworkRequestFactoryPrivate8userName(
    QNetworkRequestFactoryPrivate *self) {
  return new QString(self->userName);
}

//  writes the data member QString QNetworkRequestFactoryPrivate::userName
extern "C" Q_DECL_EXPORT
void ritual_set_29QNetworkRequestFactoryPrivate8userName(
    QNetworkRequestFactoryPrivate *self,
    const QString *value) {
  self->userName = *value;
}

//  reads the data member QString QNetworkRequestFactoryPrivate::password
extern "C" Q_DECL_EXPORT
QString *ritual_get_29QNetworkRequestFactoryPrivate8password(
    QNetworkRequestFactoryPrivate *self) {
  return new QString(self->password);
}

//  writes the data member QString QNetworkRequestFactoryPrivate::password
extern "C" Q_DECL_EXPORT
void ritual_set_29QNetworkRequestFactoryPrivate8password(
    QNetworkRequestFactoryPrivate *self,
    const QString *value) {
  self->password = *value;
}

//  reads the data member QUrlQuery
//      QNetworkRequestFactoryPrivate::queryParameters
extern "C" Q_DECL_EXPORT
QUrlQuery *ritual_get_29QNetworkRequestFactoryPrivate15queryParameters(
    QNetworkRequestFactoryPrivate *self) {
  return &self->queryParameters;
}

//  writes the data member QUrlQuery
//      QNetworkRequestFactoryPrivate::queryParameters
extern "C" Q_DECL_EXPORT
void ritual_set_29QNetworkRequestFactoryPrivate15queryParameters(
    QNetworkRequestFactoryPrivate *self,
    const QUrlQuery *value) {
  self->queryParameters = *value;
}

//  reads the data member QNetworkRequest::Priority
//      QNetworkRequestFactoryPrivate::priority
extern "C" Q_DECL_EXPORT
QNetworkRequest::Priority ritual_get_29QNetworkRequestFactoryPrivate8priority(
    QNetworkRequestFactoryPrivate *self) {
  return self->priority;
}

//  writes the data member QNetworkRequest::Priority
//      QNetworkRequestFactoryPrivate::priority
extern "C" Q_DECL_EXPORT
void ritual_set_29QNetworkRequestFactoryPrivate8priority(
    QNetworkRequestFactoryPrivate *self,
    QNetworkRequest::Priority value) {
  self->priority = value;
}

//  reads the data member std::chrono::milliseconds
//      QNetworkRequestFactoryPrivate::transferTimeout
extern "C" Q_DECL_EXPORT
long long ritual_get_29QNetworkRequestFactoryPrivate15transferTimeout(
    QNetworkRequestFactoryPrivate *self) {
  return static_cast<long long>(self->transferTimeout.count());
}

//  writes the data member std::chrono::milliseconds
//      QNetworkRequestFactoryPrivate::transferTimeout
extern "C" Q_DECL_EXPORT
void ritual_set_29QNetworkRequestFactoryPrivate15transferTimeout(
    QNetworkRequestFactoryPrivate *self,
    long long value) {
  self->transferTimeout = std::chrono::milliseconds(value);
}

#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qvariant.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(http)

//  reads the data member QHash<QNetworkRequest::Attribute, QVariant>
//      QNetworkRequestFactoryPrivate::attributes
extern "C" Q_DECL_EXPORT
QHash<QNetworkRequest::Attribute, QVariant> *ritual_get_29QNetworkRequestFactoryPrivate10attributes(
    QNetworkRequestFactoryPrivate *self) {
  return &self->attributes;
}

//  writes the data member QHash<QNetworkRequest::Attribute, QVariant>
//      QNetworkRequestFactoryPrivate::attributes
extern "C" Q_DECL_EXPORT
void ritual_set_29QNetworkRequestFactoryPrivate10attributes(
    QNetworkRequestFactoryPrivate *self,
    const QHash<QNetworkRequest::Attribute, QVariant> *value) {
  self->attributes = *value;
}

#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(http)

//  the QMetaType of QNetworkRequestFactoryPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNetworkRequestFactoryPrivate() {
  return new QMetaType(QMetaType::fromType<QNetworkRequestFactoryPrivate>());
}

#endif  // QT_CONFIG(http)
