//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qsslconfiguration_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-26: added are 1 rituals whose code, copied from
//  Qt's source, reads constant data Qt keeps to itself
//  ('QSslConfigurationPrivate::defaultSslOptions'), copied with it 'inline'
//  from Qt's source, drafted by a copy of the generator that takes it along.
//  Kept as it is when the generator runs again.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/6.12.0/QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(ssl)
#include <QtNetwork/6.12.0/QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/6.12.0/QtNetwork/private/qsslconfiguration_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/qsslconfiguration.h>

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/network/ssl/qsslconfiguration.cpp, line 18, as _ZN24QSslConfigurationPrivate17defaultSslOptionsE
inline const QSsl::SslOptions QSslConfigurationPrivate::defaultSslOptions = QSsl::SslOptionDisableEmptyFragments
                                                                    |QSsl::SslOptionDisableLegacyRenegotiation
                                                                    |QSsl::SslOptionDisableCompression
                                                                    |QSsl::SslOptionDisableSessionPersistence;

//  from src/network/ssl/qsslconfiguration.cpp, line 1412, as _ZN24QSslConfigurationPrivate20peerSessionWasSharedERK17QSslConfiguration
inline bool QSslConfigurationPrivate::peerSessionWasShared(const QSslConfiguration &configuration) {
        return configuration.d->peerSessionShared;
    }
//  -----------------------------------------------------------------------

//  QSslConfigurationPrivate::QSslConfigurationPrivate()
extern "C" Q_DECL_EXPORT
QSslConfigurationPrivate *ritual_ZN24QSslConfigurationPrivateC1Ev() {
  return new QSslConfigurationPrivate();
}

//  bool QSslConfigurationPrivate::peerSessionWasShared(const
//      QSslConfiguration &configuration)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QSslConfigurationPrivate20peerSessionWasSharedERK17QSslConfiguration(
    const QSslConfiguration *configuration) {
  return QSslConfigurationPrivate::peerSessionWasShared(*configuration);
}

