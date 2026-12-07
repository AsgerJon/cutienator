//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetworkAuth/6.12.0/QtNetworkAuth/private/qoauth1_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtNetworkAuth/qoauth1.h>
#include <QtNetworkAuth/QtNetworkAuth>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetworkAuth/private/qoauth1_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtCore/qbytearray.h>
#include <QtNetworkAuth/qoauth1signature.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetworkAuth/qabstractoauth.h>
#include <QtNetworkAuth/qabstractoauthreplyhandler.h>
#include <QtNetworkAuth/private/qabstractoauth_p.h>
#include <QtCore/qurl.h>
#include <QtCore/qstring.h>
#include <QtCore/qurlquery.h>
#include <QtCore/qjsondocument.h>
#include <QtCore/qmessageauthenticationcode.h>
#include <QtNetwork/qnetworkrequest.h>
#include <QtNetwork/qnetworkaccessmanager.h>
#include <QtNetwork/qnetworkreply.h>
#include <QtCore/qrandom.h>
#include <QtCore/private/qlocking_p.h>
#include <QtNetworkAuth/qoauth1.h>
#include <QtNetworkAuth/private/qoauth1_p.h>
#include <QtNetworkAuth/qoauth1signature.h>
#include <QtNetworkAuth/qoauthhttpserverreplyhandler.h>
#include <QtCore/qmap.h>
#include <QtCore/qlist.h>
#include <QtCore/qvariant.h>
#include <QtCore/qurlquery.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmessageauthenticationcode.h>
#include <QtNetwork/qnetworkreply.h>
#include <QtNetwork/qnetworkrequest.h>
#include <QtNetwork/qnetworkaccessmanager.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from ../qtnetworkauth/src/oauth/qoauth1.cpp, line 75, as local:qoauth1.cpp:OAuth1
using OAuth1 = QOAuth1Private::OAuth1KeyString;

//  from ../qtnetworkauth/src/oauth/qabstractoauth.cpp, line 264, as _ZN21QAbstractOAuthPrivateC2EPKcRK4QUrlRK7QStringP21QNetworkAccessManager
inline QAbstractOAuthPrivate::QAbstractOAuthPrivate(const char *loggingCategory,
                                             const QUrl &authorizationUrl,
                                             const QString &clientIdentifier,
                                             QNetworkAccessManager *manager) :
    loggingCategory(loggingCategory),
    clientIdentifier(clientIdentifier),
    authorizationUrl(authorizationUrl),
    defaultReplyHandler(new QOAuthOobReplyHandler),
    networkAccessManagerPointer(manager)
{}

//  from ../qtnetworkauth/src/oauth/qabstractoauth.cpp, line 275, as _ZN21QAbstractOAuthPrivateD2Ev
inline QAbstractOAuthPrivate::~QAbstractOAuthPrivate()
{}

//  from ../qtnetworkauth/src/oauth/qoauth1.cpp, line 88, as _ZN14QOAuth1PrivateC1ERKSt4pairI7QStringS1_EP21QNetworkAccessManager
inline QOAuth1Private::QOAuth1Private(const std::pair<QString, QString> &clientCredentials,
                               QNetworkAccessManager *networkAccessManager) :
    QAbstractOAuthPrivate("qt.networkauth.oauth1",
                          QUrl(),
                          clientCredentials.first,
                          networkAccessManager),
    clientIdentifierSharedKey(clientCredentials.second)
{
    qRegisterMetaType<QNetworkReply::NetworkError>("QNetworkReply::NetworkError");
    qRegisterMetaType<QOAuth1::SignatureMethod>("QOAuth1::SignatureMethod");
}

//  from ../qtnetworkauth/src/oauth/qoauth1.cpp, line 199, as _ZNK14QOAuth1Private21signatureMethodStringEv
inline QString QOAuth1Private::signatureMethodString() const
{
    switch (signatureMethod) { // No default: intended
    case QOAuth1::SignatureMethod::PlainText:
        return QStringLiteral("PLAINTEXT");
    case QOAuth1::SignatureMethod::Hmac_Sha1:
        return QStringLiteral("HMAC-SHA1");
    case QOAuth1::SignatureMethod::Rsa_Sha1:
        qFatal("RSA-SHA1 signature method not supported");
        return QStringLiteral("RSA-SHA1");
    }
    qFatal("Invalid signature method");
    return QString();
}

//  from ../qtnetworkauth/src/oauth/qoauth1.cpp, line 214, as _ZNK14QOAuth1Private17generateSignatureERK9QMultiMapI7QString8QVariantERK4QUrlN21QNetworkAccessManager9OperationE
inline QByteArray QOAuth1Private::generateSignature(const QMultiMap<QString, QVariant> &parameters,
                                             const QUrl &url,
                                             QNetworkAccessManager::Operation operation) const
{
    QOAuth1Signature signature(url,
                               clientIdentifierSharedKey,
                               tokenSecret,
                               static_cast<QOAuth1Signature::HttpRequestMethod>(operation),
                               parameters);
    return formatSignature(signature);
}

