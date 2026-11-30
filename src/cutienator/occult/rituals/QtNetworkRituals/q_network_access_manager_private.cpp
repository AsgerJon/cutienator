//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qnetworkaccessmanager_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the include of
//  'qnetworkaccessdebugpipebackend_p.h' is taken out. Qt installs that
//  header only when it is built with its feature 'private_tests', and
//  nothing in this file uses what it declares. Kept as it is when the
//  generator runs again.
#include <QtNetwork/6.12.0/QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/qnetworkaccessmanager.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/6.12.0/QtNetwork/private/qnetworkaccessmanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/qsslerror.h>
#include <QtNetwork/qnetworkproxy.h>
#include <QtCore/qlist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qhstsstore_p.h>
#include <QtNetwork/qhstspolicy.h>
#include <QtCore/qstandardpaths.h>
#include <QtCore/qdatastream.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qvariant.h>
#include <QtCore/qstring.h>
#include <QtCore/qdir.h>
#include <utility>
#include <QtNetwork/private/qnetworkaccesscache_p.h>
#include "QtCore/qpointer.h"
#include "QtCore/qdeadlinetimer.h"
#include <QtNetwork/private/qnetworkaccessauthenticationmanager_p.h>
#include <QtNetwork/qnetworkaccessmanager.h>
#include <QtNetwork/private/qnetworkaccessmanager_p.h>
#include "QtCore/qbuffer.h"
#include "QtCore/qlist.h"
#include "QtCore/qurl.h"
#include "QtCore/QMutexLocker"
#include "QtNetwork/qauthenticator.h"
#include <algorithm>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/qnetworkaccessmanager.h>
#include <QtNetwork/private/qnetworkaccessmanager_p.h>
#include <QtNetwork/qnetworkrequest.h>
#include <QtNetwork/qnetworkreply.h>
#include <QtNetwork/private/qnetworkreply_p.h>
#include <QtNetwork/qnetworkcookie.h>
#include <QtNetwork/qnetworkcookiejar.h>
#include <QtNetwork/qabstractnetworkcache.h>
#include <QtNetwork/qhstspolicy.h>
#include <QtNetwork/private/qhsts_p.h>
#if QT_CONFIG(settings)
#include <QtNetwork/private/qhstsstore_p.h>
#endif
#include <QtNetwork/private/qnetworkaccessfilebackend_p.h>
#include <QtNetwork/private/qnetworkaccesscachebackend_p.h>
#include <QtNetwork/private/qnetworkreplydataimpl_p.h>
#include <QtNetwork/private/qnetworkreplyfileimpl_p.h>
#include <QtNetwork/private/qnetworkaccessbackend_p.h>
#include <QtNetwork/private/qnetworkreplyimpl_p.h>
#include "QtCore/qbuffer.h"
#include "QtCore/qlist.h"
#include "QtCore/qurl.h"
#include "QtNetwork/private/qauthenticator_p.h"
#include "QtNetwork/qsslconfiguration.h"
#if QT_CONFIG(http)
#include "QtNetwork/private/http2protocol_p.h"
#include <QtNetwork/qhttpmultipart.h>
#include <QtNetwork/private/qhttpmultipart_p.h>
#include <QtNetwork/private/qnetworkreplyhttpimpl_p.h>
#endif
#include <QtCore/qthread.h>
#include <QtNetwork/QHostInfo>
#include "QtCore/qapplicationstatic.h"
#include "QtCore/qloggingcategory.h"
#include <QtCore/private/qfactoryloader_p.h>
#if defined(Q_OS_MACOS)
#include <QtCore/private/qcore_mac_p.h>
#include <CoreServices/CoreServices.h>
#include <SystemConfiguration/SystemConfiguration.h>
#include <Security/Security.h>
#endif
#ifdef Q_OS_WASM
#include <QtNetwork/private/qnetworkreplywasmimpl_p.h>
#include <QtNetwork/qhttpmultipart.h>
#include <QtNetwork/private/qhttpmultipart_p.h>
#endif
#include <mutex>
#include <utility>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/network/access/qhstsstore.cpp, line 41, as _ZN10QHstsStoreD1Ev
inline QHstsStore::~QHstsStore()
{
    synchronize();
}

//  from src/network/access/qnetworkaccesscache.cpp, line 46, as _ZN19QNetworkAccessCacheD1Ev
inline QNetworkAccessCache::~QNetworkAccessCache()
{
    clear();
}