//  QSslConfigurationPrivate::~QSslConfigurationPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSslConfigurationPrivateD1Ev(
    QSslConfigurationPrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(ssl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(ssl)
#include <QtNetwork/qsslcertificate.h>
#include <QtNetwork/qsslkey.h>
#include <QtNetwork/qsslcipher.h>
#include <QtNetwork/qsslellipticcurve.h>
#include <QtNetwork/qssldiffiehellmanparameters.h>
#include <QtCore/qbytearray.h>
#include <QtNetwork/qsslkeyingmaterial.h>
#include <QtCore/qlist.h>

//  QSslConfigurationPrivate::QSslConfigurationPrivate(const
//      QSslConfigurationPrivate &other)
extern "C" Q_DECL_EXPORT
QSslConfigurationPrivate *ritual_ZN24QSslConfigurationPrivateC1ERKS_(
    const QSslConfigurationPrivate *other) {
  return new QSslConfigurationPrivate(*other);
}

//  reads the data member QSslCertificate
//      QSslConfigurationPrivate::peerCertificate
extern "C" Q_DECL_EXPORT
QSslCertificate *ritual_get_24QSslConfigurationPrivate15peerCertificate(
    QSslConfigurationPrivate *self) {
  return &self->peerCertificate;
}

//  writes the data member QSslCertificate
//      QSslConfigurationPrivate::peerCertificate
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate15peerCertificate(
    QSslConfigurationPrivate *self,
    const QSslCertificate *value) {
  self->peerCertificate = *value;
}

//  reads the data member QList<QSslCertificate>
//      QSslConfigurationPrivate::peerCertificateChain
extern "C" Q_DECL_EXPORT
QList<QSslCertificate> *ritual_get_24QSslConfigurationPrivate20peerCertificateChain(
    QSslConfigurationPrivate *self) {
  return &self->peerCertificateChain;
}

//  writes the data member QList<QSslCertificate>
//      QSslConfigurationPrivate::peerCertificateChain
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate20peerCertificateChain(
    QSslConfigurationPrivate *self,
    const QList<QSslCertificate> *value) {
  self->peerCertificateChain = *value;
}

//  reads the data member QList<QSslCertificate>
//      QSslConfigurationPrivate::localCertificateChain
extern "C" Q_DECL_EXPORT
QList<QSslCertificate> *ritual_get_24QSslConfigurationPrivate21localCertificateChain(
    QSslConfigurationPrivate *self) {
  return &self->localCertificateChain;
}

//  writes the data member QList<QSslCertificate>
//      QSslConfigurationPrivate::localCertificateChain
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate21localCertificateChain(
    QSslConfigurationPrivate *self,
    const QList<QSslCertificate> *value) {
  self->localCertificateChain = *value;
}

//  reads the data member QSslKey QSslConfigurationPrivate::privateKey
extern "C" Q_DECL_EXPORT
QSslKey *ritual_get_24QSslConfigurationPrivate10privateKey(
    QSslConfigurationPrivate *self) {
  return &self->privateKey;
}

//  writes the data member QSslKey QSslConfigurationPrivate::privateKey
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate10privateKey(
    QSslConfigurationPrivate *self,
    const QSslKey *value) {
  self->privateKey = *value;
}

//  reads the data member QSslCipher QSslConfigurationPrivate::sessionCipher
extern "C" Q_DECL_EXPORT
QSslCipher *ritual_get_24QSslConfigurationPrivate13sessionCipher(
    QSslConfigurationPrivate *self) {
  return &self->sessionCipher;
}

//  writes the data member QSslCipher QSslConfigurationPrivate::sessionCipher
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate13sessionCipher(
    QSslConfigurationPrivate *self,
    const QSslCipher *value) {
  self->sessionCipher = *value;
}

//  reads the data member QSsl::SslProtocol
//      QSslConfigurationPrivate::sessionProtocol
extern "C" Q_DECL_EXPORT
QSsl::SslProtocol ritual_get_24QSslConfigurationPrivate15sessionProtocol(
    QSslConfigurationPrivate *self) {
  return self->sessionProtocol;
}

//  writes the data member QSsl::SslProtocol
//      QSslConfigurationPrivate::sessionProtocol
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate15sessionProtocol(
    QSslConfigurationPrivate *self,
    QSsl::SslProtocol value) {
  self->sessionProtocol = value;
}

//  reads the data member QList<QSslCipher> QSslConfigurationPrivate::ciphers
extern "C" Q_DECL_EXPORT
QList<QSslCipher> *ritual_get_24QSslConfigurationPrivate7ciphers(
    QSslConfigurationPrivate *self) {
  return &self->ciphers;
}

//  writes the data member QList<QSslCipher>
//      QSslConfigurationPrivate::ciphers
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate7ciphers(
    QSslConfigurationPrivate *self,
    const QList<QSslCipher> *value) {
  self->ciphers = *value;
}

//  reads the data member QList<QSslCertificate>
//      QSslConfigurationPrivate::caCertificates
extern "C" Q_DECL_EXPORT
QList<QSslCertificate> *ritual_get_24QSslConfigurationPrivate14caCertificates(
    QSslConfigurationPrivate *self) {
  return &self->caCertificates;
}

//  writes the data member QList<QSslCertificate>
//      QSslConfigurationPrivate::caCertificates
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate14caCertificates(
    QSslConfigurationPrivate *self,
    const QList<QSslCertificate> *value) {
  self->caCertificates = *value;
}

//  reads the data member QSsl::SslProtocol
//      QSslConfigurationPrivate::protocol
extern "C" Q_DECL_EXPORT
QSsl::SslProtocol ritual_get_24QSslConfigurationPrivate8protocol(
    QSslConfigurationPrivate *self) {
  return self->protocol;
}

//  writes the data member QSsl::SslProtocol
//      QSslConfigurationPrivate::protocol
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate8protocol(
    QSslConfigurationPrivate *self,
    QSsl::SslProtocol value) {
  self->protocol = value;
}

//  reads the data member QSslSocket::PeerVerifyMode
//      QSslConfigurationPrivate::peerVerifyMode
extern "C" Q_DECL_EXPORT
QSslSocket::PeerVerifyMode ritual_get_24QSslConfigurationPrivate14peerVerifyMode(
    QSslConfigurationPrivate *self) {
  return self->peerVerifyMode;
}

//  writes the data member QSslSocket::PeerVerifyMode
//      QSslConfigurationPrivate::peerVerifyMode
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate14peerVerifyMode(
    QSslConfigurationPrivate *self,
    QSslSocket::PeerVerifyMode value) {
  self->peerVerifyMode = value;
}

//  reads the data member int QSslConfigurationPrivate::peerVerifyDepth
extern "C" Q_DECL_EXPORT
int ritual_get_24QSslConfigurationPrivate15peerVerifyDepth(
    QSslConfigurationPrivate *self) {
  return self->peerVerifyDepth;
}

//  writes the data member int QSslConfigurationPrivate::peerVerifyDepth
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate15peerVerifyDepth(
    QSslConfigurationPrivate *self,
    int value) {
  self->peerVerifyDepth = value;
}

//  reads the data member bool
//      QSslConfigurationPrivate::allowRootCertOnDemandLoading
extern "C" Q_DECL_EXPORT
bool ritual_get_24QSslConfigurationPrivate28allowRootCertOnDemandLoading(
    QSslConfigurationPrivate *self) {
  return self->allowRootCertOnDemandLoading;
}

//  writes the data member bool
//      QSslConfigurationPrivate::allowRootCertOnDemandLoading
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate28allowRootCertOnDemandLoading(
    QSslConfigurationPrivate *self,
    bool value) {
  self->allowRootCertOnDemandLoading = value;
}

//  reads the data member bool QSslConfigurationPrivate::peerSessionShared
extern "C" Q_DECL_EXPORT
bool ritual_get_24QSslConfigurationPrivate17peerSessionShared(
    QSslConfigurationPrivate *self) {
  return self->peerSessionShared;
}

//  writes the data member bool QSslConfigurationPrivate::peerSessionShared
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate17peerSessionShared(
    QSslConfigurationPrivate *self,
    bool value) {
  self->peerSessionShared = value;
}

//  reads the data member QSsl::SslOptions
//      QSslConfigurationPrivate::sslOptions
extern "C" Q_DECL_EXPORT
int ritual_get_24QSslConfigurationPrivate10sslOptions(
    QSslConfigurationPrivate *self) {
  return static_cast<int>(self->sslOptions.toInt());
}

//  writes the data member QSsl::SslOptions
//      QSslConfigurationPrivate::sslOptions
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate10sslOptions(
    QSslConfigurationPrivate *self,
    int value) {
  self->sslOptions = QFlags<QSsl::SslOption>::fromInt(value);
}

//  reads the data member QList<QSslEllipticCurve>
//      QSslConfigurationPrivate::ellipticCurves
extern "C" Q_DECL_EXPORT
QList<QSslEllipticCurve> *ritual_get_24QSslConfigurationPrivate14ellipticCurves(
    QSslConfigurationPrivate *self) {
  return &self->ellipticCurves;
}

//  writes the data member QList<QSslEllipticCurve>
//      QSslConfigurationPrivate::ellipticCurves
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate14ellipticCurves(
    QSslConfigurationPrivate *self,
    const QList<QSslEllipticCurve> *value) {
  self->ellipticCurves = *value;
}

//  reads the data member QSslDiffieHellmanParameters
//      QSslConfigurationPrivate::dhParams
extern "C" Q_DECL_EXPORT
QSslDiffieHellmanParameters *ritual_get_24QSslConfigurationPrivate8dhParams(
    QSslConfigurationPrivate *self) {
  return &self->dhParams;
}

//  writes the data member QSslDiffieHellmanParameters
//      QSslConfigurationPrivate::dhParams
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate8dhParams(
    QSslConfigurationPrivate *self,
    const QSslDiffieHellmanParameters *value) {
  self->dhParams = *value;
}

//  reads the data member QByteArray QSslConfigurationPrivate::sslSession
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_24QSslConfigurationPrivate10sslSession(
    QSslConfigurationPrivate *self) {
  return &self->sslSession;
}

//  writes the data member QByteArray QSslConfigurationPrivate::sslSession
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate10sslSession(
    QSslConfigurationPrivate *self,
    const QByteArray *value) {
  self->sslSession = *value;
}

//  reads the data member int
//      QSslConfigurationPrivate::sslSessionTicketLifeTimeHint
extern "C" Q_DECL_EXPORT
int ritual_get_24QSslConfigurationPrivate28sslSessionTicketLifeTimeHint(
    QSslConfigurationPrivate *self) {
  return self->sslSessionTicketLifeTimeHint;
}

//  writes the data member int
//      QSslConfigurationPrivate::sslSessionTicketLifeTimeHint
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate28sslSessionTicketLifeTimeHint(
    QSslConfigurationPrivate *self,
    int value) {
  self->sslSessionTicketLifeTimeHint = value;
}

//  reads the data member QSslKey
//      QSslConfigurationPrivate::ephemeralServerKey
extern "C" Q_DECL_EXPORT
QSslKey *ritual_get_24QSslConfigurationPrivate18ephemeralServerKey(
    QSslConfigurationPrivate *self) {
  return &self->ephemeralServerKey;
}

//  writes the data member QSslKey
//      QSslConfigurationPrivate::ephemeralServerKey
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate18ephemeralServerKey(
    QSslConfigurationPrivate *self,
    const QSslKey *value) {
  self->ephemeralServerKey = *value;
}

//  reads the data member QByteArray
//      QSslConfigurationPrivate::preSharedKeyIdentityHint
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_24QSslConfigurationPrivate24preSharedKeyIdentityHint(
    QSslConfigurationPrivate *self) {
  return &self->preSharedKeyIdentityHint;
}

//  writes the data member QByteArray
//      QSslConfigurationPrivate::preSharedKeyIdentityHint
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate24preSharedKeyIdentityHint(
    QSslConfigurationPrivate *self,
    const QByteArray *value) {
  self->preSharedKeyIdentityHint = *value;
}

//  reads the data member QList<QByteArray>
//      QSslConfigurationPrivate::nextAllowedProtocols
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_get_24QSslConfigurationPrivate20nextAllowedProtocols(
    QSslConfigurationPrivate *self) {
  return &self->nextAllowedProtocols;
}

//  writes the data member QList<QByteArray>
//      QSslConfigurationPrivate::nextAllowedProtocols
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate20nextAllowedProtocols(
    QSslConfigurationPrivate *self,
    const QList<QByteArray> *value) {
  self->nextAllowedProtocols = *value;
}

//  reads the data member QByteArray
//      QSslConfigurationPrivate::nextNegotiatedProtocol
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_24QSslConfigurationPrivate22nextNegotiatedProtocol(
    QSslConfigurationPrivate *self) {
  return &self->nextNegotiatedProtocol;
}

//  writes the data member QByteArray
//      QSslConfigurationPrivate::nextNegotiatedProtocol
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate22nextNegotiatedProtocol(
    QSslConfigurationPrivate *self,
    const QByteArray *value) {
  self->nextNegotiatedProtocol = *value;
}

//  reads the data member QSslConfiguration::NextProtocolNegotiationStatus
//      QSslConfigurationPrivate::nextProtocolNegotiationStatus
extern "C" Q_DECL_EXPORT
QSslConfiguration::NextProtocolNegotiationStatus ritual_get_24QSslConfigurationPrivate29nextProtocolNegotiationStatus(
    QSslConfigurationPrivate *self) {
  return self->nextProtocolNegotiationStatus;
}

//  writes the data member QSslConfiguration::NextProtocolNegotiationStatus
//      QSslConfigurationPrivate::nextProtocolNegotiationStatus
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate29nextProtocolNegotiationStatus(
    QSslConfigurationPrivate *self,
    QSslConfiguration::NextProtocolNegotiationStatus value) {
  self->nextProtocolNegotiationStatus = value;
}

//  reads the data member QList<QSslKeyingMaterial>
//      QSslConfigurationPrivate::keyingMaterial
extern "C" Q_DECL_EXPORT
QList<QSslKeyingMaterial> *ritual_get_24QSslConfigurationPrivate14keyingMaterial(
    QSslConfigurationPrivate *self) {
  return &self->keyingMaterial;
}

//  writes the data member QList<QSslKeyingMaterial>
//      QSslConfigurationPrivate::keyingMaterial
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate14keyingMaterial(
    QSslConfigurationPrivate *self,
    const QList<QSslKeyingMaterial> *value) {
  self->keyingMaterial = *value;
}

#if QT_CONFIG(dtls)
//  reads the data member bool QSslConfigurationPrivate::dtlsCookieEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_24QSslConfigurationPrivate17dtlsCookieEnabled(
    QSslConfigurationPrivate *self) {
  return self->dtlsCookieEnabled;
}
#endif  // QT_CONFIG(dtls)

