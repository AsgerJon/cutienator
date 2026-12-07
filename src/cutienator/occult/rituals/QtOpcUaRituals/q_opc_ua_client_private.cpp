//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpcUa/6.12.0/QtOpcUa/private/qopcuaclient_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtOpcUa/qopcuaclient.h>
#include <QtOpcUa/QtOpcUa>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpcUa/private/qopcuaclient_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpcUa/qopcuaendpointdescription.h>
#include <QtCore/qstring.h>
#include <QtOpcUa/qopcuaapplicationidentity.h>
#include <QtOpcUa/qopcuapkiconfiguration.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QOpcUaClientPrivate that Python can take functions over in. Every QOpcUaClientPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQOpcUaClientPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQOpcUaClientPrivate : public QOpcUaClientPrivate {
public:
  using QOpcUaClientPrivate::QOpcUaClientPrivate;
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
      CuteQOpcUaClientPrivateCall0 cuteCall = reinterpret_cast<CuteQOpcUaClientPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QOpcUaClient *QOpcUaClientPrivate::q_func()
extern "C" Q_DECL_EXPORT
QOpcUaClient *ritual_ZN19QOpcUaClientPrivate6q_funcEv(
    QOpcUaClientPrivate *self) {
  return self->q_func();
}

//  const QOpcUaClient *QOpcUaClientPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QOpcUaClient *ritual_ZNK19QOpcUaClientPrivate6q_funcEv(
    const QOpcUaClientPrivate *self) {
  return self->q_func();
}

//  QOpcUaClientPrivate::QOpcUaClientPrivate(QOpcUaClientImpl *impl)
extern "C" Q_DECL_EXPORT
QOpcUaClientPrivate *ritual_ZN19QOpcUaClientPrivateC1EP16QOpcUaClientImpl(
    QOpcUaClientImpl *impl) {
  return new CuteQOpcUaClientPrivate(impl);
}

//  QOpcUaClientPrivate::~QOpcUaClientPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QOpcUaClientPrivateD1Ev(QOpcUaClientPrivate *self) {
  delete self;
}

//  void QOpcUaClientPrivate::connectToEndpoint(const
//      QOpcUaEndpointDescription &endpoint)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QOpcUaClientPrivate17connectToEndpointERK25QOpcUaEndpointDescription(
    QOpcUaClientPrivate *self,
    const QOpcUaEndpointDescription *endpoint) {
  self->connectToEndpoint(*endpoint);
}

//  void QOpcUaClientPrivate::disconnectFromEndpoint()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QOpcUaClientPrivate22disconnectFromEndpointEv(
    QOpcUaClientPrivate *self) {
  self->disconnectFromEndpoint();
}

//  void QOpcUaClientPrivate::setStateAndError(QOpcUaClient::ClientState
//      state, QOpcUaClient::ClientError error)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QOpcUaClientPrivate16setStateAndErrorEN12QOpcUaClient11ClientStateENS0_11ClientErrorE(
    QOpcUaClientPrivate *self,
    QOpcUaClient::ClientState state,
    QOpcUaClient::ClientError error) {
  self->setStateAndError(state, error);
}

//  bool QOpcUaClientPrivate::updateNamespaceArray()
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QOpcUaClientPrivate20updateNamespaceArrayEv(
    QOpcUaClientPrivate *self) {
  return self->updateNamespaceArray();
}

//  QStringList QOpcUaClientPrivate::namespaceArray() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK19QOpcUaClientPrivate14namespaceArrayEv(
    const QOpcUaClientPrivate *self) {
  return new QList<QString>(self->namespaceArray());
}

//  void QOpcUaClientPrivate::namespaceArrayUpdated(QOpcUa::NodeAttributes
//      attr)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QOpcUaClientPrivate21namespaceArrayUpdatedE6QFlagsIN6QOpcUa13NodeAttributeEE(
    QOpcUaClientPrivate *self,
    int attr) {
  self->namespaceArrayUpdated(QFlags<QOpcUa::NodeAttribute>::fromInt(attr));
}

//  void QOpcUaClientPrivate::setupNamespaceArrayMonitoring()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QOpcUaClientPrivate29setupNamespaceArrayMonitoringEv(
    QOpcUaClientPrivate *self) {
  self->setupNamespaceArrayMonitoring();
}

//  void QOpcUaClientPrivate::setApplicationIdentity(const
//      QOpcUaApplicationIdentity &identity)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QOpcUaClientPrivate22setApplicationIdentityERK25QOpcUaApplicationIdentity(
    QOpcUaClientPrivate *self,
    const QOpcUaApplicationIdentity *identity) {
  self->setApplicationIdentity(*identity);
}

