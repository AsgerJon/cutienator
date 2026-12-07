//  Written by dev_tooling.RitualGenerator from the records of
//  QtHttpServer/6.12.0/QtHttpServer/private/qhttpserverparser_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtHttpServer/QtHttpServer>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHttpServer/private/qhttpserverparser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/qhostaddress.h>
#include <QtCore/qbytearrayview.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHttpServer/private/qhttpserverrequest_p.h>
#include <QtHttpServer/private/qhttpserverparser_p.h>
#include <QtCore/qloggingcategory.h>
#include <QtNetwork/qhttpheaders.h>
#if QT_CONFIG(http)
#include <QtNetwork/private/qhttp2connection_p.h>
#endif
#include <limits>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from ../qthttpserver/src/httpserver/qhttpserverparser.cpp, line 23, as local:qhttpserverparser.cpp:parseRequestMethod
namespace {
inline QHttpServerRequest::Method parseRequestMethod(QByteArrayView str)
{
    if (str == "GET")
        return QHttpServerRequest::Method::Get;
    else if (str == "PUT")
        return QHttpServerRequest::Method::Put;
    else if (str == "DELETE")
        return QHttpServerRequest::Method::Delete;
    else if (str == "POST")
        return QHttpServerRequest::Method::Post;
    else if (str == "HEAD")
        return QHttpServerRequest::Method::Head;
    else if (str == "OPTIONS")
        return QHttpServerRequest::Method::Options;
    else if (str == "PATCH")
        return QHttpServerRequest::Method::Patch;
    else if (str == "CONNECT")
        return QHttpServerRequest::Method::Connect;
    else
        return QHttpServerRequest::Method::Unknown;
}
}  // namespace

//  from ../qthttpserver/src/httpserver/qhttpserverparser.cpp, line 45, as local:qhttpserverparser.cpp:getErrorString
namespace {
inline const char* getErrorString(QHttpServerResponder::StatusCode code)
{
    switch (code) {
    case QHttpServerResponder::StatusCode::PayloadTooLarge:
        return "Request Entity Too Large";
    case QHttpServerResponder::StatusCode::UriTooLong:
        return "Request-URI Too Long";
    case QHttpServerResponder::StatusCode::RequestHeaderFieldsTooLarge:
        return "Request Header Fields Too Large";
    default:
        return "Bad Request";
    };
}
}  // namespace

//  from ../qthttpserver/src/httpserver/qhttpserverparser.cpp, line 351, as _ZN17QHttpServerParserC1ERK12QHostAddresstS2_tP24QHttpServerRequestFilter
inline QHttpServerParser::QHttpServerParser(const QHostAddress &remoteAddress, quint16 remotePort,
                                     const QHostAddress &localAddress, quint16 localPort,
                                     QHttpServerRequestFilter *filter)
    : remoteAddress(remoteAddress),
      remotePort(remotePort),
      localAddress(localAddress),
      localPort(localPort),
      filter(filter)
{
    clear();
    headerParser.setMaxHeaderFieldSize(std::numeric_limits<qsizetype>::max());
    headerParser.setMaxTotalHeaderSize(std::numeric_limits<qsizetype>::max());
    headerParser.setMaxHeaderFields(std::numeric_limits<qsizetype>::max());
}

//  from ../qthttpserver/src/httpserver/qhttpserverparser.cpp, line 64, as _ZN17QHttpServerParser16parseRequestLineE14QByteArrayView
inline bool QHttpServerParser::parseRequestLine(QByteArrayView line)
{
    // Request-Line   = Method SP Request-URI SP HTTP-Version CRLF
    auto i = line.indexOf(' ');
    if (i == -1)
        return false;
    const auto requestMethod = line.first(i);
    i++;

    while (i < line.size() && line[i] == ' ')
        i++;

    auto j = line.indexOf(' ', i);
    if (j == -1)
        return false;

    const auto requestUrl = line.sliced(i, j - i);
    i = j + 1;

    while (i < line.size() && line[i] == ' ')
        i++;

    if (i >= line.size())
        return false;

    j = line.indexOf(' ', i);

    const auto protocol = j == -1 ? line.sliced(i) : line.sliced(i, j - i);
    if (protocol.size() != 8 || !protocol.startsWith("HTTP"))
        return false;

    headerParser.setMajorVersion(protocol[5] - '0');
    headerParser.setMinorVersion(protocol[7] - '0');
    majorVersion = protocol[5] - '0';
    minorVersion = protocol[7] - '0';

    method = parseRequestMethod(requestMethod);
    url = QUrl::fromEncoded(requestUrl.toByteArray());
    return true;
}

