//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qhttpnetworkrequest_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(http)
#if QT_CONFIG(http)
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qhttpnetworkrequest_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>
#include <QtCore/qbytearray.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qhttpnetworkheader_p.h>
#include <QtNetwork/private/qhttpnetworkrequest_p.h>
#include <QtCore/private/qnoncontiguousbytedevice_p.h>
#include <QtCore/private/qtools_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/network/access/qhttpnetworkheader.cpp, line 12, as _ZN25QHttpNetworkHeaderPrivateC2ERK4QUrl
inline QHttpNetworkHeaderPrivate::QHttpNetworkHeaderPrivate(const QUrl &newUrl)
    :url(newUrl)
{
}

//  from src/network/access/qhttpnetworkheader.cpp, line 68, as _ZNK25QHttpNetworkHeaderPrivateeqERKS_
inline bool QHttpNetworkHeaderPrivate::operator==(const QHttpNetworkHeaderPrivate &other) const
{
   return (url == other.url);
}

//  from src/network/access/qhttpnetworkrequest.cpp, line 72, as _ZNK19QHttpNetworkRequest10methodNameEv
inline QByteArray QHttpNetworkRequest::methodName() const
{
    switch (d->operation) {
    case QHttpNetworkRequest::Get:
        return "GET";
    case QHttpNetworkRequest::Head:
        return "HEAD";
    case QHttpNetworkRequest::Post:
        return "POST";
    case QHttpNetworkRequest::Options:
        return "OPTIONS";
    case QHttpNetworkRequest::Put:
        return "PUT";
    case QHttpNetworkRequest::Delete:
        return "DELETE";
    case QHttpNetworkRequest::Trace:
        return "TRACE";
    case QHttpNetworkRequest::Connect:
        return "CONNECT";
    case QHttpNetworkRequest::Custom:
        return d->customVerb;
    default:
        break;
    }
    return QByteArray();
}

//  from src/network/access/qhttpnetworkrequest.cpp, line 99, as _ZNK19QHttpNetworkRequest3uriEb
inline QByteArray QHttpNetworkRequest::uri(bool throughProxy) const
{
    QUrl::FormattingOptions format(QUrl::RemoveFragment | QUrl::RemoveUserInfo | QUrl::FullyEncoded);

    // for POST, query data is sent as content
    if (d->operation == QHttpNetworkRequest::Post && !d->uploadByteDevice)
        format |= QUrl::RemoveQuery;
    // for requests through proxy, the Request-URI contains full url
    if (!throughProxy)
        format |= QUrl::RemoveScheme | QUrl::RemoveAuthority;
    QUrl copy = d->url;
    if (copy.path().isEmpty())
        copy.setPath(QStringLiteral("/"));
    else
        format |= QUrl::NormalizePathSegments;
    QByteArray uri = copy.toEncoded(format);
    return uri;
}

//  from src/network/access/qhttpnetworkrequest.cpp, line 14, as _ZN26QHttpNetworkRequestPrivateC1EN19QHttpNetworkRequest9OperationENS0_8PriorityERK4QUrl
inline QHttpNetworkRequestPrivate::QHttpNetworkRequestPrivate(QHttpNetworkRequest::Operation op,
        QHttpNetworkRequest::Priority pri, const QUrl &newUrl)
    : QHttpNetworkHeaderPrivate(newUrl), operation(op), priority(pri), uploadByteDevice(nullptr),
      autoDecompress(false), pipeliningAllowed(false), http2Allowed(true),
      http2Direct(false), withCredentials(true), preConnect(false), redirectCount(0),
      redirectPolicy(QNetworkRequest::ManualRedirectPolicy)
{
}

//  from src/network/access/qhttpnetworkrequest.cpp, line 23, as _ZN26QHttpNetworkRequestPrivateC1ERKS_
inline QHttpNetworkRequestPrivate::QHttpNetworkRequestPrivate(const QHttpNetworkRequestPrivate &other) // = default
    : QHttpNetworkHeaderPrivate(other),
      operation(other.operation),
      customVerb(other.customVerb),
      fullLocalServerName(other.fullLocalServerName),
      priority(other.priority),
      uploadByteDevice(other.uploadByteDevice),
      autoDecompress(other.autoDecompress),
      pipeliningAllowed(other.pipeliningAllowed),
      http2Allowed(other.http2Allowed),
      http2Direct(other.http2Direct),
      h2cAllowed(other.h2cAllowed),
      withCredentials(other.withCredentials),
      ssl(other.ssl),
      preConnect(other.preConnect),
      needResendWithCredentials(other.needResendWithCredentials),
      redirectCount(other.redirectCount),
      redirectPolicy(other.redirectPolicy),
      peerVerifyName(other.peerVerifyName)
{
}

