//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qhttpnetworkreply_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(http)
#if QT_CONFIG(http)
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qhttpnetworkreply_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>
#include <QtCore/qbytearrayview.h>
#include <QtCore/qbytearray.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qhttpnetworkrequest_p.h>
#include <QtCore/private/qnoncontiguousbytedevice_p.h>
#include <QtCore/private/qtools_p.h>
#include <QtNetwork/private/qhttpnetworkheader_p.h>
#include <QtNetwork/private/qhttpnetworkreply_p.h>
#include <QtNetwork/private/qhttpnetworkconnection_p.h>
#ifndef QT_NO_SSL
#    include <QtNetwork/qsslkey.h>
#    include <QtNetwork/qsslcipher.h>
#    include <QtNetwork/qsslconfiguration.h>
#endif
#include <QtNetwork/private/qdecompresshelper_p.h>
#include <cstring>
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

//  from src/network/access/qhttpnetworkrequest.cpp, line 178, as _ZN19QHttpNetworkRequestC1ERK4QUrlNS_9OperationENS_8PriorityE
inline QHttpNetworkRequest::QHttpNetworkRequest(const QUrl &url, Operation operation, Priority priority)
    : d(new QHttpNetworkRequestPrivate(operation, priority, url))
{
}

//  from src/network/access/qhttpnetworkrequest.cpp, line 188, as _ZN19QHttpNetworkRequestD1Ev
inline QHttpNetworkRequest::~QHttpNetworkRequest()
{
}

