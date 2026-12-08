//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebSockets/6.12.0/QtWebSockets/private/qwebsocket_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-26: added are 1 rituals that lean on what moc
//  writes for a class of the part Qt keeps to itself, whose ritual file
//  carries moc's output, drafted by a copy of the generator that lets those
//  names through. A copy of a meta-object is a second one: 'qobject_cast'
//  between it and Qt's own does not match. Edited by hand on 2026-11-27:
//  code taken from Qt's source no longer stands under defined(Q_OS_LINUX),
//  which Qt does not write there; its rituals no longer stand under
//  defined(Q_OS_LINUX), as the code taken from Qt they call no longer does.
//  Edited by hand on 2026-11-30: the copy of QWebSocketDataProcessor's
//  constructor taken from Qt is taken out: under Microsoft's ABI it had this
//  file write QWebSocketDataProcessor's whole table of virtual functions,
//  whose destructor the Windows linker then found in no library; the ritual
//  file of QWebSocketDataProcessor now carries the one definition of the
//  constructor and the destructor. Kept as it is when the generator runs
//  again.
#include <QtCore/private/qglobal_p.h>
#include <QtWebSockets/qwebsocket.h>
#include <QtWebSockets/QtWebSockets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebSockets/private/qwebsocket_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtNetwork/qnetworkrequest.h>
#include <QtWebSockets/qwebsockethandshakeoptions.h>
#include <QtNetwork/qsslerror.h>
#include <QtNetwork/qsslconfiguration.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebSockets/private/qdefaultmaskgenerator_p.h>
#include <QtCore/QRandomGenerator>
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
#include <QtWebSockets/private/qwebsocketdataprocessor_p.h>
#include <QtWebSockets/qwebsocketprotocol.h>
#include <QtWebSockets/private/qwebsocketprotocol_p.h>
#include <QtWebSockets/private/qwebsocketframe_p.h>
#include <QtCore/QtEndian>
#include <QtCore/QDebug>
#include <QtCore/QIODevice>
#include <QtCore/QStringDecoder>
#include <limits.h>
#include <QtWebSockets/private/qwebsockethandshakerequest_p.h>
#include <QtWebSockets/qwebsocketprotocol.h>
#include <QtWebSockets/private/qwebsocketprotocol_p.h>
#include <QtCore/QString>
#include <QtCore/QMap>
#include <QtCore/QTextStream>
#include <QtCore/QUrl>
#include <QtCore/QList>
#include <QtCore/QStringList>
#include <functional>   //for std::greater
#include <QtWebSockets/private/qwebsockethandshakeresponse_p.h>
#include <QtWebSockets/private/qwebsockethandshakerequest_p.h>
#include <QtWebSockets/qwebsocketprotocol.h>
#include <QtWebSockets/private/qwebsocketprotocol_p.h>
#include <QtCore/QString>
#include <QtCore/QTextStream>
#include <QtCore/QByteArray>
#include <QtCore/QStringList>
#include <QtCore/QDateTime>
#include <QtCore/QLocale>
#include <QtCore/QCryptographicHash>
#include <QtCore/QSet>
#include <QtCore/QList>
#include <QtCore/QStringBuilder>   //for more efficient string concatenation
#include <algorithm>
#include <functional>   //for std::greater
#include <iterator>
#include <QtWebSockets/private/qwebsocketframe_p.h>
#include <QtWebSockets/private/qwebsocketprotocol_p.h>
#include <QtCore/QtEndian>
#include <QtCore/QDebug>
#include <QtCore/QIODevice>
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

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 46, as local:qwebsocket_p.cpp:MAX_OUTGOING_FRAME_SIZE_IN_BYTES
namespace {
constexpr quint64 MAX_OUTGOING_FRAME_SIZE_IN_BYTES = std::numeric_limits<int>::max() - 1;
}  // namespace

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 47, as local:qwebsocket_p.cpp:DEFAULT_OUTGOING_FRAME_SIZE_IN_BYTES
namespace {
constexpr quint64 DEFAULT_OUTGOING_FRAME_SIZE_IN_BYTES = 512 * 512 * 2;
}  // namespace

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 57, as local:qwebsocket_p.cpp:isSeparator
namespace {
inline bool isSeparator(char c)
{
    // separators     = "(" | ")" | "<" | ">" | "@"
    //                      | "," | ";" | ":" | "\" | <">
    //                      | "/" | "[" | "]" | "?" | "="
    //                      | "{" | "}" | SP | HT
    static const char separators[] = "()<>@,;:\\\"/[]?={} \t";
    static const char *end = separators + sizeof separators - 1;
    return std::find(separators, end, c) != end;
}
}  // namespace

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 76, as local:qwebsocket_p.cpp:isValidSubProtocolName
namespace {
inline bool isValidSubProtocolName(const QString &protocol)
{
    return std::all_of(protocol.begin(), protocol.end(), [](const QChar &c) {
        return c.unicode() >= 0x21 && c.unicode() <= 0x7E && !isSeparator(c.toLatin1());
    });
}
}  // namespace

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 953, as local:qwebsocket_p.cpp:msgUnsupportedAuthenticateChallenges
static QString msgUnsupportedAuthenticateChallenges(qsizetype count)
{
    // Keep the error on a single line so it can easily be searched for:
    //: 'WWW-Authenticate' is the HTTP header.
    return count == 1
        ? QWebSocket::tr("QWebSocketPrivate::processHandshake: "
                         "Unsupported WWW-Authenticate challenge encountered.")
        : QWebSocket::tr("QWebSocketPrivate::processHandshake: "
                         "Unsupported WWW-Authenticate challenges encountered.");
}

//  from ../qtwebsockets/src/websockets/qdefaultmaskgenerator_p.cpp, line 35, as _ZN21QDefaultMaskGeneratorC1EP7QObject
inline QDefaultMaskGenerator::QDefaultMaskGenerator(QObject *parent) :
    QMaskGenerator(parent)
{
}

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

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 179, as _ZN17QWebSocketPrivateD1Ev
inline QWebSocketPrivate::~QWebSocketPrivate()
{
#ifdef Q_OS_WASM
    if (m_socketContext) {
        uint16_t m_readyState;
        emscripten_websocket_get_ready_state(m_socketContext, &m_readyState);
        if (m_readyState == 1 || m_readyState == 0) {
            emscripten_websocket_close(m_socketContext, 1000,"");
        }
        emscripten_websocket_delete(m_socketContext);
    }
#endif
}

//  from ../qtwebsockets/src/websockets/qwebsockethandshakerequest.cpp, line 159, as _ZNK26QWebSocketHandshakeRequest10requestUrlEv
inline QUrl QWebSocketHandshakeRequest::requestUrl() const
{
    return m_requestUrl;
}

//  from ../qtwebsockets/src/websockets/qwebsockethandshakerequest.cpp, line 135, as _ZNK26QWebSocketHandshakeRequest6originEv
inline QString QWebSocketHandshakeRequest::origin() const
{
    return m_origin;
}

//  from ../qtwebsockets/src/websockets/qwebsockethandshakerequest.cpp, line 87, as _ZNK26QWebSocketHandshakeRequest7headersEv
inline QHttpHeaders QWebSocketHandshakeRequest::headers() const
{
    return m_parser.headers();
}

//  from ../qtwebsockets/src/websockets/qwebsockethandshakerequest.cpp, line 143, as _ZNK26QWebSocketHandshakeRequest9protocolsEv
inline QList<QString> QWebSocketHandshakeRequest::protocols() const
{
    return m_protocols;
}

//  from ../qtwebsockets/src/websockets/qwebsockethandshakeresponse.cpp, line 236, as _ZNK27QWebSocketHandshakeResponse15acceptedVersionEv
inline QWebSocketProtocol::Version QWebSocketHandshakeResponse::acceptedVersion() const
{
    return m_acceptedVersion;
}

//  from ../qtwebsockets/src/websockets/qwebsockethandshakeresponse.cpp, line 78, as _ZNK27QWebSocketHandshakeResponse16acceptedProtocolEv
inline QString QWebSocketHandshakeResponse::acceptedProtocol() const
{
    return m_acceptedProtocol;
}

//  from ../qtwebsockets/src/websockets/qwebsockethandshakeresponse.cpp, line 260, as _ZNK27QWebSocketHandshakeResponse17acceptedExtensionEv
inline QString QWebSocketHandshakeResponse::acceptedExtension() const
{
    return m_acceptedExtension;
}

//  from ../qtwebsockets/src/websockets/qdefaultmaskgenerator_p.cpp, line 45, as _ZN21QDefaultMaskGeneratorD1Ev
inline QDefaultMaskGenerator::~QDefaultMaskGenerator()
{
}

//  from ../qtwebsockets/src/websockets/qwebsocketdataprocessor.cpp, line 231, as _ZN23QWebSocketDataProcessor5clearEv
inline void QWebSocketDataProcessor::clear()
{
    m_processingState = PS_READ_HEADER;
    m_isFinalFrame = false;
    m_isFragmented = false;
    m_opCode = QWebSocketProtocol::OpCodeClose;
    m_hasMask = false;
    m_mask = 0;
    m_binaryMessage.clear();
    m_textMessage.clear();
    m_payloadLength = 0;
    m_decoder.resetState();
    m_hasFailed = false;
    frame.clear();
}

//  from ../qtwebsockets/src/websockets/qwebsocketdataprocessor.cpp, line 337, as _ZN23QWebSocketDataProcessor7timeoutEv
inline void QWebSocketDataProcessor::timeout()
{
    reportError(QWebSocketProtocol::CloseCodeGoingAway,
                tr("Timeout when reading data from socket."));
}

//  from ../qtwebsockets/src/websockets/qdefaultmaskgenerator_p.cpp, line 52, as _ZN21QDefaultMaskGenerator4seedEv
inline bool QDefaultMaskGenerator::seed() noexcept
{
    return true;
}

//  from ../qtwebsockets/src/websockets/qdefaultmaskgenerator_p.cpp, line 62, as _ZN21QDefaultMaskGenerator8nextMaskEv
inline quint32 QDefaultMaskGenerator::nextMask() noexcept
{
    quint32 value = QRandomGenerator::global()->generate();
    while (Q_UNLIKELY(value == 0)) {
        // a mask of zero has a special meaning
        value = QRandomGenerator::global()->generate();
    }
    return value;
}

//  from ../qtwebsockets/src/websockets/qwebsocketframe.cpp, line 140, as _ZN15QWebSocketFrame5clearEv
inline void QWebSocketFrame::clear()
{
    m_closeCode = QWebSocketProtocol::CloseCodeNormal;
    m_closeReason.clear();
    m_isFinalFrame = true;
    m_mask = 0;
    m_rsv1 = false;
    m_rsv2 = false;
    m_rsv3 = false;
    m_opCode = QWebSocketProtocol::OpCodeReservedC;
    m_length = 0;
    m_payload.clear();
    m_isValid = false;
    m_processingState = PS_READ_HEADER;
}

