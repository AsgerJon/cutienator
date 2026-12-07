//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebSockets/6.12.0/QtWebSockets/private/qwebsockethandshakerequest_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtWebSockets/QtWebSockets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebSockets/private/qwebsockethandshakerequest_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/qhttpheaders.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtCore/qlist.h>
#include <QtCore/QList>
#include <QtWebSockets/QWebSocketProtocol>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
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
#include <QtWebSockets/private/qwebsocketprotocol_p.h>
#include <QtCore/QString>
#include <QtCore/QSet>
#include <QtCore/QtEndian>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtwebsockets/src/websockets/qwebsockethandshakerequest.cpp, line 171, as local:qwebsockethandshakerequest.cpp:readLine
static QByteArrayView readLine(QByteArrayView &header, int maxHeaderLineLength)
{
    qsizetype length = qMin(maxHeaderLineLength, header.size());
    QByteArrayView line = header.first(length);
    qsizetype end = line.indexOf('\n');
    if (end != -1) {
        line = line.first(end);
        if (line.endsWith('\r'))
            line.chop(1);
        header = header.sliced(end + 1);
        return line;
    }
    return QByteArrayView();
}

//  from ../qtwebsockets/src/websockets/qwebsockethandshakerequest.cpp, line 189, as local:qwebsockethandshakerequest.cpp:appendCommmaSeparatedLineToList
static void appendCommmaSeparatedLineToList(QStringList &list, QByteArrayView line)
{
    for (auto &c : QLatin1String(line).tokenize(QLatin1String(","), Qt::SkipEmptyParts))
        list << c.trimmed().toString();
}

//  from ../qtwebsockets/src/websockets/qwebsockethandshakerequest.cpp, line 40, as _ZN26QWebSocketHandshakeRequestD1Ev
inline QWebSocketHandshakeRequest::~QWebSocketHandshakeRequest()
{
}

//  from ../qtwebsockets/src/websockets/qwebsockethandshakerequest.cpp, line 23, as _ZN26QWebSocketHandshakeRequestC1Eib
inline QWebSocketHandshakeRequest::QWebSocketHandshakeRequest(int port, bool isSecure) :
    m_port(port),
    m_isSecure(isSecure),
    m_isValid(false),
    m_parser(),
    m_versions(),
    m_key(),
    m_origin(),
    m_protocols(),
    m_extensions(),
    m_requestUrl()
{
}

//  from ../qtwebsockets/src/websockets/qwebsockethandshakerequest.cpp, line 48, as _ZN26QWebSocketHandshakeRequest5clearEv
inline void QWebSocketHandshakeRequest::clear()
{
    m_isValid = false;
    m_parser.clear();
    m_versions.clear();
    m_key.clear();
    m_origin.clear();
    m_protocols.clear();
    m_extensions.clear();
    m_requestUrl.clear();
}

//  from ../qtwebsockets/src/websockets/qwebsockethandshakerequest.cpp, line 63, as _ZNK26QWebSocketHandshakeRequest4portEv
inline int QWebSocketHandshakeRequest::port() const
{
    return m_requestUrl.port(m_port);
}

//  from ../qtwebsockets/src/websockets/qwebsockethandshakerequest.cpp, line 71, as _ZNK26QWebSocketHandshakeRequest8isSecureEv
inline bool QWebSocketHandshakeRequest::isSecure() const
{
    return m_isSecure;
}

//  from ../qtwebsockets/src/websockets/qwebsockethandshakerequest.cpp, line 79, as _ZNK26QWebSocketHandshakeRequest7isValidEv
inline bool QWebSocketHandshakeRequest::isValid() const
{
    return m_isValid;
}

//  from ../qtwebsockets/src/websockets/qwebsockethandshakerequest.cpp, line 87, as _ZNK26QWebSocketHandshakeRequest7headersEv
inline QHttpHeaders QWebSocketHandshakeRequest::headers() const
{
    return m_parser.headers();
}

//  from ../qtwebsockets/src/websockets/qwebsockethandshakerequest.cpp, line 95, as _ZNK26QWebSocketHandshakeRequest9hasHeaderERK10QByteArray
inline bool QWebSocketHandshakeRequest::hasHeader(const QByteArray &name) const
{
    return !m_parser.firstHeaderField(name).isEmpty();
}

