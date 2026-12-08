//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qhsts_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qhsts_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdatetime.h>
#include <QtCore/qbytearray.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qhsts_p.h>
#include <QtNetwork/qhttpheaders.h>
#include "QtCore/private/qipaddress_p.h"
#include "QtCore/qlist.h"
#if QT_CONFIG(settings)
#include <QtNetwork/private/qhstsstore_p.h>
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

//  from src/network/access/qhsts.cpp, line 245, as local:qhsts.cpp:isCHAR
static bool isCHAR(int c)
{
    // CHAR           = <any US-ASCII character (octets 0 - 127)>
    return c >= 0 && c <= 127;
}

//  from src/network/access/qhsts.cpp, line 251, as local:qhsts.cpp:isCTL
static bool isCTL(int c)
{
    // CTL            = <any US-ASCII control character
    //                  (octets 0 - 31) and DEL (127)>
    return (c >= 0 && c <= 31) || c == 127;
}

//  from src/network/access/qhsts.cpp, line 259, as local:qhsts.cpp:isLWS
static bool isLWS(int c)
{
    // LWS            = [CRLF] 1*( SP | HT )
    //
    // CRLF           = CR LF
    // CR             = <US-ASCII CR, carriage return (13)>
    // LF             = <US-ASCII LF, linefeed (10)>
    // SP             = <US-ASCII SP, space (32)>
    // HT             = <US-ASCII HT, horizontal-tab (9)>
    //
    // CRLF is handled by the time we parse a header (they were replaced with
    // spaces). We only have to deal with remaining SP|HT
    return c == ' '  || c == '\t';
}

//  from src/network/access/qhsts.cpp, line 274, as local:qhsts.cpp:isTEXT
static bool isTEXT(char c)
{
    // TEXT           = <any OCTET except CTLs,
    //                  but including LWS>
    return !isCTL(c) || isLWS(c);
}

//  from src/network/access/qhsts.cpp, line 292, as local:qhsts.cpp:unescapeMaxAge
static QByteArrayView unescapeMaxAge(QByteArrayView value)
{
    if (value.size() < 2 || value[0] != '"')
        return value;

    Q_ASSERT(value[value.size() - 1] == '"');
    return value.mid(1, value.size() - 2);
}

//  from src/network/access/qhsts.cpp, line 433, as _ZN17QHstsHeaderParser16processDirectiveERK10QByteArrayS2_
inline bool QHstsHeaderParser::processDirective(const QByteArray &name, const QByteArray &value)
{
    Q_ASSERT(name.size());
    // RFC6797 6.1/3 Directive names are case-insensitive
    if (name.compare("max-age", Qt::CaseInsensitive) == 0) {
        // RFC 6797, 6.1.1
        // The syntax of the max-age directive's REQUIRED value (after
        // quoted-string unescaping, if necessary) is defined as:
        //
        // max-age-value = delta-seconds
        if (maxAgeFound) {
            // RFC 6797, 6.1/2:
            // All directives MUST appear only once in an STS header field.
            return false;
        }

        const QByteArrayView unescapedValue = unescapeMaxAge(value);
        if (!unescapedValue.size())
            return false;

        bool ok = false;
        const qint64 age = unescapedValue.toLongLong(&ok);
        if (!ok || age < 0)
            return false;

        maxAge = age;
        maxAgeFound = true;
    } else if (name.compare("includesubdomains", Qt::CaseInsensitive) == 0) {
        // RFC 6797, 6.1.2.  The includeSubDomains Directive.
        // The OPTIONAL "includeSubDomains" directive is a valueless directive.

        if (subDomainsFound) {
            // RFC 6797, 6.1/2:
            // All directives MUST appear only once in an STS header field.
            return false;
        }

        subDomainsFound = true;
    } // else we do nothing, skip unknown directives (RFC 6797, 6.1/5)

    return true;
}