//  from src/network/access/qnetworkaccessauthenticationmanager.cpp, line 272, as _ZN35QNetworkAccessAuthenticationManager10clearCacheEv
inline void QNetworkAccessAuthenticationManager::clearCache()
{
    authenticationCache.clear();
}

//  from src/network/access/qnetworkaccessmanager.cpp, line 1748, as _ZN28QNetworkAccessManagerPrivateD1Ev
inline QNetworkAccessManagerPrivate::~QNetworkAccessManagerPrivate()
{
    destroyThread();
}

//  from src/network/access/qnetworkaccessmanager.cpp, line 1753, as _ZN28QNetworkAccessManagerPrivate12createThreadEv
inline QThread * QNetworkAccessManagerPrivate::createThread()
{
    if (!thread) {
        thread = new QThread;
        thread->setObjectName(QStringLiteral("QNetworkAccessManager thread"));
        thread->start();
    }
    Q_ASSERT(thread);
    return thread;
}

//  from src/network/access/qnetworkaccessmanager.cpp, line 1764, as _ZN28QNetworkAccessManagerPrivate13destroyThreadEv
inline void QNetworkAccessManagerPrivate::destroyThread()
{
    if (thread) {
        thread->quit();
        thread->wait(QDeadlineTimer(5000));
        if (thread->isFinished())
            delete thread;
        else
            QObject::connect(thread, SIGNAL(finished()), thread, SLOT(deleteLater()));
        thread = nullptr;
    }
}

//  from src/network/access/qnetworkaccessmanager.cpp, line 1554, as _ZN28QNetworkAccessManagerPrivate16_q_replyFinishedEP13QNetworkReply
inline void QNetworkAccessManagerPrivate::_q_replyFinished(QNetworkReply *reply)
{
    Q_Q(QNetworkAccessManager);

    emit q->finished(reply);
    if (reply->request().attribute(QNetworkRequest::AutoDeleteReplyOnFinishAttribute, false).toBool())
        QMetaObject::invokeMethod(reply, [reply] { reply->deleteLater(); }, Qt::QueuedConnection);
}

//  from src/network/access/qnetworkaccessmanager.cpp, line 1563, as _ZN28QNetworkAccessManagerPrivate17_q_replyEncryptedEP13QNetworkReply
inline void QNetworkAccessManagerPrivate::_q_replyEncrypted(QNetworkReply *reply)
{
#ifndef QT_NO_SSL
    Q_Q(QNetworkAccessManager);
    emit q->encrypted(reply);
#else
    Q_UNUSED(reply);
#endif
}

//  from src/network/access/qnetworkaccessmanager.cpp, line 1573, as _ZN28QNetworkAccessManagerPrivate17_q_replySslErrorsERK5QListI9QSslErrorE
inline void QNetworkAccessManagerPrivate::_q_replySslErrors(const QList<QSslError> &errors)
{
#ifndef QT_NO_SSL
    Q_Q(QNetworkAccessManager);
    QNetworkReply *reply = qobject_cast<QNetworkReply *>(q->sender());
    if (reply)
        emit q->sslErrors(reply, errors);
#else
    Q_UNUSED(errors);
#endif
}

//  from src/network/access/qnetworkaccessmanager.cpp, line 1586, as _ZN28QNetworkAccessManagerPrivate42_q_replyPreSharedKeyAuthenticationRequiredEP29QSslPreSharedKeyAuthenticator
#if !defined(QT_NO_SSL)
inline void QNetworkAccessManagerPrivate::_q_replyPreSharedKeyAuthenticationRequired(QSslPreSharedKeyAuthenticator *authenticator)
{
    Q_Q(QNetworkAccessManager);
    QNetworkReply *reply = qobject_cast<QNetworkReply *>(q->sender());
    if (reply)
    emit q->preSharedKeyAuthenticationRequired(reply, authenticator);
}
#endif  // !defined(QT_NO_SSL)

//  from src/network/access/qnetworkaccessmanager.cpp, line 1595, as _ZN28QNetworkAccessManagerPrivate11postProcessEP13QNetworkReply
inline QNetworkReply *QNetworkAccessManagerPrivate::postProcess(QNetworkReply *reply)
{
    Q_Q(QNetworkAccessManager);
    QNetworkReplyPrivate::setManager(reply, q);
    q->connect(reply, &QNetworkReply::finished, reply,
               [this, reply]() { _q_replyFinished(reply); });
#ifndef QT_NO_SSL
    /* In case we're compiled without SSL support, we don't have this signal and we need to
     * avoid getting a connection error. */
    q->connect(reply, &QNetworkReply::encrypted, reply,
               [this, reply]() { _q_replyEncrypted(reply); });
    q->connect(reply, SIGNAL(sslErrors(QList<QSslError>)), SLOT(_q_replySslErrors(QList<QSslError>)));
    q->connect(reply, SIGNAL(preSharedKeyAuthenticationRequired(QSslPreSharedKeyAuthenticator*)), SLOT(_q_replyPreSharedKeyAuthenticationRequired(QSslPreSharedKeyAuthenticator*)));
#endif

    return reply;
}