//  from src/network/access/qhttpnetworkrequest.cpp, line 45, as _ZN26QHttpNetworkRequestPrivateD1Ev
inline QHttpNetworkRequestPrivate::~QHttpNetworkRequestPrivate()
{
}

//  from src/network/access/qhttpnetworkrequest.cpp, line 49, as _ZNK26QHttpNetworkRequestPrivateeqERKS_
inline bool QHttpNetworkRequestPrivate::operator==(const QHttpNetworkRequestPrivate &other) const
{
    return QHttpNetworkHeaderPrivate::operator==(other)
        && (operation == other.operation)
        && (fullLocalServerName == other.fullLocalServerName)
        && (priority == other.priority)
        && (uploadByteDevice == other.uploadByteDevice)
        && (autoDecompress == other.autoDecompress)
        && (pipeliningAllowed == other.pipeliningAllowed)
        && (http2Allowed == other.http2Allowed)
        && (http2Direct == other.http2Direct)
        && (h2cAllowed == other.h2cAllowed)
        // we do not clear the customVerb in setOperation
        && (operation != QHttpNetworkRequest::Custom || (customVerb == other.customVerb))
        && (withCredentials == other.withCredentials)
        && (ssl == other.ssl)
        && (preConnect == other.preConnect)
        && (redirectPolicy == other.redirectPolicy)
        && (peerVerifyName == other.peerVerifyName)
        && (needResendWithCredentials == other.needResendWithCredentials)
        ;
}

//  from src/network/access/qhttpnetworkrequest.cpp, line 118, as _ZN26QHttpNetworkRequestPrivate6headerERK19QHttpNetworkRequestb
inline QByteArray QHttpNetworkRequestPrivate::header(const QHttpNetworkRequest &request, bool throughProxy)
{
    const QHttpHeaders headers = request.header();
    QByteArray ba;
    ba.reserve(40 + headers.size() * 25); // very rough lower bound estimation

    ba += request.methodName();
    ba += ' ';
    ba += request.uri(throughProxy);

    ba += " HTTP/";
    ba += QByteArray::number(request.majorVersion());
    ba += '.';
    ba += QByteArray::number(request.minorVersion());
    ba += "\r\n";

    constexpr auto titlecase = [](QByteArrayView name) {
        std::string n;
        n.reserve(size_t(name.size()));
        bool toUpperNext = true;
        for (char c : name) {
            n += toUpperNext ? QtMiscUtils::toAsciiUpper(c) : c;
            toUpperNext = c == '-';
        }
        return n;
    };

    for (qsizetype i = 0; i < headers.size(); ++i) {
        ba += titlecase(headers.nameAt(i));
        ba += ": ";
        ba += headers.valueAt(i);
        ba += "\r\n";
    }
    if (request.d->operation == QHttpNetworkRequest::Post) {
        // add content type, if not set in the request
        if (request.headerField("content-type").isEmpty() && ((request.d->uploadByteDevice && request.d->uploadByteDevice->size() > 0) || request.d->url.hasQuery())) {
            //Content-Type is mandatory. We can't say anything about the encoding, but x-www-form-urlencoded is the most likely to work.
            //This warning indicates a bug in application code not setting a required header.
            //Note that if using QHttpMultipart, the content-type is set in QNetworkAccessManagerPrivate::prepareMultipart already
            qWarning("content-type missing in HTTP POST, defaulting to application/x-www-form-urlencoded. Use QNetworkRequest::setHeader() to fix this problem.");
            ba += "Content-Type: application/x-www-form-urlencoded\r\n";
        }
        if (!request.d->uploadByteDevice && request.d->url.hasQuery()) {
            QByteArray query = request.d->url.query(QUrl::FullyEncoded).toLatin1();
            ba += "Content-Length: ";
            ba += QByteArray::number(query.size());
            ba += "\r\n\r\n";
            ba += query;
        } else {
            ba += "\r\n";
        }
    } else {
        ba += "\r\n";
    }
     return ba;
}
//  -----------------------------------------------------------------------

