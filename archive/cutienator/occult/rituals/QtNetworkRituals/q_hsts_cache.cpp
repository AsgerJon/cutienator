//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qhsts_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qhsts_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>
#include <QtNetwork/qhstspolicy.h>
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

using namespace Qt::StringLiterals;

//  from src/network/access/qhsts.cpp, line 18, as local:qhsts.cpp:is_valid_domain_name
static bool is_valid_domain_name(const QString &host)
{
    if (!host.size())
        return false;

    // RFC6797 8.1.1
    // If the substring matching the host production from the Request-URI
    // (of the message to which the host responded) syntactically matches
    //the IP-literal or IPv4address productions from Section 3.2.2 of
    //[RFC3986], then the UA MUST NOT note this host as a Known HSTS Host.
    using namespace QIPAddressUtils;

    IPv4Address ipv4Addr = {};
    if (parseIp4(ipv4Addr, host.constBegin(), host.constEnd()))
        return false;

    IPv6Address ipv6Addr = {};
    // Unlike parseIp4, parseIp6 returns nullptr if it managed to parse IPv6
    // address successfully.
    if (!parseIp6(ipv6Addr, host.constBegin(), host.constEnd()))
        return false;

    // TODO: for now we do not test IPvFuture address, it must be addressed
    // by introducing parseIpFuture (actually, there is an implementation
    // in QUrl that can be adopted/modified/moved to QIPAddressUtils).
    return true;
}

//  from src/network/access/qhstsstore.cpp, line 72, as _ZN10QHstsStore13addToObservedERK11QHstsPolicy
inline void QHstsStore::addToObserved(const QHstsPolicy &policy)
{
    observedPolicies.push_back(policy);
}

//  from src/network/access/qhsts.cpp, line 135, as _ZNK10QHstsCache11isKnownHostERK4QUrl
inline bool QHstsCache::isKnownHost(const QUrl &url) const
{
    if (!url.isValid() || !is_valid_domain_name(url.host()))
        return false;

    /*
        RFC6797, 8.2.  Known HSTS Host Domain Name Matching

        * Superdomain Match
          If a label-for-label match between an entire Known HSTS Host's
          domain name and a right-hand portion of the given domain name
          is found, then this Known HSTS Host's domain name is a
          superdomain match for the given domain name.  There could be
          multiple superdomain matches for a given domain name.
        * Congruent Match
          If a label-for-label match between a Known HSTS Host's domain
          name and the given domain name is found -- i.e., there are no
          further labels to compare -- then the given domain name
          congruently matches this Known HSTS Host.

        We start from the congruent match, and then chop labels and dots and
        proceed with superdomain match. While RFC6797 recommends to start from
        superdomain, the result is the same - some valid policy will make a host
        known.
    */

    bool superDomainMatch = false;
    const QString hostNameAsString(url.host());
    HostName nameToTest(QStringView{hostNameAsString});
    while (nameToTest.fragment.size()) {
        auto const pos = knownHosts.find(nameToTest);
        if (pos != knownHosts.end()) {
            if (pos->second.isExpired()) {
                knownHosts.erase(pos);
#if QT_CONFIG(settings)
                if (hstsStore) {
                    // Inform our store that this policy has expired.
                    hstsStore->addToObserved(pos->second);
                }
#endif // QT_CONFIG(settings)
            } else if (!superDomainMatch || pos->second.includesSubDomains()) {
                return true;
            }
        }

        const qsizetype dot = nameToTest.fragment.indexOf(u'.');
        if (dot == -1)
            break;

        nameToTest.fragment = nameToTest.fragment.mid(dot + 1);
        superDomainMatch = true;
    }

    return false;
}

//  from src/network/access/qhsts.cpp, line 191, as _ZN10QHstsCache5clearEv
inline void QHstsCache::clear()
{
    knownHosts.clear();
}

//  from src/network/access/qhsts.cpp, line 196, as _ZNK10QHstsCache8policiesEv
inline QList<QHstsPolicy> QHstsCache::policies() const
{
    QList<QHstsPolicy> values;
    values.reserve(int(knownHosts.size()));
    for (const auto &host : knownHosts)
        values << host.second;
    return values;
}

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

//  from src/network/access/qhsts.cpp, line 292, as local:qhsts.cpp:unescapeMaxAge
static QByteArrayView unescapeMaxAge(QByteArrayView value)
{
    if (value.size() < 2 || value[0] != '"')
        return value;

    Q_ASSERT(value[value.size() - 1] == '"');
    return value.mid(1, value.size() - 2);
}