//  from ../qtnetworkauth/src/oauth/qoauth1.cpp, line 226, as _ZNK14QOAuth1Private17generateSignatureERK9QMultiMapI7QString8QVariantERK4QUrlRK10QByteArray
inline QByteArray QOAuth1Private::generateSignature(const QMultiMap<QString, QVariant> &parameters,
                                             const QUrl &url,
                                             const QByteArray &verb) const
{
    QOAuth1Signature signature(url,
                               clientIdentifierSharedKey,
                               tokenSecret,
                               QOAuth1Signature::HttpRequestMethod::Custom,
                               parameters);
    signature.setCustomMethodString(verb);
    return formatSignature(signature);
}

//  from ../qtnetworkauth/src/oauth/qoauth1.cpp, line 239, as _ZNK14QOAuth1Private15formatSignatureERK16QOAuth1Signature
inline QByteArray QOAuth1Private::formatSignature(const QOAuth1Signature &signature) const
{
    switch (signatureMethod) {
    case QOAuth1::SignatureMethod::Hmac_Sha1:
        return signature.hmacSha1().toBase64();
    case QOAuth1::SignatureMethod::PlainText:
        return signature.plainText();
    default:
        qFatal("QOAuth1Private::generateSignature: Signature method not supported");
        return QByteArray();
    }
}

//  from ../qtnetworkauth/src/oauth/qoauth1.cpp, line 286, as _ZN14QOAuth1Private22_q_onTokenRequestErrorEN13QNetworkReply12NetworkErrorE
inline void QOAuth1Private::_q_onTokenRequestError(QNetworkReply::NetworkError error)
{
    Q_Q(QOAuth1);
    Q_UNUSED(error);
    Q_EMIT q->requestFailed(QAbstractOAuth::Error::NetworkError);
}
//  -----------------------------------------------------------------------

//  A QOAuth1Private that Python can take functions over in. Every QOAuth1Private
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQOAuth1PrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQOAuth1Private : public QOAuth1Private {
public:
  using QOAuth1Private::QOAuth1Private;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQOAuth1PrivateCall0 cuteCall = reinterpret_cast<CuteQOAuth1PrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QOAuth1 *QOAuth1Private::q_func()
extern "C" Q_DECL_EXPORT
QOAuth1 *ritual_ZN14QOAuth1Private6q_funcEv(QOAuth1Private *self) {
  return self->q_func();
}

//  const QOAuth1 *QOAuth1Private::q_func() const
extern "C" Q_DECL_EXPORT
const QOAuth1 *ritual_ZNK14QOAuth1Private6q_funcEv(
    const QOAuth1Private *self) {
  return self->q_func();
}

//  QOAuth1Private::QOAuth1Private(const std::pair<QString, QString>
//      &clientCredentials, QNetworkAccessManager *networkAccessManager)
extern "C" Q_DECL_EXPORT
QOAuth1Private *ritual_ZN14QOAuth1PrivateC1ERKSt4pairI7QStringS1_EP21QNetworkAccessManager(
    const std::pair<QString, QString> *clientCredentials,
    QNetworkAccessManager *networkAccessManager) {
  return new CuteQOAuth1Private(*clientCredentials, networkAccessManager);
}

//  QString QOAuth1Private::signatureMethodString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QOAuth1Private21signatureMethodStringEv(
    const QOAuth1Private *self) {
  return new QString(self->signatureMethodString());
}

//  QByteArray QOAuth1Private::generateSignature(const QMultiMap<QString,
//      QVariant> &parameters, const QUrl &url,
//      QNetworkAccessManager::Operation operation) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK14QOAuth1Private17generateSignatureERK9QMultiMapI7QString8QVariantERK4QUrlN21QNetworkAccessManager9OperationE(
    const QOAuth1Private *self,
    const QMultiMap<QString, QVariant> *parameters,
    const QUrl *url,
    QNetworkAccessManager::Operation operation) {
  return new QByteArray(
      self->generateSignature(
          *parameters,
          *url,
          operation));
}

//  QByteArray QOAuth1Private::generateSignature(const QMultiMap<QString,
//      QVariant> &parameters, const QUrl &url, const QByteArray &verb) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK14QOAuth1Private17generateSignatureERK9QMultiMapI7QString8QVariantERK4QUrlRK10QByteArray(
    const QOAuth1Private *self,
    const QMultiMap<QString, QVariant> *parameters,
    const QUrl *url,
    const QByteArray *verb) {
  return new QByteArray(self->generateSignature(*parameters, *url, *verb));
}