//  QOpcUaApplicationIdentity QOpcUaClientPrivate::applicationIdentity()
//      const
extern "C" Q_DECL_EXPORT
QOpcUaApplicationIdentity *ritual_ZNK19QOpcUaClientPrivate19applicationIdentityEv(
    const QOpcUaClientPrivate *self) {
  return new QOpcUaApplicationIdentity(self->applicationIdentity());
}

//  void QOpcUaClientPrivate::setPkiConfiguration(const
//      QOpcUaPkiConfiguration &config)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QOpcUaClientPrivate19setPkiConfigurationERK22QOpcUaPkiConfiguration(
    QOpcUaClientPrivate *self,
    const QOpcUaPkiConfiguration *config) {
  self->setPkiConfiguration(*config);
}

//  QOpcUaPkiConfiguration QOpcUaClientPrivate::pkiConfiguration() const
extern "C" Q_DECL_EXPORT
QOpcUaPkiConfiguration *ritual_ZNK19QOpcUaClientPrivate16pkiConfigurationEv(
    const QOpcUaClientPrivate *self) {
  return new QOpcUaPkiConfiguration(self->pkiConfiguration());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtOpcUa/qopcuaconnectionsettings.h>
#include <QtOpcUa/qopcuaauthenticationinformation.h>

//  reads the data member QOpcUaConnectionSettings
//      QOpcUaClientPrivate::m_connectionSettings
extern "C" Q_DECL_EXPORT
QOpcUaConnectionSettings *ritual_get_19QOpcUaClientPrivate20m_connectionSettings(
    QOpcUaClientPrivate *self) {
  return &self->m_connectionSettings;
}

//  writes the data member QOpcUaConnectionSettings
//      QOpcUaClientPrivate::m_connectionSettings
extern "C" Q_DECL_EXPORT
void ritual_set_19QOpcUaClientPrivate20m_connectionSettings(
    QOpcUaClientPrivate *self,
    const QOpcUaConnectionSettings *value) {
  self->m_connectionSettings = *value;
}

//  reads the data member QOpcUaAuthenticationInformation
//      QOpcUaClientPrivate::m_authenticationInformation
extern "C" Q_DECL_EXPORT
QOpcUaAuthenticationInformation *ritual_get_19QOpcUaClientPrivate27m_authenticationInformation(
    QOpcUaClientPrivate *self) {
  return &self->m_authenticationInformation;
}

//  writes the data member QOpcUaAuthenticationInformation
//      QOpcUaClientPrivate::m_authenticationInformation
extern "C" Q_DECL_EXPORT
void ritual_set_19QOpcUaClientPrivate27m_authenticationInformation(
    QOpcUaClientPrivate *self,
    const QOpcUaAuthenticationInformation *value) {
  self->m_authenticationInformation = *value;
}

//  reads the data member QOpcUaApplicationIdentity
//      QOpcUaClientPrivate::m_applicationIdentity
extern "C" Q_DECL_EXPORT
QOpcUaApplicationIdentity *ritual_get_19QOpcUaClientPrivate21m_applicationIdentity(
    QOpcUaClientPrivate *self) {
  return &self->m_applicationIdentity;
}

//  writes the data member QOpcUaApplicationIdentity
//      QOpcUaClientPrivate::m_applicationIdentity
extern "C" Q_DECL_EXPORT
void ritual_set_19QOpcUaClientPrivate21m_applicationIdentity(
    QOpcUaClientPrivate *self,
    const QOpcUaApplicationIdentity *value) {
  self->m_applicationIdentity = *value;
}

//  reads the data member QOpcUaPkiConfiguration
//      QOpcUaClientPrivate::m_pkiConfig
extern "C" Q_DECL_EXPORT
QOpcUaPkiConfiguration *ritual_get_19QOpcUaClientPrivate11m_pkiConfig(
    QOpcUaClientPrivate *self) {
  return &self->m_pkiConfig;
}

//  writes the data member QOpcUaPkiConfiguration
//      QOpcUaClientPrivate::m_pkiConfig
extern "C" Q_DECL_EXPORT
void ritual_set_19QOpcUaClientPrivate11m_pkiConfig(
    QOpcUaClientPrivate *self,
    const QOpcUaPkiConfiguration *value) {
  self->m_pkiConfig = *value;
}

//  reads the data member QOpcUaClient::ClientState
//      QOpcUaClientPrivate::m_state
extern "C" Q_DECL_EXPORT
QOpcUaClient::ClientState ritual_get_19QOpcUaClientPrivate7m_state(
    QOpcUaClientPrivate *self) {
  return self->m_state;
}

//  writes the data member QOpcUaClient::ClientState
//      QOpcUaClientPrivate::m_state
extern "C" Q_DECL_EXPORT
void ritual_set_19QOpcUaClientPrivate7m_state(
    QOpcUaClientPrivate *self,
    QOpcUaClient::ClientState value) {
  self->m_state = value;
}

//  reads the data member QOpcUaClient::ClientError
//      QOpcUaClientPrivate::m_error
extern "C" Q_DECL_EXPORT
QOpcUaClient::ClientError ritual_get_19QOpcUaClientPrivate7m_error(
    QOpcUaClientPrivate *self) {
  return self->m_error;
}

//  writes the data member QOpcUaClient::ClientError
//      QOpcUaClientPrivate::m_error
extern "C" Q_DECL_EXPORT
void ritual_set_19QOpcUaClientPrivate7m_error(
    QOpcUaClientPrivate *self,
    QOpcUaClient::ClientError value) {
  self->m_error = value;
}

//  reads the data member QOpcUaEndpointDescription
//      QOpcUaClientPrivate::m_endpoint
extern "C" Q_DECL_EXPORT
QOpcUaEndpointDescription *ritual_get_19QOpcUaClientPrivate10m_endpoint(
    QOpcUaClientPrivate *self) {
  return &self->m_endpoint;
}

//  writes the data member QOpcUaEndpointDescription
//      QOpcUaClientPrivate::m_endpoint
extern "C" Q_DECL_EXPORT
void ritual_set_19QOpcUaClientPrivate10m_endpoint(
    QOpcUaClientPrivate *self,
    const QOpcUaEndpointDescription *value) {
  self->m_endpoint = *value;
}

//  reads the data member bool
//      QOpcUaClientPrivate::m_enableNamespaceArrayAutoupdate
extern "C" Q_DECL_EXPORT
bool ritual_get_19QOpcUaClientPrivate32m_enableNamespaceArrayAutoupdate(
    QOpcUaClientPrivate *self) {
  return self->m_enableNamespaceArrayAutoupdate;
}

//  writes the data member bool
//      QOpcUaClientPrivate::m_enableNamespaceArrayAutoupdate
extern "C" Q_DECL_EXPORT
void ritual_set_19QOpcUaClientPrivate32m_enableNamespaceArrayAutoupdate(
    QOpcUaClientPrivate *self,
    bool value) {
  self->m_enableNamespaceArrayAutoupdate = value;
}

//  reads the data member QStringList QOpcUaClientPrivate::m_namespaceArray
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_19QOpcUaClientPrivate16m_namespaceArray(
    QOpcUaClientPrivate *self) {
  return &self->m_namespaceArray;
}

//  writes the data member QStringList QOpcUaClientPrivate::m_namespaceArray
extern "C" Q_DECL_EXPORT
void ritual_set_19QOpcUaClientPrivate16m_namespaceArray(
    QOpcUaClientPrivate *self,
    const QList<QString> *value) {
  self->m_namespaceArray = *value;
}

//  reads the data member bool
//      QOpcUaClientPrivate::m_namespaceArrayAutoupdateEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_19QOpcUaClientPrivate33m_namespaceArrayAutoupdateEnabled(
    QOpcUaClientPrivate *self) {
  return self->m_namespaceArrayAutoupdateEnabled;
}