//  from src/network/access/qhttpnetworkheader.cpp, line 12, as _ZN25QHttpNetworkHeaderPrivateC2ERK4QUrl
inline QHttpNetworkHeaderPrivate::QHttpNetworkHeaderPrivate(const QUrl &newUrl)
    :url(newUrl)
{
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

//  from src/network/access/qhttpnetworkrequest.cpp, line 219, as _ZNK19QHttpNetworkRequest17isFollowRedirectsEv
inline bool QHttpNetworkRequest::isFollowRedirects() const
{
    return d->redirectPolicy != QNetworkRequest::ManualRedirectPolicy;
}

//  from src/network/access/qhttpnetworkrequest.cpp, line 291, as _ZNK19QHttpNetworkRequest9operationEv
inline QHttpNetworkRequest::Operation QHttpNetworkRequest::operation() const
{
    return d->operation;
}

//  from src/network/access/qhttpnetworkheader.cpp, line 9, as _ZN18QHttpNetworkHeaderD2Ev
inline QHttpNetworkHeader::~QHttpNetworkHeader()
    = default;

//  from src/network/access/qhttpnetworkrequest.cpp, line 264, as _ZN19QHttpNetworkRequest14setHeaderFieldERK10QByteArrayS2_
inline void QHttpNetworkRequest::setHeaderField(const QByteArray &name, const QByteArray &data)
{
    d->setHeaderField(name, data);
}

//  from src/network/access/qhttpnetworkrequest.cpp, line 249, as _ZN19QHttpNetworkRequest16setContentLengthEx
inline void QHttpNetworkRequest::setContentLength(qint64 length)
{
    d->setContentLength(length);
}

//  from src/network/access/qhttpnetworkrequest.cpp, line 196, as _ZN19QHttpNetworkRequest6setUrlERK4QUrl
inline void QHttpNetworkRequest::setUrl(const QUrl &url)
{
    d->url = url;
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

//  from src/network/access/qhttpnetworkrequest.cpp, line 45, as _ZN26QHttpNetworkRequestPrivateD1Ev
inline QHttpNetworkRequestPrivate::~QHttpNetworkRequestPrivate()
{
}

//  from src/network/access/qhttpnetworkrequest.cpp, line 259, as _ZNK19QHttpNetworkRequest11headerFieldE14QByteArrayViewRK10QByteArray
inline QByteArray QHttpNetworkRequest::headerField(QByteArrayView name, const QByteArray &defaultValue) const
{
    return d->headerField(name, defaultValue);
}

//  from src/network/access/qhttpnetworkrequest.cpp, line 381, as _ZNK19QHttpNetworkRequest12majorVersionEv
inline int QHttpNetworkRequest::majorVersion() const
{
    return 1;
}

//  from src/network/access/qhttpnetworkrequest.cpp, line 386, as _ZNK19QHttpNetworkRequest12minorVersionEv
inline int QHttpNetworkRequest::minorVersion() const
{
    return 1;
}

//  from src/network/access/qhttpnetworkrequest.cpp, line 244, as _ZNK19QHttpNetworkRequest13contentLengthEv
inline qint64 QHttpNetworkRequest::contentLength() const
{
    return d->contentLength();
}

//  from src/network/access/qhttpnetworkrequest.cpp, line 192, as _ZNK19QHttpNetworkRequest3urlEv
inline QUrl QHttpNetworkRequest::url() const
{
    return d->url;
}

//  from src/network/access/qhttpnetworkrequest.cpp, line 254, as _ZNK19QHttpNetworkRequest6headerEv
inline QHttpHeaders QHttpNetworkRequest::header() const
{
    return d->parser.headers();
}

//  from src/network/access/qhttpnetworkheader.cpp, line 43, as _ZNK25QHttpNetworkHeaderPrivate17headerFieldValuesE14QByteArrayView
inline QList<QByteArray> QHttpNetworkHeaderPrivate::headerFieldValues(QByteArrayView name) const
{
    return parser.headerFieldValues(name);
}

//  from src/network/access/qhttpnetworkheader.cpp, line 48, as _ZN25QHttpNetworkHeaderPrivate14setHeaderFieldERK10QByteArrayS2_
inline void QHttpNetworkHeaderPrivate::setHeaderField(const QByteArray &name, const QByteArray &data)
{
    parser.setHeaderField(name, data);
}

//  from src/network/access/qhttpnetworkheader.cpp, line 29, as _ZN25QHttpNetworkHeaderPrivate16setContentLengthEx
inline void QHttpNetworkHeaderPrivate::setContentLength(qint64 length)
{
    setHeaderField("Content-Length", QByteArray::number(length));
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

//  from src/network/access/qhttpnetworkreply.cpp, line 303, as _ZN24QHttpNetworkReplyPrivateC1ERK4QUrl
inline QHttpNetworkReplyPrivate::QHttpNetworkReplyPrivate(const QUrl &newUrl)
    : QHttpNetworkHeaderPrivate(newUrl)
    , state(NothingDoneState)
    , ssl(false),
      bodyLength(0), contentRead(0), totalProgress(0),
      chunkedTransferEncoding(false),
      connectionCloseEnabled(true),
      forceConnectionCloseEnabled(false),
      lastChunkRead(false),
      currentChunkSize(0), currentChunkRead(0), readBufferMaxSize(0),
      totallyUploadedData(0),
      removedContentLength(-1),
      connection(nullptr),
      autoDecompress(false), responseData(), requestIsPrepared(false)
      ,pipeliningUsed(false), h2Used(false), downstreamLimited(false)
      ,userProvidedDownloadBuffer(nullptr)

{
    QString scheme = newUrl.scheme();
    if (scheme == "preconnect-http"_L1 || scheme == "preconnect-https"_L1)
        // make sure we do not close the socket after preconnecting
        connectionCloseEnabled = false;
}

//  from src/network/access/qhttpnetworkreply.cpp, line 327, as _ZN24QHttpNetworkReplyPrivateD1Ev
inline QHttpNetworkReplyPrivate::~QHttpNetworkReplyPrivate() = default;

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

//  from src/network/access/qhttpnetworkreply.cpp, line 431, as _ZN24QHttpNetworkReplyPrivate11parseStatusE14QByteArrayView
inline bool QHttpNetworkReplyPrivate::parseStatus(QByteArrayView status)
{
    return parser.parseStatus(status);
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

//  from src/network/access/qhttpnetworkreply.cpp, line 498, as _ZN24QHttpNetworkReplyPrivate11parseHeaderE14QByteArrayView
inline void QHttpNetworkReplyPrivate::parseHeader(QByteArrayView header)
{
    parser.parseHeaders(header);
}

//  from src/network/access/qhttpnetworkreply.cpp, line 503, as _ZN24QHttpNetworkReplyPrivate17appendHeaderFieldERK10QByteArrayS2_
inline void QHttpNetworkReplyPrivate::appendHeaderField(const QByteArray &name, const QByteArray &data)
{
    parser.appendHeaderField(name, data);
}

//  from src/network/access/qhttpnetworkreply.cpp, line 569, as _ZN24QHttpNetworkReplyPrivate8readBodyEP9QIODeviceP15QByteDataBuffer
inline qint64 QHttpNetworkReplyPrivate::readBody(QIODevice *socket, QByteDataBuffer *out)
{
    qint64 bytes = 0;

    if (isChunked()) {
        // chunked transfer encoding (rfc 2616, sec 3.6)
        bytes += readReplyBodyChunked(socket, out);
    } else if (bodyLength > 0) {
        // we have a Content-Length
        bytes += readReplyBodyRaw(socket, out, bodyLength - contentRead);
        if (contentRead + bytes == bodyLength)
            state = AllDoneState;
    } else {
        // no content length. just read what's possible
        bytes += readReplyBodyRaw(socket, out, socket->bytesAvailable());
    }
    contentRead += bytes;
    return bytes;
}

//  from src/network/access/qhttpnetworkreply.cpp, line 520, as _ZN24QHttpNetworkReplyPrivate16readBodyVeryFastEP9QIODevicePc
inline qint64 QHttpNetworkReplyPrivate::readBodyVeryFast(QIODevice *socket, char *b)
{
    // This first read is to flush the buffer inside the socket
    qint64 haveRead = 0;
    haveRead = socket->read(b, bodyLength - contentRead);
    if (haveRead == -1) {
        return -1;
    }
    contentRead += haveRead;

    if (contentRead == bodyLength) {
        state = AllDoneState;
    }

    return haveRead;
}

//  from src/network/access/qhttpnetworkreply.cpp, line 539, as _ZN24QHttpNetworkReplyPrivate12readBodyFastEP9QIODeviceP15QByteDataBuffer
inline qint64 QHttpNetworkReplyPrivate::readBodyFast(QIODevice *socket, QByteDataBuffer *rb)
{

    qint64 toBeRead = qMin(socket->bytesAvailable(), bodyLength - contentRead);
    if (readBufferMaxSize)
        toBeRead = qMin(toBeRead, readBufferMaxSize);

    if (!toBeRead)
        return 0;

    QByteArray bd;
    bd.resize(toBeRead);
    qint64 haveRead = socket->read(bd.data(), toBeRead);
    if (haveRead == -1) {
        bd.clear();
        return 0; // ### error checking here;
    }
    bd.resize(haveRead);

    rb->append(bd);

    if (contentRead + haveRead == bodyLength) {
        state = AllDoneState;
    }

    contentRead += haveRead;
    return haveRead;
}

//  from src/network/access/qhttpnetworkreply.cpp, line 343, as _ZN24QHttpNetworkReplyPrivate5clearEv
inline void QHttpNetworkReplyPrivate::clear()
{
    connection = nullptr;
    connectionChannel = nullptr;
    autoDecompress = false;
    clearHttpLayerInformation();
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

//  from src/network/access/qhttpnetworkreply.cpp, line 589, as _ZN24QHttpNetworkReplyPrivate16readReplyBodyRawEP9QIODeviceP15QByteDataBufferx
inline qint64 QHttpNetworkReplyPrivate::readReplyBodyRaw(QIODevice *socket, QByteDataBuffer *out, qint64 size)
{
    // FIXME get rid of this function and just use readBodyFast and give it socket->bytesAvailable()
    qint64 bytes = 0;
    Q_ASSERT(socket);
    Q_ASSERT(out);

    int toBeRead = qMin<qint64>(128*1024, qMin<qint64>(size, socket->bytesAvailable()));

    if (readBufferMaxSize)
        toBeRead = qMin<qint64>(toBeRead, readBufferMaxSize);

    while (toBeRead > 0) {
        QByteArray byteData;
        byteData.resize(toBeRead);
        qint64 haveRead = socket->read(byteData.data(), byteData.size());
        if (haveRead <= 0) {
            // ### error checking here
            byteData.clear();
            return bytes;
        }

        byteData.resize(haveRead);
        out->append(byteData);
        bytes += haveRead;
        size -= haveRead;

        toBeRead = qMin<qint64>(128*1024, qMin<qint64>(size, socket->bytesAvailable()));
    }
    return bytes;

}

//  from src/network/access/qhttpnetworkreply.cpp, line 622, as _ZN24QHttpNetworkReplyPrivate20readReplyBodyChunkedEP9QIODeviceP15QByteDataBuffer
inline qint64 QHttpNetworkReplyPrivate::readReplyBodyChunked(QIODevice *socket, QByteDataBuffer *out)
{
    qint64 bytes = 0;
    while (socket->bytesAvailable()) {

        if (readBufferMaxSize && (bytes > readBufferMaxSize))
            break;

        if (!lastChunkRead && currentChunkRead >= currentChunkSize) {
            // For the first chunk and when we're done with a chunk
            currentChunkSize = 0;
            currentChunkRead = 0;
            if (bytes) {
                // After a chunk
                char crlf[2];
                // read the "\r\n" after the chunk
                qint64 haveRead = socket->read(crlf, 2);
                // FIXME: This code is slightly broken and not optimal. What if the 2 bytes are not available yet?!
                // For nice reasons (the toLong in getChunkSize accepting \n at the beginning
                // it right now still works, but we should definitely fix this.

                if (haveRead != 2)
                    return bytes; // FIXME
                bytes += haveRead;
            }
            // Note that chunk size gets stored in currentChunkSize, what is returned is the bytes read
            bytes += getChunkSize(socket, &currentChunkSize);
            if (currentChunkSize == -1)
                break;
        }
        // if the chunk size is 0, end of the stream
        if (currentChunkSize == 0 || lastChunkRead) {
            lastChunkRead = true;
            // try to read the "\r\n" after the chunk
            char crlf[2];
            qint64 haveRead = socket->read(crlf, 2);
            if (haveRead > 0)
                bytes += haveRead;

            if ((haveRead == 2 && crlf[0] == '\r' && crlf[1] == '\n') || (haveRead == 1 && crlf[0] == '\n'))
                state = AllDoneState;
            else if (haveRead == 1 && crlf[0] == '\r')
                break; // Still waiting for the last \n
            else if (haveRead > 0) {
                // If we read something else then CRLF, we need to close the channel.
                forceConnectionCloseEnabled = true;
                state = AllDoneState;
            }
            break;
        }

        // otherwise, try to begin reading this chunk / to read what is missing for this chunk
        qint64 haveRead = readReplyBodyRaw (socket, out, currentChunkSize - currentChunkRead);
        currentChunkRead += haveRead;
        bytes += haveRead;

        // ### error checking here

    }
    return bytes;
}

//  from src/network/access/qhttpnetworkreply.cpp, line 684, as _ZN24QHttpNetworkReplyPrivate12getChunkSizeEP9QIODevicePx
inline qint64 QHttpNetworkReplyPrivate::getChunkSize(QIODevice *socket, qint64 *chunkSize)
{
    qint64 bytes = 0;
    char crlf[2];
    *chunkSize = -1;

    int bytesAvailable = socket->bytesAvailable();
    // FIXME rewrite to permanent loop without bytesAvailable
    while (bytesAvailable > bytes) {
        qint64 sniffedBytes = socket->peek(crlf, 2);
        int fragmentSize = fragment.size();

        // check the next two bytes for a "\r\n", skip blank lines
        if ((fragmentSize && sniffedBytes == 2 && crlf[0] == '\r' && crlf[1] == '\n')
           ||(fragmentSize > 1 && fragment.endsWith('\r')  && crlf[0] == '\n'))
        {
            bytes += socket->read(crlf, 1);     // read the \r or \n
            if (crlf[0] == '\r')
                bytes += socket->read(crlf, 1); // read the \n
            bool ok = false;
            // ignore the chunk-extension
            const auto fragmentView = QByteArrayView(fragment).mid(0, fragment.indexOf(';')).trimmed();
            *chunkSize = fragmentView.toLong(&ok, 16);
            fragment.clear();
            break; // size done
        } else {
            // read the fragment to the buffer
            char c = 0;
            qint64 haveRead = socket->read(&c, 1);
            if (haveRead < 0) {
                return -1; // FIXME
            }
            bytes += haveRead;
            fragment.append(c);
        }
    }

    return bytes;
}

//  from src/network/access/qhttpnetworkreply.cpp, line 724, as _ZNK24QHttpNetworkReplyPrivate13isRedirectingEv
inline bool QHttpNetworkReplyPrivate::isRedirecting() const
{
    // We're in the process of redirecting - if the HTTP status code says so and
    // followRedirect is switched on
    return (QHttpNetworkReply::isHttpRedirect(parser.getStatusCode())
            && request.isFollowRedirects());
}

//  from src/network/access/qhttpnetworkreply.cpp, line 732, as _ZN24QHttpNetworkReplyPrivate17shouldEmitSignalsEv
inline bool QHttpNetworkReplyPrivate::shouldEmitSignals()
{
    // for 401 & 407 don't emit the data signals. Content along with these
    // responses are sent only if the authentication fails.
    return parser.getStatusCode() != 401 && parser.getStatusCode() != 407;
}

//  from src/network/access/qhttpnetworkreply.cpp, line 739, as _ZN24QHttpNetworkReplyPrivate13expectContentEv
inline bool QHttpNetworkReplyPrivate::expectContent()
{
    int statusCode = parser.getStatusCode();
    // check whether we can expect content after the headers (rfc 2616, sec4.4)
    if ((statusCode >= 100 && statusCode < 200)
        || statusCode == 204 || statusCode == 304)
        return false;
    if (request.operation() == QHttpNetworkRequest::Head)
        return false; // no body expected for HEAD request
    qint64 expectedContentLength = contentLength();
    if (expectedContentLength == 0)
        return false;
    if (expectedContentLength == -1 && bodyLength == 0) {
        // The content-length header was stripped, but its value was 0.
        // This would be the case for an explicitly zero-length compressed response.
        return false;
    }
    return true;
}

//  from src/network/access/qhttpnetworkreply.cpp, line 759, as _ZN24QHttpNetworkReplyPrivate9eraseDataEv
inline void QHttpNetworkReplyPrivate::eraseData()
{
    responseData.clear();
}

//  from src/network/access/qhttpnetworkreply.cpp, line 352, as _ZNK24QHttpNetworkReplyPrivate14bytesAvailableEv
inline qint64 QHttpNetworkReplyPrivate::bytesAvailable() const
{
    return (state != ReadingDataState ? 0 : fragment.size());
}

//  from src/network/access/qhttpnetworkreply.cpp, line 508, as _ZN24QHttpNetworkReplyPrivate9isChunkedEv
inline bool QHttpNetworkReplyPrivate::isChunked()
{
    return chunkedTransferEncoding;
}

//  from src/network/access/qhttpnetworkreply.cpp, line 513, as _ZN24QHttpNetworkReplyPrivate24isConnectionCloseEnabledEv
inline bool QHttpNetworkReplyPrivate::isConnectionCloseEnabled()
{
    return connectionCloseEnabled || forceConnectionCloseEnabled;
}

//  from src/network/access/qhttpnetworkreply.cpp, line 357, as _ZNK24QHttpNetworkReplyPrivate12isCompressedEv
inline bool QHttpNetworkReplyPrivate::isCompressed() const
{
    return QDecompressHelper::isSupportedEncoding(headerField("content-encoding"));
}

//  from src/network/access/qhttpnetworkreply.cpp, line 368, as _ZN24QHttpNetworkReplyPrivate26removeAutoDecompressHeaderEv
inline void QHttpNetworkReplyPrivate::removeAutoDecompressHeader()
{
    // The header "Content-Encoding  = gzip" is retained.
    // Content-Length is removed since the actual one sent by the server is for compressed data
    constexpr auto name = QByteArrayView("content-length");
    QByteArray contentLength = parser.firstHeaderField(name);
    bool parseOk = false;
    qint64 value = contentLength.toLongLong(&parseOk);
    if (parseOk) {
        removedContentLength = value;
        parser.removeHeaderField(name);
    }
}

//  from src/network/access/qhttpnetworkheader.cpp, line 68, as _ZNK25QHttpNetworkHeaderPrivateeqERKS_
inline bool QHttpNetworkHeaderPrivate::operator==(const QHttpNetworkHeaderPrivate &other) const
{
   return (url == other.url);
}
//  -----------------------------------------------------------------------

//  A QHttpNetworkReplyPrivate that Python can take functions over in. Every QHttpNetworkReplyPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQHttpNetworkReplyPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQHttpNetworkReplyPrivate : public QHttpNetworkReplyPrivate {
public:
  using QHttpNetworkReplyPrivate::QHttpNetworkReplyPrivate;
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
      CuteQHttpNetworkReplyPrivateCall0 cuteCall = reinterpret_cast<CuteQHttpNetworkReplyPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QHttpNetworkReplyPrivate::QHttpNetworkReplyPrivate(const QUrl &newUrl)
extern "C" Q_DECL_EXPORT
QHttpNetworkReplyPrivate *ritual_ZN24QHttpNetworkReplyPrivateC1ERK4QUrl(
    const QUrl *newUrl) {
  return new CuteQHttpNetworkReplyPrivate(*newUrl);
}

//  QHttpNetworkReplyPrivate::~QHttpNetworkReplyPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QHttpNetworkReplyPrivateD1Ev(
    QHttpNetworkReplyPrivate *self) {
  delete self;
}

//  qint64 QHttpNetworkReplyPrivate::readStatus(QIODevice *socket)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN24QHttpNetworkReplyPrivate10readStatusEP9QIODevice(
    QHttpNetworkReplyPrivate *self,
    QIODevice *socket) {
  return self->readStatus(socket);
}

//  bool QHttpNetworkReplyPrivate::parseStatus(QByteArrayView status)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QHttpNetworkReplyPrivate11parseStatusE14QByteArrayView(
    QHttpNetworkReplyPrivate *self,
    const QByteArrayView *status) {
  return self->parseStatus(*status);
}

//  qint64 QHttpNetworkReplyPrivate::readHeader(QIODevice *socket)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN24QHttpNetworkReplyPrivate10readHeaderEP9QIODevice(
    QHttpNetworkReplyPrivate *self,
    QIODevice *socket) {
  return self->readHeader(socket);
}

//  void QHttpNetworkReplyPrivate::parseHeader(QByteArrayView header)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QHttpNetworkReplyPrivate11parseHeaderE14QByteArrayView(
    QHttpNetworkReplyPrivate *self,
    const QByteArrayView *header) {
  self->parseHeader(*header);
}