//  from src/network/access/qnetworkaccessmanager.cpp, line 1613, as _ZNK28QNetworkAccessManagerPrivate15createCookieJarEv
inline void QNetworkAccessManagerPrivate::createCookieJar() const
{
    if (!cookieJarCreated) {
        // keep the ugly hack in here
        QNetworkAccessManagerPrivate *that = const_cast<QNetworkAccessManagerPrivate *>(this);
        that->cookieJar = new QNetworkCookieJar(that->q_func());
        that->cookieJarCreated = true;
    }
}

//  from src/network/access/qnetworkaccessmanager.cpp, line 1717, as _ZN28QNetworkAccessManagerPrivate10queryProxyERK18QNetworkProxyQuery
#if !defined(QT_NO_NETWORKPROXY)
inline QList<QNetworkProxy> QNetworkAccessManagerPrivate::queryProxy(const QNetworkProxyQuery &query)
{
    QList<QNetworkProxy> proxies;
    if (proxyFactory) {
        proxies = proxyFactory->queryProxy(query);
        if (proxies.isEmpty()) {
            qWarning("QNetworkAccessManager: factory %p has returned an empty result set",
                     proxyFactory);
            proxies << QNetworkProxy::NoProxy;
        }
    } else if (proxy.type() == QNetworkProxy::DefaultProxy) {
        // no proxy set, query the application
        return QNetworkProxyFactory::proxyForQuery(query);
    } else {
        proxies << proxy;
    }

    return proxies;
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/access/qnetworkaccessmanager.cpp, line 1743, as _ZN28QNetworkAccessManagerPrivate20clearConnectionCacheEP21QNetworkAccessManager
inline void QNetworkAccessManagerPrivate::clearConnectionCache(QNetworkAccessManager *manager)
{
    manager->d_func()->destroyThread();
}
//  -----------------------------------------------------------------------

//  QNetworkAccessManagerPrivate::~QNetworkAccessManagerPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QNetworkAccessManagerPrivateD1Ev(
    QNetworkAccessManagerPrivate *self) {
  delete self;
}

//  QThread *QNetworkAccessManagerPrivate::createThread()
extern "C" Q_DECL_EXPORT
QThread *ritual_ZN28QNetworkAccessManagerPrivate12createThreadEv(
    QNetworkAccessManagerPrivate *self) {
  return self->createThread();
}

//  void QNetworkAccessManagerPrivate::destroyThread()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QNetworkAccessManagerPrivate13destroyThreadEv(
    QNetworkAccessManagerPrivate *self) {
  self->destroyThread();
}

//  void QNetworkAccessManagerPrivate::_q_replyFinished(QNetworkReply *reply)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QNetworkAccessManagerPrivate16_q_replyFinishedEP13QNetworkReply(
    QNetworkAccessManagerPrivate *self,
    QNetworkReply *reply) {
  self->_q_replyFinished(reply);
}

//  void QNetworkAccessManagerPrivate::_q_replyEncrypted(QNetworkReply
//      *reply)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QNetworkAccessManagerPrivate17_q_replyEncryptedEP13QNetworkReply(
    QNetworkAccessManagerPrivate *self,
    QNetworkReply *reply) {
  self->_q_replyEncrypted(reply);
}

//  void QNetworkAccessManagerPrivate::_q_replySslErrors(const
//      QList<QSslError> &errors)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QNetworkAccessManagerPrivate17_q_replySslErrorsERK5QListI9QSslErrorE(
    QNetworkAccessManagerPrivate *self,
    const QList<QSslError> *errors) {
  self->_q_replySslErrors(*errors);
}

#if !defined(QT_NO_SSL)
//  void QNetworkAccessManagerPrivate::_q_replyPreSharedKeyAuthenticationRequ
//      ired(QSslPreSharedKeyAuthenticator *authenticator)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QNetworkAccessManagerPrivate42_q_replyPreSharedKeyAuthenticationRequiredEP29QSslPreSharedKeyAuthenticator(
    QNetworkAccessManagerPrivate *self,
    QSslPreSharedKeyAuthenticator *authenticator) {
  self->_q_replyPreSharedKeyAuthenticationRequired(authenticator);
}
#endif  // !defined(QT_NO_SSL)