//  from ../qtwebsockets/src/websockets/qwebsockethandshakerequest.cpp, line 103, as _ZNK26QWebSocketHandshakeRequest8versionsEv
inline QList<QWebSocketProtocol::Version> QWebSocketHandshakeRequest::versions() const
{
    return m_versions;
}

//  from ../qtwebsockets/src/websockets/qwebsockethandshakerequest.cpp, line 119, as _ZNK26QWebSocketHandshakeRequest3keyEv
inline QString QWebSocketHandshakeRequest::key() const
{
    return m_key;
}

//  from ../qtwebsockets/src/websockets/qwebsockethandshakerequest.cpp, line 135, as _ZNK26QWebSocketHandshakeRequest6originEv
inline QString QWebSocketHandshakeRequest::origin() const
{
    return m_origin;
}

//  from ../qtwebsockets/src/websockets/qwebsockethandshakerequest.cpp, line 143, as _ZNK26QWebSocketHandshakeRequest9protocolsEv
inline QList<QString> QWebSocketHandshakeRequest::protocols() const
{
    return m_protocols;
}

//  from ../qtwebsockets/src/websockets/qwebsockethandshakerequest.cpp, line 151, as _ZNK26QWebSocketHandshakeRequest10extensionsEv
inline QList<QString> QWebSocketHandshakeRequest::extensions() const
{
    return m_extensions;
}

//  from ../qtwebsockets/src/websockets/qwebsockethandshakerequest.cpp, line 159, as _ZNK26QWebSocketHandshakeRequest10requestUrlEv
inline QUrl QWebSocketHandshakeRequest::requestUrl() const
{
    return m_requestUrl;
}

//  from ../qtwebsockets/src/websockets/qwebsockethandshakerequest.cpp, line 111, as _ZNK26QWebSocketHandshakeRequest12resourceNameEv
inline QString QWebSocketHandshakeRequest::resourceName() const
{
    return m_requestUrl.path();
}

//  from ../qtwebsockets/src/websockets/qwebsockethandshakerequest.cpp, line 127, as _ZNK26QWebSocketHandshakeRequest4hostEv
inline QString QWebSocketHandshakeRequest::host() const
{
    return m_requestUrl.host();
}

//  from ../qtwebsockets/src/websockets/qwebsocketprotocol.cpp, line 140, as _ZN18QWebSocketProtocol17versionFromStringE11QStringView
inline QWebSocketProtocol::Version QWebSocketProtocol::versionFromString(QStringView versionString)
{
    bool ok = false;
    Version version = VersionUnknown;
    const int ver = versionString.toInt(&ok);
    QSet<Version> supportedVersions;
    supportedVersions << Version0 << Version4 << Version5 << Version6 << Version7 << Version8
                      << Version13;
    if (Q_LIKELY(ok) && (supportedVersions.contains(static_cast<Version>(ver))))
        version = static_cast<Version>(ver);
    return version;
}