//  void QHttpNetworkReplyPrivate::appendHeaderField(const QByteArray &name,
//      const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QHttpNetworkReplyPrivate17appendHeaderFieldERK10QByteArrayS2_(
    QHttpNetworkReplyPrivate *self,
    const QByteArray *name,
    const QByteArray *data) {
  self->appendHeaderField(*name, *data);
}

//  qint64 QHttpNetworkReplyPrivate::readBody(QIODevice *socket,
//      QByteDataBuffer *out)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN24QHttpNetworkReplyPrivate8readBodyEP9QIODeviceP15QByteDataBuffer(
    QHttpNetworkReplyPrivate *self,
    QIODevice *socket,
    QByteDataBuffer *out) {
  return self->readBody(socket, out);
}

//  qint64 QHttpNetworkReplyPrivate::readBodyVeryFast(QIODevice *socket, char
//      *b)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN24QHttpNetworkReplyPrivate16readBodyVeryFastEP9QIODevicePc(
    QHttpNetworkReplyPrivate *self,
    QIODevice *socket,
    char *b) {
  return self->readBodyVeryFast(socket, b);
}

//  qint64 QHttpNetworkReplyPrivate::readBodyFast(QIODevice *socket,
//      QByteDataBuffer *rb)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN24QHttpNetworkReplyPrivate12readBodyFastEP9QIODeviceP15QByteDataBuffer(
    QHttpNetworkReplyPrivate *self,
    QIODevice *socket,
    QByteDataBuffer *rb) {
  return self->readBodyFast(socket, rb);
}