#if QT_CONFIG(dtls)
//  writes the data member bool QSslConfigurationPrivate::dtlsCookieEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate17dtlsCookieEnabled(
    QSslConfigurationPrivate *self,
    bool value) {
  self->dtlsCookieEnabled = value;
}
#endif  // QT_CONFIG(dtls)

#if QT_CONFIG(ocsp)
//  reads the data member bool QSslConfigurationPrivate::ocspStaplingEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_24QSslConfigurationPrivate19ocspStaplingEnabled(
    QSslConfigurationPrivate *self) {
  return self->ocspStaplingEnabled;
}
#endif  // QT_CONFIG(ocsp)

#if QT_CONFIG(ocsp)
//  writes the data member bool QSslConfigurationPrivate::ocspStaplingEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate19ocspStaplingEnabled(
    QSslConfigurationPrivate *self,
    bool value) {
  self->ocspStaplingEnabled = value;
}
#endif  // QT_CONFIG(ocsp)

#if QT_CONFIG(openssl)
//  reads the data member bool QSslConfigurationPrivate::reportFromCallback
extern "C" Q_DECL_EXPORT
bool ritual_get_24QSslConfigurationPrivate18reportFromCallback(
    QSslConfigurationPrivate *self) {
  return self->reportFromCallback;
}
#endif  // QT_CONFIG(openssl)