//  from ../qtwebsockets/src/websockets/qwebsockethandshakerequest.cpp, line 198, as _ZN26QWebSocketHandshakeRequest13readHandshakeE14QByteArrayViewi
inline void QWebSocketHandshakeRequest::readHandshake(QByteArrayView header, int maxHeaderLineLength)
{
    clear();
    m_parser.setMaxHeaderFieldSize(maxHeaderLineLength);
    QString requestLine = QString::fromLatin1(readLine(header, maxHeaderLineLength));
    if (requestLine.isNull()) {
        clear();
        return;
    }
    const QStringList tokens = requestLine.split(QLatin1Char(' '), Qt::SkipEmptyParts);
    if (Q_UNLIKELY(tokens.size() < 3)) {
        clear();
        return;
    }
    const QString verb(tokens.at(0));
    const QString resourceName(tokens.at(1));
    const QString httpProtocol(tokens.at(2));
    bool conversionOk = false;
    const float httpVersion = QStringView(httpProtocol).mid(5).toFloat(&conversionOk);

    if (Q_UNLIKELY(!conversionOk)) {
        clear();
        return;
    }

    bool parsed = m_parser.parseHeaders(header);
    if (!parsed) {
        clear();
        return;
    }

    m_requestUrl = QUrl::fromEncoded(resourceName.toLatin1());
    QString host = QString::fromLatin1(m_parser.firstHeaderField("host"));
    if (m_requestUrl.isRelative()) {
        // see https://tools.ietf.org/html/rfc6455#page-17
        // No. 4 item in "The requirements for this handshake"
        m_requestUrl.setAuthority(host);
        if (!m_requestUrl.userName().isNull()) { // If the username is null, the password must be too.
            m_isValid = false;
            clear();
            return;
        }
    }
    if (m_requestUrl.scheme().isEmpty()) {
        const QString scheme =  isSecure() ? QStringLiteral("wss") : QStringLiteral("ws");
        m_requestUrl.setScheme(scheme);
    }

    const QList<QByteArray> versionLines = m_parser.headerFieldValues("sec-websocket-version");
    for (auto v = versionLines.begin(); v != versionLines.end(); ++v) {
        for (const auto &version :
             QString::fromLatin1(*v).tokenize(QStringLiteral(","), Qt::SkipEmptyParts)) {
            bool ok = false;
            (void)version.toUInt(&ok);
            if (!ok) {
                clear();
                return;
            }
            const QWebSocketProtocol::Version ver =
                    QWebSocketProtocol::versionFromString(version.trimmed());
            m_versions << ver;
        }
    }
    //sort in descending order
    std::sort(m_versions.begin(), m_versions.end(), std::greater<QWebSocketProtocol::Version>());

    m_key = QString::fromLatin1(m_parser.firstHeaderField("sec-websocket-key"));
    const QByteArray upgrade = m_parser.firstHeaderField("upgrade");
    QStringList connectionValues;
    appendCommmaSeparatedLineToList(connectionValues, m_parser.firstHeaderField("connection"));

    //optional headers
    m_origin = QString::fromLatin1(m_parser.firstHeaderField("origin"));
    const QList<QByteArray> protocolLines = m_parser.headerFieldValues("sec-websocket-protocol");
    for (const QByteArray &pl : protocolLines)
        appendCommmaSeparatedLineToList(m_protocols, pl);

    const QList<QByteArray> extensionLines = m_parser.headerFieldValues("sec-websocket-extensions");
    for (const QByteArray &el : extensionLines)
        appendCommmaSeparatedLineToList(m_extensions, el);

    //TODO: authentication field

    m_isValid = !(m_requestUrl.host().isEmpty() || resourceName.isEmpty() || m_versions.isEmpty()
                  || m_key.isEmpty() || verb != QStringLiteral("GET") || !conversionOk
                  || httpVersion < 1.1f || upgrade.compare("websocket", Qt::CaseInsensitive) != 0
                  || !connectionValues.contains(QStringLiteral("upgrade"), Qt::CaseInsensitive));
    if (Q_UNLIKELY(!m_isValid))
        clear();
}
//  -----------------------------------------------------------------------

//  QWebSocketHandshakeRequest::QWebSocketHandshakeRequest(int port, bool
//      isSecure)
extern "C" Q_DECL_EXPORT
QWebSocketHandshakeRequest *ritual_ZN26QWebSocketHandshakeRequestC1Eib(
    int port,
    bool isSecure) {
  return new QWebSocketHandshakeRequest(port, isSecure);
}

//  QWebSocketHandshakeRequest::~QWebSocketHandshakeRequest()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QWebSocketHandshakeRequestD1Ev(
    QWebSocketHandshakeRequest *self) {
  delete self;
}

//  void QWebSocketHandshakeRequest::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QWebSocketHandshakeRequest5clearEv(
    QWebSocketHandshakeRequest *self) {
  self->clear();
}

//  int QWebSocketHandshakeRequest::port() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK26QWebSocketHandshakeRequest4portEv(
    const QWebSocketHandshakeRequest *self) {
  return self->port();
}

//  bool QWebSocketHandshakeRequest::isSecure() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QWebSocketHandshakeRequest8isSecureEv(
    const QWebSocketHandshakeRequest *self) {
  return self->isSecure();
}

//  bool QWebSocketHandshakeRequest::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QWebSocketHandshakeRequest7isValidEv(
    const QWebSocketHandshakeRequest *self) {
  return self->isValid();
}

//  QHttpHeaders QWebSocketHandshakeRequest::headers() const
extern "C" Q_DECL_EXPORT
QHttpHeaders *ritual_ZNK26QWebSocketHandshakeRequest7headersEv(
    const QWebSocketHandshakeRequest *self) {
  return new QHttpHeaders(self->headers());
}

//  bool QWebSocketHandshakeRequest::hasHeader(const QByteArray &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QWebSocketHandshakeRequest9hasHeaderERK10QByteArray(
    const QWebSocketHandshakeRequest *self,
    const QByteArray *name) {
  return self->hasHeader(*name);
}

