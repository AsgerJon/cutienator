//  Written by dev_tooling.RitualGenerator from the records of
//  QtMqtt/6.12.0/QtMqtt/private/qmqttconnectionproperties_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMqtt/private/qmqttglobal_p.h>
#include <QtMqtt/QtMqtt>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMqtt/private/qmqttconnectionproperties_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QMqttConnectionPropertiesData::~QMqttConnectionPropertiesData()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QMqttConnectionPropertiesDataD1Ev(
    QMqttConnectionPropertiesData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtMqtt/qmqtttype.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>

//  QMqttConnectionPropertiesData::QMqttConnectionPropertiesData()
extern "C" Q_DECL_EXPORT
QMqttConnectionPropertiesData *ritual_ZN29QMqttConnectionPropertiesDataC1Ev() {
  return new QMqttConnectionPropertiesData();
}

//  QMqttConnectionPropertiesData::QMqttConnectionPropertiesData(const
//      QMqttConnectionPropertiesData &other)
extern "C" Q_DECL_EXPORT
QMqttConnectionPropertiesData *ritual_ZN29QMqttConnectionPropertiesDataC1ERKS_(
    const QMqttConnectionPropertiesData *other) {
  return new QMqttConnectionPropertiesData(*other);
}

//  reads the data member QMqttUserProperties
//      QMqttConnectionPropertiesData::userProperties
extern "C" Q_DECL_EXPORT
QMqttUserProperties *ritual_get_29QMqttConnectionPropertiesData14userProperties(
    QMqttConnectionPropertiesData *self) {
  return &self->userProperties;
}

//  writes the data member QMqttUserProperties
//      QMqttConnectionPropertiesData::userProperties
extern "C" Q_DECL_EXPORT
void ritual_set_29QMqttConnectionPropertiesData14userProperties(
    QMqttConnectionPropertiesData *self,
    const QMqttUserProperties *value) {
  self->userProperties = *value;
}

//  reads the data member QString
//      QMqttConnectionPropertiesData::authenticationMethod
extern "C" Q_DECL_EXPORT
QString *ritual_get_29QMqttConnectionPropertiesData20authenticationMethod(
    QMqttConnectionPropertiesData *self) {
  return new QString(self->authenticationMethod);
}

//  writes the data member QString
//      QMqttConnectionPropertiesData::authenticationMethod
extern "C" Q_DECL_EXPORT
void ritual_set_29QMqttConnectionPropertiesData20authenticationMethod(
    QMqttConnectionPropertiesData *self,
    const QString *value) {
  self->authenticationMethod = *value;
}

//  reads the data member QByteArray
//      QMqttConnectionPropertiesData::authenticationData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_29QMqttConnectionPropertiesData18authenticationData(
    QMqttConnectionPropertiesData *self) {
  return &self->authenticationData;
}

//  writes the data member QByteArray
//      QMqttConnectionPropertiesData::authenticationData
extern "C" Q_DECL_EXPORT
void ritual_set_29QMqttConnectionPropertiesData18authenticationData(
    QMqttConnectionPropertiesData *self,
    const QByteArray *value) {
  self->authenticationData = *value;
}

//  reads the data member quint32
//      QMqttConnectionPropertiesData::sessionExpiryInterval
extern "C" Q_DECL_EXPORT
quint32 ritual_get_29QMqttConnectionPropertiesData21sessionExpiryInterval(
    QMqttConnectionPropertiesData *self) {
  return self->sessionExpiryInterval;
}

//  writes the data member quint32
//      QMqttConnectionPropertiesData::sessionExpiryInterval
extern "C" Q_DECL_EXPORT
void ritual_set_29QMqttConnectionPropertiesData21sessionExpiryInterval(
    QMqttConnectionPropertiesData *self,
    quint32 value) {
  self->sessionExpiryInterval = value;
}

//  reads the data member quint32
//      QMqttConnectionPropertiesData::maximumPacketSize
extern "C" Q_DECL_EXPORT
quint32 ritual_get_29QMqttConnectionPropertiesData17maximumPacketSize(
    QMqttConnectionPropertiesData *self) {
  return self->maximumPacketSize;
}

//  writes the data member quint32
//      QMqttConnectionPropertiesData::maximumPacketSize
extern "C" Q_DECL_EXPORT
void ritual_set_29QMqttConnectionPropertiesData17maximumPacketSize(
    QMqttConnectionPropertiesData *self,
    quint32 value) {
  self->maximumPacketSize = value;
}

//  reads the data member quint16
//      QMqttConnectionPropertiesData::maximumReceive
extern "C" Q_DECL_EXPORT
quint16 ritual_get_29QMqttConnectionPropertiesData14maximumReceive(
    QMqttConnectionPropertiesData *self) {
  return self->maximumReceive;
}

//  writes the data member quint16
//      QMqttConnectionPropertiesData::maximumReceive
extern "C" Q_DECL_EXPORT
void ritual_set_29QMqttConnectionPropertiesData14maximumReceive(
    QMqttConnectionPropertiesData *self,
    quint16 value) {
  self->maximumReceive = value;
}

//  reads the data member quint16
//      QMqttConnectionPropertiesData::maximumTopicAlias
extern "C" Q_DECL_EXPORT
quint16 ritual_get_29QMqttConnectionPropertiesData17maximumTopicAlias(
    QMqttConnectionPropertiesData *self) {
  return self->maximumTopicAlias;
}

//  writes the data member quint16
//      QMqttConnectionPropertiesData::maximumTopicAlias
extern "C" Q_DECL_EXPORT
void ritual_set_29QMqttConnectionPropertiesData17maximumTopicAlias(
    QMqttConnectionPropertiesData *self,
    quint16 value) {
  self->maximumTopicAlias = value;
}

//  reads the data member bool
//      QMqttConnectionPropertiesData::requestResponseInformation
extern "C" Q_DECL_EXPORT
bool ritual_get_29QMqttConnectionPropertiesData26requestResponseInformation(
    QMqttConnectionPropertiesData *self) {
  return self->requestResponseInformation;
}

//  writes the data member bool
//      QMqttConnectionPropertiesData::requestResponseInformation
extern "C" Q_DECL_EXPORT
void ritual_set_29QMqttConnectionPropertiesData26requestResponseInformation(
    QMqttConnectionPropertiesData *self,
    bool value) {
  self->requestResponseInformation = value;
}

//  reads the data member bool
//      QMqttConnectionPropertiesData::requestProblemInformation
extern "C" Q_DECL_EXPORT
bool ritual_get_29QMqttConnectionPropertiesData25requestProblemInformation(
    QMqttConnectionPropertiesData *self) {
  return self->requestProblemInformation;
}

//  writes the data member bool
//      QMqttConnectionPropertiesData::requestProblemInformation
extern "C" Q_DECL_EXPORT
void ritual_set_29QMqttConnectionPropertiesData25requestProblemInformation(
    QMqttConnectionPropertiesData *self,
    bool value) {
  self->requestProblemInformation = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMqttConnectionPropertiesData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMqttConnectionPropertiesData() {
  return new QMetaType(QMetaType::fromType<QMqttConnectionPropertiesData>());
}
