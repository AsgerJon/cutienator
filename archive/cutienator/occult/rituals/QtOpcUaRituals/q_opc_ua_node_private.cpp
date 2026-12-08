//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpcUa/6.12.0/QtOpcUa/private/qopcuanode_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtOpcUa/qopcuanode.h>
#include <QtOpcUa/QtOpcUa>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpcUa/private/qopcuanode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpcUa/qopcuareadresult.h>
#include <QtCore/qvariant.h>
#include <QtOpcUa/qopcuamonitoringparameters.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QOpcUaNodePrivate that Python can take functions over in. Every QOpcUaNodePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQOpcUaNodePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQOpcUaNodePrivate : public QOpcUaNodePrivate {
public:
  using QOpcUaNodePrivate::QOpcUaNodePrivate;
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
      CuteQOpcUaNodePrivateCall0 cuteCall = reinterpret_cast<CuteQOpcUaNodePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QOpcUaNode *QOpcUaNodePrivate::q_func()
extern "C" Q_DECL_EXPORT
QOpcUaNode *ritual_ZN17QOpcUaNodePrivate6q_funcEv(QOpcUaNodePrivate *self) {
  return self->q_func();
}

//  const QOpcUaNode *QOpcUaNodePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QOpcUaNode *ritual_ZNK17QOpcUaNodePrivate6q_funcEv(
    const QOpcUaNodePrivate *self) {
  return self->q_func();
}

//  QOpcUaNodePrivate::QOpcUaNodePrivate(QOpcUaNodeImpl *impl, QOpcUaClient
//      *client)
extern "C" Q_DECL_EXPORT
QOpcUaNodePrivate *ritual_ZN17QOpcUaNodePrivateC1EP14QOpcUaNodeImplP12QOpcUaClient(
    QOpcUaNodeImpl *impl,
    QOpcUaClient *client) {
  return new CuteQOpcUaNodePrivate(impl, client);
}

//  void QOpcUaNodePrivate::createConnections()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QOpcUaNodePrivate17createConnectionsEv(
    QOpcUaNodePrivate *self) {
  self->createConnections();
}

//  QOpcUaNodePrivate::~QOpcUaNodePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QOpcUaNodePrivateD1Ev(QOpcUaNodePrivate *self) {
  delete self;
}

//  void QOpcUaNodePrivate::handleAttributesRead(const
//      QList<QOpcUaReadResult> &attr, QOpcUa::UaStatusCode serviceResult)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QOpcUaNodePrivate20handleAttributesReadERK5QListI16QOpcUaReadResultEN6QOpcUa12UaStatusCodeE(
    QOpcUaNodePrivate *self,
    const QList<QOpcUaReadResult> *attr,
    QOpcUa::UaStatusCode serviceResult) {
  self->handleAttributesRead(*attr, serviceResult);
}

//  void QOpcUaNodePrivate::handleAttributesWritten(QOpcUa::NodeAttribute
//      attr, const QVariant &value, QOpcUa::UaStatusCode statusCode)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QOpcUaNodePrivate23handleAttributesWrittenEN6QOpcUa13NodeAttributeERK8QVariantNS0_12UaStatusCodeE(
    QOpcUaNodePrivate *self,
    QOpcUa::NodeAttribute attr,
    const QVariant *value,
    QOpcUa::UaStatusCode statusCode) {
  self->handleAttributesWritten(attr, *value, statusCode);
}

//  void
//      QOpcUaNodePrivate::handleMonitoringEnableDisable(QOpcUa::NodeAttribut
//      e attr, bool subscribe, const QOpcUaMonitoringParameters &status)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QOpcUaNodePrivate29handleMonitoringEnableDisableEN6QOpcUa13NodeAttributeEbRK26QOpcUaMonitoringParameters(
    QOpcUaNodePrivate *self,
    QOpcUa::NodeAttribute attr,
    bool subscribe,
    const QOpcUaMonitoringParameters *status) {
  self->handleMonitoringEnableDisable(attr, subscribe, *status);
}

//  void
//      QOpcUaNodePrivate::handleMonitoringStatusChange(QOpcUa::NodeAttribute
//      attr, QOpcUaMonitoringParameters::Parameters items, const
//      QOpcUaMonitoringParameters &param)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QOpcUaNodePrivate28handleMonitoringStatusChangeEN6QOpcUa13NodeAttributeE6QFlagsIN26QOpcUaMonitoringParameters9ParameterEERKS3_(
    QOpcUaNodePrivate *self,
    QOpcUa::NodeAttribute attr,
    int items,
    const QOpcUaMonitoringParameters *param) {
  self->handleMonitoringStatusChange(
      attr,
      QFlags<QOpcUaMonitoringParameters::Parameter>::fromInt(items),
      *param);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtOpcUa/qopcuaclient.h>

//  reads the data member QPointer<QOpcUaClient> QOpcUaNodePrivate::m_client
extern "C" Q_DECL_EXPORT
QOpcUaClient *ritual_get_17QOpcUaNodePrivate8m_client(
    QOpcUaNodePrivate *self) {
  return (self->m_client).data();
}

//  writes the data member QPointer<QOpcUaClient> QOpcUaNodePrivate::m_client
extern "C" Q_DECL_EXPORT
void ritual_set_17QOpcUaNodePrivate8m_client(
    QOpcUaNodePrivate *self,
    QOpcUaClient *value) {
  self->m_client = QPointer<QOpcUaClient>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQOpcUaNodePrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QOpcUaNodePrivate(
    QOpcUaNodePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQOpcUaNodePrivate *>(self)->take(key, call);
}

//  the QMetaType of QOpcUaNodePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpcUaNodePrivate() {
  return new QMetaType(QMetaType::fromType<QOpcUaNodePrivate>());
}
