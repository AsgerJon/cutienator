//  Written by dev_tooling.RitualGenerator from the records of
//  QtMqtt/6.12.0/QtMqtt/private/qmqttconnectionproperties_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMqtt/private/qmqttglobal_p.h>
#include <QtMqtt/QtMqtt>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMqtt/private/qmqttconnectionproperties_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QMqttServerConnectionPropertiesData::~QMqttServerConnectionPropertiesData
//      ()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QMqttServerConnectionPropertiesDataD1Ev(
    QMqttServerConnectionPropertiesData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QMqttServerConnectionPropertiesData::QMqttServerConnectionPropertiesData(
//      )
extern "C" Q_DECL_EXPORT
QMqttServerConnectionPropertiesData *ritual_ZN35QMqttServerConnectionPropertiesDataC1Ev() {
  return new QMqttServerConnectionPropertiesData();
}

//  QMqttServerConnectionPropertiesData::QMqttServerConnectionPropertiesData(
//      const QMqttServerConnectionPropertiesData &other)
extern "C" Q_DECL_EXPORT
QMqttServerConnectionPropertiesData *ritual_ZN35QMqttServerConnectionPropertiesDataC1ERKS_(
    const QMqttServerConnectionPropertiesData *other) {
  return new QMqttServerConnectionPropertiesData(*other);
}

//  reads the data member
//      QMqttServerConnectionProperties::ServerPropertyDetails
//      QMqttServerConnectionPropertiesData::details
extern "C" Q_DECL_EXPORT
int ritual_get_35QMqttServerConnectionPropertiesData7details(
    QMqttServerConnectionPropertiesData *self) {
  return static_cast<int>(self->details.toInt());
}

//  writes the data member
//      QMqttServerConnectionProperties::ServerPropertyDetails
//      QMqttServerConnectionPropertiesData::details
extern "C" Q_DECL_EXPORT
void ritual_set_35QMqttServerConnectionPropertiesData7details(
    QMqttServerConnectionPropertiesData *self,
    int value) {
  self->details = QFlags<QMqttServerConnectionProperties::ServerPropertyDetail>::fromInt(value);
}

//  reads the data member QString
//      QMqttServerConnectionPropertiesData::reasonString
extern "C" Q_DECL_EXPORT
QString *ritual_get_35QMqttServerConnectionPropertiesData12reasonString(
    QMqttServerConnectionPropertiesData *self) {
  return new QString(self->reasonString);
}

//  writes the data member QString
//      QMqttServerConnectionPropertiesData::reasonString
extern "C" Q_DECL_EXPORT
void ritual_set_35QMqttServerConnectionPropertiesData12reasonString(
    QMqttServerConnectionPropertiesData *self,
    const QString *value) {
  self->reasonString = *value;
}

//  reads the data member QString
//      QMqttServerConnectionPropertiesData::responseInformation
extern "C" Q_DECL_EXPORT
QString *ritual_get_35QMqttServerConnectionPropertiesData19responseInformation(
    QMqttServerConnectionPropertiesData *self) {
  return new QString(self->responseInformation);
}

//  writes the data member QString
//      QMqttServerConnectionPropertiesData::responseInformation
extern "C" Q_DECL_EXPORT
void ritual_set_35QMqttServerConnectionPropertiesData19responseInformation(
    QMqttServerConnectionPropertiesData *self,
    const QString *value) {
  self->responseInformation = *value;
}

//  reads the data member QString
//      QMqttServerConnectionPropertiesData::serverReference
extern "C" Q_DECL_EXPORT
QString *ritual_get_35QMqttServerConnectionPropertiesData15serverReference(
    QMqttServerConnectionPropertiesData *self) {
  return new QString(self->serverReference);
}

//  writes the data member QString
//      QMqttServerConnectionPropertiesData::serverReference
extern "C" Q_DECL_EXPORT
void ritual_set_35QMqttServerConnectionPropertiesData15serverReference(
    QMqttServerConnectionPropertiesData *self,
    const QString *value) {
  self->serverReference = *value;
}

//  reads the data member quint16
//      QMqttServerConnectionPropertiesData::serverKeepAlive
extern "C" Q_DECL_EXPORT
quint16 ritual_get_35QMqttServerConnectionPropertiesData15serverKeepAlive(
    QMqttServerConnectionPropertiesData *self) {
  return self->serverKeepAlive;
}

//  writes the data member quint16
//      QMqttServerConnectionPropertiesData::serverKeepAlive
extern "C" Q_DECL_EXPORT
void ritual_set_35QMqttServerConnectionPropertiesData15serverKeepAlive(
    QMqttServerConnectionPropertiesData *self,
    quint16 value) {
  self->serverKeepAlive = value;
}

//  reads the data member quint8
//      QMqttServerConnectionPropertiesData::maximumQoS
extern "C" Q_DECL_EXPORT
quint8 ritual_get_35QMqttServerConnectionPropertiesData10maximumQoS(
    QMqttServerConnectionPropertiesData *self) {
  return self->maximumQoS;
}

//  writes the data member quint8
//      QMqttServerConnectionPropertiesData::maximumQoS
extern "C" Q_DECL_EXPORT
void ritual_set_35QMqttServerConnectionPropertiesData10maximumQoS(
    QMqttServerConnectionPropertiesData *self,
    quint8 value) {
  self->maximumQoS = value;
}

//  reads the data member QMqtt::ReasonCode
//      QMqttServerConnectionPropertiesData::reasonCode
extern "C" Q_DECL_EXPORT
QMqtt::ReasonCode ritual_get_35QMqttServerConnectionPropertiesData10reasonCode(
    QMqttServerConnectionPropertiesData *self) {
  return self->reasonCode;
}

//  writes the data member QMqtt::ReasonCode
//      QMqttServerConnectionPropertiesData::reasonCode
extern "C" Q_DECL_EXPORT
void ritual_set_35QMqttServerConnectionPropertiesData10reasonCode(
    QMqttServerConnectionPropertiesData *self,
    QMqtt::ReasonCode value) {
  self->reasonCode = value;
}

//  reads the data member bool QMqttServerConnectionPropertiesData::valid
extern "C" Q_DECL_EXPORT
bool ritual_get_35QMqttServerConnectionPropertiesData5valid(
    QMqttServerConnectionPropertiesData *self) {
  return self->valid;
}

//  writes the data member bool QMqttServerConnectionPropertiesData::valid
extern "C" Q_DECL_EXPORT
void ritual_set_35QMqttServerConnectionPropertiesData5valid(
    QMqttServerConnectionPropertiesData *self,
    bool value) {
  self->valid = value;
}

//  reads the data member bool
//      QMqttServerConnectionPropertiesData::retainAvailable
extern "C" Q_DECL_EXPORT
bool ritual_get_35QMqttServerConnectionPropertiesData15retainAvailable(
    QMqttServerConnectionPropertiesData *self) {
  return self->retainAvailable;
}

//  writes the data member bool
//      QMqttServerConnectionPropertiesData::retainAvailable
extern "C" Q_DECL_EXPORT
void ritual_set_35QMqttServerConnectionPropertiesData15retainAvailable(
    QMqttServerConnectionPropertiesData *self,
    bool value) {
  self->retainAvailable = value;
}

//  reads the data member bool
//      QMqttServerConnectionPropertiesData::wildcardSupported
extern "C" Q_DECL_EXPORT
bool ritual_get_35QMqttServerConnectionPropertiesData17wildcardSupported(
    QMqttServerConnectionPropertiesData *self) {
  return self->wildcardSupported;
}

//  writes the data member bool
//      QMqttServerConnectionPropertiesData::wildcardSupported
extern "C" Q_DECL_EXPORT
void ritual_set_35QMqttServerConnectionPropertiesData17wildcardSupported(
    QMqttServerConnectionPropertiesData *self,
    bool value) {
  self->wildcardSupported = value;
}

//  reads the data member bool
//      QMqttServerConnectionPropertiesData::subscriptionIdentifierSupported
extern "C" Q_DECL_EXPORT
bool ritual_get_35QMqttServerConnectionPropertiesData31subscriptionIdentifierSupported(
    QMqttServerConnectionPropertiesData *self) {
  return self->subscriptionIdentifierSupported;
}

//  writes the data member bool
//      QMqttServerConnectionPropertiesData::subscriptionIdentifierSupported
extern "C" Q_DECL_EXPORT
void ritual_set_35QMqttServerConnectionPropertiesData31subscriptionIdentifierSupported(
    QMqttServerConnectionPropertiesData *self,
    bool value) {
  self->subscriptionIdentifierSupported = value;
}

//  reads the data member bool
//      QMqttServerConnectionPropertiesData::sharedSubscriptionSupported
extern "C" Q_DECL_EXPORT
bool ritual_get_35QMqttServerConnectionPropertiesData27sharedSubscriptionSupported(
    QMqttServerConnectionPropertiesData *self) {
  return self->sharedSubscriptionSupported;
}

//  writes the data member bool
//      QMqttServerConnectionPropertiesData::sharedSubscriptionSupported
extern "C" Q_DECL_EXPORT
void ritual_set_35QMqttServerConnectionPropertiesData27sharedSubscriptionSupported(
    QMqttServerConnectionPropertiesData *self,
    bool value) {
  self->sharedSubscriptionSupported = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMqttServerConnectionPropertiesData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMqttServerConnectionPropertiesData() {
  return new QMetaType(QMetaType::fromType<QMqttServerConnectionPropertiesData>());
}