//  void QHttpNetworkReplyPrivate::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QHttpNetworkReplyPrivate5clearEv(
    QHttpNetworkReplyPrivate *self) {
  self->clear();
}

//  void QHttpNetworkReplyPrivate::clearHttpLayerInformation()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QHttpNetworkReplyPrivate25clearHttpLayerInformationEv(
    QHttpNetworkReplyPrivate *self) {
  self->clearHttpLayerInformation();
}

//  qint64 QHttpNetworkReplyPrivate::readReplyBodyRaw(QIODevice *in,
//      QByteDataBuffer *out, qint64 size)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN24QHttpNetworkReplyPrivate16readReplyBodyRawEP9QIODeviceP15QByteDataBufferx(
    QHttpNetworkReplyPrivate *self,
    QIODevice *in,
    QByteDataBuffer *out,
    qint64 size) {
  return self->readReplyBodyRaw(in, out, size);
}

//  qint64 QHttpNetworkReplyPrivate::readReplyBodyChunked(QIODevice *in,
//      QByteDataBuffer *out)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN24QHttpNetworkReplyPrivate20readReplyBodyChunkedEP9QIODeviceP15QByteDataBuffer(
    QHttpNetworkReplyPrivate *self,
    QIODevice *in,
    QByteDataBuffer *out) {
  return self->readReplyBodyChunked(in, out);
}

