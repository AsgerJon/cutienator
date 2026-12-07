//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpcUa/6.12.0/QtOpcUa/private/qopcuamonitoringparameters_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtOpcUa/QtOpcUa>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpcUa/private/qopcuamonitoringparameters_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QOpcUaMonitoringParametersPrivate::QOpcUaMonitoringParametersPrivate()
extern "C" Q_DECL_EXPORT
QOpcUaMonitoringParametersPrivate *ritual_ZN33QOpcUaMonitoringParametersPrivateC1Ev() {
  return new QOpcUaMonitoringParametersPrivate();
}

//  QOpcUaMonitoringParametersPrivate::~QOpcUaMonitoringParametersPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QOpcUaMonitoringParametersPrivateD1Ev(
    QOpcUaMonitoringParametersPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qvariant.h>
#include <QtCore/qstring.h>

//  QOpcUaMonitoringParametersPrivate::QOpcUaMonitoringParametersPrivate(cons
//      t QOpcUaMonitoringParametersPrivate &other)
extern "C" Q_DECL_EXPORT
QOpcUaMonitoringParametersPrivate *ritual_ZN33QOpcUaMonitoringParametersPrivateC1ERKS_(
    const QOpcUaMonitoringParametersPrivate *other) {
  return new QOpcUaMonitoringParametersPrivate(*other);
}

//  reads the data member double
//      QOpcUaMonitoringParametersPrivate::samplingInterval
extern "C" Q_DECL_EXPORT
double ritual_get_33QOpcUaMonitoringParametersPrivate16samplingInterval(
    QOpcUaMonitoringParametersPrivate *self) {
  return self->samplingInterval;
}

//  writes the data member double
//      QOpcUaMonitoringParametersPrivate::samplingInterval
extern "C" Q_DECL_EXPORT
void ritual_set_33QOpcUaMonitoringParametersPrivate16samplingInterval(
    QOpcUaMonitoringParametersPrivate *self,
    double value) {
  self->samplingInterval = value;
}

//  reads the data member QVariant QOpcUaMonitoringParametersPrivate::filter
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_33QOpcUaMonitoringParametersPrivate6filter(
    QOpcUaMonitoringParametersPrivate *self) {
  return &self->filter;
}

//  writes the data member QVariant QOpcUaMonitoringParametersPrivate::filter
extern "C" Q_DECL_EXPORT
void ritual_set_33QOpcUaMonitoringParametersPrivate6filter(
    QOpcUaMonitoringParametersPrivate *self,
    const QVariant *value) {
  self->filter = *value;
}

//  reads the data member QVariant
//      QOpcUaMonitoringParametersPrivate::filterResult
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_33QOpcUaMonitoringParametersPrivate12filterResult(
    QOpcUaMonitoringParametersPrivate *self) {
  return &self->filterResult;
}

//  writes the data member QVariant
//      QOpcUaMonitoringParametersPrivate::filterResult
extern "C" Q_DECL_EXPORT
void ritual_set_33QOpcUaMonitoringParametersPrivate12filterResult(
    QOpcUaMonitoringParametersPrivate *self,
    const QVariant *value) {
  self->filterResult = *value;
}

//  reads the data member quint32
//      QOpcUaMonitoringParametersPrivate::queueSize
extern "C" Q_DECL_EXPORT
quint32 ritual_get_33QOpcUaMonitoringParametersPrivate9queueSize(
    QOpcUaMonitoringParametersPrivate *self) {
  return self->queueSize;
}

//  writes the data member quint32
//      QOpcUaMonitoringParametersPrivate::queueSize
extern "C" Q_DECL_EXPORT
void ritual_set_33QOpcUaMonitoringParametersPrivate9queueSize(
    QOpcUaMonitoringParametersPrivate *self,
    quint32 value) {
  self->queueSize = value;
}

//  reads the data member bool
//      QOpcUaMonitoringParametersPrivate::discardOldest
extern "C" Q_DECL_EXPORT
bool ritual_get_33QOpcUaMonitoringParametersPrivate13discardOldest(
    QOpcUaMonitoringParametersPrivate *self) {
  return self->discardOldest;
}

//  writes the data member bool
//      QOpcUaMonitoringParametersPrivate::discardOldest
extern "C" Q_DECL_EXPORT
void ritual_set_33QOpcUaMonitoringParametersPrivate13discardOldest(
    QOpcUaMonitoringParametersPrivate *self,
    bool value) {
  self->discardOldest = value;
}

