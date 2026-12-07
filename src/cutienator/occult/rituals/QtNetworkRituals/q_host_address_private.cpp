//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qhostaddress_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qhostaddress_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/qhostaddress.h>
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/qhostaddress.h>
#include <QtNetwork/private/qhostaddress_p.h>
#include <QtCore/private/qipaddress_p.h>
#include <QtCore/qdebug.h>
#if defined(Q_OS_WIN)
# include <winsock2.h>
# include <ws2tcpip.h>
#else
# include <netinet/in.h>
#endif
#include "qplatformdefs.h"
#include <QtCore/qstringlist.h>
#include <QtCore/qendian.h>
#ifndef QT_NO_DATASTREAM
#include <QtCore/qdatastream.h>
#endif
#ifdef __SSE2__
#  include <QtCore/private/qsimd_p.h>
#endif
#ifdef QT_LINUXBASE
#  include <arpa/inet.h>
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

//  from src/network/kernel/qhostaddress.cpp, line 58, as local:qhostaddress.cpp:convertToIpv4
static bool convertToIpv4(quint32& a, const Q_IPV6ADDR &a6, const QHostAddress::ConversionMode mode)
{
    if (mode == QHostAddress::StrictConversion)
        return false;

    const uchar *ptr = a6.c;
    if (qFromUnaligned<quint64>(ptr) != 0)
        return false;

    const quint32 mid = qFromBigEndian<quint32>(ptr + 8);
    if ((mid == 0xffff) && (mode & QHostAddress::ConvertV4MappedToIPv4)) {
        a = qFromBigEndian<quint32>(ptr + 12);
        return true;
    }
    if (mid != 0)
        return false;

    const quint32 low = qFromBigEndian<quint32>(ptr + 12);
    if ((low == 0) && (mode & QHostAddress::ConvertUnspecifiedAddress)) {
        a = 0;
        return true;
    }
    if ((low == 1) && (mode & QHostAddress::ConvertLocalHost)) {
        a = INADDR_LOOPBACK;
        return true;
    }
    if ((low != 1) && (mode & QHostAddress::ConvertV4CompatToIPv4)) {
        a = low;
        return true;
    }
    return false;
}

//  from src/network/kernel/qhostaddress.cpp, line 105, as local:qhostaddress.cpp:parseIp6
static bool parseIp6(const QString &address, QIPAddressUtils::IPv6Address &addr, QString *scopeId)
{
    QStringView tmp(address);
    qsizetype scopeIdPos = tmp.lastIndexOf(u'%');
    if (scopeIdPos != -1) {
        *scopeId = tmp.mid(scopeIdPos + 1).toString();
        tmp.chop(tmp.size() - scopeIdPos);
    } else {
        scopeId->clear();
    }
    return QIPAddressUtils::parseIp6(addr, tmp.begin(), tmp.end()) == nullptr;
}

//  from src/network/kernel/qhostaddress.cpp, line 41, as _ZN19QHostAddressPrivate10setAddressEj
inline void QHostAddressPrivate::setAddress(quint32 a_)
{
    a = a_;
    protocol = QHostAddress::IPv4Protocol;

    //create mapped address, except for a_ == 0 (any)
    a6_64.c[0] = 0;
    if (a) {
        a6_32.c[2] = qToBigEndian(0xffff);
        a6_32.c[3] = qToBigEndian(a);
    } else {
        a6_64.c[1] = 0;
    }
}

//  from src/network/kernel/qhostaddress.cpp, line 91, as _ZN19QHostAddressPrivate10setAddressEPKh
inline void QHostAddressPrivate::setAddress(const quint8 *a_)
{
    protocol = QHostAddress::IPv6Protocol;
    memcpy(a6.c, a_, sizeof(a6));
    a = 0;
    convertToIpv4(a, a6, (QHostAddress::ConvertV4MappedToIPv4
                          | QHostAddress::ConvertUnspecifiedAddress));
}

//  from src/network/kernel/qhostaddress.cpp, line 100, as _ZN19QHostAddressPrivate10setAddressERK12QIPv6Address
inline void QHostAddressPrivate::setAddress(const Q_IPV6ADDR &a_)
{
    setAddress(a_.c);
}