#if QT_CONFIG(openssl)
//  writes the data member bool QSslConfigurationPrivate::reportFromCallback
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate18reportFromCallback(
    QSslConfigurationPrivate *self,
    bool value) {
  self->reportFromCallback = value;
}
#endif  // QT_CONFIG(openssl)

#if QT_CONFIG(openssl)
//  reads the data member bool QSslConfigurationPrivate::missingCertIsFatal
extern "C" Q_DECL_EXPORT
bool ritual_get_24QSslConfigurationPrivate18missingCertIsFatal(
    QSslConfigurationPrivate *self) {
  return self->missingCertIsFatal;
}
#endif  // QT_CONFIG(openssl)

#if QT_CONFIG(openssl)
//  writes the data member bool QSslConfigurationPrivate::missingCertIsFatal
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate18missingCertIsFatal(
    QSslConfigurationPrivate *self,
    bool value) {
  self->missingCertIsFatal = value;
}
#endif  // QT_CONFIG(openssl)

#endif  // QT_CONFIG(ssl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qvariant.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(ssl)

//  reads the data member QMap<QByteArray, QVariant>
//      QSslConfigurationPrivate::backendConfig
extern "C" Q_DECL_EXPORT
QMap<QByteArray, QVariant> *ritual_get_24QSslConfigurationPrivate13backendConfig(
    QSslConfigurationPrivate *self) {
  return &self->backendConfig;
}

//  writes the data member QMap<QByteArray, QVariant>
//      QSslConfigurationPrivate::backendConfig
extern "C" Q_DECL_EXPORT
void ritual_set_24QSslConfigurationPrivate13backendConfig(
    QSslConfigurationPrivate *self,
    const QMap<QByteArray, QVariant> *value) {
  self->backendConfig = *value;
}

#endif  // QT_CONFIG(ssl)