//  reads the data member QOpcUaMonitoringParameters::MonitoringMode
//      QOpcUaMonitoringParametersPrivate::monitoringMode
extern "C" Q_DECL_EXPORT
QOpcUaMonitoringParameters::MonitoringMode ritual_get_33QOpcUaMonitoringParametersPrivate14monitoringMode(
    QOpcUaMonitoringParametersPrivate *self) {
  return self->monitoringMode;
}

//  writes the data member QOpcUaMonitoringParameters::MonitoringMode
//      QOpcUaMonitoringParametersPrivate::monitoringMode
extern "C" Q_DECL_EXPORT
void ritual_set_33QOpcUaMonitoringParametersPrivate14monitoringMode(
    QOpcUaMonitoringParametersPrivate *self,
    QOpcUaMonitoringParameters::MonitoringMode value) {
  self->monitoringMode = value;
}

//  reads the data member QString
//      QOpcUaMonitoringParametersPrivate::indexRange
extern "C" Q_DECL_EXPORT
QString *ritual_get_33QOpcUaMonitoringParametersPrivate10indexRange(
    QOpcUaMonitoringParametersPrivate *self) {
  return new QString(self->indexRange);
}

//  writes the data member QString
//      QOpcUaMonitoringParametersPrivate::indexRange
extern "C" Q_DECL_EXPORT
void ritual_set_33QOpcUaMonitoringParametersPrivate10indexRange(
    QOpcUaMonitoringParametersPrivate *self,
    const QString *value) {
  self->indexRange = *value;
}

//  reads the data member quint32
//      QOpcUaMonitoringParametersPrivate::subscriptionId
extern "C" Q_DECL_EXPORT
quint32 ritual_get_33QOpcUaMonitoringParametersPrivate14subscriptionId(
    QOpcUaMonitoringParametersPrivate *self) {
  return self->subscriptionId;
}

//  writes the data member quint32
//      QOpcUaMonitoringParametersPrivate::subscriptionId
extern "C" Q_DECL_EXPORT
void ritual_set_33QOpcUaMonitoringParametersPrivate14subscriptionId(
    QOpcUaMonitoringParametersPrivate *self,
    quint32 value) {
  self->subscriptionId = value;
}

//  reads the data member quint32
//      QOpcUaMonitoringParametersPrivate::monitoredItemId
extern "C" Q_DECL_EXPORT
quint32 ritual_get_33QOpcUaMonitoringParametersPrivate15monitoredItemId(
    QOpcUaMonitoringParametersPrivate *self) {
  return self->monitoredItemId;
}

//  writes the data member quint32
//      QOpcUaMonitoringParametersPrivate::monitoredItemId
extern "C" Q_DECL_EXPORT
void ritual_set_33QOpcUaMonitoringParametersPrivate15monitoredItemId(
    QOpcUaMonitoringParametersPrivate *self,
    quint32 value) {
  self->monitoredItemId = value;
}

//  reads the data member double
//      QOpcUaMonitoringParametersPrivate::publishingInterval
extern "C" Q_DECL_EXPORT
double ritual_get_33QOpcUaMonitoringParametersPrivate18publishingInterval(
    QOpcUaMonitoringParametersPrivate *self) {
  return self->publishingInterval;
}

//  writes the data member double
//      QOpcUaMonitoringParametersPrivate::publishingInterval
extern "C" Q_DECL_EXPORT
void ritual_set_33QOpcUaMonitoringParametersPrivate18publishingInterval(
    QOpcUaMonitoringParametersPrivate *self,
    double value) {
  self->publishingInterval = value;
}

//  reads the data member quint32
//      QOpcUaMonitoringParametersPrivate::lifetimeCount
extern "C" Q_DECL_EXPORT
quint32 ritual_get_33QOpcUaMonitoringParametersPrivate13lifetimeCount(
    QOpcUaMonitoringParametersPrivate *self) {
  return self->lifetimeCount;
}

//  writes the data member quint32
//      QOpcUaMonitoringParametersPrivate::lifetimeCount
extern "C" Q_DECL_EXPORT
void ritual_set_33QOpcUaMonitoringParametersPrivate13lifetimeCount(
    QOpcUaMonitoringParametersPrivate *self,
    quint32 value) {
  self->lifetimeCount = value;
}

//  reads the data member quint32
//      QOpcUaMonitoringParametersPrivate::maxKeepAliveCount
extern "C" Q_DECL_EXPORT
quint32 ritual_get_33QOpcUaMonitoringParametersPrivate17maxKeepAliveCount(
    QOpcUaMonitoringParametersPrivate *self) {
  return self->maxKeepAliveCount;
}