//  from ../qthttpserver/src/httpserver/qhttpserverparser.cpp, line 341, as _ZN17QHttpServerParser12sendContinueEP9QIODevice
inline qsizetype QHttpServerParser::sendContinue(QIODevice *socket)
{
    qsizetype ret = socket->write("HTTP/1.1 100 Continue\r\n\r\n");
    state = State::ReadingData;
    return ret;
}

//  from ../qthttpserver/src/httpserver/qhttpserverparser.cpp, line 483, as _ZN17QHttpServerParser12readBodyFastEP9QIODevice
inline qsizetype QHttpServerParser::readBodyFast(QIODevice *socket)
{

    qsizetype toBeRead = qMin(socket->bytesAvailable(), bodyLength - contentRead);
    if (!toBeRead)
        return 0;

    QByteArray bd;
    bd.resize(toBeRead);
    qsizetype haveRead = socket->read(bd.data(), toBeRead);
    if (haveRead == -1) {
        bd.clear();
        return 0; // ### error checking here;
    }
    bd.resize(haveRead);

    bodyBuffer.append(bd);

    contentRead += haveRead;

    if (contentRead == bodyLength)
        state = State::AllDone;

    return haveRead;
}

//  from ../qthttpserver/src/httpserver/qhttpserverparser.cpp, line 512, as _ZN17QHttpServerParser18readRequestBodyRawEP9QIODevicex
inline qsizetype QHttpServerParser::readRequestBodyRaw(QIODevice *socket, qsizetype size)
{
    // FIXME get rid of this function and just use readBodyFast and give it socket->bytesAvailable()
    qsizetype bytes = 0;
    Q_ASSERT(socket);

    int toBeRead = qMin<qsizetype>(128 * 1024, qMin<qint64>(size, socket->bytesAvailable()));

    while (toBeRead > 0) {
        QByteArray byteData;
        byteData.resize(toBeRead);
        qsizetype haveRead = socket->read(byteData.data(), byteData.size());
        if (haveRead <= 0) {
            // ### error checking here
            byteData.clear();
            return bytes;
        }

        byteData.resize(haveRead);
        bodyBuffer.append(byteData);
        bytes += haveRead;
        size -= haveRead;

        toBeRead = qMin<qsizetype>(128 * 1024, qMin<qsizetype>(size, socket->bytesAvailable()));
    }
    return bytes;
}

//  from ../qthttpserver/src/httpserver/qhttpserverparser.cpp, line 613, as _ZN17QHttpServerParser12getChunkSizeEP9QIODevicePx
inline qsizetype QHttpServerParser::getChunkSize(QIODevice *socket, qsizetype *chunkSize)
{
    qsizetype bytes = 0;
    char crlf[2];
    *chunkSize = -1;

    int bytesAvailable = socket->bytesAvailable();
    // FIXME rewrite to permanent loop without bytesAvailable
    while (bytesAvailable > bytes) {
        qsizetype sniffedBytes = socket->peek(crlf, 2);
        int fragmentSize = fragment.size();

        // check the next two bytes for a "\r\n", skip blank lines
        if ((fragmentSize && sniffedBytes == 2 && crlf[0] == '\r' && crlf[1] == '\n')
            || (fragmentSize > 1 && fragment.endsWith('\r') && crlf[0] == '\n')) {
            bytes += socket->read(crlf, 1); // read the \r or \n
            if (crlf[0] == '\r')
                bytes += socket->read(crlf, 1); // read the \n
            bool ok = false;
            // ignore the chunk-extension
            fragment = fragment.mid(0, fragment.indexOf(';')).trimmed();
            *chunkSize = fragment.toLong(&ok, 16);
            fragment.clear();
            break; // size done
        } else {
            // read the fragment to the buffer
            char c = 0;
            qsizetype haveRead = socket->read(&c, 1);
            if (haveRead < 0)
                return -1;

            bytes += haveRead;
            fragment.append(c);
        }
    }

    return bytes;
}

