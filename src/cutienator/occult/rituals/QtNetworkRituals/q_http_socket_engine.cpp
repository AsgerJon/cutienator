//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qhttpsocketengine_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qhttpsocketengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/qnetworkproxy.h>
#include <QtNetwork/qhostaddress.h>
#include <QtCore/qstring.h>
#include <QtNetwork/qnetworkinterface.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qnetworkdatagram_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdeadlinetimer.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qhttpsocketengine_p.h>
#include <QtNetwork/qtcpsocket.h>
#include <QtNetwork/qhostaddress.h>
#include <QtCore/qurl.h>
#include <QtNetwork/private/qhttpnetworkreply_p.h>
#include <QtCore/private/qiodevice_p.h>
#include <QtCore/qdeadlinetimer.h>
#include <QtNetwork/qnetworkinterface.h>
#if !defined(QT_NO_NETWORKPROXY)
#include <QtCore/qdebug.h>
#endif
#include <QtNetwork/private/qabstractsocketengine_p.h>
#include <QtNetwork/private/qnativesocketengine_p.h>
#include <QtCore/qmutex.h>
#include <QtNetwork/qnetworkproxy.h>
#include <QtNetwork/private/qhttpnetworkreply_p.h>
#include <QtNetwork/private/qhttpnetworkconnection_p.h>
#ifndef QT_NO_SSL
#    include <QtNetwork/qsslkey.h>
#    include <QtNetwork/qsslcipher.h>
#    include <QtNetwork/qsslconfiguration.h>
#endif
#include <QtNetwork/private/qdecompresshelper_p.h>
#include <QtNetwork/private/qhttpnetworkheader_p.h>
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