//  QHttpNetworkRequestPrivate::QHttpNetworkRequestPrivate(QHttpNetworkReques
//      t::Operation op, QHttpNetworkRequest::Priority pri, const QUrl
//      &newUrl)
extern "C" Q_DECL_EXPORT
QHttpNetworkRequestPrivate *ritual_ZN26QHttpNetworkRequestPrivateC1EN19QHttpNetworkRequest9OperationENS0_8PriorityERK4QUrl(
    QHttpNetworkRequest::Operation op,
    QHttpNetworkRequest::Priority pri,
    const QUrl *newUrl) {
  return new QHttpNetworkRequestPrivate(op, pri, *newUrl);
}

//  QHttpNetworkRequestPrivate::QHttpNetworkRequestPrivate(const
//      QHttpNetworkRequestPrivate &other)
extern "C" Q_DECL_EXPORT
QHttpNetworkRequestPrivate *ritual_ZN26QHttpNetworkRequestPrivateC1ERKS_(
    const QHttpNetworkRequestPrivate *other) {
  return new QHttpNetworkRequestPrivate(*other);
}

//  QHttpNetworkRequestPrivate::~QHttpNetworkRequestPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QHttpNetworkRequestPrivateD1Ev(
    QHttpNetworkRequestPrivate *self) {
  delete self;
}

//  bool QHttpNetworkRequestPrivate::operator==(const
//      QHttpNetworkRequestPrivate &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QHttpNetworkRequestPrivateeqERKS_(
    const QHttpNetworkRequestPrivate *self,
    const QHttpNetworkRequestPrivate *other) {
  return self->operator==(*other);
}

//  QByteArray QHttpNetworkRequestPrivate::header(const QHttpNetworkRequest
//      &request, bool throughProxy)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN26QHttpNetworkRequestPrivate6headerERK19QHttpNetworkRequestb(
    const QHttpNetworkRequest *request,
    bool throughProxy) {
  return new QByteArray(
      QHttpNetworkRequestPrivate::header(
          *request,
          throughProxy));
}

#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(http)
#if QT_CONFIG(http)
#include <QtCore/qstring.h>

//  reads the data member QHttpNetworkRequest::Operation
//      QHttpNetworkRequestPrivate::operation
extern "C" Q_DECL_EXPORT
QHttpNetworkRequest::Operation ritual_get_26QHttpNetworkRequestPrivate9operation(
    QHttpNetworkRequestPrivate *self) {
  return self->operation;
}

//  writes the data member QHttpNetworkRequest::Operation
//      QHttpNetworkRequestPrivate::operation
extern "C" Q_DECL_EXPORT
void ritual_set_26QHttpNetworkRequestPrivate9operation(
    QHttpNetworkRequestPrivate *self,
    QHttpNetworkRequest::Operation value) {
  self->operation = value;
}

//  reads the data member QByteArray QHttpNetworkRequestPrivate::customVerb
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_26QHttpNetworkRequestPrivate10customVerb(
    QHttpNetworkRequestPrivate *self) {
  return &self->customVerb;
}

//  writes the data member QByteArray QHttpNetworkRequestPrivate::customVerb
extern "C" Q_DECL_EXPORT
void ritual_set_26QHttpNetworkRequestPrivate10customVerb(
    QHttpNetworkRequestPrivate *self,
    const QByteArray *value) {
  self->customVerb = *value;
}

//  reads the data member QString
//      QHttpNetworkRequestPrivate::fullLocalServerName
extern "C" Q_DECL_EXPORT
QString *ritual_get_26QHttpNetworkRequestPrivate19fullLocalServerName(
    QHttpNetworkRequestPrivate *self) {
  return new QString(self->fullLocalServerName);
}

//  writes the data member QString
//      QHttpNetworkRequestPrivate::fullLocalServerName
extern "C" Q_DECL_EXPORT
void ritual_set_26QHttpNetworkRequestPrivate19fullLocalServerName(
    QHttpNetworkRequestPrivate *self,
    const QString *value) {
  self->fullLocalServerName = *value;
}

//  reads the data member QHttpNetworkRequest::Priority
//      QHttpNetworkRequestPrivate::priority
extern "C" Q_DECL_EXPORT
QHttpNetworkRequest::Priority ritual_get_26QHttpNetworkRequestPrivate8priority(
    QHttpNetworkRequestPrivate *self) {
  return self->priority;
}