//  qint64 QHttpNetworkReplyPrivate::getChunkSize(QIODevice *in, qint64
//      *chunkSize)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN24QHttpNetworkReplyPrivate12getChunkSizeEP9QIODevicePx(
    QHttpNetworkReplyPrivate *self,
    QIODevice *in,
    qint64 *chunkSize) {
  return self->getChunkSize(in, chunkSize);
}

//  bool QHttpNetworkReplyPrivate::isRedirecting() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QHttpNetworkReplyPrivate13isRedirectingEv(
    const QHttpNetworkReplyPrivate *self) {
  return self->isRedirecting();
}

//  bool QHttpNetworkReplyPrivate::shouldEmitSignals()
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QHttpNetworkReplyPrivate17shouldEmitSignalsEv(
    QHttpNetworkReplyPrivate *self) {
  return self->shouldEmitSignals();
}

//  bool QHttpNetworkReplyPrivate::expectContent()
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QHttpNetworkReplyPrivate13expectContentEv(
    QHttpNetworkReplyPrivate *self) {
  return self->expectContent();
}

//  void QHttpNetworkReplyPrivate::eraseData()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QHttpNetworkReplyPrivate9eraseDataEv(
    QHttpNetworkReplyPrivate *self) {
  self->eraseData();
}

//  qint64 QHttpNetworkReplyPrivate::bytesAvailable() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK24QHttpNetworkReplyPrivate14bytesAvailableEv(
    const QHttpNetworkReplyPrivate *self) {
  return self->bytesAvailable();
}

//  bool QHttpNetworkReplyPrivate::isChunked()
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QHttpNetworkReplyPrivate9isChunkedEv(
    QHttpNetworkReplyPrivate *self) {
  return self->isChunked();
}

//  bool QHttpNetworkReplyPrivate::isConnectionCloseEnabled()
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QHttpNetworkReplyPrivate24isConnectionCloseEnabledEv(
    QHttpNetworkReplyPrivate *self) {
  return self->isConnectionCloseEnabled();
}

//  bool QHttpNetworkReplyPrivate::isCompressed() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QHttpNetworkReplyPrivate12isCompressedEv(
    const QHttpNetworkReplyPrivate *self) {
  return self->isCompressed();
}