//  QList<QWebSocketProtocol::Version> QWebSocketHandshakeRequest::versions()
//      const
extern "C" Q_DECL_EXPORT
QList<QWebSocketProtocol::Version> *ritual_ZNK26QWebSocketHandshakeRequest8versionsEv(
    const QWebSocketHandshakeRequest *self) {
  return new QList<QWebSocketProtocol::Version>(self->versions());
}

//  QString QWebSocketHandshakeRequest::key() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK26QWebSocketHandshakeRequest3keyEv(
    const QWebSocketHandshakeRequest *self) {
  return new QString(self->key());
}

//  QString QWebSocketHandshakeRequest::origin() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK26QWebSocketHandshakeRequest6originEv(
    const QWebSocketHandshakeRequest *self) {
  return new QString(self->origin());
}

//  QList<QString> QWebSocketHandshakeRequest::protocols() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK26QWebSocketHandshakeRequest9protocolsEv(
    const QWebSocketHandshakeRequest *self) {
  return new QList<QString>(self->protocols());
}

//  QList<QString> QWebSocketHandshakeRequest::extensions() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK26QWebSocketHandshakeRequest10extensionsEv(
    const QWebSocketHandshakeRequest *self) {
  return new QList<QString>(self->extensions());
}

//  QUrl QWebSocketHandshakeRequest::requestUrl() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK26QWebSocketHandshakeRequest10requestUrlEv(
    const QWebSocketHandshakeRequest *self) {
  return new QUrl(self->requestUrl());
}

//  QString QWebSocketHandshakeRequest::resourceName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK26QWebSocketHandshakeRequest12resourceNameEv(
    const QWebSocketHandshakeRequest *self) {
  return new QString(self->resourceName());
}

//  QString QWebSocketHandshakeRequest::host() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK26QWebSocketHandshakeRequest4hostEv(
    const QWebSocketHandshakeRequest *self) {
  return new QString(self->host());
}

//  a QList<QWebSocketProtocol::Version> a ritual of
//      QWebSocketHandshakeRequest gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QWebSocketHandshakeRequest__QList_QWebSocketProtocol_Version(
    QList<QWebSocketProtocol::Version> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtNetwork/QtNetwork>
#include <QtNetwork/private/qhttpheaderparser_p.h>

//  reads the data member int QWebSocketHandshakeRequest::m_port
extern "C" Q_DECL_EXPORT
int ritual_get_26QWebSocketHandshakeRequest6m_port(
    QWebSocketHandshakeRequest *self) {
  return self->m_port;
}

//  writes the data member int QWebSocketHandshakeRequest::m_port
extern "C" Q_DECL_EXPORT
void ritual_set_26QWebSocketHandshakeRequest6m_port(
    QWebSocketHandshakeRequest *self,
    int value) {
  self->m_port = value;
}

//  reads the data member bool QWebSocketHandshakeRequest::m_isSecure
extern "C" Q_DECL_EXPORT
bool ritual_get_26QWebSocketHandshakeRequest10m_isSecure(
    QWebSocketHandshakeRequest *self) {
  return self->m_isSecure;
}

//  writes the data member bool QWebSocketHandshakeRequest::m_isSecure
extern "C" Q_DECL_EXPORT
void ritual_set_26QWebSocketHandshakeRequest10m_isSecure(
    QWebSocketHandshakeRequest *self,
    bool value) {
  self->m_isSecure = value;
}

//  reads the data member bool QWebSocketHandshakeRequest::m_isValid
extern "C" Q_DECL_EXPORT
bool ritual_get_26QWebSocketHandshakeRequest9m_isValid(
    QWebSocketHandshakeRequest *self) {
  return self->m_isValid;
}

//  writes the data member bool QWebSocketHandshakeRequest::m_isValid
extern "C" Q_DECL_EXPORT
void ritual_set_26QWebSocketHandshakeRequest9m_isValid(
    QWebSocketHandshakeRequest *self,
    bool value) {
  self->m_isValid = value;
}

//  reads the data member QHttpHeaderParser
//      QWebSocketHandshakeRequest::m_parser
extern "C" Q_DECL_EXPORT
QHttpHeaderParser *ritual_get_26QWebSocketHandshakeRequest8m_parser(
    QWebSocketHandshakeRequest *self) {
  return &self->m_parser;
}