//  writes the data member QHttpNetworkRequest::Priority
//      QHttpNetworkRequestPrivate::priority
extern "C" Q_DECL_EXPORT
void ritual_set_26QHttpNetworkRequestPrivate8priority(
    QHttpNetworkRequestPrivate *self,
    QHttpNetworkRequest::Priority value) {
  self->priority = value;
}

//  reads the data member QNonContiguousByteDevice *
//      QHttpNetworkRequestPrivate::uploadByteDevice
extern "C" Q_DECL_EXPORT
QNonContiguousByteDevice *ritual_get_26QHttpNetworkRequestPrivate16uploadByteDevice(
    QHttpNetworkRequestPrivate *self) {
  return self->uploadByteDevice;
}

//  writes the data member QNonContiguousByteDevice *
//      QHttpNetworkRequestPrivate::uploadByteDevice
extern "C" Q_DECL_EXPORT
void ritual_set_26QHttpNetworkRequestPrivate16uploadByteDevice(
    QHttpNetworkRequestPrivate *self,
    QNonContiguousByteDevice *value) {
  self->uploadByteDevice = value;
}

//  reads the data member bool QHttpNetworkRequestPrivate::autoDecompress
extern "C" Q_DECL_EXPORT
bool ritual_get_26QHttpNetworkRequestPrivate14autoDecompress(
    QHttpNetworkRequestPrivate *self) {
  return self->autoDecompress;
}

//  writes the data member bool QHttpNetworkRequestPrivate::autoDecompress
extern "C" Q_DECL_EXPORT
void ritual_set_26QHttpNetworkRequestPrivate14autoDecompress(
    QHttpNetworkRequestPrivate *self,
    bool value) {
  self->autoDecompress = value;
}

//  reads the data member bool QHttpNetworkRequestPrivate::pipeliningAllowed
extern "C" Q_DECL_EXPORT
bool ritual_get_26QHttpNetworkRequestPrivate17pipeliningAllowed(
    QHttpNetworkRequestPrivate *self) {
  return self->pipeliningAllowed;
}

//  writes the data member bool QHttpNetworkRequestPrivate::pipeliningAllowed
extern "C" Q_DECL_EXPORT
void ritual_set_26QHttpNetworkRequestPrivate17pipeliningAllowed(
    QHttpNetworkRequestPrivate *self,
    bool value) {
  self->pipeliningAllowed = value;
}

//  reads the data member bool QHttpNetworkRequestPrivate::http2Allowed
extern "C" Q_DECL_EXPORT
bool ritual_get_26QHttpNetworkRequestPrivate12http2Allowed(
    QHttpNetworkRequestPrivate *self) {
  return self->http2Allowed;
}

//  writes the data member bool QHttpNetworkRequestPrivate::http2Allowed
extern "C" Q_DECL_EXPORT
void ritual_set_26QHttpNetworkRequestPrivate12http2Allowed(
    QHttpNetworkRequestPrivate *self,
    bool value) {
  self->http2Allowed = value;
}

//  reads the data member bool QHttpNetworkRequestPrivate::http2Direct
extern "C" Q_DECL_EXPORT
bool ritual_get_26QHttpNetworkRequestPrivate11http2Direct(
    QHttpNetworkRequestPrivate *self) {
  return self->http2Direct;
}

//  writes the data member bool QHttpNetworkRequestPrivate::http2Direct
extern "C" Q_DECL_EXPORT
void ritual_set_26QHttpNetworkRequestPrivate11http2Direct(
    QHttpNetworkRequestPrivate *self,
    bool value) {
  self->http2Direct = value;
}

//  reads the data member bool QHttpNetworkRequestPrivate::h2cAllowed
extern "C" Q_DECL_EXPORT
bool ritual_get_26QHttpNetworkRequestPrivate10h2cAllowed(
    QHttpNetworkRequestPrivate *self) {
  return self->h2cAllowed;
}

//  writes the data member bool QHttpNetworkRequestPrivate::h2cAllowed
extern "C" Q_DECL_EXPORT
void ritual_set_26QHttpNetworkRequestPrivate10h2cAllowed(
    QHttpNetworkRequestPrivate *self,
    bool value) {
  self->h2cAllowed = value;
}

//  reads the data member bool QHttpNetworkRequestPrivate::withCredentials
extern "C" Q_DECL_EXPORT
bool ritual_get_26QHttpNetworkRequestPrivate15withCredentials(
    QHttpNetworkRequestPrivate *self) {
  return self->withCredentials;
}