//  from src/network/access/qhsts.cpp, line 281, as local:qhsts.cpp:isSeparator
static bool isSeparator(char c)
{
    // separators     = "(" | ")" | "<" | ">" | "@"
    //                      | "," | ";" | ":" | "\" | <">
    //                      | "/" | "[" | "]" | "?" | "="
    //                      | "{" | "}" | SP | HT
    static const char separators[] = "()<>@,;:\\\"/[]?={}";
    static const char *end = separators + sizeof separators - 1;
    return isLWS(c) || std::find(separators, end, c) != end;
}

//  from src/network/access/qhsts.cpp, line 301, as local:qhsts.cpp:isTOKEN
static bool isTOKEN(char c)
{
    // token          = 1*<any CHAR except CTLs or separators>
    return isCHAR(c) && !isCTL(c) && !isSeparator(c);
}

//  from src/network/access/qhsts.cpp, line 330, as _ZN17QHstsHeaderParser5parseERK12QHttpHeaders
inline bool QHstsHeaderParser::parse(const QHttpHeaders &headers)
{
    const auto stsHeaders = headers.values(QHttpHeaders::WellKnownHeader::StrictTransportSecurity);
    for (const auto &value : stsHeaders) {
        header = value;
        // RFC6797, 8.1:
        //
        //  The UA MUST ignore any STS header fields not conforming to the
        // grammar specified in Section 6.1 ("Strict-Transport-Security HTTP
        // Response Header Field").
        //
        // If a UA receives more than one STS header field in an HTTP
        // response message over secure transport, then the UA MUST process
        // only the first such header field.
        //
        // We read this as: ignore all invalid headers and take the first valid:
        if (parseSTSHeader() && maxAgeFound) {
            expiry = QDateTime::currentDateTimeUtc().addSecs(maxAge);
            return true;
        }
    }

    // In case it was set by a syntactically correct header (but without
    // REQUIRED max-age directive):
    subDomainsFound = false;

    return false;
}

//  from src/network/access/qhsts.cpp, line 359, as _ZN17QHstsHeaderParser14parseSTSHeaderEv
inline bool QHstsHeaderParser::parseSTSHeader()
{
    expiry = QDateTime();
    maxAgeFound = false;
    subDomainsFound = false;
    maxAge = 0;
    tokenPos = 0;
    token.clear();

    while (tokenPos < header.size()) {
        if (!parseDirective())
            return false;

        if (token.size() && token != ";") {
            // After a directive we can only have a ";" or no more tokens.
            // Invalid syntax.
            return false;
        }
    }

    return true;
}

//  from src/network/access/qhsts.cpp, line 382, as _ZN17QHstsHeaderParser14parseDirectiveEv
inline bool QHstsHeaderParser::parseDirective()
{
    // RFC 6797, 6.1:
    //
    // directive = directive-name [ "=" directive-value ]
    // directive-name = token
    // directive-value = token | quoted-string


    // RFC 2616, 2.2:
    //
    // token          = 1*<any CHAR except CTLs or separators>

    if (!nextToken())
        return false;

    if (!token.size()) // No more data, but no error.
        return true;

    if (token == ";") // That's a weird grammar, but that's what it is.
        return true;

    if (!isTOKEN(token.at(0))) // Not a valid directive-name.
        return false;

    const QByteArray directiveName = token;
    // 2. Try to read "=" or ";".
    if (!nextToken())
        return false;

    QByteArray directiveValue;
    if (token == ";") // No directive-value
        return processDirective(directiveName, directiveValue);

    if (token == "=") {
        // We expect a directive-value now:
        if (!nextToken() || !token.size())
            return false;
        directiveValue = token;
    } else if (token.size()) {
        // Invalid syntax:
        return false;
    }

    if (!processDirective(directiveName, directiveValue))
        return false;

    // Read either ";", or 'end of header', or some invalid token.
    return nextToken();
}