//  from ../qthttpserver/src/httpserver/qhttpserverparser.cpp, line 186, as _ZN17QHttpServerParser9sendErrorEP9QIODeviceN20QHttpServerResponder10StatusCodeE
inline void QHttpServerParser::sendError(QIODevice *socket, QHttpServerResponder::StatusCode error)
{
    QByteArray buffer;
    buffer.append("HTTP/1.1 ");
    buffer.append(QByteArray::number(int(error)));
    buffer.append(" ");
    buffer.append(getErrorString(error));
    buffer.append("\r\nConnection: close\r\n\r\n");
    socket->write(buffer);
}

//  from ../qthttpserver/src/httpserver/qhttpserverparser.cpp, line 161, as _ZN17QHttpServerParser16isUrlSizeAllowedE14QByteArrayView
inline bool QHttpServerParser::isUrlSizeAllowed(QByteArrayView requestLine)
{
    if (filter->isUrlSizeAllowed(requestLine.size()))
        return true; // Succeed if entire request line is not too long

    // Request-Line   = Method SP Request-URI SP HTTP-Version CRLF
    constexpr qsizetype shortestCaseExtraCharacters = 3 + 1 + 1 + 8 + 2;
    if (!filter->isUrlSizeAllowed(requestLine.size() - shortestCaseExtraCharacters))
        return false;

    qsizetype firstSpace = requestLine.indexOf(' ');
    if (firstSpace < 0)
        return false; // First space not read yet

    qsizetype uriStart = firstSpace;
    while (uriStart < requestLine.size() && requestLine[uriStart] == ' ')
        uriStart++;

    qsizetype secondSpace = requestLine.indexOf(' ', uriStart);
    if (secondSpace < 0)
        secondSpace = requestLine.size(); // Second space not read yet

    return filter->isUrlSizeAllowed(secondSpace - uriStart);
}

//  from ../qthttpserver/src/httpserver/qhttpserverparser.cpp, line 454, as _ZN17QHttpServerParser5clearEv
inline void QHttpServerParser::clear()
{
    headerParser.clear();
    bodyLength = -1;
    contentRead = 0;
    chunkedTransferEncoding = false;
    lastChunkRead = false;
    currentChunkRead = 0;
    currentChunkSize = 0;
    upgrade = false;
    majorVersion = 0;
    minorVersion = 0;

    fragment.clear();
    bodyBuffer.clear();

    url.clear();
    method = QHttpServerRequest::Method::Unknown;
    headers.clear();
    body.clear();
}

//  from ../qthttpserver/src/httpserver/qhttpserverparser.cpp, line 200, as _ZNK17QHttpServerParser13contentLengthEv
inline qint64 QHttpServerParser::contentLength() const
{
    bool ok = false;
    QByteArray value = headerParser.firstHeaderField("content-length");
    qint64 length = value.toULongLong(&ok);
    if (ok)
        return length;
    return -1; // the header field is not set
}

//  from ../qthttpserver/src/httpserver/qhttpserverparser.cpp, line 655, as _ZNK17QHttpServerParser25getClientIpAddressAndPortEv
inline QString QHttpServerParser::getClientIpAddressAndPort() const
{
    using namespace Qt::StringLiterals;
    QString result;
    if (remoteAddress.protocol() != QAbstractSocket::IPv4Protocol)
        result.append(u"["_s);
    result.append(remoteAddress.toString());
    if (remoteAddress.protocol() != QAbstractSocket::IPv4Protocol)
        result.append(u"]"_s);
    result.append(u":"_s);
    result.append(QString::number(remotePort));
    return result;
}