//  QByteArray QOAuth1Private::formatSignature(const QOAuth1Signature
//      &signature) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK14QOAuth1Private15formatSignatureERK16QOAuth1Signature(
    const QOAuth1Private *self,
    const QOAuth1Signature *signature) {
  return new QByteArray(self->formatSignature(*signature));
}

//  void QOAuth1Private::_q_onTokenRequestError(QNetworkReply::NetworkError
//      error)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOAuth1Private22_q_onTokenRequestErrorEN13QNetworkReply12NetworkErrorE(
    QOAuth1Private *self,
    QNetworkReply::NetworkError error) {
  self->_q_onTokenRequestError(error);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString QOAuth1Private::clientIdentifierSharedKey
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QOAuth1Private25clientIdentifierSharedKey(
    QOAuth1Private *self) {
  return new QString(self->clientIdentifierSharedKey);
}

//  writes the data member QString QOAuth1Private::clientIdentifierSharedKey
extern "C" Q_DECL_EXPORT
void ritual_set_14QOAuth1Private25clientIdentifierSharedKey(
    QOAuth1Private *self,
    const QString *value) {
  self->clientIdentifierSharedKey = *value;
}

//  reads the data member QString QOAuth1Private::tokenSecret
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QOAuth1Private11tokenSecret(QOAuth1Private *self) {
  return new QString(self->tokenSecret);
}

//  writes the data member QString QOAuth1Private::tokenSecret
extern "C" Q_DECL_EXPORT
void ritual_set_14QOAuth1Private11tokenSecret(
    QOAuth1Private *self,
    const QString *value) {
  self->tokenSecret = *value;
}

//  reads the data member QString QOAuth1Private::verifier
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QOAuth1Private8verifier(QOAuth1Private *self) {
  return new QString(self->verifier);
}

//  writes the data member QString QOAuth1Private::verifier
extern "C" Q_DECL_EXPORT
void ritual_set_14QOAuth1Private8verifier(
    QOAuth1Private *self,
    const QString *value) {
  self->verifier = *value;
}

//  reads the data member QUrl QOAuth1Private::temporaryCredentialsUrl
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_14QOAuth1Private23temporaryCredentialsUrl(
    QOAuth1Private *self) {
  return &self->temporaryCredentialsUrl;
}

//  writes the data member QUrl QOAuth1Private::temporaryCredentialsUrl
extern "C" Q_DECL_EXPORT
void ritual_set_14QOAuth1Private23temporaryCredentialsUrl(
    QOAuth1Private *self,
    const QUrl *value) {
  self->temporaryCredentialsUrl = *value;
}

//  reads the data member QUrl QOAuth1Private::tokenCredentialsUrl
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_14QOAuth1Private19tokenCredentialsUrl(
    QOAuth1Private *self) {
  return &self->tokenCredentialsUrl;
}

//  writes the data member QUrl QOAuth1Private::tokenCredentialsUrl
extern "C" Q_DECL_EXPORT
void ritual_set_14QOAuth1Private19tokenCredentialsUrl(
    QOAuth1Private *self,
    const QUrl *value) {
  self->tokenCredentialsUrl = *value;
}

//  reads the data member QOAuth1::SignatureMethod
//      QOAuth1Private::signatureMethod
extern "C" Q_DECL_EXPORT
QOAuth1::SignatureMethod ritual_get_14QOAuth1Private15signatureMethod(
    QOAuth1Private *self) {
  return self->signatureMethod;
}

//  writes the data member QOAuth1::SignatureMethod
//      QOAuth1Private::signatureMethod
extern "C" Q_DECL_EXPORT
void ritual_set_14QOAuth1Private15signatureMethod(
    QOAuth1Private *self,
    QOAuth1::SignatureMethod value) {
  self->signatureMethod = value;
}

//  reads the data member const QString QOAuth1Private::oauthVersion
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QOAuth1Private12oauthVersion(QOAuth1Private *self) {
  return new QString(self->oauthVersion);
}

//  reads the data member bool QOAuth1Private::tokenRequested
extern "C" Q_DECL_EXPORT
bool ritual_get_14QOAuth1Private14tokenRequested(QOAuth1Private *self) {
  return self->tokenRequested;
}

//  writes the data member bool QOAuth1Private::tokenRequested
extern "C" Q_DECL_EXPORT
void ritual_set_14QOAuth1Private14tokenRequested(
    QOAuth1Private *self,
    bool value) {
  self->tokenRequested = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQOAuth1Private, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QOAuth1Private(
    QOAuth1Private *self,
    const char *key,
    void *call) {
  return static_cast<CuteQOAuth1Private *>(self)->take(key, call);
}

//  the QMetaType of QOAuth1Private, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOAuth1Private() {
  return new QMetaType(QMetaType::fromType<QOAuth1Private>());
}