//  QNetworkReply *QNetworkAccessManagerPrivate::postProcess(QNetworkReply
//      *reply)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN28QNetworkAccessManagerPrivate11postProcessEP13QNetworkReply(
    QNetworkAccessManagerPrivate *self,
    QNetworkReply *reply) {
  return self->postProcess(reply);
}

//  void QNetworkAccessManagerPrivate::createCookieJar() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK28QNetworkAccessManagerPrivate15createCookieJarEv(
    const QNetworkAccessManagerPrivate *self) {
  self->createCookieJar();
}

#if !defined(QT_NO_NETWORKPROXY)
//  QList<QNetworkProxy> QNetworkAccessManagerPrivate::queryProxy(const
//      QNetworkProxyQuery &query)
extern "C" Q_DECL_EXPORT
QList<QNetworkProxy> *ritual_ZN28QNetworkAccessManagerPrivate10queryProxyERK18QNetworkProxyQuery(
    QNetworkAccessManagerPrivate *self,
    const QNetworkProxyQuery *query) {
  return new QList<QNetworkProxy>(self->queryProxy(*query));
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  void
//      QNetworkAccessManagerPrivate::clearConnectionCache(QNetworkAccessMana
//      ger *manager)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QNetworkAccessManagerPrivate20clearConnectionCacheEP21QNetworkAccessManager(
    QNetworkAccessManager *manager) {
  QNetworkAccessManagerPrivate::clearConnectionCache(manager);
}

//  QNetworkAccessManager *QNetworkAccessManagerPrivate::q_func()
extern "C" Q_DECL_EXPORT
QNetworkAccessManager *ritual_ZN28QNetworkAccessManagerPrivate6q_funcEv(
    QNetworkAccessManagerPrivate *self) {
  return self->q_func();
}

//  const QNetworkAccessManager *QNetworkAccessManagerPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QNetworkAccessManager *ritual_ZNK28QNetworkAccessManagerPrivate6q_funcEv(
    const QNetworkAccessManagerPrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtNetwork/6.12.0/QtNetwork/private/qhsts_p.h>

//  reads the data member QAbstractNetworkCache *
//      QNetworkAccessManagerPrivate::networkCache
extern "C" Q_DECL_EXPORT
QAbstractNetworkCache *ritual_get_28QNetworkAccessManagerPrivate12networkCache(
    QNetworkAccessManagerPrivate *self) {
  return self->networkCache;
}

//  writes the data member QAbstractNetworkCache *
//      QNetworkAccessManagerPrivate::networkCache
extern "C" Q_DECL_EXPORT
void ritual_set_28QNetworkAccessManagerPrivate12networkCache(
    QNetworkAccessManagerPrivate *self,
    QAbstractNetworkCache *value) {
  self->networkCache = value;
}

//  reads the data member QNetworkCookieJar *
//      QNetworkAccessManagerPrivate::cookieJar
extern "C" Q_DECL_EXPORT
QNetworkCookieJar *ritual_get_28QNetworkAccessManagerPrivate9cookieJar(
    QNetworkAccessManagerPrivate *self) {
  return self->cookieJar;
}

//  writes the data member QNetworkCookieJar *
//      QNetworkAccessManagerPrivate::cookieJar
extern "C" Q_DECL_EXPORT
void ritual_set_28QNetworkAccessManagerPrivate9cookieJar(
    QNetworkAccessManagerPrivate *self,
    QNetworkCookieJar *value) {
  self->cookieJar = value;
}

//  reads the data member QThread * QNetworkAccessManagerPrivate::thread
extern "C" Q_DECL_EXPORT
QThread *ritual_get_28QNetworkAccessManagerPrivate6thread(
    QNetworkAccessManagerPrivate *self) {
  return self->thread;
}

//  writes the data member QThread * QNetworkAccessManagerPrivate::thread
extern "C" Q_DECL_EXPORT
void ritual_set_28QNetworkAccessManagerPrivate6thread(
    QNetworkAccessManagerPrivate *self,
    QThread *value) {
  self->thread = value;
}