//  from ../qthttpserver/src/httpserver/qhttpserverparser.cpp, line 410, as _ZN17QHttpServerParser5parseEP12QHttp2Stream
#if QT_CONFIG(http)
inline bool QHttpServerParser::parse(QHttp2Stream *socket)
{
    clear();

    majorVersion = 2;
    minorVersion = 0;

    for (const auto &pair : socket->receivedHeaders()) {
        if (pair.name == ":method") {
            method = parseRequestMethod(pair.value);
        } else if (pair.name == ":scheme") {
            url.setScheme(QLatin1StringView(pair.value));
        } else if (pair.name == ":authority") {
            url.setAuthority(QLatin1StringView(pair.value));
        } else if (pair.name == ":path") {
            auto path = QUrl::fromEncoded(pair.value);
            url.setPath(path.path());
            url.setQuery(path.query());
        } else {
            headerParser.appendHeaderField(pair.name, pair.value);
        }
    }
    headers = headerParser.headers();

    if (url.scheme().isEmpty())
        url.setScheme(u"https"_s);

    if (url.host().isEmpty())
        url.setHost(u"127.0.0.1"_s);

    if (url.port() == -1)
        url.setPort(port);

    bodyLength = contentLength(); // cache the length

    body = socket->downloadBuffer().readAll();

    return true;
}
#endif  // QT_CONFIG(http)
//  -----------------------------------------------------------------------

//  QHttpServerParser::QHttpServerParser(const QHostAddress &remoteAddress,
//      quint16 remotePort, const QHostAddress &localAddress, quint16
//      localPort, QHttpServerRequestFilter *filter)
extern "C" Q_DECL_EXPORT
QHttpServerParser *ritual_ZN17QHttpServerParserC1ERK12QHostAddresstS2_tP24QHttpServerRequestFilter(
    const QHostAddress *remoteAddress,
    quint16 remotePort,
    const QHostAddress *localAddress,
    quint16 localPort,
    QHttpServerRequestFilter *filter) {
  return new QHttpServerParser(
      *remoteAddress,
      remotePort,
      *localAddress,
      localPort,
      filter);
}

//  bool QHttpServerParser::parseRequestLine(QByteArrayView line)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QHttpServerParser16parseRequestLineE14QByteArrayView(
    QHttpServerParser *self,
    const QByteArrayView *line) {
  return self->parseRequestLine(*line);
}

//  qsizetype QHttpServerParser::sendContinue(QIODevice *socket)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN17QHttpServerParser12sendContinueEP9QIODevice(
    QHttpServerParser *self,
    QIODevice *socket) {
  return self->sendContinue(socket);
}

//  qsizetype QHttpServerParser::readBodyFast(QIODevice *socket)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN17QHttpServerParser12readBodyFastEP9QIODevice(
    QHttpServerParser *self,
    QIODevice *socket) {
  return self->readBodyFast(socket);
}

//  qsizetype QHttpServerParser::readRequestBodyRaw(QIODevice *socket,
//      qsizetype size)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN17QHttpServerParser18readRequestBodyRawEP9QIODevicex(
    QHttpServerParser *self,
    QIODevice *socket,
    qsizetype size) {
  return self->readRequestBodyRaw(socket, size);
}

//  qsizetype QHttpServerParser::getChunkSize(QIODevice *socket, qsizetype
//      *chunkSize)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN17QHttpServerParser12getChunkSizeEP9QIODevicePx(
    QHttpServerParser *self,
    QIODevice *socket,
    qsizetype *chunkSize) {
  return self->getChunkSize(socket, chunkSize);
}