//  from src/network/kernel/qhostaddress.cpp, line 118, as _ZN19QHostAddressPrivate5parseERK7QString
inline bool QHostAddressPrivate::parse(const QString &ipString)
{
    protocol = QHostAddress::UnknownNetworkLayerProtocol;
    QString a = ipString.simplified();
    if (a.isEmpty())
        return false;

    // All IPv6 addresses contain a ':', and may contain a '.'.
    if (a.contains(u':')) {
        quint8 maybeIp6[16];
        if (parseIp6(a, maybeIp6, &scopeId)) {
            setAddress(maybeIp6);
            return true;
        }
    }

    quint32 maybeIp4 = 0;
    if (QIPAddressUtils::parseIp4(maybeIp4, a.constBegin(), a.constEnd())) {
        setAddress(maybeIp4);
        return true;
    }

    return false;
}

//  from src/network/kernel/qhostaddress.cpp, line 143, as _ZNK19QHostAddressPrivate8classifyEv
inline AddressClassification QHostAddressPrivate::classify() const
{
    if (a) {
        // This is an IPv4 address or an IPv6 v4-mapped address includes all
        // IPv6 v4-compat addresses, except for ::ffff:0.0.0.0 (because `a' is
        // zero). See setAddress(quint8*) below, which calls convertToIpv4(),
        // for details.
        // Source: RFC 5735
        if ((a & 0xff000000U) == 0x7f000000U)   // 127.0.0.0/8
            return LoopbackAddress;
        if ((a & 0xf0000000U) == 0xe0000000U)   // 224.0.0.0/4
            return MulticastAddress;
        if ((a & 0xffff0000U) == 0xa9fe0000U)   // 169.254.0.0/16
            return LinkLocalAddress;
        if ((a & 0xff000000U) == 0)             // 0.0.0.0/8 except 0.0.0.0 (handled below)
            return LocalNetAddress;
        if ((a & 0xf0000000U) == 0xf0000000U) { // 240.0.0.0/4
            if (a == 0xffffffffU)               // 255.255.255.255
                return BroadcastAddress;
            return UnknownAddress;
        }
        if (((a & 0xff000000U) == 0x0a000000U)      // 10.0.0.0/8
            || ((a & 0xfff00000U) == 0xac100000U)   // 172.16.0.0/12
            || ((a & 0xffff0000U) == 0xc0a80000U))  // 192.168.0.0/16
            return PrivateNetworkAddress;

        // Not testing for TestNetworkAddress
        // since we don't need them yet.
        return GlobalAddress;
    }

    // As `a' is zero, this address is either ::ffff:0.0.0.0 or a non-v4-mapped IPv6 address.
    // Source: https://www.iana.org/assignments/ipv6-address-space/ipv6-address-space.xhtml
    if (a6_64.c[0]) {
        quint32 high16 = qFromBigEndian(a6_32.c[0]) >> 16;
        switch (high16 >> 8) {
        case 0xff:                          // ff00::/8
            return MulticastAddress;
        case 0xfe:
            switch (high16 & 0xffc0) {
            case 0xfec0:                    // fec0::/10
                return SiteLocalAddress;

            case 0xfe80:                    // fe80::/10
                return LinkLocalAddress;

            default:                        // fe00::/9
                return UnknownAddress;
            }
        case 0xfd:                          // fc00::/7
        case 0xfc:
            return UniqueLocalAddress;
        default:
            return GlobalAddress;
        }
    }

    quint64 low64 = qFromBigEndian(a6_64.c[1]);
    if (low64 == 1)                             // ::1
        return LoopbackAddress;
    if (low64 >> 32 == 0xffff) {                // ::ffff:0.0.0.0/96
        Q_ASSERT(quint32(low64) == 0);
        return LocalNetAddress;
    }
    if (low64)                                  // not ::
        return GlobalAddress;

    if (protocol == QHostAddress::UnknownNetworkLayerProtocol)
        return UnknownAddress;

    // only :: and 0.0.0.0 remain now
    return LocalNetAddress;
}
//  -----------------------------------------------------------------------