//  from src/network/access/qhsts.cpp, line 301, as local:qhsts.cpp:isTOKEN
static bool isTOKEN(char c)
{
    // token          = 1*<any CHAR except CTLs or separators>
    return isCHAR(c) && !isCTL(c) && !isSeparator(c);
}

//  from src/network/access/qhstsstore.cpp, line 22, as local:qhstsstore.cpp:host_name_to_settings_key
static QString host_name_to_settings_key(const QString &hostName)
{
    const QByteArray hostNameAsHex(hostName.toUtf8().toHex());
    return QString::fromLatin1(hostNameAsHex);
}

//  from src/network/access/qhstsstore.cpp, line 28, as local:qhstsstore.cpp:settings_key_to_host_name
static QString settings_key_to_host_name(const QString &key)
{
    const QByteArray hostNameAsUtf8(QByteArray::fromHex(key.toLatin1()));
    return QString::fromUtf8(hostNameAsUtf8);
}

//  from src/network/access/qhstsstore.cpp, line 77, as _ZN10QHstsStore11synchronizeEv
inline void QHstsStore::synchronize()
{
    if (!isWritable())
        return;

    if (observedPolicies.size()) {
        beginHstsGroups();
        for (const QHstsPolicy &policy : std::as_const(observedPolicies)) {
            const QString key(host_name_to_settings_key(policy.host()));
            // If we fail to write a new, updated policy, we also remove the old one.
            if (policy.isExpired() || !serializePolicy(key, policy))
                evictPolicy(key);
        }
        observedPolicies.clear();
        endHstsGroups();
    }

    store.sync();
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

//  from src/network/access/qhstsstore.cpp, line 46, as _ZN10QHstsStore12readPoliciesEv
inline QList<QHstsPolicy> QHstsStore::readPolicies()
{
    // This function only attempts to read policies, making no decision about
    // expired policies. It's up to a user (QHstsCache) to mark these policies
    // for deletion and sync the store later. But we immediately remove keys/values
    // (if the store isWritable) for the policies that we fail to read.
    QList<QHstsPolicy> policies;

    beginHstsGroups();

    const QStringList keys = store.childKeys();
    for (const auto &key : keys) {
        QHstsPolicy restoredPolicy;
        if (deserializePolicy(key, restoredPolicy)) {
            restoredPolicy.setHost(settings_key_to_host_name(key));
            policies.push_back(std::move(restoredPolicy));
        } else if (isWritable()) {
            evictPolicy(key);
        }
    }

    endHstsGroups();

    return policies;
}

//  from src/network/access/qhstsstore.cpp, line 160, as _ZN10QHstsStore11evictPolicyERK7QString
inline void QHstsStore::evictPolicy(const QString &key)
{
    Q_ASSERT(store.isWritable());
    if (store.contains(key))
        store.remove(key);
}

//  from src/network/access/qhstsstore.cpp, line 115, as _ZN10QHstsStore13endHstsGroupsEv
inline void QHstsStore::endHstsGroups()
{
    store.endGroup();
    store.endGroup();
}

//  from src/network/access/qhstsstore.cpp, line 109, as _ZN10QHstsStore15beginHstsGroupsEv
inline void QHstsStore::beginHstsGroups()
{
    store.beginGroup("StrictTransportSecurity"_L1);
    store.beginGroup("Policies"_L1);
}

//  from src/network/access/qhstsstore.cpp, line 144, as _ZN10QHstsStore15serializePolicyERK7QStringRK11QHstsPolicy
inline bool QHstsStore::serializePolicy(const QString &key, const QHstsPolicy &policy)
{
    Q_ASSERT(store.isWritable());

    QByteArray serializedData;
    QDataStream streamer(&serializedData, QIODevice::WriteOnly);
    streamer << policy.expiry().toMSecsSinceEpoch();
    streamer << policy.includesSubDomains();

    if (streamer.status() != QDataStream::Ok)
        return false;

    store.setValue(key, serializedData);
    return true;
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

//  from src/network/access/qhstsstore.cpp, line 97, as _ZNK10QHstsStore10isWritableEv
inline bool QHstsStore::isWritable() const
{
    return store.isWritable();
}

//  from src/network/access/qhstsstore.cpp, line 121, as _ZN10QHstsStore17deserializePolicyERK7QStringR11QHstsPolicy
inline bool QHstsStore::deserializePolicy(const QString &key, QHstsPolicy &policy)
{
    Q_ASSERT(store.contains(key));

    const QVariant data(store.value(key));
    if (data.isNull() || !data.canConvert<QByteArray>())
        return false;

    const QByteArray serializedData(data.toByteArray());
    QDataStream streamer(serializedData);
    qint64 expiryInMS = 0;
    if (!(streamer >> expiryInMS))
        return false;
    bool includesSubDomains = false;
    if (!(streamer >> includesSubDomains))
        return false;

    policy.setExpiry(QDateTime::fromMSecsSinceEpoch(expiryInMS));
    policy.setIncludesSubDomains(includesSubDomains);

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

//  from src/network/access/qhsts.cpp, line 46, as _ZN10QHstsCache17updateFromHeadersERK12QHttpHeadersRK4QUrl
inline void QHstsCache::updateFromHeaders(const QHttpHeaders &headers,
                                   const QUrl &url)
{
    if (!url.isValid())
        return;

    QHstsHeaderParser parser;
    if (parser.parse(headers)) {
        updateKnownHost(url.host(), parser.expirationDate(), parser.includeSubDomains());
#if QT_CONFIG(settings)
        if (hstsStore)
            hstsStore->synchronize();
#endif // QT_CONFIG(settings)
    }
}

//  from src/network/access/qhsts.cpp, line 62, as _ZN10QHstsCache18updateFromPoliciesERK5QListI11QHstsPolicyE
inline void QHstsCache::updateFromPolicies(const QList<QHstsPolicy> &policies)
{
    for (const auto &policy : policies)
        updateKnownHost(policy.host(), policy.expiry(), policy.includesSubDomains());

#if QT_CONFIG(settings)
    if (hstsStore && policies.size()) {
        // These policies are coming either from store or from QNAM's setter
        // function. As a result we can notice expired or new policies, time
        // to sync ...
        hstsStore->synchronize();
    }
#endif // QT_CONFIG(settings)
}

//  from src/network/access/qhsts.cpp, line 77, as _ZN10QHstsCache15updateKnownHostERK4QUrlRK9QDateTimeb
inline void QHstsCache::updateKnownHost(const QUrl &url, const QDateTime &expires,
                                 bool includeSubDomains)
{
    if (!url.isValid())
        return;

    updateKnownHost(url.host(), expires, includeSubDomains);
#if QT_CONFIG(settings)
    if (hstsStore)
        hstsStore->synchronize();
#endif // QT_CONFIG(settings)
}

//  from src/network/access/qhsts.cpp, line 206, as _ZN10QHstsCache8setStoreEP10QHstsStore
#if QT_CONFIG(settings)
inline void QHstsCache::setStore(QHstsStore *store)
{
    // Caller retains ownership of store, which must outlive this cache.
    if (store != hstsStore) {
        hstsStore = store;

        if (!hstsStore)
            return;

        // First we augment our store with the policies we already know about
        // (and thus the cached policy takes priority over whatever policy we
        // had in the store for the same host, if any).
        if (knownHosts.size()) {
            const QList<QHstsPolicy> observed(policies());
            for (const auto &policy : observed)
                hstsStore->addToObserved(policy);
            hstsStore->synchronize();
        }

        // Now we update the cache with anything we have not observed yet, but
        // the store knows about (well, it can happen we synchronize again as a
        // result if some policies managed to expire or if we add a new one
        // from the store to cache):
        const QList<QHstsPolicy> restored(store->readPolicies());
        updateFromPolicies(restored);
    }
}
#endif  // QT_CONFIG(settings)

//  from src/network/access/qhsts.cpp, line 90, as _ZN10QHstsCache15updateKnownHostERK7QStringRK9QDateTimeb
inline void QHstsCache::updateKnownHost(const QString &host, const QDateTime &expires,
                                 bool includeSubDomains)
{
    if (!is_valid_domain_name(host))
        return;

    // HSTS is a per-host policy, regardless of protocol, port or any of the other
    // details in an URL; so we only want the host part.  QUrl::host handles
    // IDNA 2003 (RFC3490) for us, as required by HSTS (RFC6797, section 10).
    const HostName hostName(host);
    const auto pos = knownHosts.find(hostName);
    QHstsPolicy::PolicyFlags flags;
    if (includeSubDomains)
        flags = QHstsPolicy::IncludeSubDomains;

    const QHstsPolicy newPolicy(expires, flags, hostName.name);
    if (pos == knownHosts.end()) {
        // A new, previously unknown host.
        if (newPolicy.isExpired()) {
            // Nothing to do at all - we did not know this host previously,
            // we do not have to - since its policy expired.
            return;
        }

        knownHosts.insert({hostName, newPolicy});
#if QT_CONFIG(settings)
        if (hstsStore)
            hstsStore->addToObserved(newPolicy);
#endif // QT_CONFIG(settings)
        return;
    }

    if (newPolicy.isExpired())
        knownHosts.erase(pos);
    else  if (pos->second != newPolicy)
        pos->second = newPolicy;
    else
        return;

#if QT_CONFIG(settings)
    if (hstsStore)
        hstsStore->addToObserved(newPolicy);
#endif // QT_CONFIG(settings)
}
//  -----------------------------------------------------------------------

//  bool QHstsCache::isKnownHost(const QUrl &url) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QHstsCache11isKnownHostERK4QUrl(
    const QHstsCache *self,
    const QUrl *url) {
  return self->isKnownHost(*url);
}

//  void QHstsCache::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QHstsCache5clearEv(QHstsCache *self) {
  self->clear();
}

//  QList<QHstsPolicy> QHstsCache::policies() const
extern "C" Q_DECL_EXPORT
QList<QHstsPolicy> *ritual_ZNK10QHstsCache8policiesEv(
    const QHstsCache *self) {
  return new QList<QHstsPolicy>(self->policies());
}

//  QHstsCache::~QHstsCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QHstsCacheD1Ev(QHstsCache *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QHstsCache::QHstsCache()
extern "C" Q_DECL_EXPORT
QHstsCache *ritual_ZN10QHstsCacheC1Ev() {
  return new QHstsCache();
}

//  QHstsCache::QHstsCache(const QHstsCache &other)
extern "C" Q_DECL_EXPORT
QHstsCache *ritual_ZN10QHstsCacheC1ERKS_(const QHstsCache *other) {
  return new QHstsCache(*other);
}

#if QT_CONFIG(settings)
//  reads the data member QHstsStore * QHstsCache::hstsStore
extern "C" Q_DECL_EXPORT
QHstsStore *ritual_get_10QHstsCache9hstsStore(QHstsCache *self) {
  return self->hstsStore;
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  writes the data member QHstsStore * QHstsCache::hstsStore
extern "C" Q_DECL_EXPORT
void ritual_set_10QHstsCache9hstsStore(QHstsCache *self, QHstsStore *value) {
  self->hstsStore = value;
}
#endif  // QT_CONFIG(settings)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QHstsCache::updateFromHeaders(const QHttpHeaders &headers, const
//      QUrl &url)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QHstsCache17updateFromHeadersERK12QHttpHeadersRK4QUrl(
    QHstsCache *self,
    const QHttpHeaders *headers,
    const QUrl *url) {
  self->updateFromHeaders(*headers, *url);
}

//  void QHstsCache::updateFromPolicies(const QList<QHstsPolicy> &hosts)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QHstsCache18updateFromPoliciesERK5QListI11QHstsPolicyE(
    QHstsCache *self,
    const QList<QHstsPolicy> *hosts) {
  self->updateFromPolicies(*hosts);
}

//  void QHstsCache::updateKnownHost(const QUrl &url, const QDateTime
//      &expires, bool includeSubDomains)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QHstsCache15updateKnownHostERK4QUrlRK9QDateTimeb(
    QHstsCache *self,
    const QUrl *url,
    const QDateTime *expires,
    bool includeSubDomains) {
  self->updateKnownHost(*url, *expires, includeSubDomains);
}

#if QT_CONFIG(settings)
//  void QHstsCache::setStore(class QHstsStore *store)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QHstsCache8setStoreEP10QHstsStore(
    QHstsCache *self,
    class QHstsStore *store) {
  self->setStore(store);
}
#endif  // QT_CONFIG(settings)

//  void QHstsCache::updateKnownHost(const QString &hostName, const QDateTime
//      &expires, bool includeSubDomains)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QHstsCache15updateKnownHostERK7QStringRK9QDateTimeb(
    QHstsCache *self,
    const QString *hostName,
    const QDateTime *expires,
    bool includeSubDomains) {
  self->updateKnownHost(*hostName, *expires, includeSubDomains);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHstsCache, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHstsCache() {
  return new QMetaType(QMetaType::fromType<QHstsCache>());
}