//  void QHttpServerParser::sendError(QIODevice *socket,
//      QHttpServerResponder::StatusCode error)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpServerParser9sendErrorEP9QIODeviceN20QHttpServerResponder10StatusCodeE(
    QHttpServerParser *self,
    QIODevice *socket,
    QHttpServerResponder::StatusCode error) {
  self->sendError(socket, error);
}

//  bool QHttpServerParser::isUrlSizeAllowed(QByteArrayView requestLine)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QHttpServerParser16isUrlSizeAllowedE14QByteArrayView(
    QHttpServerParser *self,
    const QByteArrayView *requestLine) {
  return self->isUrlSizeAllowed(*requestLine);
}

//  void QHttpServerParser::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpServerParser5clearEv(QHttpServerParser *self) {
  self->clear();
}

//  qint64 QHttpServerParser::contentLength() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK17QHttpServerParser13contentLengthEv(
    const QHttpServerParser *self) {
  return self->contentLength();
}

//  QByteArray QHttpServerParser::headerField(const QByteArray &name) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK17QHttpServerParser11headerFieldERK10QByteArray(
    const QHttpServerParser *self,
    const QByteArray *name) {
  return new QByteArray(self->headerField(*name));
}

//  QString QHttpServerParser::getClientIpAddressAndPort() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QHttpServerParser25getClientIpAddressAndPortEv(
    const QHttpServerParser *self) {
  return new QString(self->getClientIpAddressAndPort());
}

//  QHttpServerParser::~QHttpServerParser()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpServerParserD1Ev(QHttpServerParser *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtNetwork/QtNetwork>
#include <QtNetwork/private/qhttpheaderparser_p.h>
#include <QtCore/qurl.h>
#include <QtNetwork/private/qbytedatabuffer_p.h>

//  QHttpServerParser::QHttpServerParser(const QHttpServerParser &other)
extern "C" Q_DECL_EXPORT
QHttpServerParser *ritual_ZN17QHttpServerParserC1ERKS_(
    const QHttpServerParser *other) {
  return new QHttpServerParser(*other);
}

//  reads the data member quint16 QHttpServerParser::port
extern "C" Q_DECL_EXPORT
quint16 ritual_get_17QHttpServerParser4port(QHttpServerParser *self) {
  return self->port;
}

//  writes the data member quint16 QHttpServerParser::port
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpServerParser4port(
    QHttpServerParser *self,
    quint16 value) {
  self->port = value;
}

//  reads the data member QHttpHeaderParser QHttpServerParser::headerParser
extern "C" Q_DECL_EXPORT
QHttpHeaderParser *ritual_get_17QHttpServerParser12headerParser(
    QHttpServerParser *self) {
  return &self->headerParser;
}

//  writes the data member QHttpHeaderParser QHttpServerParser::headerParser
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpServerParser12headerParser(
    QHttpServerParser *self,
    const QHttpHeaderParser *value) {
  self->headerParser = *value;
}

//  reads the data member QHostAddress QHttpServerParser::remoteAddress
extern "C" Q_DECL_EXPORT
QHostAddress *ritual_get_17QHttpServerParser13remoteAddress(
    QHttpServerParser *self) {
  return &self->remoteAddress;
}

//  writes the data member QHostAddress QHttpServerParser::remoteAddress
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpServerParser13remoteAddress(
    QHttpServerParser *self,
    const QHostAddress *value) {
  self->remoteAddress = *value;
}

//  reads the data member quint16 QHttpServerParser::remotePort
extern "C" Q_DECL_EXPORT
quint16 ritual_get_17QHttpServerParser10remotePort(QHttpServerParser *self) {
  return self->remotePort;
}

//  writes the data member quint16 QHttpServerParser::remotePort
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpServerParser10remotePort(
    QHttpServerParser *self,
    quint16 value) {
  self->remotePort = value;
}

//  reads the data member QHostAddress QHttpServerParser::localAddress
extern "C" Q_DECL_EXPORT
QHostAddress *ritual_get_17QHttpServerParser12localAddress(
    QHttpServerParser *self) {
  return &self->localAddress;
}