//  void QHttpNetworkReplyPrivate::removeAutoDecompressHeader()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QHttpNetworkReplyPrivate26removeAutoDecompressHeaderEv(
    QHttpNetworkReplyPrivate *self) {
  self->removeAutoDecompressHeader();
}

//  QHttpNetworkReplyPrivate as the QHttpNetworkHeaderPrivate it is built on
extern "C" Q_DECL_EXPORT
QHttpNetworkHeaderPrivate *ritual_cast_QHttpNetworkReplyPrivate_QHttpNetworkHeaderPrivate(
    QHttpNetworkReplyPrivate *self) {
  return static_cast<QHttpNetworkHeaderPrivate *>(self);
}

#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(http)
#if QT_CONFIG(http)
#include <QtNetwork/private/qhttpnetworkrequest_p.h>
#include <QtCore/qstring.h>
#include <QtNetwork/private/qbytedatabuffer_p.h>

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/network/access/qhttpnetworkrequest.cpp, line 279, as _ZN19QHttpNetworkRequestaSERKS_
inline QHttpNetworkRequest &QHttpNetworkRequest::operator=(const QHttpNetworkRequest &other)
{
    QHttpNetworkHeader::operator=(other);
    d = other.d;
    return *this;
}

//  -----------------------------------------------------------------------

//  reads the data member QHttpNetworkRequest
//      QHttpNetworkReplyPrivate::request
extern "C" Q_DECL_EXPORT
QHttpNetworkRequest *ritual_get_24QHttpNetworkReplyPrivate7request(
    QHttpNetworkReplyPrivate *self) {
  return &self->request;
}

//  writes the data member QHttpNetworkRequest
//      QHttpNetworkReplyPrivate::request
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpNetworkReplyPrivate7request(
    QHttpNetworkReplyPrivate *self,
    const QHttpNetworkRequest *value) {
  self->request = *value;
}

//  reads the data member bool QHttpNetworkReplyPrivate::ssl
extern "C" Q_DECL_EXPORT
bool ritual_get_24QHttpNetworkReplyPrivate3ssl(
    QHttpNetworkReplyPrivate *self) {
  return self->ssl;
}

//  writes the data member bool QHttpNetworkReplyPrivate::ssl
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpNetworkReplyPrivate3ssl(
    QHttpNetworkReplyPrivate *self,
    bool value) {
  self->ssl = value;
}

//  reads the data member QString QHttpNetworkReplyPrivate::errorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QHttpNetworkReplyPrivate11errorString(
    QHttpNetworkReplyPrivate *self) {
  return new QString(self->errorString);
}

//  writes the data member QString QHttpNetworkReplyPrivate::errorString
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpNetworkReplyPrivate11errorString(
    QHttpNetworkReplyPrivate *self,
    const QString *value) {
  self->errorString = *value;
}

//  reads the data member qint64 QHttpNetworkReplyPrivate::bodyLength
extern "C" Q_DECL_EXPORT
qint64 ritual_get_24QHttpNetworkReplyPrivate10bodyLength(
    QHttpNetworkReplyPrivate *self) {
  return self->bodyLength;
}

//  writes the data member qint64 QHttpNetworkReplyPrivate::bodyLength
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpNetworkReplyPrivate10bodyLength(
    QHttpNetworkReplyPrivate *self,
    qint64 value) {
  self->bodyLength = value;
}

//  reads the data member qint64 QHttpNetworkReplyPrivate::contentRead
extern "C" Q_DECL_EXPORT
qint64 ritual_get_24QHttpNetworkReplyPrivate11contentRead(
    QHttpNetworkReplyPrivate *self) {
  return self->contentRead;
}

//  writes the data member qint64 QHttpNetworkReplyPrivate::contentRead
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpNetworkReplyPrivate11contentRead(
    QHttpNetworkReplyPrivate *self,
    qint64 value) {
  self->contentRead = value;
}

//  reads the data member qint64 QHttpNetworkReplyPrivate::totalProgress
extern "C" Q_DECL_EXPORT
qint64 ritual_get_24QHttpNetworkReplyPrivate13totalProgress(
    QHttpNetworkReplyPrivate *self) {
  return self->totalProgress;
}

//  writes the data member qint64 QHttpNetworkReplyPrivate::totalProgress
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpNetworkReplyPrivate13totalProgress(
    QHttpNetworkReplyPrivate *self,
    qint64 value) {
  self->totalProgress = value;
}

//  reads the data member QByteArray QHttpNetworkReplyPrivate::fragment
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_24QHttpNetworkReplyPrivate8fragment(
    QHttpNetworkReplyPrivate *self) {
  return &self->fragment;
}

//  writes the data member QByteArray QHttpNetworkReplyPrivate::fragment
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpNetworkReplyPrivate8fragment(
    QHttpNetworkReplyPrivate *self,
    const QByteArray *value) {
  self->fragment = *value;
}

//  reads the data member bool
//      QHttpNetworkReplyPrivate::chunkedTransferEncoding
extern "C" Q_DECL_EXPORT
bool ritual_get_24QHttpNetworkReplyPrivate23chunkedTransferEncoding(
    QHttpNetworkReplyPrivate *self) {
  return self->chunkedTransferEncoding;
}

//  writes the data member bool
//      QHttpNetworkReplyPrivate::chunkedTransferEncoding
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpNetworkReplyPrivate23chunkedTransferEncoding(
    QHttpNetworkReplyPrivate *self,
    bool value) {
  self->chunkedTransferEncoding = value;
}

//  reads the data member bool
//      QHttpNetworkReplyPrivate::connectionCloseEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_24QHttpNetworkReplyPrivate22connectionCloseEnabled(
    QHttpNetworkReplyPrivate *self) {
  return self->connectionCloseEnabled;
}