//  from src/network/access/qhsts.cpp, line 476, as _ZN17QHstsHeaderParser9nextTokenEv
inline bool QHstsHeaderParser::nextToken()
{
    // Returns true if we found a valid token or we have no more data (token is
    // empty then).

    token.clear();

    // Fortunately enough, by this point qhttpnetworkreply already got rid of
    // [CRLF] parts, but we can have 1*(SP|HT) yet.
    while (tokenPos < header.size() && isLWS(header.at(tokenPos)))
        ++tokenPos;

    if (tokenPos == header.size())
        return true;

    const char ch = header.at(tokenPos);
    if (ch == ';' || ch == '=') {
        token.append(ch);
        ++tokenPos;
        return true;
    }

    // RFC 2616, 2.2.
    //
    // quoted-string  = ( <"> *(qdtext | quoted-pair ) <"> )
    // qdtext         = <any TEXT except <">>
    if (ch == '"') {
        int last = tokenPos + 1;
        while (last < header.size()) {
            if (header.at(last) == '"') {
                // The end of a quoted-string.
                break;
            } else if (header.at(last) == '\\') {
                // quoted-pair    = "\" CHAR
                if (last + 1 < header.size() && isCHAR(header.at(last + 1)))
                    last += 2;
                else
                    return false;
            } else {
                if (!isTEXT(header.at(last)))
                    return false;
                ++last;
            }
        }

        if (last >= header.size()) // no closing '"':
            return false;

        token = header.mid(tokenPos, last - tokenPos + 1);
        tokenPos = last + 1;
        return true;
    }

    // RFC 2616, 2.2:
    //
    // token          = 1*<any CHAR except CTLs or separators>
    if (!isTOKEN(ch))
        return false;

    int last = tokenPos + 1;
    while (last < header.size() && isTOKEN(header.at(last)))
        ++last;

    token = header.mid(tokenPos, last - tokenPos);
    tokenPos = last;

    return true;
}
//  -----------------------------------------------------------------------

//  QDateTime QHstsHeaderParser::expirationDate() const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK17QHstsHeaderParser14expirationDateEv(
    const QHstsHeaderParser *self) {
  return new QDateTime(self->expirationDate());
}

//  bool QHstsHeaderParser::includeSubDomains() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QHstsHeaderParser17includeSubDomainsEv(
    const QHstsHeaderParser *self) {
  return self->includeSubDomains();
}

//  bool QHstsHeaderParser::processDirective(const QByteArray &name, const
//      QByteArray &value)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QHstsHeaderParser16processDirectiveERK10QByteArrayS2_(
    QHstsHeaderParser *self,
    const QByteArray *name,
    const QByteArray *value) {
  return self->processDirective(*name, *value);
}

//  QHstsHeaderParser::~QHstsHeaderParser()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHstsHeaderParserD1Ev(QHstsHeaderParser *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QHstsHeaderParser::QHstsHeaderParser()
extern "C" Q_DECL_EXPORT
QHstsHeaderParser *ritual_ZN17QHstsHeaderParserC1Ev() {
  return new QHstsHeaderParser();
}

//  QHstsHeaderParser::QHstsHeaderParser(const QHstsHeaderParser &other)
extern "C" Q_DECL_EXPORT
QHstsHeaderParser *ritual_ZN17QHstsHeaderParserC1ERKS_(
    const QHstsHeaderParser *other) {
  return new QHstsHeaderParser(*other);
}

//  reads the data member QByteArray QHstsHeaderParser::header
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_17QHstsHeaderParser6header(QHstsHeaderParser *self) {
  return &self->header;
}

//  writes the data member QByteArray QHstsHeaderParser::header
extern "C" Q_DECL_EXPORT
void ritual_set_17QHstsHeaderParser6header(
    QHstsHeaderParser *self,
    const QByteArray *value) {
  self->header = *value;
}

//  reads the data member QByteArray QHstsHeaderParser::token
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_17QHstsHeaderParser5token(QHstsHeaderParser *self) {
  return &self->token;
}

