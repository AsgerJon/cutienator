//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetworkAuth/6.12.0/QtNetworkAuth/private/qabstractoauth_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtNetworkAuth/qabstractoauth.h>
#include <QtNetworkAuth/QtNetworkAuth>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetworkAuth/private/qabstractoauth_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qvariant.h>
#include <QtCore/qurlquery.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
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
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtnetworkauth/src/oauth/qabstractoauth.cpp, line 264, as _ZN21QAbstractOAuthPrivateC1EPKcRK4QUrlRK7QStringP21QNetworkAccessManager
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

//  from ../qtnetworkauth/src/oauth/qabstractoauth.cpp, line 275, as _ZN21QAbstractOAuthPrivateD1Ev
inline QAbstractOAuthPrivate::~QAbstractOAuthPrivate()
{}

//  from ../qtnetworkauth/src/oauth/qabstractoauth.cpp, line 278, as _ZN21QAbstractOAuthPrivate20networkAccessManagerEv
inline QNetworkAccessManager *QAbstractOAuthPrivate::networkAccessManager()
{
    Q_Q(QAbstractOAuth);
    if (!networkAccessManagerPointer)
        networkAccessManagerPointer = new QNetworkAccessManager(q);
    return networkAccessManagerPointer.data();
}

//  from ../qtnetworkauth/src/oauth/qabstractoauth.cpp, line 286, as _ZN21QAbstractOAuthPrivate9setStatusEN14QAbstractOAuth6StatusE
inline void QAbstractOAuthPrivate::setStatus(QAbstractOAuth::Status newStatus)
{
    Q_Q(QAbstractOAuth);
    if (status != newStatus) {
        status = newStatus;
        Q_EMIT q->statusChanged(status);
        if (status == QAbstractOAuth::Status::Granted)
            Q_EMIT q->granted();
    }
}

//  from ../qtnetworkauth/src/oauth/qabstractoauth.cpp, line 297, as _ZN21QAbstractOAuthPrivate26generateRandomBase64StringEh
inline QByteArray QAbstractOAuthPrivate::generateRandomBase64String(quint8 length)
{
    // We'll use QByteArray::toBase64() to create a random-looking string from
    // pure random data. In Base64 encoding, we get 6 bits of randomness per
    // character, so at most 255 * 6 bits are needed in this function.
    using Word = QRandomGenerator::result_type;
    auto wordCountForLength = [](int len) constexpr {
        constexpr int BitsPerWord = std::numeric_limits<Word>::digits;
        int bitcount = len * 6;
        return (bitcount + BitsPerWord - 1) / BitsPerWord;
    };
    constexpr int RandomBufferLength = wordCountForLength(std::numeric_limits<quint8>::max());
    Word randomdata[RandomBufferLength];

    qsizetype randomlen = wordCountForLength(length);
    QRandomGenerator::system()->fillRange(randomdata, randomlen);
    QByteArray ba = QByteArray::fromRawData(reinterpret_cast<char *>(randomdata),
                                            randomlen * sizeof(quint32))
            .toBase64(QByteArray::Base64UrlEncoding);
    ba.truncate(length);        // toBase64 output length has fixed lengths: 6, 11, 16, 22, 27...
    return ba;
}

//  from ../qtnetworkauth/src/oauth/qabstractoauth.cpp, line 320, as _ZN21QAbstractOAuthPrivate14setExtraTokensERK4QMapI7QString8QVariantE
inline void QAbstractOAuthPrivate::setExtraTokens(const QVariantMap &tokens)
{
    if (extraTokens == tokens)
        return;
    Q_Q(QAbstractOAuth);
    extraTokens = tokens;
    emit q->extraTokensChanged(extraTokens);
}