//  void QHostAddressPrivate::setAddress(quint32 a_)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QHostAddressPrivate10setAddressEj(
    QHostAddressPrivate *self,
    quint32 a_) {
  self->setAddress(a_);
}

//  void QHostAddressPrivate::setAddress(const quint8 *a_)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QHostAddressPrivate10setAddressEPKh(
    QHostAddressPrivate *self,
    const quint8 *a_) {
  self->setAddress(a_);
}

//  void QHostAddressPrivate::setAddress(const Q_IPV6ADDR &a_)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QHostAddressPrivate10setAddressERK12QIPv6Address(
    QHostAddressPrivate *self,
    const QIPv6Address *a_) {
  self->setAddress(*a_);
}

//  bool QHostAddressPrivate::parse(const QString &ipString)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QHostAddressPrivate5parseERK7QString(
    QHostAddressPrivate *self,
    const QString *ipString) {
  return self->parse(*ipString);
}

//  void QHostAddressPrivate::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QHostAddressPrivate5clearEv(QHostAddressPrivate *self) {
  self->clear();
}

//  AddressClassification QHostAddressPrivate::classify() const
extern "C" Q_DECL_EXPORT
AddressClassification ritual_ZNK19QHostAddressPrivate8classifyEv(
    const QHostAddressPrivate *self) {
  return self->classify();
}

//  AddressClassification QHostAddressPrivate::classify(const QHostAddress
//      &address)
extern "C" Q_DECL_EXPORT
AddressClassification ritual_ZN19QHostAddressPrivate8classifyERK12QHostAddress(
    const QHostAddress *address) {
  return QHostAddressPrivate::classify(*address);
}

//  QHostAddressPrivate::~QHostAddressPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QHostAddressPrivateD1Ev(QHostAddressPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QHostAddressPrivate::QHostAddressPrivate()
extern "C" Q_DECL_EXPORT
QHostAddressPrivate *ritual_ZN19QHostAddressPrivateC1Ev() {
  return new QHostAddressPrivate();
}

//  QHostAddressPrivate::QHostAddressPrivate(const QHostAddressPrivate
//      &other)
extern "C" Q_DECL_EXPORT
QHostAddressPrivate *ritual_ZN19QHostAddressPrivateC1ERKS_(
    const QHostAddressPrivate *other) {
  return new QHostAddressPrivate(*other);
}

//  reads the data member QString QHostAddressPrivate::scopeId
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QHostAddressPrivate7scopeId(
    QHostAddressPrivate *self) {
  return new QString(self->scopeId);
}

//  writes the data member QString QHostAddressPrivate::scopeId
extern "C" Q_DECL_EXPORT
void ritual_set_19QHostAddressPrivate7scopeId(
    QHostAddressPrivate *self,
    const QString *value) {
  self->scopeId = *value;
}

//  reads the data member quint32 QHostAddressPrivate::a
extern "C" Q_DECL_EXPORT
quint32 ritual_get_19QHostAddressPrivate1a(QHostAddressPrivate *self) {
  return self->a;
}

//  writes the data member quint32 QHostAddressPrivate::a
extern "C" Q_DECL_EXPORT
void ritual_set_19QHostAddressPrivate1a(
    QHostAddressPrivate *self,
    quint32 value) {
  self->a = value;
}

//  reads the data member qint8 QHostAddressPrivate::protocol
extern "C" Q_DECL_EXPORT
qint8 ritual_get_19QHostAddressPrivate8protocol(QHostAddressPrivate *self) {
  return self->protocol;
}

//  writes the data member qint8 QHostAddressPrivate::protocol
extern "C" Q_DECL_EXPORT
void ritual_set_19QHostAddressPrivate8protocol(
    QHostAddressPrivate *self,
    qint8 value) {
  self->protocol = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHostAddressPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHostAddressPrivate() {
  return new QMetaType(QMetaType::fromType<QHostAddressPrivate>());
}
