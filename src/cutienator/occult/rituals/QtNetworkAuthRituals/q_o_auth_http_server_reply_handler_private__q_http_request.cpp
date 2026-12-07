//  Written by dev_tooling.RitualGenerator from the records of QtNetworkAuth/
//  6.12.0/QtNetworkAuth/private/qoauthhttpserverreplyhandler_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtNetworkAuth/QtNetworkAuth>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetworkAuth/private/qoauthhttpserverreplyhandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qurl.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qloggingcategory.h>
#include <QtNetworkAuth/qabstractoauth.h>
#include <QtNetworkAuth/qoauthhttpserverreplyhandler.h>
#include <QtNetworkAuth/private/qabstractoauthreplyhandler_p.h>
#include <QtNetworkAuth/private/qoauthhttpserverreplyhandler_p.h>
#include <QtCore/qurl.h>
#include <QtCore/qurlquery.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qloggingcategory.h>
#include <QtCore/private/qlocale_p.h>
#ifndef QT_NO_SSL
#include <QtNetwork/qsslconfiguration.h>
#include <QtNetwork/qsslserver.h>
#include <QtNetwork/qsslsocket.h>
#endif
#include <QtNetwork/qtcpsocket.h>
#include <QtNetwork/qnetworkreply.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from ../qtnetworkauth/src/oauth/qabstractoauthreplyhandler.cpp, line 9, as _Z14lcReplyHandlerv
inline const QLoggingCategory &lcReplyHandler()
{
    static const QLoggingCategory category("qt.networkauth.replyhandler");
    return category;
}

//  from ../qtnetworkauth/src/oauth/qoauthhttpserverreplyhandler.cpp, line 293, as _ZN35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest10readMethodEP10QTcpSocket
inline bool QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::readMethod(QTcpSocket *socket)
{
    bool finished = false;
    while (socket->bytesAvailable() && !finished) {
        char c;
        socket->getChar(&c);
        if (std::isupper(c) && fragment.size() < 6)
            fragment += c;
        else
            finished = true;
    }
    if (finished) {
        if (fragment == "HEAD")
            method = Method::Head;
        else if (fragment == "GET")
            method = Method::Get;
        else if (fragment == "PUT")
            method = Method::Put;
        else if (fragment == "POST")
            method = Method::Post;
        else if (fragment == "DELETE")
            method = Method::Delete;
        else
            qCWarning(lcReplyHandler, "Invalid operation %s", fragment.data());

        state = State::ReadingUrl;
        fragment.clear();

        return method != Method::Unknown;
    }
    return true;
}

//  from ../qtnetworkauth/src/oauth/qoauthhttpserverreplyhandler.cpp, line 326, as _ZN35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest7readUrlEP10QTcpSocket
inline bool QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::readUrl(QTcpSocket *socket)
{
    bool finished = false;
    while (socket->bytesAvailable() && !finished) {
        char c;
        socket->getChar(&c);
        if (ascii_isspace(c))
            finished = true;
        else
            fragment += c;
    }
    if (finished) {
        url = QUrl::fromEncoded(fragment);
        state = State::ReadingStatus;

        if (!fragment.startsWith(u'/') || !url.isValid() || !url.scheme().isNull()
                || !url.host().isNull()) {
            qCWarning(lcReplyHandler, "Invalid request: invalid request-target");
            return false;
        }
        fragment.clear();
        return true;
    }
    return true;
}

//  from ../qtnetworkauth/src/oauth/qoauthhttpserverreplyhandler.cpp, line 352, as _ZN35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest10readStatusEP10QTcpSocket
inline bool QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::readStatus(QTcpSocket *socket)
{
    bool finished = false;
    while (socket->bytesAvailable() && !finished) {
        char c;
        socket->getChar(&c);
        fragment += c;
        if (fragment.endsWith("\r\n")) {
            finished = true;
            fragment.resize(fragment.size() - 2);
        }
    }
    if (finished) {
        if (!std::isdigit(fragment.at(fragment.size() - 3)) ||
                !std::isdigit(fragment.at(fragment.size() - 1))) {
            qCWarning(lcReplyHandler, "Invalid version");
            return false;
        }
        version = std::make_pair(fragment.at(fragment.size() - 3) - '0',
                            fragment.at(fragment.size() - 1) - '0');
        state = State::ReadingHeader;
        fragment.clear();
    }
    return true;
}