//  from src/network/socket/qhttpsocketengine.cpp, line 505, as _ZN17QHttpSocketEngine26slotSocketReadNotificationEv
#if !defined(QT_NO_NETWORKPROXY)
inline void QHttpSocketEngine::slotSocketReadNotification()
{
    Q_D(QHttpSocketEngine);
    if (d->state != Connected && d->socket->bytesAvailable() == 0)
        return;

    if (d->state == Connected) {
        // Forward as a read notification.
        if (d->readNotificationEnabled)
            emitReadNotification();
        return;
    }

    if (d->state == ConnectSent) {
        d->reply->d_func()->state = QHttpNetworkReplyPrivate::NothingDoneState;
        d->state = ReadResponseHeader;
    }

    if (d->state == ReadResponseHeader) {
        bool ok = readHttpHeader();
        if (!ok) {
            // protocol error, this isn't HTTP
            d->socket->close();
            setState(QAbstractSocket::UnconnectedState);
            setError(QAbstractSocket::ProxyProtocolError, tr("Did not receive HTTP response from proxy"));
            emitConnectionNotification();
            return;
        }
        if (d->state == ReadResponseHeader)
            return; // readHttpHeader() was not done yet, need to wait for more header data
    }

    if (d->state == ReadResponseContent) {
        qint64 skipped = d->socket->skip(d->pendingResponseData);
        if (skipped == -1) {
            d->socket->disconnectFromHost();
            emitWriteNotification();
            return;
        }
        d->pendingResponseData -= uint(skipped);
        if (d->pendingResponseData > 0)
            return;
        if (d->reply->statusCode() == 407)
            d->state = SendAuthentication;
    }

    int statusCode = d->reply->statusCode();
    QAuthenticatorPrivate *priv = nullptr;
    if (statusCode == 200) {
        d->state = Connected;
        setLocalAddress(d->socket->localAddress());
        setLocalPort(d->socket->localPort());
        d->inboundStreamCount = d->outboundStreamCount = 1;
        setState(QAbstractSocket::ConnectedState);
        d->authenticator.detach();
        priv = QAuthenticatorPrivate::getPrivate(d->authenticator);
        priv->hasFailed = false;
    } else if (statusCode == 407) {
        if (d->authenticator.isNull())
            d->authenticator.detach();
        priv = QAuthenticatorPrivate::getPrivate(d->authenticator);

        const auto headers = d->reply->header();
        priv->parseHttpResponse(headers, true, d->proxy.hostName());

        if (priv->phase == QAuthenticatorPrivate::Invalid) {
            // problem parsing the reply
            d->socket->close();
            setState(QAbstractSocket::UnconnectedState);
            setError(QAbstractSocket::ProxyProtocolError, tr("Error parsing authentication request from proxy"));
            emitConnectionNotification();
            return;
        }

        if (priv->phase == QAuthenticatorPrivate::Done
            || (priv->phase == QAuthenticatorPrivate::Start
                && (priv->method == QAuthenticatorPrivate::Ntlm
                    || priv->method == QAuthenticatorPrivate::Negotiate))) {
            if (priv->phase == QAuthenticatorPrivate::Start)
                priv->phase = QAuthenticatorPrivate::Phase1;
            bool credentialsWasSent = d->credentialsSent;
            if (d->credentialsSent) {
                // Remember that (e.g.) NTLM is two-phase, so only reset when the authentication is
                // not currently in progress. 407 response again means the provided
                // username/password were invalid.
                d->authenticator.detach();
                priv = QAuthenticatorPrivate::getPrivate(d->authenticator);
                priv->hasFailed = true;
                d->credentialsSent = false;
                priv->phase = QAuthenticatorPrivate::Done;
            }
            if ((priv->method != QAuthenticatorPrivate::Ntlm
                 && priv->method != QAuthenticatorPrivate::Negotiate)
                || credentialsWasSent)
                proxyAuthenticationRequired(d->proxy, &d->authenticator);
        }

        bool willClose;
        QByteArray proxyConnectionHeader = d->reply->headerField("Proxy-Connection");
        // Although most proxies use the unofficial Proxy-Connection header, the Connection header
        // from http spec is also allowed.
        if (proxyConnectionHeader.isEmpty())
            proxyConnectionHeader = d->reply->headerField("Connection");
        if (proxyConnectionHeader.compare("close", Qt::CaseInsensitive) == 0) {
            willClose = true;
        } else if (proxyConnectionHeader.compare("keep-alive", Qt::CaseInsensitive) == 0) {
            willClose = false;
        } else {
            // no Proxy-Connection header, so use the default
            // HTTP 1.1's default behaviour is to keep persistent connections
            // HTTP 1.0 or earlier, so we expect the server to close
            willClose = (d->reply->majorVersion() * 0x100 + d->reply->minorVersion()) <= 0x0100;
        }

        if (willClose) {
            // the server will disconnect, so let's avoid receiving an error
            // especially since the signal below may trigger a new event loop
            d->socket->disconnectFromHost();
            d->socket->readAll();
            //We're done with the reply and need to reset it for the next connection
            delete d->reply;
            d->reply = new QHttpNetworkReply(QUrl(), this);
        }

        if (priv->phase == QAuthenticatorPrivate::Done) {
            d->authenticator = QAuthenticator();
            setError(QAbstractSocket::ProxyAuthenticationRequiredError, tr("Authentication required"));
            d->socket->disconnectFromHost();
        } else {
            // close the connection if it isn't already and reconnect using the chosen authentication method
            d->state = SendAuthentication;
            if (willClose) {
                d->socket->connectToHost(d->proxy.hostName(), d->proxy.port());
            } else {
                // send the HTTP CONNECT again
                slotSocketConnected();
            }
            return;
        }
    } else {
        d->socket->close();
        setState(QAbstractSocket::UnconnectedState);
        if (statusCode == 403 || statusCode == 405) {
            // 403 Forbidden
            // 405 Method Not Allowed
            setError(QAbstractSocket::SocketAccessError, tr("Proxy denied connection"));
        } else if (statusCode == 404) {
            // 404 Not Found: host lookup error
            setError(QAbstractSocket::HostNotFoundError, QAbstractSocket::tr("Host not found"));
        } else if (statusCode == 503) {
            // 503 Service Unavailable: Connection Refused
            setError(QAbstractSocket::ConnectionRefusedError, QAbstractSocket::tr("Connection refused"));
        } else {
            // Some other reply
            //qWarning("UNEXPECTED RESPONSE: [%s]", responseHeader.toString().toLatin1().data());
            setError(QAbstractSocket::ProxyProtocolError, tr("Error communicating with HTTP proxy"));
        }
    }

    // The handshake is done; notify that we're connected (or failed to connect)
    emitConnectionNotification();
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qabstractsocketengine.cpp, line 164, as _ZN21QAbstractSocketEngine8setStateEN15QAbstractSocket11SocketStateE
inline void QAbstractSocketEngine::setState(QAbstractSocket::SocketState state)
{
    d_func()->socketState = state;
}

//  from src/network/access/qhttpnetworkreply.cpp, line 436, as _ZN24QHttpNetworkReplyPrivate10readHeaderEP9QIODevice
inline qint64 QHttpNetworkReplyPrivate::readHeader(QIODevice *socket)
{
    if (fragment.isEmpty()) {
        // according to http://dev.opera.com/articles/view/mama-http-headers/ the average size of the header
        // block is 381 bytes.
        // reserve bytes. This is better than always append() which reallocs the byte array.
        fragment.reserve(512);
    }

    qint64 bytes = 0;
    char c = 0;
    bool allHeaders = false;
    qint64 haveRead = 0;
    do {
        haveRead = socket->read(&c, 1);
        if (haveRead == 0) {
            // read more later
            break;
        } else if (haveRead == -1) {
            // connection broke down
            return -1;
        } else {
            fragment.append(c);
            bytes++;

            if (c == '\n') {
                // check for possible header endings. As per HTTP rfc,
                // the header endings will be marked by CRLFCRLF. But
                // we will allow CRLFCRLF, CRLFLF, LFCRLF, LFLF
                if (fragment.endsWith("\n\r\n")
                    || fragment.endsWith("\n\n"))
                    allHeaders = true;

                // there is another case: We have no headers. Then the fragment equals just the line ending
                if ((fragment.size() == 2 && fragment.endsWith("\r\n"))
                    || (fragment.size() == 1 && fragment.endsWith("\n")))
                    allHeaders = true;
            }
        }
    } while (!allHeaders && haveRead > 0);

    // we received all headers now parse them
    if (allHeaders) {
        parseHeader(fragment);
        state = ReadingDataState;
        fragment.clear(); // next fragment
        bodyLength = contentLength(); // cache the length

        // cache isChunked() since it is called often
        chunkedTransferEncoding = headerField("transfer-encoding").toLower().contains("chunked");

        // cache isConnectionCloseEnabled since it is called often
        QByteArray connectionHeaderField = headerField("connection");
        // check for explicit indication of close or the implicit connection close of HTTP/1.0
        connectionCloseEnabled = (connectionHeaderField.toLower().contains("close") ||
            headerField("proxy-connection").toLower().contains("close")) ||
            (parser.getMajorVersion() == 1 && parser.getMinorVersion() == 0 &&
            (connectionHeaderField.isEmpty() && !headerField("proxy-connection").toLower().contains("keep-alive")));
    }
    return bytes;
}

//  from src/network/access/qhttpnetworkreply.cpp, line 382, as _ZN24QHttpNetworkReplyPrivate10readStatusEP9QIODevice
inline qint64 QHttpNetworkReplyPrivate::readStatus(QIODevice *socket)
{
    if (fragment.isEmpty()) {
        // reserve bytes for the status line. This is better than always append() which reallocs the byte array
        fragment.reserve(32);
    }

    qint64 bytes = 0;
    char c;
    qint64 haveRead = 0;

    do {
        haveRead = socket->read(&c, 1);
        if (haveRead == -1)
            return -1; // unexpected EOF
        else if (haveRead == 0)
            break; // read more later
        else if (haveRead == 1 && fragment.size() == 0 && (c == 11 || c == '\n' || c == '\r' || c == ' ' || c == 31))
            continue; // Ignore all whitespace that was trailing froma previous request on that socket

        bytes++;

        // allow both CRLF & LF (only) line endings
        if (c == '\n') {
            // remove the CR at the end
            if (fragment.endsWith('\r')) {
                fragment.truncate(fragment.size()-1);
            }
            bool ok = parseStatus(fragment);
            state = ReadingHeaderState;
            fragment.clear();
            if (!ok) {
                return -1;
            }
            break;
        } else {
            fragment.append(c);
        }

        // is this a valid reply?
        if (fragment.size() == 5 && !fragment.startsWith("HTTP/")) {
            fragment.clear();
            return -1;
        }
    } while (haveRead == 1);

    return bytes;
}

//  from src/network/access/qhttpnetworkreply.cpp, line 329, as _ZN24QHttpNetworkReplyPrivate25clearHttpLayerInformationEv
inline void QHttpNetworkReplyPrivate::clearHttpLayerInformation()
{
    state = NothingDoneState;
    bodyLength = 0;
    contentRead = 0;
    totalProgress = 0;
    currentChunkSize = 0;
    currentChunkRead = 0;
    lastChunkRead = false;
    connectionCloseEnabled = true;
    parser.clear();
}

//  from src/network/socket/qhttpsocketengine.cpp, line 87, as _ZNK17QHttpSocketEngine16socketDescriptorEv
#if !defined(QT_NO_NETWORKPROXY)
inline qintptr QHttpSocketEngine::socketDescriptor() const
{
    Q_D(const QHttpSocketEngine);
    return d->socket ? d->socket->socketDescriptor() : -1;
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 93, as _ZNK17QHttpSocketEngine7isValidEv
#if !defined(QT_NO_NETWORKPROXY)
inline bool QHttpSocketEngine::isValid() const
{
    Q_D(const QHttpSocketEngine);
    return d->socket;
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 131, as _ZN17QHttpSocketEngine13connectToHostERK12QHostAddresst
#if !defined(QT_NO_NETWORKPROXY)
inline bool QHttpSocketEngine::connectToHost(const QHostAddress &address, quint16 port)
{
    Q_D(QHttpSocketEngine);

    setPeerAddress(address);
    setPeerPort(port);
    d->peerName.clear();

    return connectInternal();
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 142, as _ZN17QHttpSocketEngine19connectToHostByNameERK7QStringt
#if !defined(QT_NO_NETWORKPROXY)
inline bool QHttpSocketEngine::connectToHostByName(const QString &hostname, quint16 port)
{
    Q_D(QHttpSocketEngine);

    setPeerAddress(QHostAddress());
    setPeerPort(port);
    d->peerName = hostname;

    return connectInternal();
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 153, as _ZN17QHttpSocketEngine4bindERK12QHostAddresst
#if !defined(QT_NO_NETWORKPROXY)
inline bool QHttpSocketEngine::bind(const QHostAddress &, quint16)
{
    qWarning("Operation is not supported");
    setError(QAbstractSocket::UnsupportedSocketOperationError, "Unsupported socket operation"_L1);
    return false;
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 160, as _ZN17QHttpSocketEngine6listenEi
#if !defined(QT_NO_NETWORKPROXY)
inline bool QHttpSocketEngine::listen(int backlog)
{
    Q_UNUSED(backlog);
    qWarning("Operation is not supported");
    setError(QAbstractSocket::UnsupportedSocketOperationError, "Unsupported socket operation"_L1);
    return false;
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 168, as _ZN17QHttpSocketEngine6acceptEv
#if !defined(QT_NO_NETWORKPROXY)
inline qintptr QHttpSocketEngine::accept()
{
    qWarning("Operation is not supported");
    setError(QAbstractSocket::UnsupportedSocketOperationError, "Unsupported socket operation"_L1);
    return -1;
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 175, as _ZN17QHttpSocketEngine5closeEv
#if !defined(QT_NO_NETWORKPROXY)
inline void QHttpSocketEngine::close()
{
    Q_D(QHttpSocketEngine);
    if (d->socket) {
        d->socket->close();
        delete d->socket;
        d->socket = nullptr;
    }
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 185, as _ZNK17QHttpSocketEngine14bytesAvailableEv
#if !defined(QT_NO_NETWORKPROXY)
inline qint64 QHttpSocketEngine::bytesAvailable() const
{
    Q_D(const QHttpSocketEngine);
    return d->socket ? d->socket->bytesAvailable() : 0;
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 191, as _ZN17QHttpSocketEngine4readEPcx
#if !defined(QT_NO_NETWORKPROXY)
inline qint64 QHttpSocketEngine::read(char *data, qint64 maxlen)
{
    Q_D(QHttpSocketEngine);
    qint64 bytesRead = d->socket->read(data, maxlen);

    if (d->socket->state() == QAbstractSocket::UnconnectedState
        && d->socket->bytesAvailable() == 0) {
        emitReadNotification();
    }

    if (bytesRead == -1) {
        // If nothing has been read so far, and the direct socket read
        // failed, return the socket's error. Otherwise, fall through and
        // return as much as we read so far.
        close();
        setError(QAbstractSocket::RemoteHostClosedError, "Remote host closed"_L1);
        setState(QAbstractSocket::UnconnectedState);
        return -1;
    }
    return bytesRead;
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 221, as _ZN17QHttpSocketEngine18joinMulticastGroupERK12QHostAddressRK17QNetworkInterface
#if !defined(QT_NO_NETWORKPROXY)
#if !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_NETWORKINTERFACE)
inline bool QHttpSocketEngine::joinMulticastGroup(const QHostAddress &,
                                           const QNetworkInterface &)
{
    qWarning("Operation is not supported");
    setError(QAbstractSocket::UnsupportedSocketOperationError, "Unsupported socket operation"_L1);
    return false;
}
#endif  // !defined(QT_NO_NETWORKINTERFACE)
#endif  // !defined(QT_NO_UDPSOCKET)
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 229, as _ZN17QHttpSocketEngine19leaveMulticastGroupERK12QHostAddressRK17QNetworkInterface
#if !defined(QT_NO_NETWORKPROXY)
#if !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_NETWORKINTERFACE)
inline bool QHttpSocketEngine::leaveMulticastGroup(const QHostAddress &,
                                            const QNetworkInterface &)
{
    qWarning("Operation is not supported");
    setError(QAbstractSocket::UnsupportedSocketOperationError, "Unsupported socket operation"_L1);
    return false;
}
#endif  // !defined(QT_NO_NETWORKINTERFACE)
#endif  // !defined(QT_NO_UDPSOCKET)
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 237, as _ZNK17QHttpSocketEngine18multicastInterfaceEv
#if !defined(QT_NO_NETWORKPROXY)
#if !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_NETWORKINTERFACE)
inline QNetworkInterface QHttpSocketEngine::multicastInterface() const
{
    return QNetworkInterface();
}
#endif  // !defined(QT_NO_NETWORKINTERFACE)
#endif  // !defined(QT_NO_UDPSOCKET)
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 242, as _ZN17QHttpSocketEngine21setMulticastInterfaceERK17QNetworkInterface
#if !defined(QT_NO_NETWORKPROXY)
#if !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_NETWORKINTERFACE)
inline bool QHttpSocketEngine::setMulticastInterface(const QNetworkInterface &)
{
    qWarning("Operation is not supported");
    setError(QAbstractSocket::UnsupportedSocketOperationError, "Unsupported socket operation"_L1);
    return false;
}
#endif  // !defined(QT_NO_NETWORKINTERFACE)
#endif  // !defined(QT_NO_UDPSOCKET)
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 250, as _ZNK17QHttpSocketEngine19hasPendingDatagramsEv
#if !defined(QT_NO_NETWORKPROXY)
#if !defined(QT_NO_UDPSOCKET)
inline bool QHttpSocketEngine::hasPendingDatagrams() const
{
    qWarning("Operation is not supported");
    return false;
}
#endif  // !defined(QT_NO_UDPSOCKET)
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 256, as _ZNK17QHttpSocketEngine19pendingDatagramSizeEv
#if !defined(QT_NO_NETWORKPROXY)
#if !defined(QT_NO_UDPSOCKET)
inline qint64 QHttpSocketEngine::pendingDatagramSize() const
{
    qWarning("Operation is not supported");
    return -1;
}
#endif  // !defined(QT_NO_UDPSOCKET)
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 263, as _ZN17QHttpSocketEngine12readDatagramEPcxP15QIpPacketHeader6QFlagsIN21QAbstractSocketEngine18PacketHeaderOptionEE
#if !defined(QT_NO_NETWORKPROXY)
inline qint64 QHttpSocketEngine::readDatagram(char *, qint64, QIpPacketHeader *, PacketHeaderOptions)
{
    qWarning("Operation is not supported");
    setError(QAbstractSocket::UnsupportedSocketOperationError, "Unsupported socket operation"_L1);
    return -1;
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 277, as _ZNK17QHttpSocketEngine12bytesToWriteEv
#if !defined(QT_NO_NETWORKPROXY)
inline qint64 QHttpSocketEngine::bytesToWrite() const
{
    Q_D(const QHttpSocketEngine);
    if (d->socket) {
        return d->socket->bytesToWrite();
    } else {
        return 0;
    }
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 287, as _ZNK17QHttpSocketEngine6optionEN21QAbstractSocketEngine12SocketOptionE
#if !defined(QT_NO_NETWORKPROXY)
inline int QHttpSocketEngine::option(SocketOption option) const
{
    Q_D(const QHttpSocketEngine);
    if (d->socket) {
        // convert the enum and call the real socket
        if (option == QAbstractSocketEngine::LowDelayOption)
            return d->socket->socketOption(QAbstractSocket::LowDelayOption).toInt();
        if (option == QAbstractSocketEngine::KeepAliveOption)
            return d->socket->socketOption(QAbstractSocket::KeepAliveOption).toInt();
    }
    return -1;
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 300, as _ZN17QHttpSocketEngine9setOptionEN21QAbstractSocketEngine12SocketOptionEi
#if !defined(QT_NO_NETWORKPROXY)
inline bool QHttpSocketEngine::setOption(SocketOption option, int value)
{
    Q_D(QHttpSocketEngine);
    if (d->socket) {
        // convert the enum and call the real socket
        if (option == QAbstractSocketEngine::LowDelayOption)
            d->socket->setSocketOption(QAbstractSocket::LowDelayOption, value);
        if (option == QAbstractSocketEngine::KeepAliveOption)
            d->socket->setSocketOption(QAbstractSocket::KeepAliveOption, value);
        return true;
    }
    return false;
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 406, as _ZNK17QHttpSocketEngine25isReadNotificationEnabledEv
#if !defined(QT_NO_NETWORKPROXY)
inline bool QHttpSocketEngine::isReadNotificationEnabled() const
{
    Q_D(const QHttpSocketEngine);
    return d->readNotificationEnabled;
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 412, as _ZN17QHttpSocketEngine26setReadNotificationEnabledEb
#if !defined(QT_NO_NETWORKPROXY)
inline void QHttpSocketEngine::setReadNotificationEnabled(bool enable)
{
    Q_D(QHttpSocketEngine);
    if (d->readNotificationEnabled == enable) {
        // When already enabled, we still need to check for
        // buffered data. The inner socket may have data in its user-space
        // buffer that won't trigger a new OS-level read notification.
        // Without this check, partial reads leave data stranded forever.
        if (enable && bytesAvailable() > 0)
            emitReadNotification();
        return;
    }

    d->readNotificationEnabled = enable;
    if (enable) {
        // Enabling read notification can trigger a notification.
        if (bytesAvailable()) {
            slotSocketReadNotification();
        } else if (d->socket && d->socket->state() == QAbstractSocket::UnconnectedState) {
            emitReadNotification();
        }
    }
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 436, as _ZNK17QHttpSocketEngine26isWriteNotificationEnabledEv
#if !defined(QT_NO_NETWORKPROXY)
inline bool QHttpSocketEngine::isWriteNotificationEnabled() const
{
    Q_D(const QHttpSocketEngine);
    return d->writeNotificationEnabled;
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 442, as _ZN17QHttpSocketEngine27setWriteNotificationEnabledEb
#if !defined(QT_NO_NETWORKPROXY)
inline void QHttpSocketEngine::setWriteNotificationEnabled(bool enable)
{
    Q_D(QHttpSocketEngine);
    d->writeNotificationEnabled = enable;
    if (enable && d->state == Connected && d->socket->state() == QAbstractSocket::ConnectedState)
        QMetaObject::invokeMethod(this, "writeNotification", Qt::QueuedConnection);
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 450, as _ZNK17QHttpSocketEngine30isExceptionNotificationEnabledEv
#if !defined(QT_NO_NETWORKPROXY)
inline bool QHttpSocketEngine::isExceptionNotificationEnabled() const
{
    Q_D(const QHttpSocketEngine);
    return d->exceptNotificationEnabled;
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 456, as _ZN17QHttpSocketEngine31setExceptionNotificationEnabledEb
#if !defined(QT_NO_NETWORKPROXY)
inline void QHttpSocketEngine::setExceptionNotificationEnabled(bool enable)
{
    Q_D(QHttpSocketEngine);
    d->exceptNotificationEnabled = enable;
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/access/qhttpnetworkreply.cpp, line 498, as _ZN24QHttpNetworkReplyPrivate11parseHeaderE14QByteArrayView
inline void QHttpNetworkReplyPrivate::parseHeader(QByteArrayView header)
{
    parser.parseHeaders(header);
}

//  from src/network/access/qhttpnetworkreply.cpp, line 431, as _ZN24QHttpNetworkReplyPrivate11parseStatusE14QByteArrayView
inline bool QHttpNetworkReplyPrivate::parseStatus(QByteArrayView status)
{
    return parser.parseStatus(status);
}

//  from src/network/access/qhttpnetworkheader.cpp, line 34, as _ZNK25QHttpNetworkHeaderPrivate11headerFieldE14QByteArrayViewRK10QByteArray
inline QByteArray QHttpNetworkHeaderPrivate::headerField(QByteArrayView name, const QByteArray &defaultValue) const
{
    QList<QByteArray> allValues = headerFieldValues(name);
    if (allValues.isEmpty())
        return defaultValue;
    else
        return allValues.join(", ");
}

//  from src/network/access/qhttpnetworkheader.cpp, line 17, as _ZNK25QHttpNetworkHeaderPrivate13contentLengthEv
inline qint64 QHttpNetworkHeaderPrivate::contentLength() const
{
    bool ok = false;
    // We are not using the headerField() method here because servers might send us multiple content-length
    // headers which is crap (see QTBUG-15311). Therefore just take the first content-length header field.
    QByteArray value = parser.firstHeaderField("content-length");
    qint64 length = value.toULongLong(&ok);
    if (ok)
        return length;
    return -1; // the header field is not set
}

//  from src/network/socket/qabstractsocketengine.cpp, line 108, as _ZNK21QAbstractSocketEngine8setErrorEN15QAbstractSocket11SocketErrorERK7QString
inline void QAbstractSocketEngine::setError(QAbstractSocket::SocketError error, const QString &errorString) const
{
    Q_D(const QAbstractSocketEngine);
    d->socketError = error;
    d->socketErrorString = errorString;
}

//  from src/network/access/qhttpnetworkheader.cpp, line 43, as _ZNK25QHttpNetworkHeaderPrivate17headerFieldValuesE14QByteArrayView
inline QList<QByteArray> QHttpNetworkHeaderPrivate::headerFieldValues(QByteArrayView name) const
{
    return parser.headerFieldValues(name);
}

//  from src/network/socket/qhttpsocketengine.cpp, line 28, as _ZN17QHttpSocketEngineD1Ev
#if !defined(QT_NO_NETWORKPROXY)
inline QHttpSocketEngine::~QHttpSocketEngine()
{
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 75, as _ZN17QHttpSocketEngine8setProxyERK13QNetworkProxy
#if !defined(QT_NO_NETWORKPROXY)
inline void QHttpSocketEngine::setProxy(const QNetworkProxy &proxy)
{
    Q_D(QHttpSocketEngine);
    d->proxy = proxy;
    QString user = proxy.user();
    if (!user.isEmpty())
        d->authenticator.setUser(user);
    QString password = proxy.password();
    if (!password.isEmpty())
        d->authenticator.setPassword(password);
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 394, as _ZNK17QHttpSocketEngine24waitForProtocolHandshakeE14QDeadlineTimer
#if !defined(QT_NO_NETWORKPROXY)
inline void QHttpSocketEngine::waitForProtocolHandshake(QDeadlineTimer deadline) const
{
    Q_D(const QHttpSocketEngine);

    // If we're not connected yet, wait until we are (and until bytes have
    // been received, i.e. the socket has connected, we have sent the
    // greeting, and then received the response), or until an error occurs.
    while (d->state != Connected && d->socket->waitForReadyRead(deadline.remainingTime())) {
        // Loop while the protocol handshake is taking place.
    }
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 768, as _ZN17QHttpSocketEngine20emitReadNotificationEv
#if !defined(QT_NO_NETWORKPROXY)
inline void QHttpSocketEngine::emitReadNotification()
{
    Q_D(QHttpSocketEngine);
    // if there is a connection notification pending we have to emit the readNotification
    // in case there is connection error. This is only needed for Windows, but it does not
    // hurt in other cases.
    if ((d->readNotificationEnabled && !d->readNotificationPending) || d->connectionNotificationPending) {
        d->readNotificationPending = true;
        QMetaObject::invokeMethod(this, "emitPendingReadNotification", Qt::QueuedConnection);
    }
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 780, as _ZN17QHttpSocketEngine21emitWriteNotificationEv
#if !defined(QT_NO_NETWORKPROXY)
inline void QHttpSocketEngine::emitWriteNotification()
{
    Q_D(QHttpSocketEngine);
    if (d->writeNotificationEnabled && !d->writeNotificationPending) {
        d->writeNotificationPending = true;
        QMetaObject::invokeMethod(this, "emitPendingWriteNotification", Qt::QueuedConnection);
    }
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 789, as _ZN17QHttpSocketEngine26emitConnectionNotificationEv
#if !defined(QT_NO_NETWORKPROXY)
inline void QHttpSocketEngine::emitConnectionNotification()
{
    Q_D(QHttpSocketEngine);
    if (!d->connectionNotificationPending) {
        d->connectionNotificationPending = true;
        QMetaObject::invokeMethod(this, "emitPendingConnectionNotification", Qt::QueuedConnection);
    }
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 668, as _ZN17QHttpSocketEngine14readHttpHeaderEv
#if !defined(QT_NO_NETWORKPROXY)
inline bool QHttpSocketEngine::readHttpHeader()
{
    Q_D(QHttpSocketEngine);

    if (d->state != ReadResponseHeader)
        return false;

    bool ok = true;
    if (d->reply->d_func()->state == QHttpNetworkReplyPrivate::NothingDoneState) {
        // do not keep old content sizes, status etc. around
        d->reply->d_func()->clearHttpLayerInformation();
        d->reply->d_func()->state = QHttpNetworkReplyPrivate::ReadingStatusState;
    }
    if (d->reply->d_func()->state == QHttpNetworkReplyPrivate::ReadingStatusState) {
        ok = d->reply->d_func()->readStatus(d->socket) != -1;
        if (ok && d->reply->d_func()->state == QHttpNetworkReplyPrivate::ReadingStatusState)
            return true; //Not done parsing headers yet, wait for more data
    }
    if (ok && d->reply->d_func()->state == QHttpNetworkReplyPrivate::ReadingHeaderState) {
        ok = d->reply->d_func()->readHeader(d->socket) != -1;
        if (ok && d->reply->d_func()->state == QHttpNetworkReplyPrivate::ReadingHeaderState)
            return true; //Not done parsing headers yet, wait for more data
    }
    if (ok) {
        bool contentLengthOk;
        int contentLength = d->reply->headerField("Content-Length").toInt(&contentLengthOk);
        if (contentLengthOk && contentLength > 0)
            d->pendingResponseData = contentLength;
        d->state = ReadResponseContent; // we are done reading the header
    }
    return ok;
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 32, as _ZN17QHttpSocketEngine10initializeEN15QAbstractSocket10SocketTypeENS0_20NetworkLayerProtocolE
#if !defined(QT_NO_NETWORKPROXY)
inline bool QHttpSocketEngine::initialize(QAbstractSocket::SocketType type, QAbstractSocket::NetworkLayerProtocol protocol)
{
    Q_D(QHttpSocketEngine);
    if (type != QAbstractSocket::TcpSocket)
        return false;

    setProtocol(protocol);
    setSocketType(type);
    d->socket = new QTcpSocket(this);
    d->reply = new QHttpNetworkReply(QUrl(), this);

    // Explicitly disable proxying on the proxy socket itself to avoid
    // unwanted recursion.
    d->socket->setProxy(QNetworkProxy::NoProxy);

    // Intercept all the signals.
    connect(d->socket, SIGNAL(connected()),
            this, SLOT(slotSocketConnected()),
            Qt::DirectConnection);
    connect(d->socket, SIGNAL(disconnected()),
            this, SLOT(slotSocketDisconnected()),
            Qt::DirectConnection);
    connect(d->socket, SIGNAL(readyRead()),
            this, SLOT(slotSocketReadNotification()),
            Qt::DirectConnection);
    connect(d->socket, SIGNAL(bytesWritten(qint64)),
            this, SLOT(slotSocketBytesWritten()),
            Qt::DirectConnection);
    connect(d->socket, SIGNAL(errorOccurred(QAbstractSocket::SocketError)),
            this, SLOT(slotSocketError(QAbstractSocket::SocketError)),
            Qt::DirectConnection);
    connect(d->socket, SIGNAL(stateChanged(QAbstractSocket::SocketState)),
            this, SLOT(slotSocketStateChanged(QAbstractSocket::SocketState)),
            Qt::DirectConnection);

    return true;
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 70, as _ZN17QHttpSocketEngine10initializeExN15QAbstractSocket11SocketStateE
#if !defined(QT_NO_NETWORKPROXY)
inline bool QHttpSocketEngine::initialize(qintptr, QAbstractSocket::SocketState)
{
    return false;
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qabstractsocketengine.cpp, line 184, as _ZN21QAbstractSocketEngine11setProtocolEN15QAbstractSocket20NetworkLayerProtocolE
inline void QAbstractSocketEngine::setProtocol(QAbstractSocket::NetworkLayerProtocol protocol)
{
    d_func()->socketProtocol = protocol;
}

//  from src/network/socket/qabstractsocketengine.cpp, line 174, as _ZN21QAbstractSocketEngine13setSocketTypeEN15QAbstractSocket10SocketTypeE
inline void QAbstractSocketEngine::setSocketType(QAbstractSocket::SocketType socketType)
{
    d_func()->socketType = socketType;
}

//  from src/network/socket/qhttpsocketengine.cpp, line 213, as _ZN17QHttpSocketEngine5writeEPKcx
#if !defined(QT_NO_NETWORKPROXY)
inline qint64 QHttpSocketEngine::write(const char *data, qint64 len)
{
    Q_D(QHttpSocketEngine);
    return d->socket->write(data, len);
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 270, as _ZN17QHttpSocketEngine13writeDatagramEPKcxRK15QIpPacketHeader
#if !defined(QT_NO_NETWORKPROXY)
inline qint64 QHttpSocketEngine::writeDatagram(const char *, qint64, const QIpPacketHeader &)
{
    qWarning("Operation is not supported");
    setError(QAbstractSocket::UnsupportedSocketOperationError, "Unsupported socket operation"_L1);
    return -1;
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 314, as _ZN17QHttpSocketEngine11waitForReadE14QDeadlineTimerPb
#if !defined(QT_NO_NETWORKPROXY)
inline bool QHttpSocketEngine::waitForRead(QDeadlineTimer deadline, bool *timedOut)
{
    Q_D(const QHttpSocketEngine);

    if (!d->socket || d->socket->state() == QAbstractSocket::UnconnectedState)
        return false;

    // Wait for more data if nothing is available.
    if (!d->socket->bytesAvailable()) {
        if (!d->socket->waitForReadyRead(deadline.remainingTime())) {
            if (d->socket->state() == QAbstractSocket::UnconnectedState)
                return true;
            setError(d->socket->error(), d->socket->errorString());
            if (timedOut && d->socket->error() == QAbstractSocket::SocketTimeoutError)
                *timedOut = true;
            return false;
        }
    }

    waitForProtocolHandshake(deadline);

    // Report any error that may occur.
    if (d->state != Connected) {
        setError(d->socket->error(), d->socket->errorString());
        if (timedOut && d->socket->error() == QAbstractSocket::SocketTimeoutError)
            *timedOut = true;
        return false;
    }
    return true;
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 345, as _ZN17QHttpSocketEngine12waitForWriteE14QDeadlineTimerPb
#if !defined(QT_NO_NETWORKPROXY)
inline bool QHttpSocketEngine::waitForWrite(QDeadlineTimer deadline, bool *timedOut)
{
    Q_D(const QHttpSocketEngine);

    // If we're connected, just forward the call.
    if (d->state == Connected) {
        if (d->socket->bytesToWrite()) {
            if (!d->socket->waitForBytesWritten(deadline.remainingTime())) {
                if (d->socket->error() == QAbstractSocket::SocketTimeoutError && timedOut)
                    *timedOut = true;
                return false;
            }
        }
        return true;
    }

    waitForProtocolHandshake(deadline);

    // Report any error that may occur.
    if (d->state != Connected) {
//        setError(d->socket->error(), d->socket->errorString());
        if (timedOut && d->socket->error() == QAbstractSocket::SocketTimeoutError)
            *timedOut = true;
    }

    return true;
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 373, as _ZN17QHttpSocketEngine18waitForReadOrWriteEPbS0_bb14QDeadlineTimerS0_
#if !defined(QT_NO_NETWORKPROXY)
inline bool QHttpSocketEngine::waitForReadOrWrite(bool *readyToRead, bool *readyToWrite,
                                           bool checkRead, bool checkWrite,
                                           QDeadlineTimer deadline, bool *timedOut)
{
    Q_UNUSED(checkRead);

    if (!checkWrite) {
        // Not interested in writing? Then we wait for read notifications.
        bool canRead = waitForRead(deadline, timedOut);
        if (readyToRead)
            *readyToRead = canRead;
        return canRead;
    }

    // Interested in writing? Then we wait for write notifications.
    bool canWrite = waitForWrite(deadline, timedOut);
    if (readyToWrite)
        *readyToWrite = canWrite;
    return canWrite;
}
#endif  // !defined(QT_NO_NETWORKPROXY)
//  -----------------------------------------------------------------------

//  A QHttpSocketEngine that Python can take functions over in. Every QHttpSocketEngine
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef bool (*CuteQHttpSocketEngineCall0)(const void *, int, int, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef bool (*CuteQHttpSocketEngineCall1)(const void *, qintptr, int, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef qintptr (*CuteQHttpSocketEngineCall2)(const void *, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef bool (*CuteQHttpSocketEngineCall3)(const void *, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef bool (*CuteQHttpSocketEngineCall4)(const void *, const QHostAddress *, quint16, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef bool (*CuteQHttpSocketEngineCall5)(const void *, const QString *, quint16, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef bool (*CuteQHttpSocketEngineCall6)(const void *, const QHostAddress *, quint16, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef bool (*CuteQHttpSocketEngineCall7)(const void *, int, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef qintptr (*CuteQHttpSocketEngineCall8)(const void *, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef void (*CuteQHttpSocketEngineCall9)(const void *, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef qint64 (*CuteQHttpSocketEngineCall10)(const void *, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef qint64 (*CuteQHttpSocketEngineCall11)(const void *, char *, qint64, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef qint64 (*CuteQHttpSocketEngineCall12)(const void *, const char *, qint64, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_NETWORKINTERFACE)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef bool (*CuteQHttpSocketEngineCall13)(const void *, const QHostAddress *, const QNetworkInterface *, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#endif  // !defined(QT_NO_NETWORKINTERFACE)
#endif  // !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_NETWORKINTERFACE)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef bool (*CuteQHttpSocketEngineCall14)(const void *, const QHostAddress *, const QNetworkInterface *, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#endif  // !defined(QT_NO_NETWORKINTERFACE)
#endif  // !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_NETWORKINTERFACE)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef const QNetworkInterface * (*CuteQHttpSocketEngineCall15)(const void *, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#endif  // !defined(QT_NO_NETWORKINTERFACE)
#endif  // !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_NETWORKINTERFACE)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef bool (*CuteQHttpSocketEngineCall16)(const void *, const QNetworkInterface *, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#endif  // !defined(QT_NO_NETWORKINTERFACE)
#endif  // !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_UDPSOCKET)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef bool (*CuteQHttpSocketEngineCall17)(const void *, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#endif  // !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_UDPSOCKET)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef qint64 (*CuteQHttpSocketEngineCall18)(const void *, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#endif  // !defined(QT_NO_UDPSOCKET)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef qint64 (*CuteQHttpSocketEngineCall19)(const void *, char *, qint64, QIpPacketHeader *, int, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef qint64 (*CuteQHttpSocketEngineCall20)(const void *, const char *, qint64, const QIpPacketHeader *, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef qint64 (*CuteQHttpSocketEngineCall21)(const void *, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef int (*CuteQHttpSocketEngineCall22)(const void *, int, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef bool (*CuteQHttpSocketEngineCall23)(const void *, int, int, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef bool (*CuteQHttpSocketEngineCall24)(const void *, const QDeadlineTimer *, bool *, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef bool (*CuteQHttpSocketEngineCall25)(const void *, const QDeadlineTimer *, bool *, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef bool (*CuteQHttpSocketEngineCall26)(const void *, bool *, bool *, bool, bool, const QDeadlineTimer *, bool *, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef bool (*CuteQHttpSocketEngineCall27)(const void *, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef void (*CuteQHttpSocketEngineCall28)(const void *, bool, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef bool (*CuteQHttpSocketEngineCall29)(const void *, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef void (*CuteQHttpSocketEngineCall30)(const void *, bool, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef bool (*CuteQHttpSocketEngineCall31)(const void *, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
typedef void (*CuteQHttpSocketEngineCall32)(const void *, bool, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQHttpSocketEngineCall33)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQHttpSocketEngineCall34)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHttpSocketEngineCall35)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHttpSocketEngineCall36)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHttpSocketEngineCall37)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHttpSocketEngineCall38)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHttpSocketEngineCall39)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQHttpSocketEngine : public QHttpSocketEngine {
public:
  using QHttpSocketEngine::QHttpSocketEngine;
  void *taken[40] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZN21QAbstractSocketEngine10initializeEN15QAbstractSocket10SocketTypeENS0_20NetworkLayerProtocolE")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZN21QAbstractSocketEngine10initializeExN15QAbstractSocket11SocketStateE")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZNK21QAbstractSocketEngine16socketDescriptorEv")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZNK21QAbstractSocketEngine7isValidEv")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZN21QAbstractSocketEngine13connectToHostERK12QHostAddresst")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZN21QAbstractSocketEngine19connectToHostByNameERK7QStringt")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZN21QAbstractSocketEngine4bindERK12QHostAddresst")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZN21QAbstractSocketEngine6listenEi")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZN21QAbstractSocketEngine6acceptEv")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZN21QAbstractSocketEngine5closeEv")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZNK21QAbstractSocketEngine14bytesAvailableEv")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZN21QAbstractSocketEngine4readEPcx")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZN21QAbstractSocketEngine5writeEPKcx")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_NETWORKINTERFACE)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZN21QAbstractSocketEngine18joinMulticastGroupERK12QHostAddressRK17QNetworkInterface")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#endif  // !defined(QT_NO_NETWORKINTERFACE)
#endif  // !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_NETWORKINTERFACE)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZN21QAbstractSocketEngine19leaveMulticastGroupERK12QHostAddressRK17QNetworkInterface")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#endif  // !defined(QT_NO_NETWORKINTERFACE)
#endif  // !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_NETWORKINTERFACE)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZNK21QAbstractSocketEngine18multicastInterfaceEv")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#endif  // !defined(QT_NO_NETWORKINTERFACE)
#endif  // !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_NETWORKINTERFACE)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZN21QAbstractSocketEngine21setMulticastInterfaceERK17QNetworkInterface")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#endif  // !defined(QT_NO_NETWORKINTERFACE)
#endif  // !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_UDPSOCKET)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZNK21QAbstractSocketEngine19hasPendingDatagramsEv")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#endif  // !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_UDPSOCKET)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZNK21QAbstractSocketEngine19pendingDatagramSizeEv")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#endif  // !defined(QT_NO_UDPSOCKET)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZN21QAbstractSocketEngine12readDatagramEPcxP15QIpPacketHeader6QFlagsINS_18PacketHeaderOptionEE")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZN21QAbstractSocketEngine13writeDatagramEPKcxRK15QIpPacketHeader")) {
      taken[20] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZNK21QAbstractSocketEngine12bytesToWriteEv")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZNK21QAbstractSocketEngine6optionENS_12SocketOptionE")) {
      taken[22] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZN21QAbstractSocketEngine9setOptionENS_12SocketOptionEi")) {
      taken[23] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZN21QAbstractSocketEngine11waitForReadE14QDeadlineTimerPb")) {
      taken[24] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZN21QAbstractSocketEngine12waitForWriteE14QDeadlineTimerPb")) {
      taken[25] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZN21QAbstractSocketEngine18waitForReadOrWriteEPbS0_bb14QDeadlineTimerS0_")) {
      taken[26] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZNK21QAbstractSocketEngine25isReadNotificationEnabledEv")) {
      taken[27] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZN21QAbstractSocketEngine26setReadNotificationEnabledEb")) {
      taken[28] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZNK21QAbstractSocketEngine26isWriteNotificationEnabledEv")) {
      taken[29] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZN21QAbstractSocketEngine27setWriteNotificationEnabledEb")) {
      taken[30] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZNK21QAbstractSocketEngine30isExceptionNotificationEnabledEv")) {
      taken[31] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZN21QAbstractSocketEngine31setExceptionNotificationEnabledEb")) {
      taken[32] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[33] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[34] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[35] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[36] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[37] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[38] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[39] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  bool QHttpSocketEngine::initialize(QAbstractSocket::SocketType type,
  //      QAbstractSocket::NetworkLayerProtocol protocol)
  bool initialize(
      QAbstractSocket::SocketType type,
      QAbstractSocket::NetworkLayerProtocol protocol) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall0 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, static_cast<int>(type), static_cast<int>(protocol), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHttpSocketEngine::initialize(type, protocol);
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  bool QHttpSocketEngine::initialize(qintptr socketDescriptor,
  //      QAbstractSocket::SocketState socketState)
  bool initialize(
      qintptr socketDescriptor,
      QAbstractSocket::SocketState socketState) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall1 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, socketDescriptor, static_cast<int>(socketState), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHttpSocketEngine::initialize(socketDescriptor, socketState);
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  qintptr QHttpSocketEngine::socketDescriptor() const
  qintptr socketDescriptor() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall2 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall2>(taken[2]);
      qintptr cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHttpSocketEngine::socketDescriptor();
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  bool QHttpSocketEngine::isValid() const
  bool isValid() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall3 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHttpSocketEngine::isValid();
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  bool QHttpSocketEngine::connectToHost(const QHostAddress &address,
  //      quint16 port)
  bool connectToHost(const QHostAddress &address, quint16 port) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall4 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, &address, port, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHttpSocketEngine::connectToHost(address, port);
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  bool QHttpSocketEngine::connectToHostByName(const QString &name,
  //      quint16 port)
  bool connectToHostByName(const QString &name, quint16 port) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall5 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, &name, port, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHttpSocketEngine::connectToHostByName(name, port);
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  bool QHttpSocketEngine::bind(const QHostAddress &address, quint16
  //      port)
  bool bind(const QHostAddress &address, quint16 port) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall6 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, &address, port, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHttpSocketEngine::bind(address, port);
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  bool QHttpSocketEngine::listen(int backlog)
  bool listen(int backlog) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall7 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, backlog, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHttpSocketEngine::listen(backlog);
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  qintptr QHttpSocketEngine::accept()
  qintptr accept() override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall8 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall8>(taken[8]);
      qintptr cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHttpSocketEngine::accept();
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  void QHttpSocketEngine::close()
  void close() override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall9 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall9>(taken[9]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QHttpSocketEngine::close();
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  qint64 QHttpSocketEngine::bytesAvailable() const
  qint64 bytesAvailable() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall10 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall10>(taken[10]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHttpSocketEngine::bytesAvailable();
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  qint64 QHttpSocketEngine::read(char *data, qint64 maxlen)
  qint64 read(char *data, qint64 maxlen) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall11 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall11>(taken[11]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHttpSocketEngine::read(data, maxlen);
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  qint64 QHttpSocketEngine::write(const char *data, qint64 len)
  qint64 write(const char *data, qint64 len) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall12 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall12>(taken[12]);
      qint64 cuteGiven = cuteCall(this, data, len, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHttpSocketEngine::write(data, len);
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)

#if !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_NETWORKINTERFACE)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  bool QHttpSocketEngine::joinMulticastGroup(const QHostAddress
  //      &groupAddress, const QNetworkInterface &iface)
  bool joinMulticastGroup(
      const QHostAddress &groupAddress,
      const QNetworkInterface &iface) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall13 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, &groupAddress, &iface, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHttpSocketEngine::joinMulticastGroup(groupAddress, iface);
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#endif  // !defined(QT_NO_NETWORKINTERFACE)
#endif  // !defined(QT_NO_UDPSOCKET)

#if !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_NETWORKINTERFACE)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  bool QHttpSocketEngine::leaveMulticastGroup(const QHostAddress
  //      &groupAddress, const QNetworkInterface &iface)
  bool leaveMulticastGroup(
      const QHostAddress &groupAddress,
      const QNetworkInterface &iface) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall14 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, &groupAddress, &iface, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHttpSocketEngine::leaveMulticastGroup(groupAddress, iface);
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#endif  // !defined(QT_NO_NETWORKINTERFACE)
#endif  // !defined(QT_NO_UDPSOCKET)

#if !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_NETWORKINTERFACE)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  QNetworkInterface QHttpSocketEngine::multicastInterface() const
  QNetworkInterface multicastInterface() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall15 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall15>(taken[15]);
      const QNetworkInterface * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QHttpSocketEngine::multicastInterface();
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#endif  // !defined(QT_NO_NETWORKINTERFACE)
#endif  // !defined(QT_NO_UDPSOCKET)

#if !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_NETWORKINTERFACE)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  bool QHttpSocketEngine::setMulticastInterface(const QNetworkInterface
  //      &iface)
  bool setMulticastInterface(const QNetworkInterface &iface) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall16 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, &iface, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHttpSocketEngine::setMulticastInterface(iface);
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#endif  // !defined(QT_NO_NETWORKINTERFACE)
#endif  // !defined(QT_NO_UDPSOCKET)

#if !defined(QT_NO_UDPSOCKET)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  bool QHttpSocketEngine::hasPendingDatagrams() const
  bool hasPendingDatagrams() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall17 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall17>(taken[17]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHttpSocketEngine::hasPendingDatagrams();
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#endif  // !defined(QT_NO_UDPSOCKET)

#if !defined(QT_NO_UDPSOCKET)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  qint64 QHttpSocketEngine::pendingDatagramSize() const
  qint64 pendingDatagramSize() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall18 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall18>(taken[18]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHttpSocketEngine::pendingDatagramSize();
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#endif  // !defined(QT_NO_UDPSOCKET)

#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  qint64 QHttpSocketEngine::readDatagram(char *data, qint64 maxlen,
  //      QIpPacketHeader *a2, PacketHeaderOptions a3)
  qint64 readDatagram(
      char *data,
      qint64 maxlen,
      QIpPacketHeader *a2,
      QAbstractSocketEngine::PacketHeaderOptions a3) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall19 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall19>(taken[19]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, a2, static_cast<int>(a3.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHttpSocketEngine::readDatagram(data, maxlen, a2, a3);
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  qint64 QHttpSocketEngine::writeDatagram(const char *data, qint64 len,
  //      const QIpPacketHeader &a2)
  qint64 writeDatagram(
      const char *data,
      qint64 len,
      const QIpPacketHeader &a2) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall20 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall20>(taken[20]);
      qint64 cuteGiven = cuteCall(this, data, len, &a2, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHttpSocketEngine::writeDatagram(data, len, a2);
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  qint64 QHttpSocketEngine::bytesToWrite() const
  qint64 bytesToWrite() const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall21 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall21>(taken[21]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHttpSocketEngine::bytesToWrite();
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  int QHttpSocketEngine::option(SocketOption option) const
  int option(QAbstractSocketEngine::SocketOption option) const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall22 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall22>(taken[22]);
      int cuteGiven = cuteCall(this, static_cast<int>(option), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHttpSocketEngine::option(option);
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  bool QHttpSocketEngine::setOption(SocketOption option, int value)
  bool setOption(
      QAbstractSocketEngine::SocketOption option,
      int value) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall23 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall23>(taken[23]);
      bool cuteGiven = cuteCall(this, static_cast<int>(option), value, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHttpSocketEngine::setOption(option, value);
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  bool QHttpSocketEngine::waitForRead(QDeadlineTimer deadline, bool
  //      *timedOut)
  bool waitForRead(QDeadlineTimer deadline, bool *timedOut) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall24 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall24>(taken[24]);
      bool cuteGiven = cuteCall(this, &deadline, timedOut, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHttpSocketEngine::waitForRead(deadline, timedOut);
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  bool QHttpSocketEngine::waitForWrite(QDeadlineTimer deadline, bool
  //      *timedOut)
  bool waitForWrite(QDeadlineTimer deadline, bool *timedOut) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall25 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall25>(taken[25]);
      bool cuteGiven = cuteCall(this, &deadline, timedOut, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHttpSocketEngine::waitForWrite(deadline, timedOut);
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  bool QHttpSocketEngine::waitForReadOrWrite(bool *readyToRead, bool
  //      *readyToWrite, bool checkRead, bool checkWrite, QDeadlineTimer
  //      deadline, bool *timedOut)
  bool waitForReadOrWrite(
      bool *readyToRead,
      bool *readyToWrite,
      bool checkRead,
      bool checkWrite,
      QDeadlineTimer deadline,
      bool *timedOut) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall26 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall26>(taken[26]);
      bool cuteGiven = cuteCall(this, readyToRead, readyToWrite, checkRead, checkWrite, &deadline, timedOut, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHttpSocketEngine::waitForReadOrWrite(readyToRead, readyToWrite, checkRead, checkWrite, deadline, timedOut);
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  bool QHttpSocketEngine::isReadNotificationEnabled() const
  bool isReadNotificationEnabled() const override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall27 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall27>(taken[27]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHttpSocketEngine::isReadNotificationEnabled();
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  void QHttpSocketEngine::setReadNotificationEnabled(bool enable)
  void setReadNotificationEnabled(bool enable) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall28 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall28>(taken[28]);
      cuteCall(this, enable, &cuteHandled);
      if (cuteHandled) return;
    }
    QHttpSocketEngine::setReadNotificationEnabled(enable);
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  bool QHttpSocketEngine::isWriteNotificationEnabled() const
  bool isWriteNotificationEnabled() const override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall29 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall29>(taken[29]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHttpSocketEngine::isWriteNotificationEnabled();
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  void QHttpSocketEngine::setWriteNotificationEnabled(bool enable)
  void setWriteNotificationEnabled(bool enable) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall30 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall30>(taken[30]);
      cuteCall(this, enable, &cuteHandled);
      if (cuteHandled) return;
    }
    QHttpSocketEngine::setWriteNotificationEnabled(enable);
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  bool QHttpSocketEngine::isExceptionNotificationEnabled() const
  bool isExceptionNotificationEnabled() const override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall31 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall31>(taken[31]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHttpSocketEngine::isExceptionNotificationEnabled();
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
  //  void QHttpSocketEngine::setExceptionNotificationEnabled(bool enable)
  void setExceptionNotificationEnabled(bool enable) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall32 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall32>(taken[32]);
      cuteCall(this, enable, &cuteHandled);
      if (cuteHandled) return;
    }
    QHttpSocketEngine::setExceptionNotificationEnabled(enable);
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall33 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall33>(taken[33]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall34 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall34>(taken[34]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall35 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall35>(taken[35]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall36 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall36>(taken[36]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall37 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall37>(taken[37]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall38 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall38>(taken[38]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQHttpSocketEngineCall39 cuteCall = reinterpret_cast<CuteQHttpSocketEngineCall39>(taken[39]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QHttpSocketEngine::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QHttpSocketEngine::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QHttpSocketEngine::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QHttpSocketEngine10metaObjectEv(
    const QHttpSocketEngine *self) {
  return self->metaObject();
}

//  void *QHttpSocketEngine::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QHttpSocketEngine11qt_metacastEPKc(
    QHttpSocketEngine *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QHttpSocketEngine::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QHttpSocketEngine11qt_metacallEN11QMetaObject4CallEiPPv(
    QHttpSocketEngine *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QHttpSocketEngine::~QHttpSocketEngine()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpSocketEngineD1Ev(QHttpSocketEngine *self) {
  delete self;
}

//  bool QHttpSocketEngine::initialize(QAbstractSocket::SocketType type,
//      QAbstractSocket::NetworkLayerProtocol protocol)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QHttpSocketEngine10initializeEN15QAbstractSocket10SocketTypeENS0_20NetworkLayerProtocolE(
    QHttpSocketEngine *self,
    QAbstractSocket::SocketType type,
    QAbstractSocket::NetworkLayerProtocol protocol) {
  return self->initialize(type, protocol);
}

//  bool QHttpSocketEngine::initialize(qintptr socketDescriptor,
//      QAbstractSocket::SocketState socketState)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QHttpSocketEngine10initializeExN15QAbstractSocket11SocketStateE(
    QHttpSocketEngine *self,
    qintptr socketDescriptor,
    QAbstractSocket::SocketState socketState) {
  return self->initialize(socketDescriptor, socketState);
}

#if !defined(QT_NO_NETWORKPROXY)
//  void QHttpSocketEngine::setProxy(const QNetworkProxy &networkProxy)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpSocketEngine8setProxyERK13QNetworkProxy(
    QHttpSocketEngine *self,
    const QNetworkProxy *networkProxy) {
  self->setProxy(*networkProxy);
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  qintptr QHttpSocketEngine::socketDescriptor() const
extern "C" Q_DECL_EXPORT
qintptr ritual_ZNK17QHttpSocketEngine16socketDescriptorEv(
    const QHttpSocketEngine *self) {
  return self->socketDescriptor();
}

//  bool QHttpSocketEngine::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QHttpSocketEngine7isValidEv(const QHttpSocketEngine *self) {
  return self->isValid();
}

//  bool QHttpSocketEngine::connectToHost(const QHostAddress &address,
//      quint16 port)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QHttpSocketEngine13connectToHostERK12QHostAddresst(
    QHttpSocketEngine *self,
    const QHostAddress *address,
    quint16 port) {
  return self->connectToHost(*address, port);
}

//  bool QHttpSocketEngine::connectToHostByName(const QString &name, quint16
//      port)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QHttpSocketEngine19connectToHostByNameERK7QStringt(
    QHttpSocketEngine *self,
    const QString *name,
    quint16 port) {
  return self->connectToHostByName(*name, port);
}

//  bool QHttpSocketEngine::bind(const QHostAddress &address, quint16 port)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QHttpSocketEngine4bindERK12QHostAddresst(
    QHttpSocketEngine *self,
    const QHostAddress *address,
    quint16 port) {
  return self->bind(*address, port);
}

//  bool QHttpSocketEngine::listen(int backlog)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QHttpSocketEngine6listenEi(
    QHttpSocketEngine *self,
    int backlog) {
  return self->listen(backlog);
}

//  qintptr QHttpSocketEngine::accept()
extern "C" Q_DECL_EXPORT
qintptr ritual_ZN17QHttpSocketEngine6acceptEv(QHttpSocketEngine *self) {
  return self->accept();
}

//  void QHttpSocketEngine::close()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpSocketEngine5closeEv(QHttpSocketEngine *self) {
  self->close();
}

//  qint64 QHttpSocketEngine::bytesAvailable() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK17QHttpSocketEngine14bytesAvailableEv(
    const QHttpSocketEngine *self) {
  return self->bytesAvailable();
}

//  qint64 QHttpSocketEngine::read(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN17QHttpSocketEngine4readEPcx(
    QHttpSocketEngine *self,
    char *data,
    qint64 maxlen) {
  return self->read(data, maxlen);
}

//  qint64 QHttpSocketEngine::write(const char *data, qint64 len)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN17QHttpSocketEngine5writeEPKcx(
    QHttpSocketEngine *self,
    const char *data,
    qint64 len) {
  return self->write(data, len);
}

#if !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_NETWORKINTERFACE)
//  bool QHttpSocketEngine::joinMulticastGroup(const QHostAddress
//      &groupAddress, const QNetworkInterface &iface)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QHttpSocketEngine18joinMulticastGroupERK12QHostAddressRK17QNetworkInterface(
    QHttpSocketEngine *self,
    const QHostAddress *groupAddress,
    const QNetworkInterface *iface) {
  return self->joinMulticastGroup(*groupAddress, *iface);
}
#endif  // !defined(QT_NO_NETWORKINTERFACE)
#endif  // !defined(QT_NO_UDPSOCKET)

#if !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_NETWORKINTERFACE)
//  bool QHttpSocketEngine::leaveMulticastGroup(const QHostAddress
//      &groupAddress, const QNetworkInterface &iface)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QHttpSocketEngine19leaveMulticastGroupERK12QHostAddressRK17QNetworkInterface(
    QHttpSocketEngine *self,
    const QHostAddress *groupAddress,
    const QNetworkInterface *iface) {
  return self->leaveMulticastGroup(*groupAddress, *iface);
}
#endif  // !defined(QT_NO_NETWORKINTERFACE)
#endif  // !defined(QT_NO_UDPSOCKET)

#if !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_NETWORKINTERFACE)
//  QNetworkInterface QHttpSocketEngine::multicastInterface() const
extern "C" Q_DECL_EXPORT
QNetworkInterface *ritual_ZNK17QHttpSocketEngine18multicastInterfaceEv(
    const QHttpSocketEngine *self) {
  return new QNetworkInterface(self->multicastInterface());
}
#endif  // !defined(QT_NO_NETWORKINTERFACE)
#endif  // !defined(QT_NO_UDPSOCKET)

#if !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_NETWORKINTERFACE)
//  bool QHttpSocketEngine::setMulticastInterface(const QNetworkInterface
//      &iface)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QHttpSocketEngine21setMulticastInterfaceERK17QNetworkInterface(
    QHttpSocketEngine *self,
    const QNetworkInterface *iface) {
  return self->setMulticastInterface(*iface);
}
#endif  // !defined(QT_NO_NETWORKINTERFACE)
#endif  // !defined(QT_NO_UDPSOCKET)

#if !defined(QT_NO_UDPSOCKET)
//  bool QHttpSocketEngine::hasPendingDatagrams() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QHttpSocketEngine19hasPendingDatagramsEv(
    const QHttpSocketEngine *self) {
  return self->hasPendingDatagrams();
}
#endif  // !defined(QT_NO_UDPSOCKET)

#if !defined(QT_NO_UDPSOCKET)
//  qint64 QHttpSocketEngine::pendingDatagramSize() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK17QHttpSocketEngine19pendingDatagramSizeEv(
    const QHttpSocketEngine *self) {
  return self->pendingDatagramSize();
}
#endif  // !defined(QT_NO_UDPSOCKET)

//  qint64 QHttpSocketEngine::readDatagram(char *data, qint64 maxlen,
//      QIpPacketHeader *a2, PacketHeaderOptions a3)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN17QHttpSocketEngine12readDatagramEPcxP15QIpPacketHeader6QFlagsIN21QAbstractSocketEngine18PacketHeaderOptionEE(
    QHttpSocketEngine *self,
    char *data,
    qint64 maxlen,
    QIpPacketHeader *a2,
    int a3) {
  return self->readDatagram(
      data,
      maxlen,
      a2,
      QFlags<QAbstractSocketEngine::PacketHeaderOption>::fromInt(a3));
}

//  qint64 QHttpSocketEngine::writeDatagram(const char *data, qint64 len,
//      const QIpPacketHeader &a2)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN17QHttpSocketEngine13writeDatagramEPKcxRK15QIpPacketHeader(
    QHttpSocketEngine *self,
    const char *data,
    qint64 len,
    const QIpPacketHeader *a2) {
  return self->writeDatagram(data, len, *a2);
}

//  qint64 QHttpSocketEngine::bytesToWrite() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK17QHttpSocketEngine12bytesToWriteEv(
    const QHttpSocketEngine *self) {
  return self->bytesToWrite();
}

//  int QHttpSocketEngine::option(SocketOption option) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QHttpSocketEngine6optionEN21QAbstractSocketEngine12SocketOptionE(
    const QHttpSocketEngine *self,
    QAbstractSocketEngine::SocketOption option) {
  return self->option(option);
}

//  bool QHttpSocketEngine::setOption(SocketOption option, int value)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QHttpSocketEngine9setOptionEN21QAbstractSocketEngine12SocketOptionEi(
    QHttpSocketEngine *self,
    QAbstractSocketEngine::SocketOption option,
    int value) {
  return self->setOption(option, value);
}

//  bool QHttpSocketEngine::waitForRead(QDeadlineTimer deadline, bool
//      *timedOut)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QHttpSocketEngine11waitForReadE14QDeadlineTimerPb(
    QHttpSocketEngine *self,
    const QDeadlineTimer *deadline,
    bool *timedOut) {
  return self->waitForRead(*deadline, timedOut);
}

//  bool QHttpSocketEngine::waitForWrite(QDeadlineTimer deadline, bool
//      *timedOut)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QHttpSocketEngine12waitForWriteE14QDeadlineTimerPb(
    QHttpSocketEngine *self,
    const QDeadlineTimer *deadline,
    bool *timedOut) {
  return self->waitForWrite(*deadline, timedOut);
}

//  bool QHttpSocketEngine::waitForReadOrWrite(bool *readyToRead, bool
//      *readyToWrite, bool checkRead, bool checkWrite, QDeadlineTimer
//      deadline, bool *timedOut)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QHttpSocketEngine18waitForReadOrWriteEPbS0_bb14QDeadlineTimerS0_(
    QHttpSocketEngine *self,
    bool *readyToRead,
    bool *readyToWrite,
    bool checkRead,
    bool checkWrite,
    const QDeadlineTimer *deadline,
    bool *timedOut) {
  return self->waitForReadOrWrite(
      readyToRead,
      readyToWrite,
      checkRead,
      checkWrite,
      *deadline,
      timedOut);
}

#if !defined(QT_NO_NETWORKPROXY)
//  void QHttpSocketEngine::waitForProtocolHandshake(QDeadlineTimer deadline)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK17QHttpSocketEngine24waitForProtocolHandshakeE14QDeadlineTimer(
    const QHttpSocketEngine *self,
    const QDeadlineTimer *deadline) {
  self->waitForProtocolHandshake(*deadline);
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  bool QHttpSocketEngine::isReadNotificationEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QHttpSocketEngine25isReadNotificationEnabledEv(
    const QHttpSocketEngine *self) {
  return self->isReadNotificationEnabled();
}

//  void QHttpSocketEngine::setReadNotificationEnabled(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpSocketEngine26setReadNotificationEnabledEb(
    QHttpSocketEngine *self,
    bool enable) {
  self->setReadNotificationEnabled(enable);
}

//  bool QHttpSocketEngine::isWriteNotificationEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QHttpSocketEngine26isWriteNotificationEnabledEv(
    const QHttpSocketEngine *self) {
  return self->isWriteNotificationEnabled();
}

//  void QHttpSocketEngine::setWriteNotificationEnabled(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpSocketEngine27setWriteNotificationEnabledEb(
    QHttpSocketEngine *self,
    bool enable) {
  self->setWriteNotificationEnabled(enable);
}

//  bool QHttpSocketEngine::isExceptionNotificationEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QHttpSocketEngine30isExceptionNotificationEnabledEv(
    const QHttpSocketEngine *self) {
  return self->isExceptionNotificationEnabled();
}

//  void QHttpSocketEngine::setExceptionNotificationEnabled(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpSocketEngine31setExceptionNotificationEnabledEb(
    QHttpSocketEngine *self,
    bool enable) {
  self->setExceptionNotificationEnabled(enable);
}

//  void QHttpSocketEngine::slotSocketConnected()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpSocketEngine19slotSocketConnectedEv(
    QHttpSocketEngine *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QHttpSocketEngine")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "slotSocketConnected()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "slotSocketConnected()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QHttpSocketEngine::slotSocketDisconnected()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpSocketEngine22slotSocketDisconnectedEv(
    QHttpSocketEngine *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QHttpSocketEngine")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "slotSocketDisconnected()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "slotSocketDisconnected()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QHttpSocketEngine::slotSocketReadNotification()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpSocketEngine26slotSocketReadNotificationEv(
    QHttpSocketEngine *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QHttpSocketEngine")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "slotSocketReadNotification()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "slotSocketReadNotification()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QHttpSocketEngine::slotSocketBytesWritten()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpSocketEngine22slotSocketBytesWrittenEv(
    QHttpSocketEngine *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QHttpSocketEngine")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "slotSocketBytesWritten()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "slotSocketBytesWritten()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QHttpSocketEngine::slotSocketError(QAbstractSocket::SocketError
//      error)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpSocketEngine15slotSocketErrorEN15QAbstractSocket11SocketErrorE(
    QHttpSocketEngine *self,
    QAbstractSocket::SocketError error) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QHttpSocketEngine")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "slotSocketError(QAbstractSocket::SocketError)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "slotSocketError(QAbstractSocket::SocketError)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&error)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void
//      QHttpSocketEngine::slotSocketStateChanged(QAbstractSocket::SocketStat
//      e state)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpSocketEngine22slotSocketStateChangedEN15QAbstractSocket11SocketStateE(
    QHttpSocketEngine *self,
    QAbstractSocket::SocketState state) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QHttpSocketEngine")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "slotSocketStateChanged(QAbstractSocket::SocketState)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "slotSocketStateChanged(QAbstractSocket::SocketState)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&state)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QHttpSocketEngine::emitPendingReadNotification()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpSocketEngine27emitPendingReadNotificationEv(
    QHttpSocketEngine *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QHttpSocketEngine")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "emitPendingReadNotification()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "emitPendingReadNotification()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QHttpSocketEngine::emitPendingWriteNotification()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpSocketEngine28emitPendingWriteNotificationEv(
    QHttpSocketEngine *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QHttpSocketEngine")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "emitPendingWriteNotification()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "emitPendingWriteNotification()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QHttpSocketEngine::emitPendingConnectionNotification()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpSocketEngine33emitPendingConnectionNotificationEv(
    QHttpSocketEngine *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QHttpSocketEngine")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "emitPendingConnectionNotification()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "emitPendingConnectionNotification()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

#if !defined(QT_NO_NETWORKPROXY)
//  void QHttpSocketEngine::emitReadNotification()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpSocketEngine20emitReadNotificationEv(
    QHttpSocketEngine *self) {
  self->emitReadNotification();
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  void QHttpSocketEngine::emitWriteNotification()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpSocketEngine21emitWriteNotificationEv(
    QHttpSocketEngine *self) {
  self->emitWriteNotification();
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  void QHttpSocketEngine::emitConnectionNotification()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpSocketEngine26emitConnectionNotificationEv(
    QHttpSocketEngine *self) {
  self->emitConnectionNotification();
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  bool QHttpSocketEngine::readHttpHeader()
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QHttpSocketEngine14readHttpHeaderEv(
    QHttpSocketEngine *self) {
  return self->readHttpHeader();
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  QHttpSocketEnginePrivate *QHttpSocketEngine::d_func()
extern "C" Q_DECL_EXPORT
QHttpSocketEnginePrivate *ritual_ZN17QHttpSocketEngine6d_funcEv(
    QHttpSocketEngine *self) {
  return self->d_func();
}

//  const QHttpSocketEnginePrivate *QHttpSocketEngine::d_func() const
extern "C" Q_DECL_EXPORT
const QHttpSocketEnginePrivate *ritual_ZNK17QHttpSocketEngine6d_funcEv(
    const QHttpSocketEngine *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQHttpSocketEngine, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QHttpSocketEngine(
    QHttpSocketEngine *self,
    const char *key,
    void *call) {
  return static_cast<CuteQHttpSocketEngine *>(self)->take(key, call);
}

//  the method list moc wrote for QHttpSocketEngine, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QHttpSocketEngine() {
  return &QHttpSocketEngine::staticMetaObject;
}

#if !defined(QT_NO_NETWORKPROXY)
//  qintptr QHttpSocketEngine::socketDescriptor() const
extern "C" Q_DECL_EXPORT
qintptr ritual_own_ZNK17QHttpSocketEngine16socketDescriptorEv(
    const QHttpSocketEngine *self) {
  return self->QHttpSocketEngine::socketDescriptor();
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  bool QHttpSocketEngine::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK17QHttpSocketEngine7isValidEv(
    const QHttpSocketEngine *self) {
  return self->QHttpSocketEngine::isValid();
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  bool QHttpSocketEngine::bind(const QHostAddress &address, quint16 port)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QHttpSocketEngine4bindERK12QHostAddresst(
    QHttpSocketEngine *self,
    const QHostAddress *address,
    quint16 port) {
  return self->QHttpSocketEngine::bind(*address, port);
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  bool QHttpSocketEngine::listen(int backlog)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QHttpSocketEngine6listenEi(
    QHttpSocketEngine *self,
    int backlog) {
  return self->QHttpSocketEngine::listen(backlog);
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  qintptr QHttpSocketEngine::accept()
extern "C" Q_DECL_EXPORT
qintptr ritual_own_ZN17QHttpSocketEngine6acceptEv(QHttpSocketEngine *self) {
  return self->QHttpSocketEngine::accept();
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  void QHttpSocketEngine::close()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QHttpSocketEngine5closeEv(QHttpSocketEngine *self) {
  self->QHttpSocketEngine::close();
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  qint64 QHttpSocketEngine::bytesAvailable() const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK17QHttpSocketEngine14bytesAvailableEv(
    const QHttpSocketEngine *self) {
  return self->QHttpSocketEngine::bytesAvailable();
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  qint64 QHttpSocketEngine::read(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN17QHttpSocketEngine4readEPcx(
    QHttpSocketEngine *self,
    char *data,
    qint64 maxlen) {
  return self->QHttpSocketEngine::read(data, maxlen);
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_NETWORKINTERFACE)
#if !defined(QT_NO_NETWORKPROXY)
//  bool QHttpSocketEngine::joinMulticastGroup(const QHostAddress
//      &groupAddress, const QNetworkInterface &iface)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QHttpSocketEngine18joinMulticastGroupERK12QHostAddressRK17QNetworkInterface(
    QHttpSocketEngine *self,
    const QHostAddress *groupAddress,
    const QNetworkInterface *iface) {
  return self->QHttpSocketEngine::joinMulticastGroup(*groupAddress, *iface);
}
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // !defined(QT_NO_NETWORKINTERFACE)
#endif  // !defined(QT_NO_UDPSOCKET)

#if !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_NETWORKINTERFACE)
#if !defined(QT_NO_NETWORKPROXY)
//  bool QHttpSocketEngine::leaveMulticastGroup(const QHostAddress
//      &groupAddress, const QNetworkInterface &iface)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QHttpSocketEngine19leaveMulticastGroupERK12QHostAddressRK17QNetworkInterface(
    QHttpSocketEngine *self,
    const QHostAddress *groupAddress,
    const QNetworkInterface *iface) {
  return self->QHttpSocketEngine::leaveMulticastGroup(*groupAddress, *iface);
}
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // !defined(QT_NO_NETWORKINTERFACE)
#endif  // !defined(QT_NO_UDPSOCKET)

#if !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_NETWORKINTERFACE)
#if !defined(QT_NO_NETWORKPROXY)
//  QNetworkInterface QHttpSocketEngine::multicastInterface() const
extern "C" Q_DECL_EXPORT
QNetworkInterface *ritual_own_ZNK17QHttpSocketEngine18multicastInterfaceEv(
    const QHttpSocketEngine *self) {
  return new QNetworkInterface(
      self->QHttpSocketEngine::multicastInterface());
}
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // !defined(QT_NO_NETWORKINTERFACE)
#endif  // !defined(QT_NO_UDPSOCKET)

#if !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_NETWORKINTERFACE)
#if !defined(QT_NO_NETWORKPROXY)
//  bool QHttpSocketEngine::setMulticastInterface(const QNetworkInterface
//      &iface)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QHttpSocketEngine21setMulticastInterfaceERK17QNetworkInterface(
    QHttpSocketEngine *self,
    const QNetworkInterface *iface) {
  return self->QHttpSocketEngine::setMulticastInterface(*iface);
}
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // !defined(QT_NO_NETWORKINTERFACE)
#endif  // !defined(QT_NO_UDPSOCKET)

#if !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_NETWORKPROXY)
//  bool QHttpSocketEngine::hasPendingDatagrams() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK17QHttpSocketEngine19hasPendingDatagramsEv(
    const QHttpSocketEngine *self) {
  return self->QHttpSocketEngine::hasPendingDatagrams();
}
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // !defined(QT_NO_UDPSOCKET)

#if !defined(QT_NO_UDPSOCKET)
#if !defined(QT_NO_NETWORKPROXY)
//  qint64 QHttpSocketEngine::pendingDatagramSize() const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK17QHttpSocketEngine19pendingDatagramSizeEv(
    const QHttpSocketEngine *self) {
  return self->QHttpSocketEngine::pendingDatagramSize();
}
#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // !defined(QT_NO_UDPSOCKET)

#if !defined(QT_NO_NETWORKPROXY)
//  qint64 QHttpSocketEngine::readDatagram(char *data, qint64 maxlen,
//      QIpPacketHeader *a2, PacketHeaderOptions a3)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN17QHttpSocketEngine12readDatagramEPcxP15QIpPacketHeader6QFlagsIN21QAbstractSocketEngine18PacketHeaderOptionEE(
    QHttpSocketEngine *self,
    char *data,
    qint64 maxlen,
    QIpPacketHeader *a2,
    int a3) {
  return self->QHttpSocketEngine::readDatagram(
      data,
      maxlen,
      a2,
      QFlags<QAbstractSocketEngine::PacketHeaderOption>::fromInt(a3));
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  qint64 QHttpSocketEngine::bytesToWrite() const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK17QHttpSocketEngine12bytesToWriteEv(
    const QHttpSocketEngine *self) {
  return self->QHttpSocketEngine::bytesToWrite();
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  int QHttpSocketEngine::option(SocketOption option) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK17QHttpSocketEngine6optionEN21QAbstractSocketEngine12SocketOptionE(
    const QHttpSocketEngine *self,
    QAbstractSocketEngine::SocketOption option) {
  return self->QHttpSocketEngine::option(option);
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  bool QHttpSocketEngine::setOption(SocketOption option, int value)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QHttpSocketEngine9setOptionEN21QAbstractSocketEngine12SocketOptionEi(
    QHttpSocketEngine *self,
    QAbstractSocketEngine::SocketOption option,
    int value) {
  return self->QHttpSocketEngine::setOption(option, value);
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  bool QHttpSocketEngine::isReadNotificationEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK17QHttpSocketEngine25isReadNotificationEnabledEv(
    const QHttpSocketEngine *self) {
  return self->QHttpSocketEngine::isReadNotificationEnabled();
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  bool QHttpSocketEngine::isWriteNotificationEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK17QHttpSocketEngine26isWriteNotificationEnabledEv(
    const QHttpSocketEngine *self) {
  return self->QHttpSocketEngine::isWriteNotificationEnabled();
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  void QHttpSocketEngine::setWriteNotificationEnabled(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QHttpSocketEngine27setWriteNotificationEnabledEb(
    QHttpSocketEngine *self,
    bool enable) {
  self->QHttpSocketEngine::setWriteNotificationEnabled(enable);
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  bool QHttpSocketEngine::isExceptionNotificationEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK17QHttpSocketEngine30isExceptionNotificationEnabledEv(
    const QHttpSocketEngine *self) {
  return self->QHttpSocketEngine::isExceptionNotificationEnabled();
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  void QHttpSocketEngine::setExceptionNotificationEnabled(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QHttpSocketEngine31setExceptionNotificationEnabledEb(
    QHttpSocketEngine *self,
    bool enable) {
  self->QHttpSocketEngine::setExceptionNotificationEnabled(enable);
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  bool QHttpSocketEngine::initialize(QAbstractSocket::SocketType type,
//      QAbstractSocket::NetworkLayerProtocol protocol)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QHttpSocketEngine10initializeEN15QAbstractSocket10SocketTypeENS0_20NetworkLayerProtocolE(
    QHttpSocketEngine *self,
    QAbstractSocket::SocketType type,
    QAbstractSocket::NetworkLayerProtocol protocol) {
  return self->QHttpSocketEngine::initialize(type, protocol);
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  bool QHttpSocketEngine::initialize(qintptr socketDescriptor,
//      QAbstractSocket::SocketState socketState)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QHttpSocketEngine10initializeExN15QAbstractSocket11SocketStateE(
    QHttpSocketEngine *self,
    qintptr socketDescriptor,
    QAbstractSocket::SocketState socketState) {
  return self->QHttpSocketEngine::initialize(socketDescriptor, socketState);
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  qint64 QHttpSocketEngine::write(const char *data, qint64 len)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN17QHttpSocketEngine5writeEPKcx(
    QHttpSocketEngine *self,
    const char *data,
    qint64 len) {
  return self->QHttpSocketEngine::write(data, len);
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  qint64 QHttpSocketEngine::writeDatagram(const char *data, qint64 len,
//      const QIpPacketHeader &a2)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN17QHttpSocketEngine13writeDatagramEPKcxRK15QIpPacketHeader(
    QHttpSocketEngine *self,
    const char *data,
    qint64 len,
    const QIpPacketHeader *a2) {
  return self->QHttpSocketEngine::writeDatagram(data, len, *a2);
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  bool QHttpSocketEngine::waitForRead(QDeadlineTimer deadline, bool
//      *timedOut)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QHttpSocketEngine11waitForReadE14QDeadlineTimerPb(
    QHttpSocketEngine *self,
    const QDeadlineTimer *deadline,
    bool *timedOut) {
  return self->QHttpSocketEngine::waitForRead(*deadline, timedOut);
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  bool QHttpSocketEngine::waitForWrite(QDeadlineTimer deadline, bool
//      *timedOut)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QHttpSocketEngine12waitForWriteE14QDeadlineTimerPb(
    QHttpSocketEngine *self,
    const QDeadlineTimer *deadline,
    bool *timedOut) {
  return self->QHttpSocketEngine::waitForWrite(*deadline, timedOut);
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  bool QHttpSocketEngine::waitForReadOrWrite(bool *readyToRead, bool
//      *readyToWrite, bool checkRead, bool checkWrite, QDeadlineTimer
//      deadline, bool *timedOut)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QHttpSocketEngine18waitForReadOrWriteEPbS0_bb14QDeadlineTimerS0_(
    QHttpSocketEngine *self,
    bool *readyToRead,
    bool *readyToWrite,
    bool checkRead,
    bool checkWrite,
    const QDeadlineTimer *deadline,
    bool *timedOut) {
  return self->QHttpSocketEngine::waitForReadOrWrite(
      readyToRead,
      readyToWrite,
      checkRead,
      checkWrite,
      *deadline,
      timedOut);
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http)