//  writes the data member bool QHttpNetworkRequestPrivate::withCredentials
extern "C" Q_DECL_EXPORT
void ritual_set_26QHttpNetworkRequestPrivate15withCredentials(
    QHttpNetworkRequestPrivate *self,
    bool value) {
  self->withCredentials = value;
}

//  reads the data member bool QHttpNetworkRequestPrivate::ssl
extern "C" Q_DECL_EXPORT
bool ritual_get_26QHttpNetworkRequestPrivate3ssl(
    QHttpNetworkRequestPrivate *self) {
  return self->ssl;
}

//  writes the data member bool QHttpNetworkRequestPrivate::ssl
extern "C" Q_DECL_EXPORT
void ritual_set_26QHttpNetworkRequestPrivate3ssl(
    QHttpNetworkRequestPrivate *self,
    bool value) {
  self->ssl = value;
}

//  reads the data member bool QHttpNetworkRequestPrivate::preConnect
extern "C" Q_DECL_EXPORT
bool ritual_get_26QHttpNetworkRequestPrivate10preConnect(
    QHttpNetworkRequestPrivate *self) {
  return self->preConnect;
}

//  writes the data member bool QHttpNetworkRequestPrivate::preConnect
extern "C" Q_DECL_EXPORT
void ritual_set_26QHttpNetworkRequestPrivate10preConnect(
    QHttpNetworkRequestPrivate *self,
    bool value) {
  self->preConnect = value;
}

//  reads the data member bool
//      QHttpNetworkRequestPrivate::needResendWithCredentials
extern "C" Q_DECL_EXPORT
bool ritual_get_26QHttpNetworkRequestPrivate25needResendWithCredentials(
    QHttpNetworkRequestPrivate *self) {
  return self->needResendWithCredentials;
}

//  writes the data member bool
//      QHttpNetworkRequestPrivate::needResendWithCredentials
extern "C" Q_DECL_EXPORT
void ritual_set_26QHttpNetworkRequestPrivate25needResendWithCredentials(
    QHttpNetworkRequestPrivate *self,
    bool value) {
  self->needResendWithCredentials = value;
}

//  reads the data member int QHttpNetworkRequestPrivate::redirectCount
extern "C" Q_DECL_EXPORT
int ritual_get_26QHttpNetworkRequestPrivate13redirectCount(
    QHttpNetworkRequestPrivate *self) {
  return self->redirectCount;
}

//  writes the data member int QHttpNetworkRequestPrivate::redirectCount
extern "C" Q_DECL_EXPORT
void ritual_set_26QHttpNetworkRequestPrivate13redirectCount(
    QHttpNetworkRequestPrivate *self,
    int value) {
  self->redirectCount = value;
}

//  reads the data member QNetworkRequest::RedirectPolicy
//      QHttpNetworkRequestPrivate::redirectPolicy
extern "C" Q_DECL_EXPORT
QNetworkRequest::RedirectPolicy ritual_get_26QHttpNetworkRequestPrivate14redirectPolicy(
    QHttpNetworkRequestPrivate *self) {
  return self->redirectPolicy;
}

//  writes the data member QNetworkRequest::RedirectPolicy
//      QHttpNetworkRequestPrivate::redirectPolicy
extern "C" Q_DECL_EXPORT
void ritual_set_26QHttpNetworkRequestPrivate14redirectPolicy(
    QHttpNetworkRequestPrivate *self,
    QNetworkRequest::RedirectPolicy value) {
  self->redirectPolicy = value;
}

//  reads the data member QString QHttpNetworkRequestPrivate::peerVerifyName
extern "C" Q_DECL_EXPORT
QString *ritual_get_26QHttpNetworkRequestPrivate14peerVerifyName(
    QHttpNetworkRequestPrivate *self) {
  return new QString(self->peerVerifyName);
}

//  writes the data member QString QHttpNetworkRequestPrivate::peerVerifyName
extern "C" Q_DECL_EXPORT
void ritual_set_26QHttpNetworkRequestPrivate14peerVerifyName(
    QHttpNetworkRequestPrivate *self,
    const QString *value) {
  self->peerVerifyName = *value;
}

#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(http)
#if QT_CONFIG(http)

//  the QMetaType of QHttpNetworkRequestPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHttpNetworkRequestPrivate() {
  return new QMetaType(QMetaType::fromType<QHttpNetworkRequestPrivate>());
}

#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http)