//  writes the data member bool
//      QHttpNetworkReplyPrivate::connectionCloseEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpNetworkReplyPrivate22connectionCloseEnabled(
    QHttpNetworkReplyPrivate *self,
    bool value) {
  self->connectionCloseEnabled = value;
}

//  reads the data member bool
//      QHttpNetworkReplyPrivate::forceConnectionCloseEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_24QHttpNetworkReplyPrivate27forceConnectionCloseEnabled(
    QHttpNetworkReplyPrivate *self) {
  return self->forceConnectionCloseEnabled;
}

//  writes the data member bool
//      QHttpNetworkReplyPrivate::forceConnectionCloseEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpNetworkReplyPrivate27forceConnectionCloseEnabled(
    QHttpNetworkReplyPrivate *self,
    bool value) {
  self->forceConnectionCloseEnabled = value;
}

//  reads the data member bool QHttpNetworkReplyPrivate::lastChunkRead
extern "C" Q_DECL_EXPORT
bool ritual_get_24QHttpNetworkReplyPrivate13lastChunkRead(
    QHttpNetworkReplyPrivate *self) {
  return self->lastChunkRead;
}

//  writes the data member bool QHttpNetworkReplyPrivate::lastChunkRead
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpNetworkReplyPrivate13lastChunkRead(
    QHttpNetworkReplyPrivate *self,
    bool value) {
  self->lastChunkRead = value;
}

//  reads the data member qint64 QHttpNetworkReplyPrivate::currentChunkSize
extern "C" Q_DECL_EXPORT
qint64 ritual_get_24QHttpNetworkReplyPrivate16currentChunkSize(
    QHttpNetworkReplyPrivate *self) {
  return self->currentChunkSize;
}

//  writes the data member qint64 QHttpNetworkReplyPrivate::currentChunkSize
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpNetworkReplyPrivate16currentChunkSize(
    QHttpNetworkReplyPrivate *self,
    qint64 value) {
  self->currentChunkSize = value;
}

//  reads the data member qint64 QHttpNetworkReplyPrivate::currentChunkRead
extern "C" Q_DECL_EXPORT
qint64 ritual_get_24QHttpNetworkReplyPrivate16currentChunkRead(
    QHttpNetworkReplyPrivate *self) {
  return self->currentChunkRead;
}

//  writes the data member qint64 QHttpNetworkReplyPrivate::currentChunkRead
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpNetworkReplyPrivate16currentChunkRead(
    QHttpNetworkReplyPrivate *self,
    qint64 value) {
  self->currentChunkRead = value;
}

//  reads the data member qint64 QHttpNetworkReplyPrivate::readBufferMaxSize
extern "C" Q_DECL_EXPORT
qint64 ritual_get_24QHttpNetworkReplyPrivate17readBufferMaxSize(
    QHttpNetworkReplyPrivate *self) {
  return self->readBufferMaxSize;
}

//  writes the data member qint64 QHttpNetworkReplyPrivate::readBufferMaxSize
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpNetworkReplyPrivate17readBufferMaxSize(
    QHttpNetworkReplyPrivate *self,
    qint64 value) {
  self->readBufferMaxSize = value;
}

//  reads the data member qint64
//      QHttpNetworkReplyPrivate::totallyUploadedData
extern "C" Q_DECL_EXPORT
qint64 ritual_get_24QHttpNetworkReplyPrivate19totallyUploadedData(
    QHttpNetworkReplyPrivate *self) {
  return self->totallyUploadedData;
}

//  writes the data member qint64
//      QHttpNetworkReplyPrivate::totallyUploadedData
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpNetworkReplyPrivate19totallyUploadedData(
    QHttpNetworkReplyPrivate *self,
    qint64 value) {
  self->totallyUploadedData = value;
}

//  reads the data member qint64
//      QHttpNetworkReplyPrivate::removedContentLength
extern "C" Q_DECL_EXPORT
qint64 ritual_get_24QHttpNetworkReplyPrivate20removedContentLength(
    QHttpNetworkReplyPrivate *self) {
  return self->removedContentLength;
}

//  writes the data member qint64
//      QHttpNetworkReplyPrivate::removedContentLength
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpNetworkReplyPrivate20removedContentLength(
    QHttpNetworkReplyPrivate *self,
    qint64 value) {
  self->removedContentLength = value;
}

//  reads the data member QNetworkReply::NetworkError
//      QHttpNetworkReplyPrivate::httpErrorCode
extern "C" Q_DECL_EXPORT
QNetworkReply::NetworkError ritual_get_24QHttpNetworkReplyPrivate13httpErrorCode(
    QHttpNetworkReplyPrivate *self) {
  return self->httpErrorCode;
}

//  writes the data member QNetworkReply::NetworkError
//      QHttpNetworkReplyPrivate::httpErrorCode
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpNetworkReplyPrivate13httpErrorCode(
    QHttpNetworkReplyPrivate *self,
    QNetworkReply::NetworkError value) {
  self->httpErrorCode = value;
}

//  reads the data member bool QHttpNetworkReplyPrivate::autoDecompress
extern "C" Q_DECL_EXPORT
bool ritual_get_24QHttpNetworkReplyPrivate14autoDecompress(
    QHttpNetworkReplyPrivate *self) {
  return self->autoDecompress;
}

//  writes the data member bool QHttpNetworkReplyPrivate::autoDecompress
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpNetworkReplyPrivate14autoDecompress(
    QHttpNetworkReplyPrivate *self,
    bool value) {
  self->autoDecompress = value;
}

//  reads the data member QByteDataBuffer
//      QHttpNetworkReplyPrivate::responseData
extern "C" Q_DECL_EXPORT
QByteDataBuffer *ritual_get_24QHttpNetworkReplyPrivate12responseData(
    QHttpNetworkReplyPrivate *self) {
  return &self->responseData;
}