//  writes the data member bool
//      QOpcUaClientPrivate::m_namespaceArrayAutoupdateEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_19QOpcUaClientPrivate33m_namespaceArrayAutoupdateEnabled(
    QOpcUaClientPrivate *self,
    bool value) {
  self->m_namespaceArrayAutoupdateEnabled = value;
}

//  reads the data member unsigned int
//      QOpcUaClientPrivate::m_namespaceArrayUpdateInterval
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_19QOpcUaClientPrivate30m_namespaceArrayUpdateInterval(
    QOpcUaClientPrivate *self) {
  return self->m_namespaceArrayUpdateInterval;
}

//  writes the data member unsigned int
//      QOpcUaClientPrivate::m_namespaceArrayUpdateInterval
extern "C" Q_DECL_EXPORT
void ritual_set_19QOpcUaClientPrivate30m_namespaceArrayUpdateInterval(
    QOpcUaClientPrivate *self,
    unsigned int value) {
  self->m_namespaceArrayUpdateInterval = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQOpcUaClientPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QOpcUaClientPrivate(
    QOpcUaClientPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQOpcUaClientPrivate *>(self)->take(key, call);
}

//  the QMetaType of QOpcUaClientPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpcUaClientPrivate() {
  return new QMetaType(QMetaType::fromType<QOpcUaClientPrivate>());
}