//  from ../qtwebsockets/src/websockets/qwebsocketdataprocessor.cpp, line 253, as _ZN23QWebSocketDataProcessor11reportErrorEN18QWebSocketProtocol9CloseCodeERK7QString
inline void QWebSocketDataProcessor::reportError(QWebSocketProtocol::CloseCode code,
                                          const QString &description)
{
    clear();
    m_hasFailed = true;
    Q_EMIT errorEncountered(code, description);
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 101, as _ZN17QWebSocketPrivateC1ERK7QStringN18QWebSocketProtocol7VersionE
inline QWebSocketPrivate::QWebSocketPrivate(const QString &origin, QWebSocketProtocol::Version version) :
    QObjectPrivate(),
    m_pSocket(nullptr),
    m_errorString(),
    m_version(version),
    m_resourceName(),
    m_request(),
    m_origin(origin),
    m_protocol(),
    m_extension(),
    m_socketState(QAbstractSocket::UnconnectedState),
    m_pauseMode(QAbstractSocket::PauseNever),
    m_readBufferSize(0),
    m_key(),
    m_mustMask(true),
    m_isClosingHandshakeSent(false),
    m_isClosingHandshakeReceived(false),
    m_closeCode(QWebSocketProtocol::CloseCodeNormal),
    m_closeReason(),
    m_pingTimer(),
    m_configuration(),
    m_pMaskGenerator(&m_defaultMaskGenerator),
    m_defaultMaskGenerator(),
    m_outgoingFrameSize(DEFAULT_OUTGOING_FRAME_SIZE_IN_BYTES)
{
    m_pingTimer.start();
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 208, as _ZN17QWebSocketPrivate5abortEv
inline void QWebSocketPrivate::abort()
{
    if (m_pSocket)
        m_pSocket->abort();
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 217, as _ZNK17QWebSocketPrivate5errorEv
inline QAbstractSocket::SocketError QWebSocketPrivate::error() const
{
    QAbstractSocket::SocketError err = QAbstractSocket::UnknownSocketError;
    if (Q_LIKELY(m_pSocket))
        err = m_pSocket->error();
    return err;
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 228, as _ZNK17QWebSocketPrivate11errorStringEv
inline QString QWebSocketPrivate::errorString() const
{
    QString errMsg;
    if (!m_errorString.isEmpty())
        errMsg = m_errorString;
    else if (m_pSocket)
        errMsg = m_pSocket->errorString();
    return errMsg;
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 241, as _ZN17QWebSocketPrivate5flushEv
inline bool QWebSocketPrivate::flush()
{
    bool result = true;
    if (Q_LIKELY(m_pSocket))
        result = m_pSocket->flush();
    return result;
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 710, as _ZNK17QWebSocketPrivate7versionEv
inline QWebSocketProtocol::Version QWebSocketPrivate::version() const
{
    return m_version;
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 718, as _ZNK17QWebSocketPrivate12resourceNameEv
inline QString QWebSocketPrivate::resourceName() const
{
    return m_resourceName;
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 726, as _ZNK17QWebSocketPrivate7requestEv
inline QNetworkRequest QWebSocketPrivate::request() const
{
    return m_request;
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 734, as _ZNK17QWebSocketPrivate6originEv
inline QString QWebSocketPrivate::origin() const
{
    return m_origin;
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 742, as _ZNK17QWebSocketPrivate16handshakeOptionsEv
inline QWebSocketHandshakeOptions QWebSocketPrivate::handshakeOptions() const
{
    return m_options;
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 750, as _ZNK17QWebSocketPrivate8protocolEv
inline QString QWebSocketPrivate::protocol() const
{
    return m_protocol;
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 758, as _ZNK17QWebSocketPrivate9extensionEv
inline QString QWebSocketPrivate::extension() const
{
    return m_extension;
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 766, as _ZNK17QWebSocketPrivate9closeCodeEv
inline QWebSocketProtocol::CloseCode QWebSocketPrivate::closeCode() const
{
    return m_closeCode;
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 774, as _ZNK17QWebSocketPrivate11closeReasonEv
inline QString QWebSocketPrivate::closeReason() const
{
    return m_closeReason;
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 289, as _ZN17QWebSocketPrivate15ignoreSslErrorsERK5QListI9QSslErrorE
#if !defined(QT_NO_SSL)
inline void QWebSocketPrivate::ignoreSslErrors(const QList<QSslError> &errors)
{
    m_configuration.m_ignoredSslErrors = errors;
    if (Q_LIKELY(m_pSocket)) {
        QSslSocket *pSslSocket = qobject_cast<QSslSocket *>(m_pSocket);
        if (Q_LIKELY(pSslSocket))
            pSslSocket->ignoreSslErrors(errors);
    }
}
#endif  // !defined(QT_NO_SSL)

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 302, as _ZN17QWebSocketPrivate15ignoreSslErrorsEv
#if !defined(QT_NO_SSL)
inline void QWebSocketPrivate::ignoreSslErrors()
{
    m_configuration.m_ignoreSslErrors = true;
    if (Q_LIKELY(m_pSocket)) {
        QSslSocket *pSslSocket = qobject_cast<QSslSocket *>(m_pSocket);
        if (Q_LIKELY(pSslSocket))
            pSslSocket->ignoreSslErrors();
    }
}
#endif  // !defined(QT_NO_SSL)

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 315, as _ZN17QWebSocketPrivate28continueInterruptedHandshakeEv
#if !defined(QT_NO_SSL)
inline void QWebSocketPrivate::continueInterruptedHandshake()
{
    if (Q_LIKELY(m_pSocket)) {
        QSslSocket *pSslSocket = qobject_cast<QSslSocket *>(m_pSocket);
        if (Q_LIKELY(pSslSocket))
            pSslSocket->continueInterruptedHandshake();
    }
}
#endif  // !defined(QT_NO_SSL)

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 273, as _ZN17QWebSocketPrivate19setSslConfigurationERK17QSslConfiguration
#if !defined(QT_NO_SSL)
inline void QWebSocketPrivate::setSslConfiguration(const QSslConfiguration &sslConfiguration)
{
    m_configuration.m_sslConfiguration = sslConfiguration;
}
#endif  // !defined(QT_NO_SSL)

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 281, as _ZNK17QWebSocketPrivate16sslConfigurationEv
#if !defined(QT_NO_SSL)
inline QSslConfiguration QWebSocketPrivate::sslConfiguration() const
{
    return m_configuration.m_sslConfiguration;
}
#endif  // !defined(QT_NO_SSL)

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 327, as _ZN17QWebSocketPrivate25_q_updateSslConfigurationEv
#if !defined(QT_NO_SSL)
inline void QWebSocketPrivate::_q_updateSslConfiguration()
{
    if (QSslSocket *sslSock = qobject_cast<QSslSocket *>(m_pSocket))
        m_configuration.m_sslConfiguration = sslSock->sslConfiguration();
}
#endif  // !defined(QT_NO_SSL)

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 545, as _ZN17QWebSocketPrivate10setVersionEN18QWebSocketProtocol7VersionE
inline void QWebSocketPrivate::setVersion(QWebSocketProtocol::Version version)
{
    if (m_version != version)
        m_version = version;
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 555, as _ZN17QWebSocketPrivate15setResourceNameERK7QString
inline void QWebSocketPrivate::setResourceName(const QString &resourceName)
{
    if (m_resourceName != resourceName)
        m_resourceName = resourceName;
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 564, as _ZN17QWebSocketPrivate10setRequestERK15QNetworkRequestRK26QWebSocketHandshakeOptions
inline void QWebSocketPrivate::setRequest(const QNetworkRequest &request,
                                   const QWebSocketHandshakeOptions &options)
{
    if (m_request != request)
        m_request = request;
    if (m_options != options)
        m_options = options;
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 576, as _ZN17QWebSocketPrivate9setOriginERK7QString
inline void QWebSocketPrivate::setOrigin(const QString &origin)
{
    if (m_origin != origin)
        m_origin = origin;
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 585, as _ZN17QWebSocketPrivate11setProtocolERK7QString
inline void QWebSocketPrivate::setProtocol(const QString &protocol)
{
    if (m_protocol != protocol)
        m_protocol = protocol;
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 594, as _ZN17QWebSocketPrivate12setExtensionERK7QString
inline void QWebSocketPrivate::setExtension(const QString &extension)
{
    if (m_extension != extension)
        m_extension = extension;
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 603, as _ZN17QWebSocketPrivate13enableMaskingEb
inline void QWebSocketPrivate::enableMasking(bool enable)
{
    if (m_mustMask != enable)
        m_mustMask = enable;
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 335, as _ZNK17QWebSocketPrivate21requestedSubProtocolsEv
inline QStringList QWebSocketPrivate::requestedSubProtocols() const
{
    auto subprotocolsRequestedInRawHeader = [this]() {
        QStringList protocols;
        QByteArrayView rawProtocols = m_request.headers().value("Sec-WebSocket-Protocol");
        QLatin1StringView rawProtocolsView(rawProtocols);
        const QStringList &optionsProtocols = m_options.subprotocols();
        for (auto &&entry : rawProtocolsView.tokenize(u',', Qt::SkipEmptyParts)) {
            if (QLatin1StringView trimmed = entry.trimmed(); !trimmed.isEmpty()) {
                if (!optionsProtocols.contains(trimmed))
                    protocols << trimmed;
            }
        }
        return protocols;
    };
    return m_options.subprotocols() + subprotocolsRequestedInRawHeader();
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 921, as _ZNK17QWebSocketPrivate18calculateAcceptKeyERK10QByteArray
inline QString QWebSocketPrivate::calculateAcceptKey(const QByteArray &key) const
{
    const QByteArray tmpKey = key + QByteArrayLiteral("258EAFA5-E914-47DA-95CA-C5AB0DC85B11");
    const QByteArray hash = QCryptographicHash::hash(tmpKey, QCryptographicHash::Sha1).toBase64();
    return QString::fromLatin1(hash);
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 357, as _ZN17QWebSocketPrivate11upgradeFromEP10QTcpSocketRK26QWebSocketHandshakeRequestRK27QWebSocketHandshakeResponseP7QObject
inline QWebSocket *QWebSocketPrivate::upgradeFrom(QTcpSocket *pTcpSocket,
                                           const QWebSocketHandshakeRequest &request,
                                           const QWebSocketHandshakeResponse &response,
                                           QObject *parent)
{
    QWebSocket *pWebSocket = new QWebSocket(pTcpSocket, response.acceptedVersion(), parent);
    if (Q_LIKELY(pWebSocket)) {
        QNetworkRequest netRequest(request.requestUrl());
        netRequest.setHeaders(request.headers());
#ifndef QT_NO_SSL
        if (QSslSocket *sslSock = qobject_cast<QSslSocket *>(pTcpSocket))
            pWebSocket->setSslConfiguration(sslSock->sslConfiguration());
#endif
        QWebSocketHandshakeOptions options;
        options.setSubprotocols(request.protocols());

        pWebSocket->d_func()->setExtension(response.acceptedExtension());
        pWebSocket->d_func()->setOrigin(request.origin());
        pWebSocket->d_func()->setRequest(netRequest, options);
        pWebSocket->d_func()->setProtocol(response.acceptedProtocol());
        pWebSocket->d_func()->setResourceName(request.requestUrl().toString(QUrl::RemoveUserInfo));
        //a server should not send masked frames
        pWebSocket->d_func()->enableMasking(false);
    }

    return pWebSocket;
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 897, as _ZNK17QWebSocketPrivate18generateMaskingKeyEv
inline quint32 QWebSocketPrivate::generateMaskingKey() const
{
    return m_pMaskGenerator->nextMask();
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 905, as _ZNK17QWebSocketPrivate11generateKeyEv
inline QByteArray QWebSocketPrivate::generateKey() const
{
    QByteArray key;

    for (int i = 0; i < 4; ++i) {
        const quint32 tmp = m_pMaskGenerator->nextMask();
        key.append(static_cast<const char *>(static_cast<const void *>(&tmp)), sizeof(quint32));
    }

    return key.toBase64();
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 931, as _ZN17QWebSocketPrivate11writeFramesERK5QListI10QByteArrayE
inline qint64 QWebSocketPrivate::writeFrames(const QList<QByteArray> &frames)
{
    qint64 written = 0;
    if (Q_LIKELY(m_pSocket)) {
        QList<QByteArray>::const_iterator it;
        for (it = frames.cbegin(); it < frames.cend(); ++it)
            written += writeFrame(*it);
    }
    return written;
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 945, as _ZN17QWebSocketPrivate10writeFrameERK10QByteArray
inline qint64 QWebSocketPrivate::writeFrame(const QByteArray &frame)
{
    qint64 written = 0;
    if (Q_LIKELY(m_pSocket))
        written = m_pSocket->write(frame);
    return written;
}
//  -----------------------------------------------------------------------

//  QWebSocket *QWebSocketPrivate::q_func()
extern "C" Q_DECL_EXPORT
QWebSocket *ritual_ZN17QWebSocketPrivate6q_funcEv(QWebSocketPrivate *self) {
  return self->q_func();
}

//  const QWebSocket *QWebSocketPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QWebSocket *ritual_ZNK17QWebSocketPrivate6q_funcEv(
    const QWebSocketPrivate *self) {
  return self->q_func();
}

//  QWebSocketPrivate::QWebSocketPrivate(const QString &origin,
//      QWebSocketProtocol::Version version)
extern "C" Q_DECL_EXPORT
QWebSocketPrivate *ritual_ZN17QWebSocketPrivateC1ERK7QStringN18QWebSocketProtocol7VersionE(
    const QString *origin,
    QWebSocketProtocol::Version version) {
  return new QWebSocketPrivate(*origin, version);
}

//  QWebSocketPrivate::~QWebSocketPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QWebSocketPrivateD1Ev(QWebSocketPrivate *self) {
  delete self;
}

//  void QWebSocketPrivate::abort()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QWebSocketPrivate5abortEv(QWebSocketPrivate *self) {
  self->abort();
}

//  QAbstractSocket::SocketError QWebSocketPrivate::error() const
extern "C" Q_DECL_EXPORT
QAbstractSocket::SocketError ritual_ZNK17QWebSocketPrivate5errorEv(
    const QWebSocketPrivate *self) {
  return self->error();
}

//  QString QWebSocketPrivate::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QWebSocketPrivate11errorStringEv(
    const QWebSocketPrivate *self) {
  return new QString(self->errorString());
}

//  bool QWebSocketPrivate::flush()
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QWebSocketPrivate5flushEv(QWebSocketPrivate *self) {
  return self->flush();
}

//  QWebSocketProtocol::Version QWebSocketPrivate::version() const
extern "C" Q_DECL_EXPORT
QWebSocketProtocol::Version ritual_ZNK17QWebSocketPrivate7versionEv(
    const QWebSocketPrivate *self) {
  return self->version();
}

//  QString QWebSocketPrivate::resourceName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QWebSocketPrivate12resourceNameEv(
    const QWebSocketPrivate *self) {
  return new QString(self->resourceName());
}

//  QNetworkRequest QWebSocketPrivate::request() const
extern "C" Q_DECL_EXPORT
QNetworkRequest *ritual_ZNK17QWebSocketPrivate7requestEv(
    const QWebSocketPrivate *self) {
  return new QNetworkRequest(self->request());
}

//  QString QWebSocketPrivate::origin() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QWebSocketPrivate6originEv(
    const QWebSocketPrivate *self) {
  return new QString(self->origin());
}

//  QWebSocketHandshakeOptions QWebSocketPrivate::handshakeOptions() const
extern "C" Q_DECL_EXPORT
QWebSocketHandshakeOptions *ritual_ZNK17QWebSocketPrivate16handshakeOptionsEv(
    const QWebSocketPrivate *self) {
  return new QWebSocketHandshakeOptions(self->handshakeOptions());
}

//  QString QWebSocketPrivate::protocol() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QWebSocketPrivate8protocolEv(
    const QWebSocketPrivate *self) {
  return new QString(self->protocol());
}

//  QString QWebSocketPrivate::extension() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QWebSocketPrivate9extensionEv(
    const QWebSocketPrivate *self) {
  return new QString(self->extension());
}

//  QWebSocketProtocol::CloseCode QWebSocketPrivate::closeCode() const
extern "C" Q_DECL_EXPORT
QWebSocketProtocol::CloseCode ritual_ZNK17QWebSocketPrivate9closeCodeEv(
    const QWebSocketPrivate *self) {
  return self->closeCode();
}

//  QString QWebSocketPrivate::closeReason() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QWebSocketPrivate11closeReasonEv(
    const QWebSocketPrivate *self) {
  return new QString(self->closeReason());
}

#if !defined(QT_NO_SSL)
//  void QWebSocketPrivate::ignoreSslErrors(const QList<QSslError> &errors)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QWebSocketPrivate15ignoreSslErrorsERK5QListI9QSslErrorE(
    QWebSocketPrivate *self,
    const QList<QSslError> *errors) {
  self->ignoreSslErrors(*errors);
}
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
//  void QWebSocketPrivate::ignoreSslErrors()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QWebSocketPrivate15ignoreSslErrorsEv(
    QWebSocketPrivate *self) {
  self->ignoreSslErrors();
}
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
//  void QWebSocketPrivate::continueInterruptedHandshake()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QWebSocketPrivate28continueInterruptedHandshakeEv(
    QWebSocketPrivate *self) {
  self->continueInterruptedHandshake();
}
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
//  void QWebSocketPrivate::setSslConfiguration(const QSslConfiguration
//      &sslConfiguration)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QWebSocketPrivate19setSslConfigurationERK17QSslConfiguration(
    QWebSocketPrivate *self,
    const QSslConfiguration *sslConfiguration) {
  self->setSslConfiguration(*sslConfiguration);
}
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
//  QSslConfiguration QWebSocketPrivate::sslConfiguration() const
extern "C" Q_DECL_EXPORT
QSslConfiguration *ritual_ZNK17QWebSocketPrivate16sslConfigurationEv(
    const QWebSocketPrivate *self) {
  return new QSslConfiguration(self->sslConfiguration());
}
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
//  void QWebSocketPrivate::_q_updateSslConfiguration()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QWebSocketPrivate25_q_updateSslConfigurationEv(
    QWebSocketPrivate *self) {
  self->_q_updateSslConfiguration();
}
#endif  // !defined(QT_NO_SSL)

//  void QWebSocketPrivate::setVersion(QWebSocketProtocol::Version version)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QWebSocketPrivate10setVersionEN18QWebSocketProtocol7VersionE(
    QWebSocketPrivate *self,
    QWebSocketProtocol::Version version) {
  self->setVersion(version);
}

//  void QWebSocketPrivate::setResourceName(const QString &resourceName)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QWebSocketPrivate15setResourceNameERK7QString(
    QWebSocketPrivate *self,
    const QString *resourceName) {
  self->setResourceName(*resourceName);
}

//  void QWebSocketPrivate::setRequest(const QNetworkRequest &request, const
//      QWebSocketHandshakeOptions &options)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QWebSocketPrivate10setRequestERK15QNetworkRequestRK26QWebSocketHandshakeOptions(
    QWebSocketPrivate *self,
    const QNetworkRequest *request,
    const QWebSocketHandshakeOptions *options) {
  self->setRequest(*request, *options);
}

//  void QWebSocketPrivate::setOrigin(const QString &origin)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QWebSocketPrivate9setOriginERK7QString(
    QWebSocketPrivate *self,
    const QString *origin) {
  self->setOrigin(*origin);
}

//  void QWebSocketPrivate::setProtocol(const QString &protocol)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QWebSocketPrivate11setProtocolERK7QString(
    QWebSocketPrivate *self,
    const QString *protocol) {
  self->setProtocol(*protocol);
}

//  void QWebSocketPrivate::setExtension(const QString &extension)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QWebSocketPrivate12setExtensionERK7QString(
    QWebSocketPrivate *self,
    const QString *extension) {
  self->setExtension(*extension);
}

//  void QWebSocketPrivate::enableMasking(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QWebSocketPrivate13enableMaskingEb(
    QWebSocketPrivate *self,
    bool enable) {
  self->enableMasking(enable);
}

//  QStringList QWebSocketPrivate::requestedSubProtocols() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK17QWebSocketPrivate21requestedSubProtocolsEv(
    const QWebSocketPrivate *self) {
  return new QList<QString>(self->requestedSubProtocols());
}

//  QString QWebSocketPrivate::calculateAcceptKey(const QByteArray &key)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QWebSocketPrivate18calculateAcceptKeyERK10QByteArray(
    const QWebSocketPrivate *self,
    const QByteArray *key) {
  return new QString(self->calculateAcceptKey(*key));
}

//  QWebSocket *QWebSocketPrivate::upgradeFrom(QTcpSocket *tcpSocket, const
//      QWebSocketHandshakeRequest &request, const
//      QWebSocketHandshakeResponse &response, QObject *parent)
extern "C" Q_DECL_EXPORT
QWebSocket *ritual_ZN17QWebSocketPrivate11upgradeFromEP10QTcpSocketRK26QWebSocketHandshakeRequestRK27QWebSocketHandshakeResponseP7QObject(
    QTcpSocket *tcpSocket,
    const QWebSocketHandshakeRequest *request,
    const QWebSocketHandshakeResponse *response,
    QObject *parent) {
  return QWebSocketPrivate::upgradeFrom(
      tcpSocket,
      *request,
      *response,
      parent);
}

//  quint32 QWebSocketPrivate::generateMaskingKey() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK17QWebSocketPrivate18generateMaskingKeyEv(
    const QWebSocketPrivate *self) {
  return self->generateMaskingKey();
}

//  QByteArray QWebSocketPrivate::generateKey() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK17QWebSocketPrivate11generateKeyEv(
    const QWebSocketPrivate *self) {
  return new QByteArray(self->generateKey());
}

//  qint64 QWebSocketPrivate::writeFrames(const QList<QByteArray> &frames)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN17QWebSocketPrivate11writeFramesERK5QListI10QByteArrayE(
    QWebSocketPrivate *self,
    const QList<QByteArray> *frames) {
  return self->writeFrames(*frames);
}

//  qint64 QWebSocketPrivate::writeFrame(const QByteArray &frame)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN17QWebSocketPrivate10writeFrameERK10QByteArray(
    QWebSocketPrivate *self,
    const QByteArray *frame) {
  return self->writeFrame(*frame);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qurl.h>
#include <QtNetwork/qauthenticator.h>
#include <QtCore/qelapsedtimer.h>

//  reads the data member QTcpSocket * QWebSocketPrivate::m_pSocket
extern "C" Q_DECL_EXPORT
QTcpSocket *ritual_get_17QWebSocketPrivate9m_pSocket(
    QWebSocketPrivate *self) {
  return self->m_pSocket;
}

//  writes the data member QTcpSocket * QWebSocketPrivate::m_pSocket
extern "C" Q_DECL_EXPORT
void ritual_set_17QWebSocketPrivate9m_pSocket(
    QWebSocketPrivate *self,
    QTcpSocket *value) {
  self->m_pSocket = value;
}

//  reads the data member QString QWebSocketPrivate::m_errorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QWebSocketPrivate13m_errorString(
    QWebSocketPrivate *self) {
  return new QString(self->m_errorString);
}

//  writes the data member QString QWebSocketPrivate::m_errorString
extern "C" Q_DECL_EXPORT
void ritual_set_17QWebSocketPrivate13m_errorString(
    QWebSocketPrivate *self,
    const QString *value) {
  self->m_errorString = *value;
}

//  reads the data member QWebSocketProtocol::Version
//      QWebSocketPrivate::m_version
extern "C" Q_DECL_EXPORT
QWebSocketProtocol::Version ritual_get_17QWebSocketPrivate9m_version(
    QWebSocketPrivate *self) {
  return self->m_version;
}

//  writes the data member QWebSocketProtocol::Version
//      QWebSocketPrivate::m_version
extern "C" Q_DECL_EXPORT
void ritual_set_17QWebSocketPrivate9m_version(
    QWebSocketPrivate *self,
    QWebSocketProtocol::Version value) {
  self->m_version = value;
}

//  reads the data member QUrl QWebSocketPrivate::m_resource
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_17QWebSocketPrivate10m_resource(QWebSocketPrivate *self) {
  return &self->m_resource;
}

//  writes the data member QUrl QWebSocketPrivate::m_resource
extern "C" Q_DECL_EXPORT
void ritual_set_17QWebSocketPrivate10m_resource(
    QWebSocketPrivate *self,
    const QUrl *value) {
  self->m_resource = *value;
}

//  reads the data member QString QWebSocketPrivate::m_resourceName
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QWebSocketPrivate14m_resourceName(
    QWebSocketPrivate *self) {
  return new QString(self->m_resourceName);
}

//  writes the data member QString QWebSocketPrivate::m_resourceName
extern "C" Q_DECL_EXPORT
void ritual_set_17QWebSocketPrivate14m_resourceName(
    QWebSocketPrivate *self,
    const QString *value) {
  self->m_resourceName = *value;
}

//  reads the data member QNetworkRequest QWebSocketPrivate::m_request
extern "C" Q_DECL_EXPORT
QNetworkRequest *ritual_get_17QWebSocketPrivate9m_request(
    QWebSocketPrivate *self) {
  return &self->m_request;
}

//  writes the data member QNetworkRequest QWebSocketPrivate::m_request
extern "C" Q_DECL_EXPORT
void ritual_set_17QWebSocketPrivate9m_request(
    QWebSocketPrivate *self,
    const QNetworkRequest *value) {
  self->m_request = *value;
}

//  reads the data member QWebSocketHandshakeOptions
//      QWebSocketPrivate::m_options
extern "C" Q_DECL_EXPORT
QWebSocketHandshakeOptions *ritual_get_17QWebSocketPrivate9m_options(
    QWebSocketPrivate *self) {
  return &self->m_options;
}

//  writes the data member QWebSocketHandshakeOptions
//      QWebSocketPrivate::m_options
extern "C" Q_DECL_EXPORT
void ritual_set_17QWebSocketPrivate9m_options(
    QWebSocketPrivate *self,
    const QWebSocketHandshakeOptions *value) {
  self->m_options = *value;
}

//  reads the data member QString QWebSocketPrivate::m_origin
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QWebSocketPrivate8m_origin(QWebSocketPrivate *self) {
  return new QString(self->m_origin);
}

//  writes the data member QString QWebSocketPrivate::m_origin
extern "C" Q_DECL_EXPORT
void ritual_set_17QWebSocketPrivate8m_origin(
    QWebSocketPrivate *self,
    const QString *value) {
  self->m_origin = *value;
}

//  reads the data member QString QWebSocketPrivate::m_protocol
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QWebSocketPrivate10m_protocol(
    QWebSocketPrivate *self) {
  return new QString(self->m_protocol);
}

//  writes the data member QString QWebSocketPrivate::m_protocol
extern "C" Q_DECL_EXPORT
void ritual_set_17QWebSocketPrivate10m_protocol(
    QWebSocketPrivate *self,
    const QString *value) {
  self->m_protocol = *value;
}

//  reads the data member QString QWebSocketPrivate::m_extension
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QWebSocketPrivate11m_extension(
    QWebSocketPrivate *self) {
  return new QString(self->m_extension);
}

//  writes the data member QString QWebSocketPrivate::m_extension
extern "C" Q_DECL_EXPORT
void ritual_set_17QWebSocketPrivate11m_extension(
    QWebSocketPrivate *self,
    const QString *value) {
  self->m_extension = *value;
}

//  reads the data member QAbstractSocket::SocketState
//      QWebSocketPrivate::m_socketState
extern "C" Q_DECL_EXPORT
QAbstractSocket::SocketState ritual_get_17QWebSocketPrivate13m_socketState(
    QWebSocketPrivate *self) {
  return self->m_socketState;
}

//  writes the data member QAbstractSocket::SocketState
//      QWebSocketPrivate::m_socketState
extern "C" Q_DECL_EXPORT
void ritual_set_17QWebSocketPrivate13m_socketState(
    QWebSocketPrivate *self,
    QAbstractSocket::SocketState value) {
  self->m_socketState = value;
}

//  reads the data member QAbstractSocket::PauseModes
//      QWebSocketPrivate::m_pauseMode
extern "C" Q_DECL_EXPORT
int ritual_get_17QWebSocketPrivate11m_pauseMode(QWebSocketPrivate *self) {
  return static_cast<int>(self->m_pauseMode.toInt());
}

//  writes the data member QAbstractSocket::PauseModes
//      QWebSocketPrivate::m_pauseMode
extern "C" Q_DECL_EXPORT
void ritual_set_17QWebSocketPrivate11m_pauseMode(
    QWebSocketPrivate *self,
    int value) {
  self->m_pauseMode = QFlags<QAbstractSocket::PauseMode>::fromInt(value);
}

//  reads the data member qint64 QWebSocketPrivate::m_readBufferSize
extern "C" Q_DECL_EXPORT
qint64 ritual_get_17QWebSocketPrivate16m_readBufferSize(
    QWebSocketPrivate *self) {
  return self->m_readBufferSize;
}

//  writes the data member qint64 QWebSocketPrivate::m_readBufferSize
extern "C" Q_DECL_EXPORT
void ritual_set_17QWebSocketPrivate16m_readBufferSize(
    QWebSocketPrivate *self,
    qint64 value) {
  self->m_readBufferSize = value;
}

//  reads the data member QAuthenticator QWebSocketPrivate::m_authenticator
extern "C" Q_DECL_EXPORT
QAuthenticator *ritual_get_17QWebSocketPrivate15m_authenticator(
    QWebSocketPrivate *self) {
  return &self->m_authenticator;
}

//  writes the data member QAuthenticator QWebSocketPrivate::m_authenticator
extern "C" Q_DECL_EXPORT
void ritual_set_17QWebSocketPrivate15m_authenticator(
    QWebSocketPrivate *self,
    const QAuthenticator *value) {
  self->m_authenticator = *value;
}

//  reads the data member qint64
//      QWebSocketPrivate::m_bytesToSkipBeforeNewResponse
extern "C" Q_DECL_EXPORT
qint64 ritual_get_17QWebSocketPrivate30m_bytesToSkipBeforeNewResponse(
    QWebSocketPrivate *self) {
  return self->m_bytesToSkipBeforeNewResponse;
}

//  writes the data member qint64
//      QWebSocketPrivate::m_bytesToSkipBeforeNewResponse
extern "C" Q_DECL_EXPORT
void ritual_set_17QWebSocketPrivate30m_bytesToSkipBeforeNewResponse(
    QWebSocketPrivate *self,
    qint64 value) {
  self->m_bytesToSkipBeforeNewResponse = value;
}

//  reads the data member QByteArray QWebSocketPrivate::m_key
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_17QWebSocketPrivate5m_key(QWebSocketPrivate *self) {
  return &self->m_key;
}

//  writes the data member QByteArray QWebSocketPrivate::m_key
extern "C" Q_DECL_EXPORT
void ritual_set_17QWebSocketPrivate5m_key(
    QWebSocketPrivate *self,
    const QByteArray *value) {
  self->m_key = *value;
}

//  reads the data member bool QWebSocketPrivate::m_mustMask
extern "C" Q_DECL_EXPORT
bool ritual_get_17QWebSocketPrivate10m_mustMask(QWebSocketPrivate *self) {
  return self->m_mustMask;
}

//  writes the data member bool QWebSocketPrivate::m_mustMask
extern "C" Q_DECL_EXPORT
void ritual_set_17QWebSocketPrivate10m_mustMask(
    QWebSocketPrivate *self,
    bool value) {
  self->m_mustMask = value;
}

//  reads the data member bool QWebSocketPrivate::m_isClosingHandshakeSent
extern "C" Q_DECL_EXPORT
bool ritual_get_17QWebSocketPrivate24m_isClosingHandshakeSent(
    QWebSocketPrivate *self) {
  return self->m_isClosingHandshakeSent;
}

//  writes the data member bool QWebSocketPrivate::m_isClosingHandshakeSent
extern "C" Q_DECL_EXPORT
void ritual_set_17QWebSocketPrivate24m_isClosingHandshakeSent(
    QWebSocketPrivate *self,
    bool value) {
  self->m_isClosingHandshakeSent = value;
}

//  reads the data member bool
//      QWebSocketPrivate::m_isClosingHandshakeReceived
extern "C" Q_DECL_EXPORT
bool ritual_get_17QWebSocketPrivate28m_isClosingHandshakeReceived(
    QWebSocketPrivate *self) {
  return self->m_isClosingHandshakeReceived;
}

//  writes the data member bool
//      QWebSocketPrivate::m_isClosingHandshakeReceived
extern "C" Q_DECL_EXPORT
void ritual_set_17QWebSocketPrivate28m_isClosingHandshakeReceived(
    QWebSocketPrivate *self,
    bool value) {
  self->m_isClosingHandshakeReceived = value;
}

//  reads the data member bool
//      QWebSocketPrivate::m_needsResendWithCredentials
extern "C" Q_DECL_EXPORT
bool ritual_get_17QWebSocketPrivate28m_needsResendWithCredentials(
    QWebSocketPrivate *self) {
  return self->m_needsResendWithCredentials;
}

//  writes the data member bool
//      QWebSocketPrivate::m_needsResendWithCredentials
extern "C" Q_DECL_EXPORT
void ritual_set_17QWebSocketPrivate28m_needsResendWithCredentials(
    QWebSocketPrivate *self,
    bool value) {
  self->m_needsResendWithCredentials = value;
}

//  reads the data member bool QWebSocketPrivate::m_needsReconnect
extern "C" Q_DECL_EXPORT
bool ritual_get_17QWebSocketPrivate16m_needsReconnect(
    QWebSocketPrivate *self) {
  return self->m_needsReconnect;
}

//  writes the data member bool QWebSocketPrivate::m_needsReconnect
extern "C" Q_DECL_EXPORT
void ritual_set_17QWebSocketPrivate16m_needsReconnect(
    QWebSocketPrivate *self,
    bool value) {
  self->m_needsReconnect = value;
}

//  reads the data member QWebSocketProtocol::CloseCode
//      QWebSocketPrivate::m_closeCode
extern "C" Q_DECL_EXPORT
QWebSocketProtocol::CloseCode ritual_get_17QWebSocketPrivate11m_closeCode(
    QWebSocketPrivate *self) {
  return self->m_closeCode;
}

//  writes the data member QWebSocketProtocol::CloseCode
//      QWebSocketPrivate::m_closeCode
extern "C" Q_DECL_EXPORT
void ritual_set_17QWebSocketPrivate11m_closeCode(
    QWebSocketPrivate *self,
    QWebSocketProtocol::CloseCode value) {
  self->m_closeCode = value;
}

//  reads the data member QString QWebSocketPrivate::m_closeReason
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QWebSocketPrivate13m_closeReason(
    QWebSocketPrivate *self) {
  return new QString(self->m_closeReason);
}

//  writes the data member QString QWebSocketPrivate::m_closeReason
extern "C" Q_DECL_EXPORT
void ritual_set_17QWebSocketPrivate13m_closeReason(
    QWebSocketPrivate *self,
    const QString *value) {
  self->m_closeReason = *value;
}

//  reads the data member QElapsedTimer QWebSocketPrivate::m_pingTimer
extern "C" Q_DECL_EXPORT
QElapsedTimer *ritual_get_17QWebSocketPrivate11m_pingTimer(
    QWebSocketPrivate *self) {
  return &self->m_pingTimer;
}

//  writes the data member QElapsedTimer QWebSocketPrivate::m_pingTimer
extern "C" Q_DECL_EXPORT
void ritual_set_17QWebSocketPrivate11m_pingTimer(
    QWebSocketPrivate *self,
    const QElapsedTimer *value) {
  self->m_pingTimer = *value;
}

//  reads the data member QWebSocketDataProcessor *
//      QWebSocketPrivate::m_dataProcessor
extern "C" Q_DECL_EXPORT
QWebSocketDataProcessor *ritual_get_17QWebSocketPrivate15m_dataProcessor(
    QWebSocketPrivate *self) {
  return self->m_dataProcessor;
}

//  writes the data member QWebSocketDataProcessor *
//      QWebSocketPrivate::m_dataProcessor
extern "C" Q_DECL_EXPORT
void ritual_set_17QWebSocketPrivate15m_dataProcessor(
    QWebSocketPrivate *self,
    QWebSocketDataProcessor *value) {
  self->m_dataProcessor = value;
}

//  reads the data member QMaskGenerator *
//      QWebSocketPrivate::m_pMaskGenerator
extern "C" Q_DECL_EXPORT
QMaskGenerator *ritual_get_17QWebSocketPrivate16m_pMaskGenerator(
    QWebSocketPrivate *self) {
  return self->m_pMaskGenerator;
}

//  writes the data member QMaskGenerator *
//      QWebSocketPrivate::m_pMaskGenerator
extern "C" Q_DECL_EXPORT
void ritual_set_17QWebSocketPrivate16m_pMaskGenerator(
    QWebSocketPrivate *self,
    QMaskGenerator *value) {
  self->m_pMaskGenerator = value;
}

//  reads the data member quint64 QWebSocketPrivate::m_outgoingFrameSize
extern "C" Q_DECL_EXPORT
quint64 ritual_get_17QWebSocketPrivate19m_outgoingFrameSize(
    QWebSocketPrivate *self) {
  return self->m_outgoingFrameSize;
}

//  writes the data member quint64 QWebSocketPrivate::m_outgoingFrameSize
extern "C" Q_DECL_EXPORT
void ritual_set_17QWebSocketPrivate19m_outgoingFrameSize(
    QWebSocketPrivate *self,
    quint64 value) {
  self->m_outgoingFrameSize = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtwebsockets/src/websockets/qwebsocketprotocol.cpp, line 158, as _ZN18QWebSocketProtocol4maskEP10QByteArrayj
inline void QWebSocketProtocol::mask(QByteArray *payload, quint32 maskingKey)
{
    Q_ASSERT(payload);
    mask(payload->data(), quint64(payload->size()), maskingKey);
}

//  from ../qtwebsockets/src/websockets/qwebsocketprotocol.cpp, line 170, as _ZN18QWebSocketProtocol4maskEPcyj
inline void QWebSocketProtocol::mask(char *payload, quint64 size, quint32 maskingKey)
{
    Q_ASSERT(payload);
    const quint8 mask[] = { quint8((maskingKey & 0xFF000000u) >> 24),
                            quint8((maskingKey & 0x00FF0000u) >> 16),
                            quint8((maskingKey & 0x0000FF00u) >> 8),
                            quint8((maskingKey & 0x000000FFu))
                          };
    quint64 i = 0;
    while (size-- > 0)
        *payload++ ^= mask[i++ % 4];
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 523, as _ZN17QWebSocketPrivate4pingERK10QByteArray
inline void QWebSocketPrivate::ping(const QByteArray &payload)
{
    QByteArray payloadTruncated = payload.left(125);
    m_pingTimer.start();
    quint32 maskingKey = 0;
    if (m_mustMask)
        maskingKey = generateMaskingKey();
    QByteArray pingFrame = getFrameHeader(QWebSocketProtocol::OpCodePing,
                                          quint64(payloadTruncated.size()),
                                          maskingKey, true);
    if (m_mustMask)
        QWebSocketProtocol::mask(&payloadTruncated, maskingKey);
    pingFrame.append(payloadTruncated);
    qint64 ret = writeFrame(pingFrame);
    Q_UNUSED(ret);
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 968, as _ZN17QWebSocketPrivate16processHandshakeEP10QTcpSocket
#if defined(Q_OS_LINUX)
inline void QWebSocketPrivate::processHandshake(QTcpSocket *pSocket)
{
    Q_Q(QWebSocket);
    if (Q_UNLIKELY(!pSocket))
        return;

    static const QByteArray endOfHeaderMarker = QByteArrayLiteral("\r\n\r\n");
    const qint64 byteAvailable = pSocket->bytesAvailable();
    QByteArray available = pSocket->peek(byteAvailable);
    const int endOfHeaderIndex = available.indexOf(endOfHeaderMarker);
    if (endOfHeaderIndex < 0) {
        //then we don't have our header complete yet
        //check that no one is trying to exhaust our virtual memory
        const qint64 maxHeaderLength = MAX_HEADERLINE_LENGTH * MAX_HEADERLINES + endOfHeaderMarker.size();
        if (Q_UNLIKELY(byteAvailable > maxHeaderLength)) {
            setErrorString(QWebSocket::tr("Header is too large"));
            emitErrorOccurred(QAbstractSocket::ConnectionRefusedError);
        }
        return;
    }
    const int headerSize = endOfHeaderIndex + endOfHeaderMarker.size();
    //don't read past the header
    QByteArrayView headers = QByteArrayView(available).first(headerSize);
    //remove our header from the tcpSocket
    qint64 skippedSize = pSocket->skip(headerSize);

    if (Q_UNLIKELY(skippedSize != headerSize)) {
        setErrorString(QWebSocket::tr("Read handshake request header failed"));
        emitErrorOccurred(QAbstractSocket::ConnectionRefusedError);
        return;
    }

    QHttpHeaderParser parser;
    static const QByteArray endOfStatusMarker = QByteArrayLiteral("\r\n");
    const int endOfStatusIndex = headers.indexOf(endOfStatusMarker);
    const QByteArrayView status = headers.first(endOfStatusIndex);

    if (!parser.parseStatus(status)) {
        setErrorString(QWebSocket::tr("Read handshake request status failed"));
        emitErrorOccurred(QAbstractSocket::ConnectionRefusedError);
        return;
    }

    if (!parser.parseHeaders(headers.sliced(endOfStatusIndex + endOfStatusMarker.size()))) {
        setErrorString(QWebSocket::tr("Parsing handshake request header failed"));
        emitErrorOccurred(QAbstractSocket::ConnectionRefusedError);
        return;
    }

    const QString acceptKey = QString::fromLatin1(parser.combinedHeaderValue(
                                QByteArrayLiteral("sec-websocket-accept")));
    const QString upgrade = QString::fromLatin1(parser.combinedHeaderValue(
                                QByteArrayLiteral("upgrade")));
    const QString connection = QString::fromLatin1(parser.combinedHeaderValue(
                                QByteArrayLiteral("connection")));
#if 0 // unused for the moment
    const QString extensions = QString::fromLatin1(parser.combinedHeaderValue(
                                QByteArrayLiteral("sec-websocket-extensions"));
#endif
    const QString protocol = QString::fromLatin1(parser.combinedHeaderValue(
                                QByteArrayLiteral("sec-websocket-protocol")));
    if (!protocol.isEmpty() && !requestedSubProtocols().contains(protocol)) {
        setErrorString(QWebSocket::tr("WebSocket server has chosen protocol %1 which has not been "
                                      "requested")
                               .arg(protocol));
        emitErrorOccurred(QAbstractSocket::ConnectionRefusedError);
        return;
    }

    const QString version = QString::fromLatin1(parser.combinedHeaderValue(
                                QByteArrayLiteral("sec-websocket-version")));
    bool ok = false;
    QString errorDescription;
    switch (parser.getStatusCode()) {
    case 101: {
        //HTTP/x.y 101 Switching Protocols
        //TODO: do not check the httpStatusText right now
        ok = (acceptKey.size() > 0
              && parser.getMajorVersion() > 0 && parser.getMinorVersion() > 0
              && upgrade.compare(u"websocket", Qt::CaseInsensitive) == 0
              && connection.compare(u"upgrade", Qt::CaseInsensitive) == 0);

        if (ok) {
            const QString accept = calculateAcceptKey(m_key);
            if (accept != acceptKey) {
                ok = false;
                errorDescription = QWebSocket::tr(
                        "Accept-Key received from server %1 does not match the client key %2.")
                            .arg(acceptKey, accept);
            }
        } else {
            const QString upgradeParms = QLatin1String(
                    "Accept-key size: %1, version: %2.%3, upgrade: %4, connection: %5").arg(
                    QString::number(acceptKey.size()), QString::number(parser.getMajorVersion()),
                    QString::number(parser.getMinorVersion()), upgrade, connection);
            errorDescription = QWebSocket::tr(
                "Invalid parameter encountered during protocol upgrade: %1").arg(upgradeParms);
        }
        break;
    }
    case 400: {
        //HTTP/1.1 400 Bad Request
        if (!version.isEmpty()) {
            const QStringList versions = version.split(QStringLiteral(", "), Qt::SkipEmptyParts);
            if (!versions.contains(QString::number(QWebSocketProtocol::currentVersion()))) {
                //if needed to switch protocol version, then we are finished here
                //because we cannot handle other protocols than the RFC one (v13)
                errorDescription =
                    QWebSocket::tr("Handshake: Server requests a version that we don't support: %1.")
                        .arg(versions.join(QStringLiteral(", ")));
            } else {
                //we tried v13, but something different went wrong
                errorDescription =
                    QWebSocket::tr("QWebSocketPrivate::processHandshake: Unknown error condition encountered. Aborting connection.");
            }
        } else {
            errorDescription =
                QWebSocket::tr("QWebSocketPrivate::processHandshake: Unknown error condition encountered. Aborting connection.");
        }
        break;
    }
    case 401: {
        // HTTP/1.1 401 UNAUTHORIZED
        if (m_authenticator.isNull())
            m_authenticator.detach();
        auto *priv = QAuthenticatorPrivate::getPrivate(m_authenticator);
        const QList<QByteArray> challenges = parser.headerFieldValues("WWW-Authenticate");
        const bool isSupported = std::any_of(challenges.begin(), challenges.end(),
                                             QAuthenticatorPrivate::isMethodSupported);
        if (isSupported)
            priv->parseHttpResponse(parser.headers(), /*isProxy=*/false, m_request.url().host());
        if (!isSupported || priv->method == QAuthenticatorPrivate::None) {
            errorDescription = msgUnsupportedAuthenticateChallenges(challenges.size());
            break;
        }

        const QUrl url = m_request.url();
        const bool hasCredentials = !url.userName().isEmpty() || !url.password().isEmpty();
        if (hasCredentials) {
            m_authenticator.setUser(url.userName());
            m_authenticator.setPassword(url.password());
            // Unset username and password so we don't try it again
            QUrl copy = url;
            copy.setUserName({});
            copy.setPassword({});
            m_request.setUrl(copy);
        }
        if (priv->phase == QAuthenticatorPrivate::Done) { // No user/pass from URL:
            emit q->authenticationRequired(&m_authenticator);
            if (priv->phase == QAuthenticatorPrivate::Done) {
                // user/pass was not updated:
                errorDescription = QWebSocket::tr(
                        "QWebSocket::processHandshake: Host requires authentication");
                break;
            }
        }
        m_needsResendWithCredentials = true;
        if (parser.firstHeaderField("Connection").compare("close", Qt::CaseInsensitive) == 0)
            m_needsReconnect = true;
        else
            m_bytesToSkipBeforeNewResponse = parser.firstHeaderField("Content-Length").toInt();
        break;
    }
    default: {
        errorDescription =
            QWebSocket::tr("QWebSocketPrivate::processHandshake: Unhandled http status code: %1 (%2).")
                    .arg(parser.getStatusCode()).arg(parser.getReasonPhrase());
    }
    }

    if (ok) {
        // handshake succeeded
        setProtocol(protocol);
        setSocketState(QAbstractSocket::ConnectedState);
        Q_EMIT q->connected();
    } else if (m_needsResendWithCredentials) {
        if (m_needsReconnect && m_pSocket->state() != QAbstractSocket::UnconnectedState) {
            // Disconnect here, then in processStateChanged() we reconnect when
            // we are unconnected.
            m_pSocket->disconnectFromHost();
        } else {
            // I'm cheating, this is how a handshake starts:
            processStateChanged(QAbstractSocket::ConnectedState);
        }
        return;
    } else {
        // handshake failed
        setErrorString(errorDescription);
        emitErrorOccurred(QAbstractSocket::ConnectionRefusedError);
        if (m_pSocket->state() != QAbstractSocket::UnconnectedState)
            m_pSocket->disconnectFromHost();
    }
}

/*!
    \internal
*/
static QString removeZoneId(const QString& hostPort)
{
    const auto closeBracketIndex = hostPort.indexOf(u']');
    const auto percentIndex = hostPort.indexOf(u'%');
    // Only perform a minimal sanity check, as at this point the
    // URI parts host and port were already used successfully to
    // connect to the host.
    if (!hostPort.startsWith(u'[') || closeBracketIndex == -1
        || percentIndex == -1 || percentIndex > closeBracketIndex) {
        return hostPort;
    }

    return hostPort.left(percentIndex) + hostPort.mid(closeBracketIndex);
}

/*!
    \internal
 */
void QWebSocketPrivate::processStateChanged(QAbstractSocket::SocketState socketState)
{
    Q_ASSERT(m_pSocket);
    Q_Q(QWebSocket);
    QAbstractSocket::SocketState webSocketState = this->state();

    switch (socketState) {
    case QAbstractSocket::ConnectedState:
#ifndef QT_NO_SSL
        if (QSslSocket *sslSock = qobject_cast<QSslSocket *>(m_pSocket))
            m_configuration.m_sslConfiguration = sslSock->sslConfiguration();
#endif
        if (webSocketState == QAbstractSocket::ConnectingState) {
            m_key = generateKey();

            QList<QPair<QString, QString> > headers;
            QString hostHeaderOverride;
            const auto h = m_request.headers();
            for (qsizetype i = 0; i < h.size(); ++i) {
                const auto name = h.nameAt(i);
                const auto value = h.valueAt(i);

                if (name.compare("Host", Qt::CaseInsensitive) == 0) {
                    hostHeaderOverride = QString::fromLatin1(value);
                    continue;
                }
                // protocols handled separately below
                if (name.compare("Sec-WebSocket-Protocol", Qt::CaseInsensitive) == 0)
                    continue;
                headers << qMakePair(QString::fromLatin1(name),
                                     QString::fromLatin1(value));
            }
            const QStringList subProtocols = requestedSubProtocols();

            // Perform authorization if needed:
            if (m_needsResendWithCredentials) {
                m_needsResendWithCredentials = false;
                // Based on QHttpNetworkRequest::uri:
                auto uri = [](QUrl url) -> QByteArray {
                    QUrl::FormattingOptions format(QUrl::RemoveFragment | QUrl::RemoveUserInfo
                                                   | QUrl::FullyEncoded);
                    if (url.path().isEmpty())
                        url.setPath(QStringLiteral("/"));
                    else
                        format |= QUrl::NormalizePathSegments;
                    return url.toEncoded(format);
                };
                auto *priv = QAuthenticatorPrivate::getPrivate(m_authenticator);
                Q_ASSERT(priv);
                QByteArray response = priv->calculateResponse("GET", uri(m_request.url()),
                                                              m_request.url().host());
                if (!response.isEmpty())
                    headers << qMakePair(u"Authorization"_s, QString::fromLatin1(response));
            }

            const auto format = QUrl::RemoveScheme | QUrl::RemoveUserInfo
                                | QUrl::RemovePath | QUrl::RemoveQuery
                                | QUrl::RemoveFragment;
            // mid(2) removes the prefix "//" from the remaining url
            const QString host = hostHeaderOverride.isEmpty()
                    ? removeZoneId(m_request.url().toString(format).mid(2))
                    : hostHeaderOverride;
            const QString handshake = createHandShakeRequest(m_resourceName,
                                                             host,
                                                             origin(),
                                                             QString(),
                                                             subProtocols,
                                                             m_key,
                                                             headers);
            if (handshake.isEmpty()) {
                m_pSocket->abort();
                emitErrorOccurred(QAbstractSocket::ConnectionRefusedError);
                return;
            }
            m_pSocket->write(handshake.toLatin1());
        }
        break;

    case QAbstractSocket::ClosingState:
        if (webSocketState == QAbstractSocket::ConnectedState)
            setSocketState(QAbstractSocket::ClosingState);
        break;

    case QAbstractSocket::UnconnectedState:
        if (m_needsReconnect) {
            // Need to reinvoke the lambda queued because the underlying socket
            // isn't done cleaning up yet...
            auto reconnect = [this]() {
                m_needsReconnect = false;
                const QUrl url = m_request.url();
#if QT_CONFIG(ssl)
                const bool isEncrypted = url.scheme().compare(u"wss", Qt::CaseInsensitive) == 0;
                if (isEncrypted) {
                    // This has to work because we did it earlier; this is just us
                    // reconnecting!
                    auto *sslSocket = qobject_cast<QSslSocket *>(m_pSocket);
                    Q_ASSERT(sslSocket);
                    sslSocket->connectToHostEncrypted(url.host(), quint16(url.port(443)));
                } else
#endif
                {
                    m_pSocket->connectToHost(url.host(), quint16(url.port(80)));
                }
            };
            QMetaObject::invokeMethod(q, reconnect, Qt::QueuedConnection);
        } else if (webSocketState != QAbstractSocket::UnconnectedState) {
            setSocketState(QAbstractSocket::UnconnectedState);
            Q_EMIT q->disconnected();
        }
        break;

    case QAbstractSocket::HostLookupState:
    case QAbstractSocket::ConnectingState:
    case QAbstractSocket::BoundState:
    case QAbstractSocket::ListeningState:
        //do nothing
        //to make C++ compiler happy;
        break;
    }
}

/*!
    \internal

    Sends the Close frame and then either closes the connection or waits for the
    peer to do so. \a isFailed tells whether we are failing the connection as
    described in RFC 6455 paragraph 7.1.7, in which case the transport is closed
    right away instead.
 */
void QWebSocketPrivate::doClose(QWebSocketProtocol::CloseCode closeCode,
                                QString reason, bool isFailed)
{
    if (Q_UNLIKELY(!m_pSocket))
        return;
    Q_Q(QWebSocket);
    if (!m_isClosingHandshakeSent) {
        m_closeCode = closeCode;
        // 125 is the maximum length of a control frame, and 2 bytes are used for the close code:
        const QByteArray reasonUtf8 = reason.toUtf8().left(123);
        m_closeReason = QString::fromUtf8(reasonUtf8);
        const quint16 code = qToBigEndian<quint16>(closeCode);
        QByteArray payload;
        payload.append(static_cast<const char *>(static_cast<const void *>(&code)), 2);
        if (!reasonUtf8.isEmpty())
            payload.append(reasonUtf8);
        quint32 maskingKey = 0;
        if (m_mustMask) {
            maskingKey = generateMaskingKey();
            QWebSocketProtocol::mask(payload.data(), quint64(payload.size()), maskingKey);
        }
        QByteArray frame = getFrameHeader(QWebSocketProtocol::OpCodeClose,
                                          quint64(payload.size()), maskingKey, true);

        Q_ASSERT(payload.size() <= 125);
        frame.append(payload);
        m_pSocket->write(frame);
        m_pSocket->flush();

        m_isClosingHandshakeSent = true;

        Q_EMIT q->aboutToClose();
    }

    static constexpr auto closeTimerName = "_closeTimer"_L1;
    const bool waitForPeer = !m_isClosingHandshakeReceived && !isFailed;
    if (waitForPeer) {
        if (q->findChild<QTimer *>(closeTimerName))
            return;
        QTimer *closeTimer = new QTimer(q);
        closeTimer->setObjectName(closeTimerName);
        closeTimer->setInterval(3000);
        closeTimer->setSingleShot(true);
        QObject::connect(q, &QWebSocket::disconnected, closeTimer, &QTimer::stop);
        QObject::connect(q, &QWebSocket::disconnected, closeTimer, &QTimer::deleteLater);
        QObject::connect(closeTimer, &QTimer::timeout, m_pSocket, &QTcpSocket::close);
        QObject::connect(closeTimer, &QTimer::timeout, closeTimer, &QTimer::deleteLater);
        closeTimer->start();
    } else {
        m_pSocket->close();
        if (QTimer *closeTimer = q->findChild<QTimer *>(closeTimerName)) {
            closeTimer->stop();
            delete closeTimer;
        }
    }
}

void QWebSocketPrivate::socketDestroyed(QObject *socket)
{
    Q_ASSERT(m_pSocket);
    if (m_pSocket == socket)
        m_pSocket = nullptr;
}

/*!
 \internal
 */
void QWebSocketPrivate::processData()
{
    if (!m_pSocket) // disconnected with data still in-bound
        return;
    if (state() == QAbstractSocket::ConnectingState) {
        if (m_bytesToSkipBeforeNewResponse > 0)
            m_bytesToSkipBeforeNewResponse -= m_pSocket->skip(m_bytesToSkipBeforeNewResponse);
        if (m_bytesToSkipBeforeNewResponse > 0 || !m_pSocket->canReadLine())
            return;
        processHandshake(m_pSocket);
       // That may have changed state(), recheck in the next 'if' below.
    }
    if (state() != QAbstractSocket::ConnectingState) {
        while (m_pSocket->bytesAvailable()) {
            if (!m_dataProcessor->process(m_pSocket))
                return;
        }
    }
}

/*!
 \internal
 */
void QWebSocketPrivate::processPing(const QByteArray &data)
{
    Q_ASSERT(m_pSocket);
    quint32 maskingKey = 0;
    if (m_mustMask)
        maskingKey = generateMaskingKey();
    m_pSocket->write(getFrameHeader(QWebSocketProtocol::OpCodePong,
                                    unsigned(data.size()),
                                    maskingKey,
                                    true));
    if (data.size() > 0) {
        QByteArray maskedData = data;
        if (m_mustMask)
            QWebSocketProtocol::mask(&maskedData, maskingKey);
        m_pSocket->write(maskedData);
    }
}

/*!
 \internal
 */
void QWebSocketPrivate::processPong(const QByteArray &data)
{
    Q_Q(QWebSocket);
    Q_EMIT q->pong(static_cast<quint64>(m_pingTimer.elapsed()), data);
}

/*!
 \internal
 */
void QWebSocketPrivate::processClose(QWebSocketProtocol::CloseCode closeCode, QString closeReason)
{
    m_isClosingHandshakeReceived = true;
    close(closeCode, closeReason);
}

/*!
    \internal

    Fails the connection as described in RFC 6455 paragraph 7.1.7: send a Close
    frame, then close the connection straight away. No reply can be processed
    afterwards, so neither endpoint has anything to wait for.
 */
void QWebSocketPrivate::processError(QWebSocketProtocol::CloseCode closeCode, QString reason)
{
    doClose(closeCode, reason, true);
}

/*!
    \internal
 */
QString QWebSocketPrivate::createHandShakeRequest(QString resourceName,
                                                  QString host,
                                                  QString origin,
                                                  QString extensions,
                                                  const QStringList &protocols,
                                                  QByteArray key,
                                                  const QList<QPair<QString, QString> > &headers)
{
    QStringList handshakeRequest;
    if (resourceName.contains(QStringLiteral("\r\n"))) {
        setErrorString(QWebSocket::tr("The resource name contains newlines. " \
                                      "Possible attack detected."));
        return QString();
    }
    if (host.contains(QStringLiteral("\r\n"))) {
        setErrorString(QWebSocket::tr("The hostname contains newlines. " \
                                      "Possible attack detected."));
        return QString();
    }
    if (origin.contains(QStringLiteral("\r\n"))) {
        setErrorString(QWebSocket::tr("The origin contains newlines. " \
                                      "Possible attack detected."));
        return QString();
    }
    if (extensions.contains(QStringLiteral("\r\n"))) {
        setErrorString(QWebSocket::tr("The extensions attribute contains newlines. " \
                                      "Possible attack detected."));
        return QString();
    }

    handshakeRequest << QStringLiteral("GET ") % resourceName % QStringLiteral(" HTTP/1.1") <<
                        QStringLiteral("Host: ") % host <<
                        QStringLiteral("Upgrade: websocket") <<
                        QStringLiteral("Connection: Upgrade") <<
                        QStringLiteral("Sec-WebSocket-Key: ") % QString::fromLatin1(key);
    if (!origin.isEmpty())
        handshakeRequest << QStringLiteral("Origin: ") % origin;
    handshakeRequest << QStringLiteral("Sec-WebSocket-Version: ")
                            % QString::number(QWebSocketProtocol::currentVersion());
    if (extensions.size() > 0)
        handshakeRequest << QStringLiteral("Sec-WebSocket-Extensions: ") % extensions;

    const QStringList validProtocols = [&] {
        QStringList validProtocols;
        validProtocols.reserve(protocols.size());
        for (const auto &p : protocols) {
            if (isValidSubProtocolName(p))
                validProtocols.append(p);
            else
                qWarning() << "Ignoring invalid WebSocket subprotocol name" << p;
        }

        return validProtocols;
    }();

    if (!validProtocols.isEmpty()) {
        handshakeRequest << QStringLiteral("Sec-WebSocket-Protocol: ")
                                % validProtocols.join(QLatin1String(", "));
    }

    for (const auto &header : headers)
        handshakeRequest << header.first % QStringLiteral(": ") % header.second;

    handshakeRequest << QStringLiteral("\r\n");

    return handshakeRequest.join(QStringLiteral("\r\n"));
}

/*!
    \internal
 */
QAbstractSocket::SocketState QWebSocketPrivate::state() const
{
    return m_socketState;
}

/*!
    \internal
 */
void QWebSocketPrivate::setSocketState(QAbstractSocket::SocketState state)
{
    Q_Q(QWebSocket);
    if (m_socketState != state) {
        m_socketState = state;
        Q_EMIT q->stateChanged(m_socketState);
    }
}

/*!
    \internal
 */
void QWebSocketPrivate::setMaxAllowedIncomingFrameSize(quint64 maxAllowedIncomingFrameSize)
{
    m_dataProcessor->setMaxAllowedFrameSize(maxAllowedIncomingFrameSize);
}

/*!
    \internal
 */
quint64 QWebSocketPrivate::maxAllowedIncomingFrameSize() const
{
    return m_dataProcessor->maxAllowedFrameSize();
}

/*!
    \internal
 */
void QWebSocketPrivate::setMaxAllowedIncomingMessageSize(quint64 maxAllowedIncomingMessageSize)
{
    m_dataProcessor->setMaxAllowedMessageSize(maxAllowedIncomingMessageSize);
}

/*!
    \internal
 */
quint64 QWebSocketPrivate::maxAllowedIncomingMessageSize() const
{
    return m_dataProcessor->maxAllowedMessageSize();
}

/*!
    \internal
 */
quint64 QWebSocketPrivate::maxIncomingMessageSize()
{
    return QWebSocketDataProcessor::maxMessageSize();
}

/*!
    \internal
 */
quint64 QWebSocketPrivate::maxIncomingFrameSize()
{
    return QWebSocketDataProcessor::maxFrameSize();
}

/*!
    \internal
 */
void QWebSocketPrivate::setOutgoingFrameSize(quint64 outgoingFrameSize)
{
    if (outgoingFrameSize <= maxOutgoingFrameSize())
        m_outgoingFrameSize = outgoingFrameSize;
}

/*!
    \internal
 */
quint64 QWebSocketPrivate::outgoingFrameSize() const
{
    return m_outgoingFrameSize;
}

/*!
    \internal
 */
quint64 QWebSocketPrivate::maxOutgoingFrameSize()
{
    return MAX_OUTGOING_FRAME_SIZE_IN_BYTES;
}


/*!
    \internal
 */
void QWebSocketPrivate::setErrorString(const QString &errorString)
{
    if (m_errorString != errorString)
        m_errorString = errorString;
}

/*!
    \internal
 */
QHostAddress QWebSocketPrivate::localAddress() const
{
    QHostAddress address;
    if (Q_LIKELY(m_pSocket))
        address = m_pSocket->localAddress();
    return address;
}

/*!
    \internal
 */
quint16 QWebSocketPrivate::localPort() const
{
    quint16 port = 0;
    if (Q_LIKELY(m_pSocket))
        port = m_pSocket->localPort();
    return port;
}

/*!
    \internal
 */
QAbstractSocket::PauseModes QWebSocketPrivate::pauseMode() const
{
    return m_pauseMode;
}

/*!
    \internal
 */
QHostAddress QWebSocketPrivate::peerAddress() const
{
    QHostAddress address;
    if (Q_LIKELY(m_pSocket))
        address = m_pSocket->peerAddress();
    return address;
}

/*!
    \internal
 */
QString QWebSocketPrivate::peerName() const
{
    QString name;
    if (Q_LIKELY(m_pSocket))
        name = m_pSocket->peerName();
    return name;
}

/*!
    \internal
 */
quint16 QWebSocketPrivate::peerPort() const
{
    quint16 port = 0;
    if (Q_LIKELY(m_pSocket))
        port = m_pSocket->peerPort();
    return port;
}

#ifndef QT_NO_NETWORKPROXY
/*!
    \internal
 */
QNetworkProxy QWebSocketPrivate::proxy() const
{
    return m_configuration.m_proxy;
}

/*!
    \internal
 */
void QWebSocketPrivate::setProxy(const QNetworkProxy &networkProxy)
{
    if (m_configuration.m_proxy != networkProxy)
        m_configuration.m_proxy = networkProxy;
}
#endif  //QT_NO_NETWORKPROXY

/*!
    \internal
 */
void QWebSocketPrivate::setMaskGenerator(const QMaskGenerator *maskGenerator)
{
    if (!maskGenerator)
        m_pMaskGenerator = &m_defaultMaskGenerator;
    else if (maskGenerator != m_pMaskGenerator)
        m_pMaskGenerator = const_cast<QMaskGenerator *>(maskGenerator);
}

/*!
    \internal
 */
const QMaskGenerator *QWebSocketPrivate::maskGenerator() const
{
    Q_ASSERT(m_pMaskGenerator);
    return m_pMaskGenerator;
}

/*!
    \internal
 */
qint64 QWebSocketPrivate::readBufferSize() const
{
    return m_readBufferSize;
}

/*!
    \internal
 */
void QWebSocketPrivate::resume()
{
    if (Q_LIKELY(m_pSocket))
        m_pSocket->resume();
}

/*!
  \internal
 */
void QWebSocketPrivate::setPauseMode(QAbstractSocket::PauseModes pauseMode)
{
    m_pauseMode = pauseMode;
    if (Q_LIKELY(m_pSocket))
        m_pSocket->setPauseMode(m_pauseMode);
}

/*!
    \internal
 */
void QWebSocketPrivate::setReadBufferSize(qint64 size)
{
    m_readBufferSize = size;
    if (Q_LIKELY(m_pSocket))
        m_pSocket->setReadBufferSize(m_readBufferSize);
}

void QWebSocketPrivate::emitErrorOccurred(QAbstractSocket::SocketError error)
{
    Q_Q(QWebSocket);
    Q_EMIT q->errorOccurred(error);
#if QT_DEPRECATED_SINCE(6, 5)
    QT_WARNING_PUSH
    QT_WARNING_DISABLE_DEPRECATED
    Q_EMIT q->error(error);
    QT_WARNING_POP
#endif
}

#ifndef Q_OS_WASM
/*!
    \internal
 */
bool QWebSocketPrivate::isValid() const
{
    return (m_pSocket && m_pSocket->isValid() &&
            (m_socketState == QAbstractSocket::ConnectedState));
}
#endif

QT_END_NAMESPACE

#endif  // defined(Q_OS_LINUX)

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 828, as _ZN17QWebSocketPrivate13doWriteFramesERK10QByteArrayb
inline qint64 QWebSocketPrivate::doWriteFrames(const QByteArray &data, bool isBinary)
{
    qint64 payloadWritten = 0;
    if (Q_UNLIKELY(!m_pSocket) || (state() != QAbstractSocket::ConnectedState))
        return payloadWritten;

    const QWebSocketProtocol::OpCode firstOpCode = isBinary ?
                QWebSocketProtocol::OpCodeBinary : QWebSocketProtocol::OpCodeText;

    int numFrames = data.size() / int(outgoingFrameSize());
    QByteArray tmpData(data);
    tmpData.detach();
    char *payload = tmpData.data();
    quint64 sizeLeft = quint64(data.size()) % outgoingFrameSize();
    if (Q_LIKELY(sizeLeft))
        ++numFrames;

    //catch the case where the payload is zero bytes;
    //in this case, we still need to send a frame
    if (Q_UNLIKELY(numFrames == 0))
        numFrames = 1;
    quint64 currentPosition = 0;
    quint64 bytesLeft = quint64(data.size());

    for (int i = 0; i < numFrames; ++i) {
        quint32 maskingKey = 0;
        if (m_mustMask)
            maskingKey = generateMaskingKey();

        const bool isLastFrame = (i == (numFrames - 1));
        const bool isFirstFrame = (i == 0);

        const quint64 size = qMin(bytesLeft, outgoingFrameSize());
        const QWebSocketProtocol::OpCode opcode = isFirstFrame ? firstOpCode
                                                               : QWebSocketProtocol::OpCodeContinue;

        //write header
        m_pSocket->write(getFrameHeader(opcode, size, maskingKey, isLastFrame));

        //write payload
        if (Q_LIKELY(size > 0)) {
            char *currentData = payload + currentPosition;
            if (m_mustMask)
                QWebSocketProtocol::mask(currentData, size, maskingKey);
            qint64 written = m_pSocket->write(currentData, static_cast<qint64>(size));
            if (Q_LIKELY(written > 0)) {
                payloadWritten += written;
            } else {
                m_pSocket->flush();
                setErrorString(QWebSocket::tr("Error writing bytes to socket: %1.")
                               .arg(m_pSocket->errorString()));
                emitErrorOccurred(QAbstractSocket::NetworkError);
                break;
            }
        }
        currentPosition += size;
        bytesLeft -= size;
    }
    if (Q_UNLIKELY(payloadWritten != data.size())) {
        setErrorString(QWebSocket::tr("Bytes written %1 != %2.")
                       .arg(payloadWritten).arg(data.size()));
        emitErrorOccurred(QAbstractSocket::NetworkError);
    }
    return payloadWritten;
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 693, as _ZN17QWebSocketPrivate18releaseConnectionsEPK10QTcpSocket
inline void QWebSocketPrivate::releaseConnections(const QTcpSocket *pTcpSocket)
{
    if (Q_LIKELY(pTcpSocket)) {
        // Explicitly disconnect this signal to avoid warning being printed about a destroyed-signal
        // being disconnected with the wildcard disconnect below
        disconnect(pTcpSocket, &QObject::destroyed, this, &QWebSocketPrivate::socketDestroyed);
        pTcpSocket->disconnect();
        // Re-connect, we need 'socketDestroyed' slot executed
        QObjectPrivate::connect(pTcpSocket, &QObject::destroyed,
                                this, &QWebSocketPrivate::socketDestroyed);
    }
    m_dataProcessor->disconnect();
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 782, as _ZN17QWebSocketPrivate14getFrameHeaderEN18QWebSocketProtocol6OpCodeEyjb
inline QByteArray QWebSocketPrivate::getFrameHeader(QWebSocketProtocol::OpCode opCode,
                                             quint64 payloadLength, quint32 maskingKey,
                                             bool lastFrame)
{
    QByteArray header;
    bool ok = payloadLength <= 0x7FFFFFFFFFFFFFFFULL;

    if (Q_LIKELY(ok)) {
        //FIN, RSV1-3, opcode (RSV-1, RSV-2 and RSV-3 are zero)
        quint8 byte = static_cast<quint8>((opCode & 0x0F) | (lastFrame ? 0x80 : 0x00));
        header.append(static_cast<char>(byte));

        byte = 0x00;
        if (maskingKey != 0)
            byte |= 0x80;
        if (payloadLength <= 125) {
            byte |= static_cast<quint8>(payloadLength);
            header.append(static_cast<char>(byte));
        } else if (payloadLength <= 0xFFFFU) {
            byte |= 126;
            header.append(static_cast<char>(byte));
            quint16 swapped = qToBigEndian<quint16>(static_cast<quint16>(payloadLength));
            header.append(static_cast<const char *>(static_cast<const void *>(&swapped)), 2);
        } else if (payloadLength <= 0x7FFFFFFFFFFFFFFFULL) {
            byte |= 127;
            header.append(static_cast<char>(byte));
            quint64 swapped = qToBigEndian<quint64>(payloadLength);
            header.append(static_cast<const char *>(static_cast<const void *>(&swapped)), 8);
        }

        if (maskingKey != 0) {
            const quint32 mask = qToBigEndian<quint32>(maskingKey);
            header.append(static_cast<const char *>(static_cast<const void *>(&mask)),
                          sizeof(quint32));
        }
    } else {
        setErrorString(QStringLiteral("WebSocket::getHeader: payload too big!"));
        emitErrorOccurred(QAbstractSocket::DatagramTooLargeError);
    }

    return header;
}

//  Taken by hand on 2026-11-30: what the copies above call that Qt's
//  library offers under no name, on Windows (QWebSocketPrivate) or on
//  Linux (close, QWebSocketDataProcessor).

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 390, taken by hand
inline void QWebSocketPrivate::close(QWebSocketProtocol::CloseCode closeCode, QString reason)
{
    doClose(closeCode, reason, false);
}

//  Where the copy of processHandshake above stands (Linux), it brings
//  these five with it.
#if !defined(Q_OS_LINUX)
//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 1763, taken by hand
inline void QWebSocketPrivate::emitErrorOccurred(QAbstractSocket::SocketError error)
{
    Q_Q(QWebSocket);
    Q_EMIT q->errorOccurred(error);
#if QT_DEPRECATED_SINCE(6, 5)
    QT_WARNING_PUSH
    QT_WARNING_DISABLE_DEPRECATED
    Q_EMIT q->error(error);
    QT_WARNING_POP
#endif
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 1601, taken by hand
inline quint64 QWebSocketPrivate::outgoingFrameSize() const
{
    return m_outgoingFrameSize;
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 1618, taken by hand
inline void QWebSocketPrivate::setErrorString(const QString &errorString)
{
    if (m_errorString != errorString)
        m_errorString = errorString;
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 1369, taken by hand
inline void QWebSocketPrivate::socketDestroyed(QObject *socket)
{
    Q_ASSERT(m_pSocket);
    if (m_pSocket == socket)
        m_pSocket = nullptr;
}

//  from ../qtwebsockets/src/websockets/qwebsocket_p.cpp, line 1524, taken by hand
inline QAbstractSocket::SocketState QWebSocketPrivate::state() const
{
    return m_socketState;
}
#endif  // !defined(Q_OS_LINUX)

//  from ../qtwebsockets/src/websockets/qwebsocketframe.cpp, line 50, taken by hand
inline quint64 QWebSocketFrame::maxFrameSize()
{
    return MAX_FRAME_SIZE_IN_BYTES;
}

//  from ../qtwebsockets/src/websockets/qwebsocketframe.cpp, line 33, taken by hand
inline void QWebSocketFrame::setMaxAllowedFrameSize(quint64 maxAllowedFrameSize)
{
    if (maxAllowedFrameSize <= maxFrameSize())
        m_maxAllowedFrameSize = maxAllowedFrameSize;
}

//  from ../qtwebsockets/src/websockets/qwebsocketframe.cpp, line 42, taken by hand
inline quint64 QWebSocketFrame::maxAllowedFrameSize() const
{
    return m_maxAllowedFrameSize;
}

//  from ../qtwebsockets/src/websockets/qwebsocketdataprocessor.cpp, line 106, taken by hand
inline quint64 QWebSocketDataProcessor::maxFrameSize()
{
   return QWebSocketFrame::maxFrameSize();
}

//  from ../qtwebsockets/src/websockets/qwebsocketdataprocessor.cpp, line 98, taken by hand
inline quint64 QWebSocketDataProcessor::maxMessageSize()
{
    return MAX_MESSAGE_SIZE_IN_BYTES;   //COV_NF_LINE
}

//  from ../qtwebsockets/src/websockets/qwebsocketdataprocessor.cpp, line 68, taken by hand
inline void QWebSocketDataProcessor::setMaxAllowedFrameSize(quint64 maxAllowedFrameSize)
{
    frame.setMaxAllowedFrameSize(maxAllowedFrameSize);
}

//  from ../qtwebsockets/src/websockets/qwebsocketdataprocessor.cpp, line 81, taken by hand
inline void QWebSocketDataProcessor::setMaxAllowedMessageSize(quint64 maxAllowedMessageSize)
{
    if (maxAllowedMessageSize <= maxMessageSize())
        m_maxAllowedMessageSize = maxAllowedMessageSize;
}

//  from ../qtwebsockets/src/websockets/qwebsocketdataprocessor.cpp, line 73, taken by hand
inline quint64 QWebSocketDataProcessor::maxAllowedFrameSize() const
{
    return frame.maxAllowedFrameSize();
}

//  from ../qtwebsockets/src/websockets/qwebsocketdataprocessor.cpp, line 90, taken by hand
inline quint64 QWebSocketDataProcessor::maxAllowedMessageSize() const
{
    return m_maxAllowedMessageSize;
}

//  -----------------------------------------------------------------------

//  void QWebSocketPrivate::ping(const QByteArray &payload)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QWebSocketPrivate4pingERK10QByteArray(
    QWebSocketPrivate *self,
    const QByteArray *payload) {
  self->ping(*payload);
}

#if defined(Q_OS_LINUX)
//  void QWebSocketPrivate::processHandshake(QTcpSocket *pSocket)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QWebSocketPrivate16processHandshakeEP10QTcpSocket(
    QWebSocketPrivate *self,
    QTcpSocket *pSocket) {
  self->processHandshake(pSocket);
}
#endif  // defined(Q_OS_LINUX)

//  qint64 QWebSocketPrivate::doWriteFrames(const QByteArray &data, bool
//      isBinary)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN17QWebSocketPrivate13doWriteFramesERK10QByteArrayb(
    QWebSocketPrivate *self,
    const QByteArray *data,
    bool isBinary) {
  return self->doWriteFrames(*data, isBinary);
}

//  void QWebSocketPrivate::releaseConnections(const QTcpSocket *pTcpSocket)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QWebSocketPrivate18releaseConnectionsEPK10QTcpSocket(
    QWebSocketPrivate *self,
    const QTcpSocket *pTcpSocket) {
  self->releaseConnections(pTcpSocket);
}

//  QByteArray QWebSocketPrivate::getFrameHeader(QWebSocketProtocol::OpCode
//      opCode, quint64 payloadLength, quint32 maskingKey, bool lastFrame)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN17QWebSocketPrivate14getFrameHeaderEN18QWebSocketProtocol6OpCodeEyjb(
    QWebSocketPrivate *self,
    QWebSocketProtocol::OpCode opCode,
    quint64 payloadLength,
    quint32 maskingKey,
    bool lastFrame) {
  return new QByteArray(
      self->getFrameHeader(
          opCode,
          payloadLength,
          maskingKey,
          lastFrame));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWebSocketPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWebSocketPrivate() {
  return new QMetaType(QMetaType::fromType<QWebSocketPrivate>());
}