//  writes the data member QByteDataBuffer
//      QHttpNetworkReplyPrivate::responseData
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpNetworkReplyPrivate12responseData(
    QHttpNetworkReplyPrivate *self,
    const QByteDataBuffer *value) {
  self->responseData = *value;
}

//  reads the data member bool QHttpNetworkReplyPrivate::requestIsPrepared
extern "C" Q_DECL_EXPORT
bool ritual_get_24QHttpNetworkReplyPrivate17requestIsPrepared(
    QHttpNetworkReplyPrivate *self) {
  return self->requestIsPrepared;
}

//  writes the data member bool QHttpNetworkReplyPrivate::requestIsPrepared
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpNetworkReplyPrivate17requestIsPrepared(
    QHttpNetworkReplyPrivate *self,
    bool value) {
  self->requestIsPrepared = value;
}

//  reads the data member bool QHttpNetworkReplyPrivate::pipeliningUsed
extern "C" Q_DECL_EXPORT
bool ritual_get_24QHttpNetworkReplyPrivate14pipeliningUsed(
    QHttpNetworkReplyPrivate *self) {
  return self->pipeliningUsed;
}

//  writes the data member bool QHttpNetworkReplyPrivate::pipeliningUsed
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpNetworkReplyPrivate14pipeliningUsed(
    QHttpNetworkReplyPrivate *self,
    bool value) {
  self->pipeliningUsed = value;
}

//  reads the data member bool QHttpNetworkReplyPrivate::h2Used
extern "C" Q_DECL_EXPORT
bool ritual_get_24QHttpNetworkReplyPrivate6h2Used(
    QHttpNetworkReplyPrivate *self) {
  return self->h2Used;
}

//  writes the data member bool QHttpNetworkReplyPrivate::h2Used
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpNetworkReplyPrivate6h2Used(
    QHttpNetworkReplyPrivate *self,
    bool value) {
  self->h2Used = value;
}

//  reads the data member bool QHttpNetworkReplyPrivate::downstreamLimited
extern "C" Q_DECL_EXPORT
bool ritual_get_24QHttpNetworkReplyPrivate17downstreamLimited(
    QHttpNetworkReplyPrivate *self) {
  return self->downstreamLimited;
}

//  writes the data member bool QHttpNetworkReplyPrivate::downstreamLimited
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpNetworkReplyPrivate17downstreamLimited(
    QHttpNetworkReplyPrivate *self,
    bool value) {
  self->downstreamLimited = value;
}

//  reads the data member char *
//      QHttpNetworkReplyPrivate::userProvidedDownloadBuffer
extern "C" Q_DECL_EXPORT
char *ritual_get_24QHttpNetworkReplyPrivate26userProvidedDownloadBuffer(
    QHttpNetworkReplyPrivate *self) {
  return self->userProvidedDownloadBuffer;
}

//  writes the data member char *
//      QHttpNetworkReplyPrivate::userProvidedDownloadBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpNetworkReplyPrivate26userProvidedDownloadBuffer(
    QHttpNetworkReplyPrivate *self,
    char *value) {
  self->userProvidedDownloadBuffer = value;
}

//  reads the data member QUrl QHttpNetworkReplyPrivate::redirectUrl
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_24QHttpNetworkReplyPrivate11redirectUrl(
    QHttpNetworkReplyPrivate *self) {
  return &self->redirectUrl;
}

//  writes the data member QUrl QHttpNetworkReplyPrivate::redirectUrl
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpNetworkReplyPrivate11redirectUrl(
    QHttpNetworkReplyPrivate *self,
    const QUrl *value) {
  self->redirectUrl = *value;
}

#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(http)
#if QT_CONFIG(http)

//  reads the data member QPointer<QHttpNetworkConnection>
//      QHttpNetworkReplyPrivate::connection
extern "C" Q_DECL_EXPORT
QHttpNetworkConnection *ritual_get_24QHttpNetworkReplyPrivate10connection(
    QHttpNetworkReplyPrivate *self) {
  return (self->connection).data();
}

//  writes the data member QPointer<QHttpNetworkConnection>
//      QHttpNetworkReplyPrivate::connection
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpNetworkReplyPrivate10connection(
    QHttpNetworkReplyPrivate *self,
    QHttpNetworkConnection *value) {
  self->connection = QPointer<QHttpNetworkConnection>(value);
}

//  reads the data member QPointer<QHttpNetworkConnectionChannel>
//      QHttpNetworkReplyPrivate::connectionChannel
extern "C" Q_DECL_EXPORT
QHttpNetworkConnectionChannel *ritual_get_24QHttpNetworkReplyPrivate17connectionChannel(
    QHttpNetworkReplyPrivate *self) {
  return (self->connectionChannel).data();
}

//  writes the data member QPointer<QHttpNetworkConnectionChannel>
//      QHttpNetworkReplyPrivate::connectionChannel
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpNetworkReplyPrivate17connectionChannel(
    QHttpNetworkReplyPrivate *self,
    QHttpNetworkConnectionChannel *value) {
  self->connectionChannel = QPointer<QHttpNetworkConnectionChannel>(value);
}

#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(http)
#if QT_CONFIG(http)

//  a Python function taken by a CuteQHttpNetworkReplyPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QHttpNetworkReplyPrivate(
    QHttpNetworkReplyPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQHttpNetworkReplyPrivate *>(self)->take(key, call);
}

//  the QMetaType of QHttpNetworkReplyPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHttpNetworkReplyPrivate() {
  return new QMetaType(QMetaType::fromType<QHttpNetworkReplyPrivate>());
}

#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http)