//  writes the data member quint32
//      QOpcUaMonitoringParametersPrivate::maxKeepAliveCount
extern "C" Q_DECL_EXPORT
void ritual_set_33QOpcUaMonitoringParametersPrivate17maxKeepAliveCount(
    QOpcUaMonitoringParametersPrivate *self,
    quint32 value) {
  self->maxKeepAliveCount = value;
}

//  reads the data member quint32
//      QOpcUaMonitoringParametersPrivate::maxNotificationsPerPublish
extern "C" Q_DECL_EXPORT
quint32 ritual_get_33QOpcUaMonitoringParametersPrivate26maxNotificationsPerPublish(
    QOpcUaMonitoringParametersPrivate *self) {
  return self->maxNotificationsPerPublish;
}

//  writes the data member quint32
//      QOpcUaMonitoringParametersPrivate::maxNotificationsPerPublish
extern "C" Q_DECL_EXPORT
void ritual_set_33QOpcUaMonitoringParametersPrivate26maxNotificationsPerPublish(
    QOpcUaMonitoringParametersPrivate *self,
    quint32 value) {
  self->maxNotificationsPerPublish = value;
}

//  reads the data member quint8 QOpcUaMonitoringParametersPrivate::priority
extern "C" Q_DECL_EXPORT
quint8 ritual_get_33QOpcUaMonitoringParametersPrivate8priority(
    QOpcUaMonitoringParametersPrivate *self) {
  return self->priority;
}

//  writes the data member quint8 QOpcUaMonitoringParametersPrivate::priority
extern "C" Q_DECL_EXPORT
void ritual_set_33QOpcUaMonitoringParametersPrivate8priority(
    QOpcUaMonitoringParametersPrivate *self,
    quint8 value) {
  self->priority = value;
}

//  reads the data member bool
//      QOpcUaMonitoringParametersPrivate::publishingEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_33QOpcUaMonitoringParametersPrivate17publishingEnabled(
    QOpcUaMonitoringParametersPrivate *self) {
  return self->publishingEnabled;
}

//  writes the data member bool
//      QOpcUaMonitoringParametersPrivate::publishingEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_33QOpcUaMonitoringParametersPrivate17publishingEnabled(
    QOpcUaMonitoringParametersPrivate *self,
    bool value) {
  self->publishingEnabled = value;
}

//  reads the data member QOpcUa::UaStatusCode
//      QOpcUaMonitoringParametersPrivate::statusCode
extern "C" Q_DECL_EXPORT
QOpcUa::UaStatusCode ritual_get_33QOpcUaMonitoringParametersPrivate10statusCode(
    QOpcUaMonitoringParametersPrivate *self) {
  return self->statusCode;
}

//  writes the data member QOpcUa::UaStatusCode
//      QOpcUaMonitoringParametersPrivate::statusCode
extern "C" Q_DECL_EXPORT
void ritual_set_33QOpcUaMonitoringParametersPrivate10statusCode(
    QOpcUaMonitoringParametersPrivate *self,
    QOpcUa::UaStatusCode value) {
  self->statusCode = value;
}

//  reads the data member QOpcUaMonitoringParameters::SubscriptionType
//      QOpcUaMonitoringParametersPrivate::shared
extern "C" Q_DECL_EXPORT
QOpcUaMonitoringParameters::SubscriptionType ritual_get_33QOpcUaMonitoringParametersPrivate6shared(
    QOpcUaMonitoringParametersPrivate *self) {
  return self->shared;
}

//  writes the data member QOpcUaMonitoringParameters::SubscriptionType
//      QOpcUaMonitoringParametersPrivate::shared
extern "C" Q_DECL_EXPORT
void ritual_set_33QOpcUaMonitoringParametersPrivate6shared(
    QOpcUaMonitoringParametersPrivate *self,
    QOpcUaMonitoringParameters::SubscriptionType value) {
  self->shared = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  reads the data member QSet<quint32>
//      QOpcUaMonitoringParametersPrivate::triggeredItemIds
extern "C" Q_DECL_EXPORT
QSet<unsigned int> *ritual_get_33QOpcUaMonitoringParametersPrivate16triggeredItemIds(
    QOpcUaMonitoringParametersPrivate *self) {
  return &self->triggeredItemIds;
}

//  writes the data member QSet<quint32>
//      QOpcUaMonitoringParametersPrivate::triggeredItemIds
extern "C" Q_DECL_EXPORT
void ritual_set_33QOpcUaMonitoringParametersPrivate16triggeredItemIds(
    QOpcUaMonitoringParametersPrivate *self,
    const QSet<unsigned int> *value) {
  self->triggeredItemIds = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOpcUaMonitoringParametersPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpcUaMonitoringParametersPrivate() {
  return new QMetaType(QMetaType::fromType<QOpcUaMonitoringParametersPrivate>());
}
