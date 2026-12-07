//  Written by hand on 2026-11-25 from
//  QtOpcUa/6.12.0/QtOpcUa/private/qopcuagdsclient_p.h, Qt 6.12.0, from
//  Qt's source. Kept as it is when the generator runs again.
//  Qt's library offers nothing of this class by name: only its virtual
//  destructor is called, through the object. Not written: the
//  constructor and every other function (declared, not inline). The
//  whole file stands under the condition the part's CMakeLists.txt
//  builds the class under, with <QtOpcUa/qtopcua-config.h> included
//  before it as it defines the feature 'gds'.
//  Edited by hand on 2026-11-30 (the hand fix): the rituals the cute class
//  calls that this file lacked are added at its end, under the heading of
//  that day: written by dev_tooling.RitualGenerator, with its probe compiled
//  as the summon compiles the file, which its probe of every part at once
//  refused.
#include <QtCore/private/qglobal_p.h>
#include <QtOpcUa/qopcuaglobal.h>
#include <QtOpcUa/qtopcua-config.h>
#if QT_CONFIG(gds) && QT_CONFIG(openssl) \
    && !defined(Q_OS_DARWIN) && !defined(Q_OS_WINRT)
#include <QtOpcUa/QtOpcUa>
#include <QtOpcUa/private/qopcuagdsclient_p.h>

//  QOpcUaGdsClientPrivate::~QOpcUaGdsClientPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QOpcUaGdsClientPrivateD1Ev(
    QOpcUaGdsClientPrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(gds) && QT_CONFIG(openssl) && !defined(Q_OS_DARWIN) && !defined(Q_OS_WINRT)

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

#if QT_CONFIG(gds) && QT_CONFIG(openssl) && !defined(Q_OS_DARWIN) && !defined(Q_OS_WINRT)
#include <QtOpcUa/qopcuaendpointdescription.h>
#include <QtCore/qstring.h>
#include <QtOpcUa/qopcuapkiconfiguration.h>
#include <QtOpcUa/qopcuaapplicationidentity.h>
#include <QtOpcUa/qopcuaapplicationrecorddatatype.h>
#include <QtOpcUa/qopcuax509distinguishedname.h>
#include <QtOpcUa/qopcuax509certificatesigningrequest.h>
#include <QtCore/qlist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpcUa/private/qopcuagdsclient_p.h>
#include <QtOpcUa/QOpcUaProvider>
#include <QtOpcUa/QOpcUaExtensionObject>
#include <QtOpcUa/QOpcUaBinaryDataEncoding>
#include <QtOpcUa/QOpcUaErrorState>
#include <QtOpcUa/QOpcUaKeyPair>
#include <QtOpcUa/QOpcUaX509ExtensionSubjectAlternativeName>
#include <QtOpcUa/QOpcUaX509ExtensionBasicConstraints>
#include <QtOpcUa/QOpcUaX509ExtensionKeyUsage>
#include <QtCore/QFile>
#include <QtCore/QTimer>
#include <QtCore/QTemporaryFile>
#include <QtCore/QSettings>
#include <QtNetwork/QSslCertificate>
#include <QtCore/qloggingcategory.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::Literals::StringLiterals;

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 25, as local:qopcuagdsclient.cpp:elementsToResolve
Q_STATIC_LOGGING_CATEGORY(QT_OPCUA_GDSCLIENT, "qt.opcua.gdsclient")