//  writes the data member QHostAddress QHttpServerParser::localAddress
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpServerParser12localAddress(
    QHttpServerParser *self,
    const QHostAddress *value) {
  self->localAddress = *value;
}

//  reads the data member quint16 QHttpServerParser::localPort
extern "C" Q_DECL_EXPORT
quint16 ritual_get_17QHttpServerParser9localPort(QHttpServerParser *self) {
  return self->localPort;
}

//  writes the data member quint16 QHttpServerParser::localPort
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpServerParser9localPort(
    QHttpServerParser *self,
    quint16 value) {
  self->localPort = value;
}

//  reads the data member QHttpServerRequestFilter *
//      QHttpServerParser::filter
extern "C" Q_DECL_EXPORT
QHttpServerRequestFilter *ritual_get_17QHttpServerParser6filter(
    QHttpServerParser *self) {
  return self->filter;
}

//  writes the data member QHttpServerRequestFilter *
//      QHttpServerParser::filter
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpServerParser6filter(
    QHttpServerParser *self,
    QHttpServerRequestFilter *value) {
  self->filter = value;
}

//  reads the data member QUrl QHttpServerParser::url
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_17QHttpServerParser3url(QHttpServerParser *self) {
  return &self->url;
}

//  writes the data member QUrl QHttpServerParser::url
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpServerParser3url(
    QHttpServerParser *self,
    const QUrl *value) {
  self->url = *value;
}

//  reads the data member QHttpServerRequest::Method
//      QHttpServerParser::method
extern "C" Q_DECL_EXPORT
QHttpServerRequest::Method ritual_get_17QHttpServerParser6method(
    QHttpServerParser *self) {
  return self->method;
}

//  writes the data member QHttpServerRequest::Method
//      QHttpServerParser::method
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpServerParser6method(
    QHttpServerParser *self,
    QHttpServerRequest::Method value) {
  self->method = value;
}

//  reads the data member QHttpHeaders QHttpServerParser::headers
extern "C" Q_DECL_EXPORT
QHttpHeaders *ritual_get_17QHttpServerParser7headers(
    QHttpServerParser *self) {
  return &self->headers;
}

//  writes the data member QHttpHeaders QHttpServerParser::headers
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpServerParser7headers(
    QHttpServerParser *self,
    const QHttpHeaders *value) {
  self->headers = *value;
}

//  reads the data member QByteArray QHttpServerParser::body
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_17QHttpServerParser4body(QHttpServerParser *self) {
  return &self->body;
}

//  writes the data member QByteArray QHttpServerParser::body
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpServerParser4body(
    QHttpServerParser *self,
    const QByteArray *value) {
  self->body = *value;
}

//  reads the data member bool QHttpServerParser::handling
extern "C" Q_DECL_EXPORT
bool ritual_get_17QHttpServerParser8handling(QHttpServerParser *self) {
  return self->handling;
}

//  writes the data member bool QHttpServerParser::handling
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpServerParser8handling(
    QHttpServerParser *self,
    bool value) {
  self->handling = value;
}

//  reads the data member qsizetype QHttpServerParser::bodyLength
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_17QHttpServerParser10bodyLength(
    QHttpServerParser *self) {
  return self->bodyLength;
}

//  writes the data member qsizetype QHttpServerParser::bodyLength
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpServerParser10bodyLength(
    QHttpServerParser *self,
    qsizetype value) {
  self->bodyLength = value;
}

//  reads the data member qsizetype QHttpServerParser::contentRead
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_17QHttpServerParser11contentRead(
    QHttpServerParser *self) {
  return self->contentRead;
}

//  writes the data member qsizetype QHttpServerParser::contentRead
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpServerParser11contentRead(
    QHttpServerParser *self,
    qsizetype value) {
  self->contentRead = value;
}

//  reads the data member bool QHttpServerParser::chunkedTransferEncoding
extern "C" Q_DECL_EXPORT
bool ritual_get_17QHttpServerParser23chunkedTransferEncoding(
    QHttpServerParser *self) {
  return self->chunkedTransferEncoding;
}

