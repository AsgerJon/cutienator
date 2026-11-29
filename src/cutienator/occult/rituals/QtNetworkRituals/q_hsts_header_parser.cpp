//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qhsts_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtNetwork/6.12.0/QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/6.12.0/QtNetwork/private/qhsts_p.h>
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
