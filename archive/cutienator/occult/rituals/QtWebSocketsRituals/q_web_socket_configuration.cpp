//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebSockets/6.12.0/QtWebSockets/private/qwebsocket_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtWebSockets/QtWebSockets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebSockets/private/qwebsocket_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebSockets/qwebsocket.h>
#include <QtWebSockets/private/qwebsocket_p.h>
#include <QtWebSockets/private/qwebsocketprotocol_p.h>
#include <QtWebSockets/private/qwebsockethandshakerequest_p.h>
#include <QtWebSockets/private/qwebsockethandshakeresponse_p.h>
#include <QtWebSockets/private/qdefaultmaskgenerator_p.h>
#include <QtCore/QUrl>
#include <QtNetwork/QAuthenticator>
#include <QtNetwork/QTcpSocket>
#include <QtCore/QByteArray>
#include <QtCore/QtEndian>
#include <QtCore/QCryptographicHash>
#include <QtCore/QRegularExpression>
#include <QtCore/QStringList>
#include <QtNetwork/QHostAddress>
#include <QtCore/QStringBuilder>   //for more efficient string concatenation
#ifndef QT_NONETWORKPROXY
#include <QtNetwork/QNetworkProxy>
#endif
#ifndef QT_NO_SSL
#include <QtNetwork/QSslConfiguration>
#include <QtNetwork/QSslError>
#include <QtNetwork/QSslPreSharedKeyAuthenticator>
#endif
#include <QtNetwork/private/qhttpheaderparser_p.h>
#include <QtNetwork/private/qauthenticator_p.h>
#include <QtCore/QDebug>
#include <QtCore/QTimer>
#include <limits>
#include <memory>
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

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 85, as _ZN23QWebSocketConfigurationC1Ev
inline QWebSocketConfiguration::QWebSocketConfiguration() :
#ifndef QT_NO_SSL
    m_sslConfiguration(QSslConfiguration::defaultConfiguration()),
    m_ignoredSslErrors(),
    m_ignoreSslErrors(false),
#endif
#ifndef QT_NO_NETWORKPROXY
    m_proxy(QNetworkProxy::DefaultProxy),
#endif
    m_pSocket(nullptr)
{
}
//  -----------------------------------------------------------------------

//  QWebSocketConfiguration::QWebSocketConfiguration()
extern "C" Q_DECL_EXPORT
QWebSocketConfiguration *ritual_ZN23QWebSocketConfigurationC1Ev() {
  return new QWebSocketConfiguration();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtNetwork/qsslconfiguration.h>
#include <QtNetwork/qsslerror.h>
#include <QtNetwork/qnetworkproxy.h>
#include <QtCore/qlist.h>

#if !defined(QT_NO_SSL)
//  reads the data member QSslConfiguration
//      QWebSocketConfiguration::m_sslConfiguration
extern "C" Q_DECL_EXPORT
QSslConfiguration *ritual_get_23QWebSocketConfiguration18m_sslConfiguration(
    QWebSocketConfiguration *self) {
  return &self->m_sslConfiguration;
}
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
//  writes the data member QSslConfiguration
//      QWebSocketConfiguration::m_sslConfiguration
extern "C" Q_DECL_EXPORT
void ritual_set_23QWebSocketConfiguration18m_sslConfiguration(
    QWebSocketConfiguration *self,
    const QSslConfiguration *value) {
  self->m_sslConfiguration = *value;
}
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
//  reads the data member QList<QSslError>
//      QWebSocketConfiguration::m_ignoredSslErrors
extern "C" Q_DECL_EXPORT
QList<QSslError> *ritual_get_23QWebSocketConfiguration18m_ignoredSslErrors(
    QWebSocketConfiguration *self) {
  return &self->m_ignoredSslErrors;
}
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
//  writes the data member QList<QSslError>
//      QWebSocketConfiguration::m_ignoredSslErrors
extern "C" Q_DECL_EXPORT
void ritual_set_23QWebSocketConfiguration18m_ignoredSslErrors(
    QWebSocketConfiguration *self,
    const QList<QSslError> *value) {
  self->m_ignoredSslErrors = *value;
}
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
//  reads the data member bool QWebSocketConfiguration::m_ignoreSslErrors
extern "C" Q_DECL_EXPORT
bool ritual_get_23QWebSocketConfiguration17m_ignoreSslErrors(
    QWebSocketConfiguration *self) {
  return self->m_ignoreSslErrors;
}
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
//  writes the data member bool QWebSocketConfiguration::m_ignoreSslErrors
extern "C" Q_DECL_EXPORT
void ritual_set_23QWebSocketConfiguration17m_ignoreSslErrors(
    QWebSocketConfiguration *self,
    bool value) {
  self->m_ignoreSslErrors = value;
}
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_NETWORKPROXY)
//  reads the data member QNetworkProxy QWebSocketConfiguration::m_proxy
extern "C" Q_DECL_EXPORT
QNetworkProxy *ritual_get_23QWebSocketConfiguration7m_proxy(
    QWebSocketConfiguration *self) {
  return &self->m_proxy;
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  writes the data member QNetworkProxy QWebSocketConfiguration::m_proxy
extern "C" Q_DECL_EXPORT
void ritual_set_23QWebSocketConfiguration7m_proxy(
    QWebSocketConfiguration *self,
    const QNetworkProxy *value) {
  self->m_proxy = *value;
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  reads the data member QTcpSocket * QWebSocketConfiguration::m_pSocket
extern "C" Q_DECL_EXPORT
QTcpSocket *ritual_get_23QWebSocketConfiguration9m_pSocket(
    QWebSocketConfiguration *self) {
  return self->m_pSocket;
}

//  writes the data member QTcpSocket * QWebSocketConfiguration::m_pSocket
extern "C" Q_DECL_EXPORT
void ritual_set_23QWebSocketConfiguration9m_pSocket(
    QWebSocketConfiguration *self,
    QTcpSocket *value) {
  self->m_pSocket = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWebSocketConfiguration, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWebSocketConfiguration() {
  return new QMetaType(QMetaType::fromType<QWebSocketConfiguration>());
}