//  writes the data member QByteArray QHstsHeaderParser::token
extern "C" Q_DECL_EXPORT
void ritual_set_17QHstsHeaderParser5token(
    QHstsHeaderParser *self,
    const QByteArray *value) {
  self->token = *value;
}

//  reads the data member QDateTime QHstsHeaderParser::expiry
extern "C" Q_DECL_EXPORT
QDateTime *ritual_get_17QHstsHeaderParser6expiry(QHstsHeaderParser *self) {
  return &self->expiry;
}

//  writes the data member QDateTime QHstsHeaderParser::expiry
extern "C" Q_DECL_EXPORT
void ritual_set_17QHstsHeaderParser6expiry(
    QHstsHeaderParser *self,
    const QDateTime *value) {
  self->expiry = *value;
}

//  reads the data member int QHstsHeaderParser::tokenPos
extern "C" Q_DECL_EXPORT
int ritual_get_17QHstsHeaderParser8tokenPos(QHstsHeaderParser *self) {
  return self->tokenPos;
}

//  writes the data member int QHstsHeaderParser::tokenPos
extern "C" Q_DECL_EXPORT
void ritual_set_17QHstsHeaderParser8tokenPos(
    QHstsHeaderParser *self,
    int value) {
  self->tokenPos = value;
}

//  reads the data member bool QHstsHeaderParser::maxAgeFound
extern "C" Q_DECL_EXPORT
bool ritual_get_17QHstsHeaderParser11maxAgeFound(QHstsHeaderParser *self) {
  return self->maxAgeFound;
}

//  writes the data member bool QHstsHeaderParser::maxAgeFound
extern "C" Q_DECL_EXPORT
void ritual_set_17QHstsHeaderParser11maxAgeFound(
    QHstsHeaderParser *self,
    bool value) {
  self->maxAgeFound = value;
}

//  reads the data member qint64 QHstsHeaderParser::maxAge
extern "C" Q_DECL_EXPORT
qint64 ritual_get_17QHstsHeaderParser6maxAge(QHstsHeaderParser *self) {
  return self->maxAge;
}

//  writes the data member qint64 QHstsHeaderParser::maxAge
extern "C" Q_DECL_EXPORT
void ritual_set_17QHstsHeaderParser6maxAge(
    QHstsHeaderParser *self,
    qint64 value) {
  self->maxAge = value;
}

//  reads the data member bool QHstsHeaderParser::subDomainsFound
extern "C" Q_DECL_EXPORT
bool ritual_get_17QHstsHeaderParser15subDomainsFound(
    QHstsHeaderParser *self) {
  return self->subDomainsFound;
}

//  writes the data member bool QHstsHeaderParser::subDomainsFound
extern "C" Q_DECL_EXPORT
void ritual_set_17QHstsHeaderParser15subDomainsFound(
    QHstsHeaderParser *self,
    bool value) {
  self->subDomainsFound = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  bool QHstsHeaderParser::parse(const QHttpHeaders &headers)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QHstsHeaderParser5parseERK12QHttpHeaders(
    QHstsHeaderParser *self,
    const QHttpHeaders *headers) {
  return self->parse(*headers);
}

//  bool QHstsHeaderParser::parseSTSHeader()
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QHstsHeaderParser14parseSTSHeaderEv(
    QHstsHeaderParser *self) {
  return self->parseSTSHeader();
}

//  bool QHstsHeaderParser::parseDirective()
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QHstsHeaderParser14parseDirectiveEv(
    QHstsHeaderParser *self) {
  return self->parseDirective();
}

//  bool QHstsHeaderParser::nextToken()
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QHstsHeaderParser9nextTokenEv(QHstsHeaderParser *self) {
  return self->nextToken();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHstsHeaderParser, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHstsHeaderParser() {
  return new QMetaType(QMetaType::fromType<QHstsHeaderParser>());
}