//  from ../qtnetworkauth/src/oauth/qoauthhttpserverreplyhandler.cpp, line 378, as _ZN35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest10readHeaderEP10QTcpSocket
inline bool QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::readHeader(QTcpSocket *socket)
{
    while (socket->bytesAvailable()) {
        char c;
        socket->getChar(&c);
        fragment += c;
        if (fragment.endsWith("\r\n")) {
            if (fragment == "\r\n") {
                state = State::ReadingBody;
                fragment.clear();
                return true;
            } else {
                fragment.chop(2);
                const int index = fragment.indexOf(':');
                if (index == -1)
                    return false;

                const QByteArray key = fragment.mid(0, index).trimmed();
                const QByteArray value = fragment.mid(index + 1).trimmed();
                headers.insert(key, value);
                fragment.clear();
            }
        }
    }
    return false;
}
//  -----------------------------------------------------------------------

//  bool
//      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::readMethod(QTcpSoc
//      ket *socket)
extern "C" Q_DECL_EXPORT
bool ritual_ZN35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest10readMethodEP10QTcpSocket(
    QOAuthHttpServerReplyHandlerPrivate::QHttpRequest *self,
    QTcpSocket *socket) {
  return self->readMethod(socket);
}

//  bool
//      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::readUrl(QTcpSocket
//      *socket)
extern "C" Q_DECL_EXPORT
bool ritual_ZN35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest7readUrlEP10QTcpSocket(
    QOAuthHttpServerReplyHandlerPrivate::QHttpRequest *self,
    QTcpSocket *socket) {
  return self->readUrl(socket);
}

//  bool
//      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::readStatus(QTcpSoc
//      ket *socket)
extern "C" Q_DECL_EXPORT
bool ritual_ZN35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest10readStatusEP10QTcpSocket(
    QOAuthHttpServerReplyHandlerPrivate::QHttpRequest *self,
    QTcpSocket *socket) {
  return self->readStatus(socket);
}

//  bool
//      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::readHeader(QTcpSoc
//      ket *socket)
extern "C" Q_DECL_EXPORT
bool ritual_ZN35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest10readHeaderEP10QTcpSocket(
    QOAuthHttpServerReplyHandlerPrivate::QHttpRequest *self,
    QTcpSocket *socket) {
  return self->readHeader(socket);
}

//  QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::QHttpRequest()
extern "C" Q_DECL_EXPORT
QOAuthHttpServerReplyHandlerPrivate::QHttpRequest *ritual_ZN35QOAuthHttpServerReplyHandlerPrivate12QHttpRequestC1Ev() {
  return new QOAuthHttpServerReplyHandlerPrivate::QHttpRequest();
}

//  reads the data member quint16
//      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::port
extern "C" Q_DECL_EXPORT
quint16 ritual_get_35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest4port(
    QOAuthHttpServerReplyHandlerPrivate::QHttpRequest *self) {
  return self->port;
}

//  writes the data member quint16
//      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::port
extern "C" Q_DECL_EXPORT
void ritual_set_35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest4port(
    QOAuthHttpServerReplyHandlerPrivate::QHttpRequest *self,
    quint16 value) {
  self->port = value;
}

//  reads the data member QByteArray
//      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::fragment
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest8fragment(
    QOAuthHttpServerReplyHandlerPrivate::QHttpRequest *self) {
  return &self->fragment;
}

//  writes the data member QByteArray
//      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::fragment
extern "C" Q_DECL_EXPORT
void ritual_set_35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest8fragment(
    QOAuthHttpServerReplyHandlerPrivate::QHttpRequest *self,
    const QByteArray *value) {
  self->fragment = *value;
}

//  reads the data member QUrl
//      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::url
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest3url(
    QOAuthHttpServerReplyHandlerPrivate::QHttpRequest *self) {
  return &self->url;
}

//  writes the data member QUrl
//      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::url
extern "C" Q_DECL_EXPORT
void ritual_set_35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest3url(
    QOAuthHttpServerReplyHandlerPrivate::QHttpRequest *self,
    const QUrl *value) {
  self->url = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::~QHttpRequest()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QOAuthHttpServerReplyHandlerPrivate12QHttpRequestD1Ev(
    QOAuthHttpServerReplyHandlerPrivate::QHttpRequest *self) {
  delete self;
}

//  reads the data member QMap<QByteArray, QByteArray>
//      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::headers
extern "C" Q_DECL_EXPORT
QMap<QByteArray, QByteArray> *ritual_get_35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest7headers(
    QOAuthHttpServerReplyHandlerPrivate::QHttpRequest *self) {
  return &self->headers;
}

//  writes the data member QMap<QByteArray, QByteArray>
//      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::headers
extern "C" Q_DECL_EXPORT
void ritual_set_35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest7headers(
    QOAuthHttpServerReplyHandlerPrivate::QHttpRequest *self,
    const QMap<QByteArray, QByteArray> *value) {
  self->headers = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOAuthHttpServerReplyHandlerPrivate::QHttpRequest, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOAuthHttpServerReplyHandlerPrivate_QHttpRequest() {
  return new QMetaType(QMetaType::fromType<QOAuthHttpServerReplyHandlerPrivate::QHttpRequest>());
}