#if !defined(QT_NO_NETWORKPROXY)
//  reads the data member QNetworkProxy QNetworkAccessManagerPrivate::proxy
extern "C" Q_DECL_EXPORT
QNetworkProxy *ritual_get_28QNetworkAccessManagerPrivate5proxy(
    QNetworkAccessManagerPrivate *self) {
  return &self->proxy;
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  writes the data member QNetworkProxy QNetworkAccessManagerPrivate::proxy
extern "C" Q_DECL_EXPORT
void ritual_set_28QNetworkAccessManagerPrivate5proxy(
    QNetworkAccessManagerPrivate *self,
    const QNetworkProxy *value) {
  self->proxy = *value;
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  reads the data member QNetworkProxyFactory *
//      QNetworkAccessManagerPrivate::proxyFactory
extern "C" Q_DECL_EXPORT
QNetworkProxyFactory *ritual_get_28QNetworkAccessManagerPrivate12proxyFactory(
    QNetworkAccessManagerPrivate *self) {
  return self->proxyFactory;
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  writes the data member QNetworkProxyFactory *
//      QNetworkAccessManagerPrivate::proxyFactory
extern "C" Q_DECL_EXPORT
void ritual_set_28QNetworkAccessManagerPrivate12proxyFactory(
    QNetworkAccessManagerPrivate *self,
    QNetworkProxyFactory *value) {
  self->proxyFactory = value;
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  reads the data member bool QNetworkAccessManagerPrivate::cookieJarCreated
extern "C" Q_DECL_EXPORT
bool ritual_get_28QNetworkAccessManagerPrivate16cookieJarCreated(
    QNetworkAccessManagerPrivate *self) {
  return self->cookieJarCreated;
}

//  writes the data member bool
//      QNetworkAccessManagerPrivate::cookieJarCreated
extern "C" Q_DECL_EXPORT
void ritual_set_28QNetworkAccessManagerPrivate16cookieJarCreated(
    QNetworkAccessManagerPrivate *self,
    bool value) {
  self->cookieJarCreated = value;
}

//  reads the data member bool
//      QNetworkAccessManagerPrivate::defaultAccessControl
extern "C" Q_DECL_EXPORT
bool ritual_get_28QNetworkAccessManagerPrivate20defaultAccessControl(
    QNetworkAccessManagerPrivate *self) {
  return self->defaultAccessControl;
}

//  writes the data member bool
//      QNetworkAccessManagerPrivate::defaultAccessControl
extern "C" Q_DECL_EXPORT
void ritual_set_28QNetworkAccessManagerPrivate20defaultAccessControl(
    QNetworkAccessManagerPrivate *self,
    bool value) {
  self->defaultAccessControl = value;
}

//  reads the data member QNetworkRequest::RedirectPolicy
//      QNetworkAccessManagerPrivate::redirectPolicy
extern "C" Q_DECL_EXPORT
QNetworkRequest::RedirectPolicy ritual_get_28QNetworkAccessManagerPrivate14redirectPolicy(
    QNetworkAccessManagerPrivate *self) {
  return self->redirectPolicy;
}

//  writes the data member QNetworkRequest::RedirectPolicy
//      QNetworkAccessManagerPrivate::redirectPolicy
extern "C" Q_DECL_EXPORT
void ritual_set_28QNetworkAccessManagerPrivate14redirectPolicy(
    QNetworkAccessManagerPrivate *self,
    QNetworkRequest::RedirectPolicy value) {
  self->redirectPolicy = value;
}

//  reads the data member QHstsCache QNetworkAccessManagerPrivate::stsCache
extern "C" Q_DECL_EXPORT
QHstsCache *ritual_get_28QNetworkAccessManagerPrivate8stsCache(
    QNetworkAccessManagerPrivate *self) {
  return &self->stsCache;
}

//  writes the data member QHstsCache QNetworkAccessManagerPrivate::stsCache
extern "C" Q_DECL_EXPORT
void ritual_set_28QNetworkAccessManagerPrivate8stsCache(
    QNetworkAccessManagerPrivate *self,
    const QHstsCache *value) {
  self->stsCache = *value;
}

//  reads the data member bool QNetworkAccessManagerPrivate::stsEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_28QNetworkAccessManagerPrivate10stsEnabled(
    QNetworkAccessManagerPrivate *self) {
  return self->stsEnabled;
}

//  writes the data member bool QNetworkAccessManagerPrivate::stsEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_28QNetworkAccessManagerPrivate10stsEnabled(
    QNetworkAccessManagerPrivate *self,
    bool value) {
  self->stsEnabled = value;
}

//  reads the data member bool
//      QNetworkAccessManagerPrivate::autoDeleteReplies
extern "C" Q_DECL_EXPORT
bool ritual_get_28QNetworkAccessManagerPrivate17autoDeleteReplies(
    QNetworkAccessManagerPrivate *self) {
  return self->autoDeleteReplies;
}

//  writes the data member bool
//      QNetworkAccessManagerPrivate::autoDeleteReplies
extern "C" Q_DECL_EXPORT
void ritual_set_28QNetworkAccessManagerPrivate17autoDeleteReplies(
    QNetworkAccessManagerPrivate *self,
    bool value) {
  self->autoDeleteReplies = value;
}

//  reads the data member std::chrono::milliseconds
//      QNetworkAccessManagerPrivate::transferTimeout
extern "C" Q_DECL_EXPORT
long long ritual_get_28QNetworkAccessManagerPrivate15transferTimeout(
    QNetworkAccessManagerPrivate *self) {
  return static_cast<long long>(self->transferTimeout.count());
}

//  writes the data member std::chrono::milliseconds
//      QNetworkAccessManagerPrivate::transferTimeout
extern "C" Q_DECL_EXPORT
void ritual_set_28QNetworkAccessManagerPrivate15transferTimeout(
    QNetworkAccessManagerPrivate *self,
    long long value) {
  self->transferTimeout = std::chrono::milliseconds(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#if QT_CONFIG(settings)
#endif
#if QT_CONFIG(http)
#endif
#if defined(Q_OS_MACOS)
#endif
#ifdef Q_OS_WASM
#endif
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

//  from src/network/access/qnetworkaccessmanager.cpp, line 1780, as _ZN28QNetworkAccessManagerPrivate16prepareMultipartERK15QNetworkRequestP14QHttpMultiPart
#if QT_CONFIG(http) || defined(Q_OS_WASM)
inline QNetworkRequest QNetworkAccessManagerPrivate::prepareMultipart(const QNetworkRequest &request, QHttpMultiPart *multiPart)
{
    // copy the request, we probably need to add some headers
    QNetworkRequest newRequest(request);
    auto h = newRequest.headers();

    // add Content-Type header if not there already
    if (!h.contains(QHttpHeaders::WellKnownHeader::ContentType)) {
        QByteArray contentType;
        contentType.reserve(34 + multiPart->d_func()->boundary.size());
        contentType += "multipart/";
        switch (multiPart->d_func()->contentType) {
        case QHttpMultiPart::RelatedType:
            contentType += "related";
            break;
        case QHttpMultiPart::FormDataType:
            contentType += "form-data";
            break;
        case QHttpMultiPart::AlternativeType:
            contentType += "alternative";
            break;
        default:
            contentType += "mixed";
            break;
        }
        // putting the boundary into quotes, recommended in RFC 2046 section 5.1.1
        contentType += "; boundary=\"" + multiPart->d_func()->boundary + '"';
        h.append(QHttpHeaders::WellKnownHeader::ContentType, contentType);
    }

    // add MIME-Version header if not there already (we must include the header
    // if the message conforms to RFC 2045, see section 4 of that RFC)
    if (!h.contains(QHttpHeaders::WellKnownHeader::MIMEVersion))
        h.append(QHttpHeaders::WellKnownHeader::MIMEVersion, "1.0"_ba);

    newRequest.setHeaders(std::move(h));

    QIODevice *device = multiPart->d_func()->device;
    if (!device->isReadable()) {
        if (!device->isOpen()) {
            if (!device->open(QIODevice::ReadOnly))
                qWarning("could not open device for reading");
        } else {
            qWarning("device is not readable");
        }
    }

    return newRequest;
}
#endif  // QT_CONFIG(http) || defined(Q_OS_WASM)

//  -----------------------------------------------------------------------

#if QT_CONFIG(http) || defined(Q_OS_WASM)
//  QNetworkRequest QNetworkAccessManagerPrivate::prepareMultipart(const
//      QNetworkRequest &request, QHttpMultiPart *multiPart)
extern "C" Q_DECL_EXPORT
QNetworkRequest *ritual_ZN28QNetworkAccessManagerPrivate16prepareMultipartERK15QNetworkRequestP14QHttpMultiPart(
    QNetworkAccessManagerPrivate *self,
    const QNetworkRequest *request,
    QHttpMultiPart *multiPart) {
  return new QNetworkRequest(self->prepareMultipart(*request, multiPart));
}
#endif  // QT_CONFIG(http) || defined(Q_OS_WASM)