//  from ../qtnetworkauth/src/oauth/qabstractoauth.cpp, line 330, as _ZN21QAbstractOAuthPrivate17convertParametersERK4QMapI7QString8QVariantE
inline QByteArray QAbstractOAuthPrivate::convertParameters(const QVariantMap &parameters)
{
    QByteArray data;
    switch (contentType) {
    case QAbstractOAuth::ContentType::Json:
        data = QJsonDocument::fromVariant(QVariant(parameters)).toJson();
        break;
    case QAbstractOAuth::ContentType::WwwFormUrlEncoded: {
        QUrlQuery query;
        for (auto it = parameters.begin(), end = parameters.end(); it != end; ++it)
            query.addQueryItem(it.key(), it->toString());
        data = query.toString(QUrl::FullyEncoded).toLatin1();
        break;
    }
    }
    return data;
}

//  from ../qtnetworkauth/src/oauth/qabstractoauth.cpp, line 349, as _ZN21QAbstractOAuthPrivate21addContentTypeHeadersEP15QNetworkRequest
inline void QAbstractOAuthPrivate::addContentTypeHeaders(QNetworkRequest *request)
{
    Q_ASSERT(request);

    switch (contentType) {
    case QAbstractOAuth::ContentType::WwwFormUrlEncoded:
        request->setHeader(QNetworkRequest::ContentTypeHeader,
                           QStringLiteral("application/x-www-form-urlencoded"));
        break;
    case QAbstractOAuth::ContentType::Json:
        request->setHeader(QNetworkRequest::ContentTypeHeader,
                           QStringLiteral("application/json"));
        break;
    }
}

//  from ../qtnetworkauth/src/oauth/qabstractoauth.cpp, line 365, as _ZN21QAbstractOAuthPrivate11createQueryERK9QMultiMapI7QString8QVariantE
inline QUrlQuery QAbstractOAuthPrivate::createQuery(const QMultiMap<QString, QVariant> &parameters)
{
    QUrlQuery query;
    for (auto it = parameters.begin(), end = parameters.end(); it != end; ++it)
        query.addQueryItem(it.key(), it.value().toString());
    return query;
}
//  -----------------------------------------------------------------------

//  A QAbstractOAuthPrivate that Python can take functions over in. Every QAbstractOAuthPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQAbstractOAuthPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQAbstractOAuthPrivate : public QAbstractOAuthPrivate {
public:
  using QAbstractOAuthPrivate::QAbstractOAuthPrivate;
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
      CuteQAbstractOAuthPrivateCall0 cuteCall = reinterpret_cast<CuteQAbstractOAuthPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QAbstractOAuth *QAbstractOAuthPrivate::q_func()
extern "C" Q_DECL_EXPORT
QAbstractOAuth *ritual_ZN21QAbstractOAuthPrivate6q_funcEv(
    QAbstractOAuthPrivate *self) {
  return self->q_func();
}

//  const QAbstractOAuth *QAbstractOAuthPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QAbstractOAuth *ritual_ZNK21QAbstractOAuthPrivate6q_funcEv(
    const QAbstractOAuthPrivate *self) {
  return self->q_func();
}

//  QAbstractOAuthPrivate::QAbstractOAuthPrivate(const char *loggingCategory,
//      const QUrl &authorizationUrl, const QString &clientIdentifier,
//      QNetworkAccessManager *manager)
extern "C" Q_DECL_EXPORT
QAbstractOAuthPrivate *ritual_ZN21QAbstractOAuthPrivateC1EPKcRK4QUrlRK7QStringP21QNetworkAccessManager(
    const char *loggingCategory,
    const QUrl *authorizationUrl,
    const QString *clientIdentifier,
    QNetworkAccessManager *manager) {
  return new CuteQAbstractOAuthPrivate(
      loggingCategory,
      *authorizationUrl,
      *clientIdentifier,
      manager);
}

//  QAbstractOAuthPrivate::~QAbstractOAuthPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QAbstractOAuthPrivateD1Ev(QAbstractOAuthPrivate *self) {
  delete self;
}