//  writes the data member QHttpHeaderParser
//      QWebSocketHandshakeRequest::m_parser
extern "C" Q_DECL_EXPORT
void ritual_set_26QWebSocketHandshakeRequest8m_parser(
    QWebSocketHandshakeRequest *self,
    const QHttpHeaderParser *value) {
  self->m_parser = *value;
}

//  reads the data member QList<QWebSocketProtocol::Version>
//      QWebSocketHandshakeRequest::m_versions
extern "C" Q_DECL_EXPORT
QList<QWebSocketProtocol::Version> *ritual_get_26QWebSocketHandshakeRequest10m_versions(
    QWebSocketHandshakeRequest *self) {
  return &self->m_versions;
}

//  writes the data member QList<QWebSocketProtocol::Version>
//      QWebSocketHandshakeRequest::m_versions
extern "C" Q_DECL_EXPORT
void ritual_set_26QWebSocketHandshakeRequest10m_versions(
    QWebSocketHandshakeRequest *self,
    const QList<QWebSocketProtocol::Version> *value) {
  self->m_versions = *value;
}

//  reads the data member QString QWebSocketHandshakeRequest::m_key
extern "C" Q_DECL_EXPORT
QString *ritual_get_26QWebSocketHandshakeRequest5m_key(
    QWebSocketHandshakeRequest *self) {
  return new QString(self->m_key);
}

//  writes the data member QString QWebSocketHandshakeRequest::m_key
extern "C" Q_DECL_EXPORT
void ritual_set_26QWebSocketHandshakeRequest5m_key(
    QWebSocketHandshakeRequest *self,
    const QString *value) {
  self->m_key = *value;
}

//  reads the data member QString QWebSocketHandshakeRequest::m_origin
extern "C" Q_DECL_EXPORT
QString *ritual_get_26QWebSocketHandshakeRequest8m_origin(
    QWebSocketHandshakeRequest *self) {
  return new QString(self->m_origin);
}

//  writes the data member QString QWebSocketHandshakeRequest::m_origin
extern "C" Q_DECL_EXPORT
void ritual_set_26QWebSocketHandshakeRequest8m_origin(
    QWebSocketHandshakeRequest *self,
    const QString *value) {
  self->m_origin = *value;
}

//  reads the data member QList<QString>
//      QWebSocketHandshakeRequest::m_protocols
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_26QWebSocketHandshakeRequest11m_protocols(
    QWebSocketHandshakeRequest *self) {
  return &self->m_protocols;
}

//  writes the data member QList<QString>
//      QWebSocketHandshakeRequest::m_protocols
extern "C" Q_DECL_EXPORT
void ritual_set_26QWebSocketHandshakeRequest11m_protocols(
    QWebSocketHandshakeRequest *self,
    const QList<QString> *value) {
  self->m_protocols = *value;
}

//  reads the data member QList<QString>
//      QWebSocketHandshakeRequest::m_extensions
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_26QWebSocketHandshakeRequest12m_extensions(
    QWebSocketHandshakeRequest *self) {
  return &self->m_extensions;
}

//  writes the data member QList<QString>
//      QWebSocketHandshakeRequest::m_extensions
extern "C" Q_DECL_EXPORT
void ritual_set_26QWebSocketHandshakeRequest12m_extensions(
    QWebSocketHandshakeRequest *self,
    const QList<QString> *value) {
  self->m_extensions = *value;
}

//  reads the data member QUrl QWebSocketHandshakeRequest::m_requestUrl
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_26QWebSocketHandshakeRequest12m_requestUrl(
    QWebSocketHandshakeRequest *self) {
  return &self->m_requestUrl;
}

//  writes the data member QUrl QWebSocketHandshakeRequest::m_requestUrl
extern "C" Q_DECL_EXPORT
void ritual_set_26QWebSocketHandshakeRequest12m_requestUrl(
    QWebSocketHandshakeRequest *self,
    const QUrl *value) {
  self->m_requestUrl = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qbytearrayview.h>

//  void QWebSocketHandshakeRequest::readHandshake(QByteArrayView header, int
//      maxHeaderLineLength)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QWebSocketHandshakeRequest13readHandshakeE14QByteArrayViewi(
    QWebSocketHandshakeRequest *self,
    const QByteArrayView *header,
    int maxHeaderLineLength) {
  self->readHandshake(*header, maxHeaderLineLength);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWebSocketHandshakeRequest, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWebSocketHandshakeRequest() {
  return new QMetaType(QMetaType::fromType<QWebSocketHandshakeRequest>());
}