static const QStringList elementsToResolve {
    u"GetApplication"_s,
    u"FindApplications"_s,
    u"RegisterApplication"_s,
    u"UnregisterApplication"_s,
    u"GetCertificateGroups"_s,
    u"GetCertificateStatus"_s,
    u"StartSigningRequest"_s,
    u"FinishRequest"_s,
    u"GetTrustList"_s,
};

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 1784, as _ZN22QOpcUaGdsClientPrivate18_q_updateTrustListEv
inline void QOpcUaGdsClientPrivate::_q_updateTrustList()
{
    // OPC UA Specification Version 1.05 Part 12 Chapter 7.9.9 GetTrustList

    if (!m_client || m_client->state() != QOpcUaClient::Connected) {
        qCWarning(QT_OPCUA_GDSCLIENT) << "No connection";
        return;
    }

    if (!m_certificateGroupNode) {
        qCWarning(QT_OPCUA_GDSCLIENT) << "No certificate group node";
        return;
    }

    QList<QOpcUa::TypedVariant> arguments;
    arguments.push_back(QOpcUa::TypedVariant(m_appRecord.applicationId(), QOpcUa::NodeId));
    arguments.push_back(QOpcUa::TypedVariant(m_certificateGroupNode->nodeId(), QOpcUa::NodeId));

    if (!m_directoryNode->callMethod(m_directoryNodes[u"GetTrustList"_s], arguments)) {
        qCWarning(QT_OPCUA_GDSCLIENT) << "Failed to call GetTrustList";
        setError(QOpcUaGdsClient::Error::FailedToGetCertificate);
    }
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 1748, as _ZN22QOpcUaGdsClientPrivate26_q_certificateCheckTimeoutEv
inline void QOpcUaGdsClientPrivate::_q_certificateCheckTimeout()
{
    Q_Q(QOpcUaGdsClient);

    QFile file(m_pkiConfig.clientCertificateFile());
    if (!file.open(QFile::ReadOnly)) {
        qCWarning(QT_OPCUA_GDSCLIENT) << "Failed to load certificate from file" << m_pkiConfig.clientCertificateFile();
    }

    QSslCertificate cert(&file, QSsl::Der);
    if (cert.isNull()) {
        qCWarning(QT_OPCUA_GDSCLIENT) << "Failed to load certificate from file" << m_pkiConfig.clientCertificateFile();
        return;
    }

    bool needsUpdate = false;

    if (cert.isSelfSigned()) {
        needsUpdate = true;
        qCInfo(QT_OPCUA_GDSCLIENT) << "Certificate is self-signed: requesting update";
    }

    if (QDateTime::currentDateTime().addSecs(24*60*60) > cert.expiryDate()) {
        needsUpdate = true;
        qCInfo(QT_OPCUA_GDSCLIENT) << "Certificate expiry date is due: requesting update";
    }

    if (!needsUpdate)
        getCertificateStatus();

    if (needsUpdate) {
        emit q->certificateUpdateRequired();
        startCertificateRequest();
    }
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 1335, as _ZN22QOpcUaGdsClientPrivate20getCertificateStatusEv
inline void QOpcUaGdsClientPrivate::getCertificateStatus()
{
    // OPC UA Specification Version 1.05 Part 12 Chapter 7.9.10 GetCertificateStatus

    if (!m_client || m_client->state() != QOpcUaClient::Connected) {
        qCWarning(QT_OPCUA_GDSCLIENT) << "No connection";
        return;
    }

    if (!m_directoryNode) {
        qCWarning(QT_OPCUA_GDSCLIENT) << "No directory node";
        setError(QOpcUaGdsClient::Error::FailedToGetCertificateStatus);
        return;
    }

    if (m_certificateGroups.isEmpty()) {
        qCWarning(QT_OPCUA_GDSCLIENT) << "No certificate groups received";
        setError(QOpcUaGdsClient::Error::FailedToGetCertificateStatus);
        return;
    }

    QString certificateType = u"ns=0;i=0"_s; // null node

    QList<QOpcUa::TypedVariant> arguments;
    arguments.push_back(QOpcUa::TypedVariant(m_appRecord.applicationId(), QOpcUa::NodeId));
    // Let the server choose the certificate group id
    arguments.push_back(QOpcUa::TypedVariant(m_certificateGroups[0], QOpcUa::NodeId));
    // Let the server choose the certificate type id
    arguments.push_back(QOpcUa::TypedVariant(certificateType, QOpcUa::NodeId));

    if (!m_directoryNode->callMethod(m_directoryNodes[u"GetCertificateStatus"_s], arguments)) {
        qCWarning(QT_OPCUA_GDSCLIENT) << "Failed to call GetCertificateStatus";
        setError(QOpcUaGdsClient::Error::FailedToGetCertificateStatus);
    }
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 1388, as _ZN22QOpcUaGdsClientPrivate23startCertificateRequestEv
inline void QOpcUaGdsClientPrivate::startCertificateRequest()
{
    // OPC UA Specification Version 1.05 Part 12 Chapter 7.9.3 StartSigningRequest

    if (!m_client || m_client->state() != QOpcUaClient::Connected) {
        qCWarning(QT_OPCUA_GDSCLIENT) << "No connection";
        return;
    }

    if (!m_directoryNode) {
        qCWarning(QT_OPCUA_GDSCLIENT) << "No directory node";
        setError(QOpcUaGdsClient::Error::FailedToGetCertificateStatus);
        return;
    }

    QOpcUaKeyPair keyPair;
    QFile keyFile(m_pkiConfig.privateKeyFile());

    qCDebug(QT_OPCUA_GDSCLIENT) << "Using private key" << keyFile.fileName();

    if (!keyFile.open(QFile::ReadOnly)) {
        qCWarning(QT_OPCUA_GDSCLIENT) << "Failed to open private key file" << keyFile.fileName() << "for reading:" << keyFile.errorString();
        setError(QOpcUaGdsClient::Error::ConnectionError);
        return;
    }

    auto data = keyFile.readAll();
    keyFile.close();

    if (!keyPair.loadFromPemData(data)) {
        qCWarning(QT_OPCUA_GDSCLIENT) << "Failed to load private key";
        setError(QOpcUaGdsClient::Error::ConnectionError);
        return;
    }

    if (!keyPair.hasPrivateKey()) {
        qCWarning(QT_OPCUA_GDSCLIENT) << "Private key does not contain a private key";
        setError(QOpcUaGdsClient::Error::ConnectionError);
        return;
    }

    auto csr = createSigningRequest();
    csr.setEncoding(QOpcUaX509CertificateSigningRequest::Encoding::DER);
    const auto csrData = csr.createRequest(keyPair);


    QList<QOpcUa::TypedVariant> arguments;
    arguments.push_back(QOpcUa::TypedVariant(m_appRecord.applicationId(), QOpcUa::NodeId));
    // Let the server choose the certificate group id
    arguments.push_back(QOpcUa::TypedVariant(u"ns=0;i=0"_s, QOpcUa::NodeId));
    // Let the server choose the certificate type id
    arguments.push_back(QOpcUa::TypedVariant(u"ns=0;i=0"_s, QOpcUa::NodeId));

    arguments.push_back(QOpcUa::TypedVariant(csrData, QOpcUa::ByteString));

    if (!m_directoryNode->callMethod(m_directoryNodes[u"StartSigningRequest"_s], arguments)) {
        qCWarning(QT_OPCUA_GDSCLIENT) << "Failed to call StartSigningRequest";
        setError(QOpcUaGdsClient::Error::FailedToGetCertificate);
    }
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 584, as _ZN22QOpcUaGdsClientPrivateC1Ev
inline QOpcUaGdsClientPrivate::QOpcUaGdsClientPrivate()
    : QObjectPrivate()
    , m_certificateCheckTimer(new QTimer)
    , m_trustListUpdateTimer(new QTimer)
{
    m_certificateCheckTimer->setInterval(60*60*1000);
    m_trustListUpdateTimer->setInterval(60*60*1000);
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 593, as _ZN22QOpcUaGdsClientPrivateD1Ev
inline QOpcUaGdsClientPrivate::~QOpcUaGdsClientPrivate()
{
    delete m_client;
    delete m_directoryNode;
    delete m_certificateGroupNode;
    delete m_certificateTypesNode;
    delete m_certificateFinishTimer;
    delete m_certificateCheckTimer;
    delete m_trustListUpdateTimer;
    delete m_trustListNode;
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 605, as _ZN22QOpcUaGdsClientPrivate28initializePrivateConnectionsEv
inline void QOpcUaGdsClientPrivate::initializePrivateConnections()
{
    Q_Q(QOpcUaGdsClient);
    QObject::connect(m_certificateCheckTimer, SIGNAL(timeout()), q, SLOT(_q_certificateCheckTimeout()));
    QObject::connect(m_trustListUpdateTimer, SIGNAL(timeout()), q, SLOT(_q_updateTrustList()));
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 612, as _ZN22QOpcUaGdsClientPrivate11setEndpointERK25QOpcUaEndpointDescription
inline void QOpcUaGdsClientPrivate::setEndpoint(const QOpcUaEndpointDescription &endpoint)
{
    m_endpoint = endpoint;
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 617, as _ZNK22QOpcUaGdsClientPrivate8endpointEv
inline const QOpcUaEndpointDescription &QOpcUaGdsClientPrivate::endpoint() const
{
    return m_endpoint;
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 622, as _ZN22QOpcUaGdsClientPrivate10setBackendERK7QString
inline void QOpcUaGdsClientPrivate::setBackend(const QString &backend)
{
    m_backend = backend;
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 627, as _ZNK22QOpcUaGdsClientPrivate7backendEv
inline const QString &QOpcUaGdsClientPrivate::backend() const
{
    return m_backend;
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 1615, as _ZN22QOpcUaGdsClientPrivate19setPkiConfigurationERK22QOpcUaPkiConfiguration
inline void QOpcUaGdsClientPrivate::setPkiConfiguration(const QOpcUaPkiConfiguration &pkiConfig)
{
    m_pkiConfig = pkiConfig;
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 1620, as _ZNK22QOpcUaGdsClientPrivate16pkiConfigurationEv
inline const QOpcUaPkiConfiguration &QOpcUaGdsClientPrivate::pkiConfiguration() const
{
    return m_pkiConfig;
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 1625, as _ZN22QOpcUaGdsClientPrivate22setApplicationIdentityERK25QOpcUaApplicationIdentity
inline void QOpcUaGdsClientPrivate::setApplicationIdentity(const QOpcUaApplicationIdentity &appIdentity)
{
    m_appIdentitiy = appIdentity;
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 1630, as _ZNK22QOpcUaGdsClientPrivate19applicationIdentityEv
inline const QOpcUaApplicationIdentity &QOpcUaGdsClientPrivate::applicationIdentity() const
{
    return m_appIdentitiy;
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 1635, as _ZN22QOpcUaGdsClientPrivate20setApplicationRecordERK31QOpcUaApplicationRecordDataType
inline void QOpcUaGdsClientPrivate::setApplicationRecord(const QOpcUaApplicationRecordDataType &appRecord)
{
    m_appRecord = appRecord;
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 1640, as _ZNK22QOpcUaGdsClientPrivate17applicationRecordEv
inline const QOpcUaApplicationRecordDataType &QOpcUaGdsClientPrivate::applicationRecord() const
{
    return m_appRecord;
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 1645, as _ZN22QOpcUaGdsClientPrivate35setCertificateSigningRequestPresetsERK27QOpcUaX509DistinguishedNameRK7QString
inline void QOpcUaGdsClientPrivate::setCertificateSigningRequestPresets(const QOpcUaX509DistinguishedName &dn, const QString &dns)
{
    csrPresets.dn = dn;
    csrPresets.dns = dns;
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 1651, as _ZNK22QOpcUaGdsClientPrivate48distinguishedNameCertificateSigningRequestPresetEv
inline const QOpcUaX509DistinguishedName &QOpcUaGdsClientPrivate::distinguishedNameCertificateSigningRequestPreset() const
{
    return csrPresets.dn;
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 1656, as _ZNK22QOpcUaGdsClientPrivate34dnsCertificateSigningRequestPresetEv
inline const QString &QOpcUaGdsClientPrivate::dnsCertificateSigningRequestPreset() const
{
    return csrPresets.dns;
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 1661, as _ZN22QOpcUaGdsClientPrivate27setCertificateCheckIntervalEi
inline void QOpcUaGdsClientPrivate::setCertificateCheckInterval(int interval)
{
    m_certificateCheckTimer->setInterval(interval);
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 1666, as _ZNK22QOpcUaGdsClientPrivate24certificateCheckIntervalEv
inline int QOpcUaGdsClientPrivate::certificateCheckInterval() const
{
    return m_certificateCheckTimer->interval();
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 1671, as _ZN22QOpcUaGdsClientPrivate26setTrustListUpdateIntervalEi
inline void QOpcUaGdsClientPrivate::setTrustListUpdateInterval(int interval)
{
    m_trustListUpdateTimer->setInterval(interval);
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 1676, as _ZNK22QOpcUaGdsClientPrivate23trustListUpdateIntervalEv
inline int QOpcUaGdsClientPrivate::trustListUpdateInterval() const
{
    return m_trustListUpdateTimer->interval();
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 632, as _ZNK22QOpcUaGdsClientPrivate13applicationIdEv
inline QString QOpcUaGdsClientPrivate::applicationId() const
{
    return m_appRecord.applicationId();
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 1681, as _ZNK22QOpcUaGdsClientPrivate5errorEv
inline QOpcUaGdsClient::Error QOpcUaGdsClientPrivate::error() const
{
    return m_error;
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 1686, as _ZNK22QOpcUaGdsClientPrivate5stateEv
inline QOpcUaGdsClient::State QOpcUaGdsClientPrivate::state() const
{
    return m_state;
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 637, as _ZN22QOpcUaGdsClientPrivate8setErrorEN15QOpcUaGdsClient5ErrorE
inline void QOpcUaGdsClientPrivate::setError(QOpcUaGdsClient::Error error)
{
    Q_Q(QOpcUaGdsClient);
    m_error = error;
    setState(QOpcUaGdsClient::State::Error);
    emit q->errorChanged(m_error);
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 645, as _ZN22QOpcUaGdsClientPrivate8setStateEN15QOpcUaGdsClient5StateE
inline void QOpcUaGdsClientPrivate::setState(QOpcUaGdsClient::State state)
{
    Q_Q(QOpcUaGdsClient);
    m_state = state;
    emit q->stateChanged(state);
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 905, as _ZN22QOpcUaGdsClientPrivate18resolveMethodNodesEv
inline void QOpcUaGdsClientPrivate::resolveMethodNodes()
{
    // See OPC UA Specification 1.05 part 12 6.6.2 "Directory"

    QOpcUaRelativePathElement pathElement(QOpcUaQualifiedName(m_gdsNamespaceIndex, {}),
                                           QOpcUa::ReferenceTypeId::HasComponent);
    QList<QOpcUaRelativePathElement> browsePath { pathElement };


    // Resolve all needed nodes from the directory
    for (const auto &key : std::as_const(elementsToResolve)) {
        if (!m_directoryNodes.value(key).isEmpty())
            continue; // Already resolved

        auto target = browsePath[0].targetName();
        target.setName(key);
        browsePath[0].setTargetName(target);

        if (!m_directoryNode->resolveBrowsePath(browsePath)) {
            qCWarning(QT_OPCUA_GDSCLIENT) << "Could not resolve Directory node";
            setError(QOpcUaGdsClient::Error::DirectoryNodeNotFound);
            return;
        }
    }
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 1321, as _ZN22QOpcUaGdsClientPrivate16registrationDoneEv
inline void QOpcUaGdsClientPrivate::registrationDone()
{
    Q_Q(QOpcUaGdsClient);

    setState(QOpcUaGdsClient::State::ApplicationRegistered);
    emit q->applicationRegistered();

    m_certificateCheckTimer->start();
    _q_certificateCheckTimeout(); // Force a check now

    m_trustListUpdateTimer->start();
    _q_updateTrustList(); // Force a check now
}

//  from ../qtopcua/src/opcua/client/qopcuagdsclient.cpp, line 1691, as _ZNK22QOpcUaGdsClientPrivate20createSigningRequestEv
inline QOpcUaX509CertificateSigningRequest QOpcUaGdsClientPrivate::createSigningRequest() const
{
    QOpcUaX509CertificateSigningRequest csr;
    QOpcUaX509DistinguishedName dn = csrPresets.dn;
    // Overwrite the application name because it has to match the identity
    dn.setEntry(QOpcUaX509DistinguishedName::Type::CommonName, m_appIdentitiy.applicationName());
    csr.setSubject(dn);

    QOpcUaX509ExtensionSubjectAlternativeName *san = new QOpcUaX509ExtensionSubjectAlternativeName;
    san->addEntry(QOpcUaX509ExtensionSubjectAlternativeName::Type::URI, m_appIdentitiy.applicationUri());
    if (!csrPresets.dns.isEmpty())
        san->addEntry(QOpcUaX509ExtensionSubjectAlternativeName::Type::DNS, csrPresets.dns);
    san->setCritical(true);
    csr.addExtension(san);

    QOpcUaX509ExtensionBasicConstraints *bc = new QOpcUaX509ExtensionBasicConstraints;
    bc->setCa(false);
    bc->setCritical(true);
    csr.addExtension(bc);

    QOpcUaX509ExtensionKeyUsage *ku = new QOpcUaX509ExtensionKeyUsage;
    ku->setCritical(true);
    ku->setKeyUsage(QOpcUaX509ExtensionKeyUsage::KeyUsage::DigitalSignature);
    ku->setKeyUsage(QOpcUaX509ExtensionKeyUsage::KeyUsage::NonRepudiation);
    ku->setKeyUsage(QOpcUaX509ExtensionKeyUsage::KeyUsage::KeyEncipherment);
    ku->setKeyUsage(QOpcUaX509ExtensionKeyUsage::KeyUsage::DataEncipherment);
    ku->setKeyUsage(QOpcUaX509ExtensionKeyUsage::KeyUsage::CertificateSigning);
    csr.addExtension(ku);

    return csr;
}

//  -----------------------------------------------------------------------

//  QOpcUaGdsClient *QOpcUaGdsClientPrivate::q_func()
extern "C" Q_DECL_EXPORT
QOpcUaGdsClient *ritual_ZN22QOpcUaGdsClientPrivate6q_funcEv(
    QOpcUaGdsClientPrivate *self) {
  return self->q_func();
}

//  QOpcUaGdsClientPrivate::QOpcUaGdsClientPrivate()
extern "C" Q_DECL_EXPORT
QOpcUaGdsClientPrivate *ritual_ZN22QOpcUaGdsClientPrivateC1Ev() {
  return new QOpcUaGdsClientPrivate();
}

//  void QOpcUaGdsClientPrivate::initializePrivateConnections()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QOpcUaGdsClientPrivate28initializePrivateConnectionsEv(
    QOpcUaGdsClientPrivate *self) {
  self->initializePrivateConnections();
}

//  void QOpcUaGdsClientPrivate::setEndpoint(const QOpcUaEndpointDescription
//      &url)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QOpcUaGdsClientPrivate11setEndpointERK25QOpcUaEndpointDescription(
    QOpcUaGdsClientPrivate *self,
    const QOpcUaEndpointDescription *url) {
  self->setEndpoint(*url);
}

//  const QOpcUaEndpointDescription &QOpcUaGdsClientPrivate::endpoint() const
extern "C" Q_DECL_EXPORT
QOpcUaEndpointDescription *ritual_ZNK22QOpcUaGdsClientPrivate8endpointEv(
    const QOpcUaGdsClientPrivate *self) {
  return new QOpcUaEndpointDescription(self->endpoint());
}

//  void QOpcUaGdsClientPrivate::setBackend(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QOpcUaGdsClientPrivate10setBackendERK7QString(
    QOpcUaGdsClientPrivate *self,
    const QString *a0) {
  self->setBackend(*a0);
}

//  const QString &QOpcUaGdsClientPrivate::backend() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK22QOpcUaGdsClientPrivate7backendEv(
    const QOpcUaGdsClientPrivate *self) {
  return new QString(self->backend());
}

//  void QOpcUaGdsClientPrivate::setPkiConfiguration(const
//      QOpcUaPkiConfiguration &pkiConfig)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QOpcUaGdsClientPrivate19setPkiConfigurationERK22QOpcUaPkiConfiguration(
    QOpcUaGdsClientPrivate *self,
    const QOpcUaPkiConfiguration *pkiConfig) {
  self->setPkiConfiguration(*pkiConfig);
}

//  const QOpcUaPkiConfiguration &QOpcUaGdsClientPrivate::pkiConfiguration()
//      const
extern "C" Q_DECL_EXPORT
QOpcUaPkiConfiguration *ritual_ZNK22QOpcUaGdsClientPrivate16pkiConfigurationEv(
    const QOpcUaGdsClientPrivate *self) {
  return new QOpcUaPkiConfiguration(self->pkiConfiguration());
}

//  void QOpcUaGdsClientPrivate::setApplicationIdentity(const
//      QOpcUaApplicationIdentity &appIdentity)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QOpcUaGdsClientPrivate22setApplicationIdentityERK25QOpcUaApplicationIdentity(
    QOpcUaGdsClientPrivate *self,
    const QOpcUaApplicationIdentity *appIdentity) {
  self->setApplicationIdentity(*appIdentity);
}

//  const QOpcUaApplicationIdentity
//      &QOpcUaGdsClientPrivate::applicationIdentity() const
extern "C" Q_DECL_EXPORT
QOpcUaApplicationIdentity *ritual_ZNK22QOpcUaGdsClientPrivate19applicationIdentityEv(
    const QOpcUaGdsClientPrivate *self) {
  return new QOpcUaApplicationIdentity(self->applicationIdentity());
}

//  void QOpcUaGdsClientPrivate::setApplicationRecord(const
//      QOpcUaApplicationRecordDataType &appIdentity)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QOpcUaGdsClientPrivate20setApplicationRecordERK31QOpcUaApplicationRecordDataType(
    QOpcUaGdsClientPrivate *self,
    const QOpcUaApplicationRecordDataType *appIdentity) {
  self->setApplicationRecord(*appIdentity);
}

//  const QOpcUaApplicationRecordDataType
//      &QOpcUaGdsClientPrivate::applicationRecord() const
extern "C" Q_DECL_EXPORT
QOpcUaApplicationRecordDataType *ritual_ZNK22QOpcUaGdsClientPrivate17applicationRecordEv(
    const QOpcUaGdsClientPrivate *self) {
  return new QOpcUaApplicationRecordDataType(self->applicationRecord());
}

//  void QOpcUaGdsClientPrivate::setCertificateSigningRequestPresets(const
//      QOpcUaX509DistinguishedName &dn, const QString &dns)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QOpcUaGdsClientPrivate35setCertificateSigningRequestPresetsERK27QOpcUaX509DistinguishedNameRK7QString(
    QOpcUaGdsClientPrivate *self,
    const QOpcUaX509DistinguishedName *dn,
    const QString *dns) {
  self->setCertificateSigningRequestPresets(*dn, *dns);
}

//  const QOpcUaX509DistinguishedName &QOpcUaGdsClientPrivate::distinguishedN
//      ameCertificateSigningRequestPreset() const
extern "C" Q_DECL_EXPORT
QOpcUaX509DistinguishedName *ritual_ZNK22QOpcUaGdsClientPrivate48distinguishedNameCertificateSigningRequestPresetEv(
    const QOpcUaGdsClientPrivate *self) {
  return new QOpcUaX509DistinguishedName(
      self->distinguishedNameCertificateSigningRequestPreset());
}

//  const QString
//      &QOpcUaGdsClientPrivate::dnsCertificateSigningRequestPreset() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK22QOpcUaGdsClientPrivate34dnsCertificateSigningRequestPresetEv(
    const QOpcUaGdsClientPrivate *self) {
  return new QString(self->dnsCertificateSigningRequestPreset());
}

//  void QOpcUaGdsClientPrivate::setCertificateCheckInterval(int timeout)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QOpcUaGdsClientPrivate27setCertificateCheckIntervalEi(
    QOpcUaGdsClientPrivate *self,
    int timeout) {
  self->setCertificateCheckInterval(timeout);
}

//  int QOpcUaGdsClientPrivate::certificateCheckInterval() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QOpcUaGdsClientPrivate24certificateCheckIntervalEv(
    const QOpcUaGdsClientPrivate *self) {
  return self->certificateCheckInterval();
}

//  void QOpcUaGdsClientPrivate::setTrustListUpdateInterval(int interval)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QOpcUaGdsClientPrivate26setTrustListUpdateIntervalEi(
    QOpcUaGdsClientPrivate *self,
    int interval) {
  self->setTrustListUpdateInterval(interval);
}

//  int QOpcUaGdsClientPrivate::trustListUpdateInterval() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QOpcUaGdsClientPrivate23trustListUpdateIntervalEv(
    const QOpcUaGdsClientPrivate *self) {
  return self->trustListUpdateInterval();
}

//  QString QOpcUaGdsClientPrivate::applicationId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK22QOpcUaGdsClientPrivate13applicationIdEv(
    const QOpcUaGdsClientPrivate *self) {
  return new QString(self->applicationId());
}

//  QOpcUaGdsClient::Error QOpcUaGdsClientPrivate::error() const
extern "C" Q_DECL_EXPORT
QOpcUaGdsClient::Error ritual_ZNK22QOpcUaGdsClientPrivate5errorEv(
    const QOpcUaGdsClientPrivate *self) {
  return self->error();
}

//  QOpcUaGdsClient::State QOpcUaGdsClientPrivate::state() const
extern "C" Q_DECL_EXPORT
QOpcUaGdsClient::State ritual_ZNK22QOpcUaGdsClientPrivate5stateEv(
    const QOpcUaGdsClientPrivate *self) {
  return self->state();
}

//  void QOpcUaGdsClientPrivate::setError(QOpcUaGdsClient::Error a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QOpcUaGdsClientPrivate8setErrorEN15QOpcUaGdsClient5ErrorE(
    QOpcUaGdsClientPrivate *self,
    QOpcUaGdsClient::Error a0) {
  self->setError(a0);
}

//  void QOpcUaGdsClientPrivate::setState(QOpcUaGdsClient::State a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QOpcUaGdsClientPrivate8setStateEN15QOpcUaGdsClient5StateE(
    QOpcUaGdsClientPrivate *self,
    QOpcUaGdsClient::State a0) {
  self->setState(a0);
}

//  void QOpcUaGdsClientPrivate::resolveMethodNodes()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QOpcUaGdsClientPrivate18resolveMethodNodesEv(
    QOpcUaGdsClientPrivate *self) {
  self->resolveMethodNodes();
}

//  void QOpcUaGdsClientPrivate::registrationDone()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QOpcUaGdsClientPrivate16registrationDoneEv(
    QOpcUaGdsClientPrivate *self) {
  self->registrationDone();
}

//  QOpcUaX509CertificateSigningRequest
//      QOpcUaGdsClientPrivate::createSigningRequest() const
extern "C" Q_DECL_EXPORT
QOpcUaX509CertificateSigningRequest *ritual_ZNK22QOpcUaGdsClientPrivate20createSigningRequestEv(
    const QOpcUaGdsClientPrivate *self) {
  return new QOpcUaX509CertificateSigningRequest(
      self->createSigningRequest());
}

//  reads the data member QOpcUaClient * QOpcUaGdsClientPrivate::m_client
extern "C" Q_DECL_EXPORT
QOpcUaClient *ritual_get_22QOpcUaGdsClientPrivate8m_client(
    QOpcUaGdsClientPrivate *self) {
  return self->m_client;
}

//  writes the data member QOpcUaClient * QOpcUaGdsClientPrivate::m_client
extern "C" Q_DECL_EXPORT
void ritual_set_22QOpcUaGdsClientPrivate8m_client(
    QOpcUaGdsClientPrivate *self,
    QOpcUaClient *value) {
  self->m_client = value;
}

//  reads the data member QOpcUaEndpointDescription
//      QOpcUaGdsClientPrivate::m_endpoint
extern "C" Q_DECL_EXPORT
QOpcUaEndpointDescription *ritual_get_22QOpcUaGdsClientPrivate10m_endpoint(
    QOpcUaGdsClientPrivate *self) {
  return &self->m_endpoint;
}

//  writes the data member QOpcUaEndpointDescription
//      QOpcUaGdsClientPrivate::m_endpoint
extern "C" Q_DECL_EXPORT
void ritual_set_22QOpcUaGdsClientPrivate10m_endpoint(
    QOpcUaGdsClientPrivate *self,
    const QOpcUaEndpointDescription *value) {
  self->m_endpoint = *value;
}

//  reads the data member QOpcUaPkiConfiguration
//      QOpcUaGdsClientPrivate::m_pkiConfig
extern "C" Q_DECL_EXPORT
QOpcUaPkiConfiguration *ritual_get_22QOpcUaGdsClientPrivate11m_pkiConfig(
    QOpcUaGdsClientPrivate *self) {
  return &self->m_pkiConfig;
}

//  writes the data member QOpcUaPkiConfiguration
//      QOpcUaGdsClientPrivate::m_pkiConfig
extern "C" Q_DECL_EXPORT
void ritual_set_22QOpcUaGdsClientPrivate11m_pkiConfig(
    QOpcUaGdsClientPrivate *self,
    const QOpcUaPkiConfiguration *value) {
  self->m_pkiConfig = *value;
}

//  reads the data member QOpcUaApplicationIdentity
//      QOpcUaGdsClientPrivate::m_appIdentitiy
extern "C" Q_DECL_EXPORT
QOpcUaApplicationIdentity *ritual_get_22QOpcUaGdsClientPrivate14m_appIdentitiy(
    QOpcUaGdsClientPrivate *self) {
  return &self->m_appIdentitiy;
}

//  writes the data member QOpcUaApplicationIdentity
//      QOpcUaGdsClientPrivate::m_appIdentitiy
extern "C" Q_DECL_EXPORT
void ritual_set_22QOpcUaGdsClientPrivate14m_appIdentitiy(
    QOpcUaGdsClientPrivate *self,
    const QOpcUaApplicationIdentity *value) {
  self->m_appIdentitiy = *value;
}

//  reads the data member QOpcUaApplicationRecordDataType
//      QOpcUaGdsClientPrivate::m_appRecord
extern "C" Q_DECL_EXPORT
QOpcUaApplicationRecordDataType *ritual_get_22QOpcUaGdsClientPrivate11m_appRecord(
    QOpcUaGdsClientPrivate *self) {
  return &self->m_appRecord;
}

//  writes the data member QOpcUaApplicationRecordDataType
//      QOpcUaGdsClientPrivate::m_appRecord
extern "C" Q_DECL_EXPORT
void ritual_set_22QOpcUaGdsClientPrivate11m_appRecord(
    QOpcUaGdsClientPrivate *self,
    const QOpcUaApplicationRecordDataType *value) {
  self->m_appRecord = *value;
}

//  reads the data member QString QOpcUaGdsClientPrivate::m_backend
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QOpcUaGdsClientPrivate9m_backend(
    QOpcUaGdsClientPrivate *self) {
  return new QString(self->m_backend);
}

//  writes the data member QString QOpcUaGdsClientPrivate::m_backend
extern "C" Q_DECL_EXPORT
void ritual_set_22QOpcUaGdsClientPrivate9m_backend(
    QOpcUaGdsClientPrivate *self,
    const QString *value) {
  self->m_backend = *value;
}

//  reads the data member QStringList
//      QOpcUaGdsClientPrivate::m_certificateGroups
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_22QOpcUaGdsClientPrivate19m_certificateGroups(
    QOpcUaGdsClientPrivate *self) {
  return &self->m_certificateGroups;
}

//  writes the data member QStringList
//      QOpcUaGdsClientPrivate::m_certificateGroups
extern "C" Q_DECL_EXPORT
void ritual_set_22QOpcUaGdsClientPrivate19m_certificateGroups(
    QOpcUaGdsClientPrivate *self,
    const QList<QString> *value) {
  self->m_certificateGroups = *value;
}

//  reads the data member QOpcUaGdsClient::Error
//      QOpcUaGdsClientPrivate::m_error
extern "C" Q_DECL_EXPORT
QOpcUaGdsClient::Error ritual_get_22QOpcUaGdsClientPrivate7m_error(
    QOpcUaGdsClientPrivate *self) {
  return self->m_error;
}

//  writes the data member QOpcUaGdsClient::Error
//      QOpcUaGdsClientPrivate::m_error
extern "C" Q_DECL_EXPORT
void ritual_set_22QOpcUaGdsClientPrivate7m_error(
    QOpcUaGdsClientPrivate *self,
    QOpcUaGdsClient::Error value) {
  self->m_error = value;
}

//  reads the data member QOpcUaGdsClient::State
//      QOpcUaGdsClientPrivate::m_state
extern "C" Q_DECL_EXPORT
QOpcUaGdsClient::State ritual_get_22QOpcUaGdsClientPrivate7m_state(
    QOpcUaGdsClientPrivate *self) {
  return self->m_state;
}

//  writes the data member QOpcUaGdsClient::State
//      QOpcUaGdsClientPrivate::m_state
extern "C" Q_DECL_EXPORT
void ritual_set_22QOpcUaGdsClientPrivate7m_state(
    QOpcUaGdsClientPrivate *self,
    QOpcUaGdsClient::State value) {
  self->m_state = value;
}

//  reads the data member QOpcUaNode *
//      QOpcUaGdsClientPrivate::m_directoryNode
extern "C" Q_DECL_EXPORT
QOpcUaNode *ritual_get_22QOpcUaGdsClientPrivate15m_directoryNode(
    QOpcUaGdsClientPrivate *self) {
  return self->m_directoryNode;
}

//  writes the data member QOpcUaNode *
//      QOpcUaGdsClientPrivate::m_directoryNode
extern "C" Q_DECL_EXPORT
void ritual_set_22QOpcUaGdsClientPrivate15m_directoryNode(
    QOpcUaGdsClientPrivate *self,
    QOpcUaNode *value) {
  self->m_directoryNode = value;
}

//  reads the data member QOpcUaNode *
//      QOpcUaGdsClientPrivate::m_certificateGroupNode
extern "C" Q_DECL_EXPORT
QOpcUaNode *ritual_get_22QOpcUaGdsClientPrivate22m_certificateGroupNode(
    QOpcUaGdsClientPrivate *self) {
  return self->m_certificateGroupNode;
}

//  writes the data member QOpcUaNode *
//      QOpcUaGdsClientPrivate::m_certificateGroupNode
extern "C" Q_DECL_EXPORT
void ritual_set_22QOpcUaGdsClientPrivate22m_certificateGroupNode(
    QOpcUaGdsClientPrivate *self,
    QOpcUaNode *value) {
  self->m_certificateGroupNode = value;
}

//  reads the data member QString
//      QOpcUaGdsClientPrivate::m_certificateTypesNodeId
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QOpcUaGdsClientPrivate24m_certificateTypesNodeId(
    QOpcUaGdsClientPrivate *self) {
  return new QString(self->m_certificateTypesNodeId);
}

//  writes the data member QString
//      QOpcUaGdsClientPrivate::m_certificateTypesNodeId
extern "C" Q_DECL_EXPORT
void ritual_set_22QOpcUaGdsClientPrivate24m_certificateTypesNodeId(
    QOpcUaGdsClientPrivate *self,
    const QString *value) {
  self->m_certificateTypesNodeId = *value;
}

//  reads the data member int QOpcUaGdsClientPrivate::m_gdsNamespaceIndex
extern "C" Q_DECL_EXPORT
int ritual_get_22QOpcUaGdsClientPrivate19m_gdsNamespaceIndex(
    QOpcUaGdsClientPrivate *self) {
  return self->m_gdsNamespaceIndex;
}

//  writes the data member int QOpcUaGdsClientPrivate::m_gdsNamespaceIndex
extern "C" Q_DECL_EXPORT
void ritual_set_22QOpcUaGdsClientPrivate19m_gdsNamespaceIndex(
    QOpcUaGdsClientPrivate *self,
    int value) {
  self->m_gdsNamespaceIndex = value;
}

//  reads the data member QOpcUaNode *
//      QOpcUaGdsClientPrivate::m_certificateTypesNode
extern "C" Q_DECL_EXPORT
QOpcUaNode *ritual_get_22QOpcUaGdsClientPrivate22m_certificateTypesNode(
    QOpcUaGdsClientPrivate *self) {
  return self->m_certificateTypesNode;
}

//  writes the data member QOpcUaNode *
//      QOpcUaGdsClientPrivate::m_certificateTypesNode
extern "C" Q_DECL_EXPORT
void ritual_set_22QOpcUaGdsClientPrivate22m_certificateTypesNode(
    QOpcUaGdsClientPrivate *self,
    QOpcUaNode *value) {
  self->m_certificateTypesNode = value;
}

//  reads the data member QOpcUaNode *
//      QOpcUaGdsClientPrivate::m_trustListNode
extern "C" Q_DECL_EXPORT
QOpcUaNode *ritual_get_22QOpcUaGdsClientPrivate15m_trustListNode(
    QOpcUaGdsClientPrivate *self) {
  return self->m_trustListNode;
}

//  writes the data member QOpcUaNode *
//      QOpcUaGdsClientPrivate::m_trustListNode
extern "C" Q_DECL_EXPORT
void ritual_set_22QOpcUaGdsClientPrivate15m_trustListNode(
    QOpcUaGdsClientPrivate *self,
    QOpcUaNode *value) {
  self->m_trustListNode = value;
}

//  reads the data member QTimer *
//      QOpcUaGdsClientPrivate::m_certificateFinishTimer
extern "C" Q_DECL_EXPORT
QTimer *ritual_get_22QOpcUaGdsClientPrivate24m_certificateFinishTimer(
    QOpcUaGdsClientPrivate *self) {
  return self->m_certificateFinishTimer;
}

//  writes the data member QTimer *
//      QOpcUaGdsClientPrivate::m_certificateFinishTimer
extern "C" Q_DECL_EXPORT
void ritual_set_22QOpcUaGdsClientPrivate24m_certificateFinishTimer(
    QOpcUaGdsClientPrivate *self,
    QTimer *value) {
  self->m_certificateFinishTimer = value;
}

//  reads the data member QTimer *
//      QOpcUaGdsClientPrivate::m_certificateCheckTimer
extern "C" Q_DECL_EXPORT
QTimer *ritual_get_22QOpcUaGdsClientPrivate23m_certificateCheckTimer(
    QOpcUaGdsClientPrivate *self) {
  return self->m_certificateCheckTimer;
}

//  writes the data member QTimer *
//      QOpcUaGdsClientPrivate::m_certificateCheckTimer
extern "C" Q_DECL_EXPORT
void ritual_set_22QOpcUaGdsClientPrivate23m_certificateCheckTimer(
    QOpcUaGdsClientPrivate *self,
    QTimer *value) {
  self->m_certificateCheckTimer = value;
}

//  reads the data member QString
//      QOpcUaGdsClientPrivate::m_certificateRequestId
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QOpcUaGdsClientPrivate22m_certificateRequestId(
    QOpcUaGdsClientPrivate *self) {
  return new QString(self->m_certificateRequestId);
}

//  writes the data member QString
//      QOpcUaGdsClientPrivate::m_certificateRequestId
extern "C" Q_DECL_EXPORT
void ritual_set_22QOpcUaGdsClientPrivate22m_certificateRequestId(
    QOpcUaGdsClientPrivate *self,
    const QString *value) {
  self->m_certificateRequestId = *value;
}

//  reads the data member QTimer *
//      QOpcUaGdsClientPrivate::m_trustListUpdateTimer
extern "C" Q_DECL_EXPORT
QTimer *ritual_get_22QOpcUaGdsClientPrivate22m_trustListUpdateTimer(
    QOpcUaGdsClientPrivate *self) {
  return self->m_trustListUpdateTimer;
}

//  writes the data member QTimer *
//      QOpcUaGdsClientPrivate::m_trustListUpdateTimer
extern "C" Q_DECL_EXPORT
void ritual_set_22QOpcUaGdsClientPrivate22m_trustListUpdateTimer(
    QOpcUaGdsClientPrivate *self,
    QTimer *value) {
  self->m_trustListUpdateTimer = value;
}

//  reads the data member bool QOpcUaGdsClientPrivate::m_restartRequired
extern "C" Q_DECL_EXPORT
bool ritual_get_22QOpcUaGdsClientPrivate17m_restartRequired(
    QOpcUaGdsClientPrivate *self) {
  return self->m_restartRequired;
}

//  writes the data member bool QOpcUaGdsClientPrivate::m_restartRequired
extern "C" Q_DECL_EXPORT
void ritual_set_22QOpcUaGdsClientPrivate17m_restartRequired(
    QOpcUaGdsClientPrivate *self,
    bool value) {
  self->m_restartRequired = value;
}

//  reads the data member QString QOpcUaGdsClientPrivate::m_configFilePath
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QOpcUaGdsClientPrivate16m_configFilePath(
    QOpcUaGdsClientPrivate *self) {
  return new QString(self->m_configFilePath);
}

//  writes the data member QString QOpcUaGdsClientPrivate::m_configFilePath
extern "C" Q_DECL_EXPORT
void ritual_set_22QOpcUaGdsClientPrivate16m_configFilePath(
    QOpcUaGdsClientPrivate *self,
    const QString *value) {
  self->m_configFilePath = *value;
}

#endif  // QT_CONFIG(gds) && QT_CONFIG(openssl) && !defined(Q_OS_DARWIN) && !defined(Q_OS_WINRT)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(gds) && QT_CONFIG(openssl) && !defined(Q_OS_DARWIN) && !defined(Q_OS_WINRT)

//  const QOpcUaGdsClient *QOpcUaGdsClientPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QOpcUaGdsClient *ritual_ZNK22QOpcUaGdsClientPrivate6q_funcEv(
    const QOpcUaGdsClientPrivate *self) {
  return self->q_func();
}

//  reads the data member QMap<QString, QString>
//      QOpcUaGdsClientPrivate::m_directoryNodes
extern "C" Q_DECL_EXPORT
QMap<QString, QString> *ritual_get_22QOpcUaGdsClientPrivate16m_directoryNodes(
    QOpcUaGdsClientPrivate *self) {
  return &self->m_directoryNodes;
}

//  writes the data member QMap<QString, QString>
//      QOpcUaGdsClientPrivate::m_directoryNodes
extern "C" Q_DECL_EXPORT
void ritual_set_22QOpcUaGdsClientPrivate16m_directoryNodes(
    QOpcUaGdsClientPrivate *self,
    const QMap<QString, QString> *value) {
  self->m_directoryNodes = *value;
}

#endif  // QT_CONFIG(gds) && QT_CONFIG(openssl) && !defined(Q_OS_DARWIN) && !defined(Q_OS_WINRT)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(gds) && QT_CONFIG(openssl) && !defined(Q_OS_DARWIN) && !defined(Q_OS_WINRT)

//  the QMetaType of QOpcUaGdsClientPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpcUaGdsClientPrivate() {
  return new QMetaType(QMetaType::fromType<QOpcUaGdsClientPrivate>());
}

#endif  // QT_CONFIG(gds) && QT_CONFIG(openssl) && !defined(Q_OS_DARWIN) && !defined(Q_OS_WINRT)