//  QNetworkAccessManager *QAbstractOAuthPrivate::networkAccessManager()
extern "C" Q_DECL_EXPORT
QNetworkAccessManager *ritual_ZN21QAbstractOAuthPrivate20networkAccessManagerEv(
    QAbstractOAuthPrivate *self) {
  return self->networkAccessManager();
}

//  void QAbstractOAuthPrivate::setStatus(QAbstractOAuth::Status status)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QAbstractOAuthPrivate9setStatusEN14QAbstractOAuth6StatusE(
    QAbstractOAuthPrivate *self,
    QAbstractOAuth::Status status) {
  self->setStatus(status);
}

//  QByteArray QAbstractOAuthPrivate::generateRandomBase64String(quint8
//      length)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN21QAbstractOAuthPrivate26generateRandomBase64StringEh(
    quint8 length) {
  return new QByteArray(
      QAbstractOAuthPrivate::generateRandomBase64String(
          length));
}

//  void QAbstractOAuthPrivate::setExtraTokens(const QVariantMap &tokens)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QAbstractOAuthPrivate14setExtraTokensERK4QMapI7QString8QVariantE(
    QAbstractOAuthPrivate *self,
    const QMap<QString, QVariant> *tokens) {
  self->setExtraTokens(*tokens);
}

//  QByteArray QAbstractOAuthPrivate::convertParameters(const QVariantMap
//      &parameters)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN21QAbstractOAuthPrivate17convertParametersERK4QMapI7QString8QVariantE(
    QAbstractOAuthPrivate *self,
    const QMap<QString, QVariant> *parameters) {
  return new QByteArray(self->convertParameters(*parameters));
}

//  void QAbstractOAuthPrivate::addContentTypeHeaders(QNetworkRequest
//      *request)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QAbstractOAuthPrivate21addContentTypeHeadersEP15QNetworkRequest(
    QAbstractOAuthPrivate *self,
    QNetworkRequest *request) {
  self->addContentTypeHeaders(request);
}