//  writes the data member bool QHttpServerParser::chunkedTransferEncoding
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpServerParser23chunkedTransferEncoding(
    QHttpServerParser *self,
    bool value) {
  self->chunkedTransferEncoding = value;
}

//  reads the data member bool QHttpServerParser::lastChunkRead
extern "C" Q_DECL_EXPORT
bool ritual_get_17QHttpServerParser13lastChunkRead(QHttpServerParser *self) {
  return self->lastChunkRead;
}

//  writes the data member bool QHttpServerParser::lastChunkRead
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpServerParser13lastChunkRead(
    QHttpServerParser *self,
    bool value) {
  self->lastChunkRead = value;
}

//  reads the data member qsizetype QHttpServerParser::currentChunkRead
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_17QHttpServerParser16currentChunkRead(
    QHttpServerParser *self) {
  return self->currentChunkRead;
}

//  writes the data member qsizetype QHttpServerParser::currentChunkRead
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpServerParser16currentChunkRead(
    QHttpServerParser *self,
    qsizetype value) {
  self->currentChunkRead = value;
}

//  reads the data member qsizetype QHttpServerParser::currentChunkSize
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_17QHttpServerParser16currentChunkSize(
    QHttpServerParser *self) {
  return self->currentChunkSize;
}

//  writes the data member qsizetype QHttpServerParser::currentChunkSize
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpServerParser16currentChunkSize(
    QHttpServerParser *self,
    qsizetype value) {
  self->currentChunkSize = value;
}

//  reads the data member bool QHttpServerParser::upgrade
extern "C" Q_DECL_EXPORT
bool ritual_get_17QHttpServerParser7upgrade(QHttpServerParser *self) {
  return self->upgrade;
}

//  writes the data member bool QHttpServerParser::upgrade
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpServerParser7upgrade(
    QHttpServerParser *self,
    bool value) {
  self->upgrade = value;
}

//  reads the data member int QHttpServerParser::majorVersion
extern "C" Q_DECL_EXPORT
int ritual_get_17QHttpServerParser12majorVersion(QHttpServerParser *self) {
  return self->majorVersion;
}

//  writes the data member int QHttpServerParser::majorVersion
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpServerParser12majorVersion(
    QHttpServerParser *self,
    int value) {
  self->majorVersion = value;
}

//  reads the data member int QHttpServerParser::minorVersion
extern "C" Q_DECL_EXPORT
int ritual_get_17QHttpServerParser12minorVersion(QHttpServerParser *self) {
  return self->minorVersion;
}

//  writes the data member int QHttpServerParser::minorVersion
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpServerParser12minorVersion(
    QHttpServerParser *self,
    int value) {
  self->minorVersion = value;
}

//  reads the data member QByteArray QHttpServerParser::fragment
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_17QHttpServerParser8fragment(
    QHttpServerParser *self) {
  return &self->fragment;
}

//  writes the data member QByteArray QHttpServerParser::fragment
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpServerParser8fragment(
    QHttpServerParser *self,
    const QByteArray *value) {
  self->fragment = *value;
}

//  reads the data member QByteDataBuffer QHttpServerParser::bodyBuffer
extern "C" Q_DECL_EXPORT
QByteDataBuffer *ritual_get_17QHttpServerParser10bodyBuffer(
    QHttpServerParser *self) {
  return &self->bodyBuffer;
}

//  writes the data member QByteDataBuffer QHttpServerParser::bodyBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpServerParser10bodyBuffer(
    QHttpServerParser *self,
    const QByteDataBuffer *value) {
  self->bodyBuffer = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(http)
//  bool QHttpServerParser::parse(QHttp2Stream *socket)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QHttpServerParser5parseEP12QHttp2Stream(
    QHttpServerParser *self,
    QHttp2Stream *socket) {
  return self->parse(socket);
}
#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHttpServerParser, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHttpServerParser() {
  return new QMetaType(QMetaType::fromType<QHttpServerParser>());
}