//  QUrlQuery QAbstractOAuthPrivate::createQuery(const QMultiMap<QString,
//      QVariant> &parameters)
extern "C" Q_DECL_EXPORT
QUrlQuery *ritual_ZN21QAbstractOAuthPrivate11createQueryERK9QMultiMapI7QString8QVariantE(
    const QMultiMap<QString, QVariant> *parameters) {
  return new QUrlQuery(QAbstractOAuthPrivate::createQuery(*parameters));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString QAbstractOAuthPrivate::clientIdentifier
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QAbstractOAuthPrivate16clientIdentifier(
    QAbstractOAuthPrivate *self) {
  return new QString(self->clientIdentifier);
}

//  writes the data member QString QAbstractOAuthPrivate::clientIdentifier
extern "C" Q_DECL_EXPORT
void ritual_set_21QAbstractOAuthPrivate16clientIdentifier(
    QAbstractOAuthPrivate *self,
    const QString *value) {
  self->clientIdentifier = *value;
}

//  reads the data member QString QAbstractOAuthPrivate::token
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QAbstractOAuthPrivate5token(
    QAbstractOAuthPrivate *self) {
  return new QString(self->token);
}

//  writes the data member QString QAbstractOAuthPrivate::token
extern "C" Q_DECL_EXPORT
void ritual_set_21QAbstractOAuthPrivate5token(
    QAbstractOAuthPrivate *self,
    const QString *value) {
  self->token = *value;
}

//  reads the data member QUrl QAbstractOAuthPrivate::authorizationUrl
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_21QAbstractOAuthPrivate16authorizationUrl(
    QAbstractOAuthPrivate *self) {
  return &self->authorizationUrl;
}

//  writes the data member QUrl QAbstractOAuthPrivate::authorizationUrl
extern "C" Q_DECL_EXPORT
void ritual_set_21QAbstractOAuthPrivate16authorizationUrl(
    QAbstractOAuthPrivate *self,
    const QUrl *value) {
  self->authorizationUrl = *value;
}

//  reads the data member QVariantMap QAbstractOAuthPrivate::extraTokens
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_get_21QAbstractOAuthPrivate11extraTokens(
    QAbstractOAuthPrivate *self) {
  return &self->extraTokens;
}

//  writes the data member QVariantMap QAbstractOAuthPrivate::extraTokens
extern "C" Q_DECL_EXPORT
void ritual_set_21QAbstractOAuthPrivate11extraTokens(
    QAbstractOAuthPrivate *self,
    const QMap<QString, QVariant> *value) {
  self->extraTokens = *value;
}

//  reads the data member QAbstractOAuth::Status
//      QAbstractOAuthPrivate::status
extern "C" Q_DECL_EXPORT
QAbstractOAuth::Status ritual_get_21QAbstractOAuthPrivate6status(
    QAbstractOAuthPrivate *self) {
  return self->status;
}

//  writes the data member QAbstractOAuth::Status
//      QAbstractOAuthPrivate::status
extern "C" Q_DECL_EXPORT
void ritual_set_21QAbstractOAuthPrivate6status(
    QAbstractOAuthPrivate *self,
    QAbstractOAuth::Status value) {
  self->status = value;
}

//  reads the data member QAbstractOAuth::ContentType
//      QAbstractOAuthPrivate::contentType
extern "C" Q_DECL_EXPORT
QAbstractOAuth::ContentType ritual_get_21QAbstractOAuthPrivate11contentType(
    QAbstractOAuthPrivate *self) {
  return self->contentType;
}

//  writes the data member QAbstractOAuth::ContentType
//      QAbstractOAuthPrivate::contentType
extern "C" Q_DECL_EXPORT
void ritual_set_21QAbstractOAuthPrivate11contentType(
    QAbstractOAuthPrivate *self,
    QAbstractOAuth::ContentType value) {
  self->contentType = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QPointer<QAbstractOAuthReplyHandler>
//      QAbstractOAuthPrivate::replyHandler
extern "C" Q_DECL_EXPORT
QAbstractOAuthReplyHandler *ritual_get_21QAbstractOAuthPrivate12replyHandler(
    QAbstractOAuthPrivate *self) {
  return (self->replyHandler).data();
}

//  writes the data member QPointer<QAbstractOAuthReplyHandler>
//      QAbstractOAuthPrivate::replyHandler
extern "C" Q_DECL_EXPORT
void ritual_set_21QAbstractOAuthPrivate12replyHandler(
    QAbstractOAuthPrivate *self,
    QAbstractOAuthReplyHandler *value) {
  self->replyHandler = QPointer<QAbstractOAuthReplyHandler>(value);
}

//  reads the data member QPointer<QNetworkAccessManager>
//      QAbstractOAuthPrivate::networkAccessManagerPointer
extern "C" Q_DECL_EXPORT
QNetworkAccessManager *ritual_get_21QAbstractOAuthPrivate27networkAccessManagerPointer(
    QAbstractOAuthPrivate *self) {
  return (self->networkAccessManagerPointer).data();
}

//  writes the data member QPointer<QNetworkAccessManager>
//      QAbstractOAuthPrivate::networkAccessManagerPointer
extern "C" Q_DECL_EXPORT
void ritual_set_21QAbstractOAuthPrivate27networkAccessManagerPointer(
    QAbstractOAuthPrivate *self,
    QNetworkAccessManager *value) {
  self->networkAccessManagerPointer = QPointer<QNetworkAccessManager>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQAbstractOAuthPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractOAuthPrivate(
    QAbstractOAuthPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractOAuthPrivate *>(self)->take(key, call);
}

//  the QMetaType of QAbstractOAuthPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractOAuthPrivate() {
  return new QMetaType(QMetaType::fromType<QAbstractOAuthPrivate>());
}
