//  Written by dev_tooling.RitualGenerator from the records of
//  QtMqtt/6.12.0/QtMqtt/private/qmqttpublishproperties_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMqtt/private/qmqttglobal_p.h>
#include <QtMqtt/QtMqtt>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMqtt/private/qmqttpublishproperties_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QMqttPublishPropertiesData::~QMqttPublishPropertiesData()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QMqttPublishPropertiesDataD1Ev(
    QMqttPublishPropertiesData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtMqtt/qmqtttype.h>
#include <QtCore/qlist.h>

//  QMqttPublishPropertiesData::QMqttPublishPropertiesData()
extern "C" Q_DECL_EXPORT
QMqttPublishPropertiesData *ritual_ZN26QMqttPublishPropertiesDataC1Ev() {
  return new QMqttPublishPropertiesData();
}

//  QMqttPublishPropertiesData::QMqttPublishPropertiesData(const
//      QMqttPublishPropertiesData &other)
extern "C" Q_DECL_EXPORT
QMqttPublishPropertiesData *ritual_ZN26QMqttPublishPropertiesDataC1ERKS_(
    const QMqttPublishPropertiesData *other) {
  return new QMqttPublishPropertiesData(*other);
}

//  reads the data member QString QMqttPublishPropertiesData::responseTopic
extern "C" Q_DECL_EXPORT
QString *ritual_get_26QMqttPublishPropertiesData13responseTopic(
    QMqttPublishPropertiesData *self) {
  return new QString(self->responseTopic);
}

//  writes the data member QString QMqttPublishPropertiesData::responseTopic
extern "C" Q_DECL_EXPORT
void ritual_set_26QMqttPublishPropertiesData13responseTopic(
    QMqttPublishPropertiesData *self,
    const QString *value) {
  self->responseTopic = *value;
}

//  reads the data member QString QMqttPublishPropertiesData::contentType
extern "C" Q_DECL_EXPORT
QString *ritual_get_26QMqttPublishPropertiesData11contentType(
    QMqttPublishPropertiesData *self) {
  return new QString(self->contentType);
}

//  writes the data member QString QMqttPublishPropertiesData::contentType
extern "C" Q_DECL_EXPORT
void ritual_set_26QMqttPublishPropertiesData11contentType(
    QMqttPublishPropertiesData *self,
    const QString *value) {
  self->contentType = *value;
}

//  reads the data member QByteArray
//      QMqttPublishPropertiesData::correlationData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_26QMqttPublishPropertiesData15correlationData(
    QMqttPublishPropertiesData *self) {
  return &self->correlationData;
}

//  writes the data member QByteArray
//      QMqttPublishPropertiesData::correlationData
extern "C" Q_DECL_EXPORT
void ritual_set_26QMqttPublishPropertiesData15correlationData(
    QMqttPublishPropertiesData *self,
    const QByteArray *value) {
  self->correlationData = *value;
}

//  reads the data member quint32 QMqttPublishPropertiesData::messageExpiry
extern "C" Q_DECL_EXPORT
quint32 ritual_get_26QMqttPublishPropertiesData13messageExpiry(
    QMqttPublishPropertiesData *self) {
  return self->messageExpiry;
}

//  writes the data member quint32 QMqttPublishPropertiesData::messageExpiry
extern "C" Q_DECL_EXPORT
void ritual_set_26QMqttPublishPropertiesData13messageExpiry(
    QMqttPublishPropertiesData *self,
    quint32 value) {
  self->messageExpiry = value;
}

//  reads the data member QList<quint32>
//      QMqttPublishPropertiesData::subscriptionIdentifier
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_26QMqttPublishPropertiesData22subscriptionIdentifier(
    QMqttPublishPropertiesData *self) {
  return &self->subscriptionIdentifier;
}

//  writes the data member QList<quint32>
//      QMqttPublishPropertiesData::subscriptionIdentifier
extern "C" Q_DECL_EXPORT
void ritual_set_26QMqttPublishPropertiesData22subscriptionIdentifier(
    QMqttPublishPropertiesData *self,
    const QList<unsigned int> *value) {
  self->subscriptionIdentifier = *value;
}

//  reads the data member QMqttPublishProperties::PublishPropertyDetails
//      QMqttPublishPropertiesData::details
extern "C" Q_DECL_EXPORT
int ritual_get_26QMqttPublishPropertiesData7details(
    QMqttPublishPropertiesData *self) {
  return static_cast<int>(self->details.toInt());
}

//  writes the data member QMqttPublishProperties::PublishPropertyDetails
//      QMqttPublishPropertiesData::details
extern "C" Q_DECL_EXPORT
void ritual_set_26QMqttPublishPropertiesData7details(
    QMqttPublishPropertiesData *self,
    int value) {
  self->details = QFlags<QMqttPublishProperties::PublishPropertyDetail>::fromInt(value);
}

//  reads the data member quint16 QMqttPublishPropertiesData::topicAlias
extern "C" Q_DECL_EXPORT
quint16 ritual_get_26QMqttPublishPropertiesData10topicAlias(
    QMqttPublishPropertiesData *self) {
  return self->topicAlias;
}

//  writes the data member quint16 QMqttPublishPropertiesData::topicAlias
extern "C" Q_DECL_EXPORT
void ritual_set_26QMqttPublishPropertiesData10topicAlias(
    QMqttPublishPropertiesData *self,
    quint16 value) {
  self->topicAlias = value;
}

//  reads the data member QMqtt::PayloadFormatIndicator
//      QMqttPublishPropertiesData::payloadIndicator
extern "C" Q_DECL_EXPORT
QMqtt::PayloadFormatIndicator ritual_get_26QMqttPublishPropertiesData16payloadIndicator(
    QMqttPublishPropertiesData *self) {
  return self->payloadIndicator;
}

//  writes the data member QMqtt::PayloadFormatIndicator
//      QMqttPublishPropertiesData::payloadIndicator
extern "C" Q_DECL_EXPORT
void ritual_set_26QMqttPublishPropertiesData16payloadIndicator(
    QMqttPublishPropertiesData *self,
    QMqtt::PayloadFormatIndicator value) {
  self->payloadIndicator = value;
}

//  reads the data member QMqttUserProperties
//      QMqttPublishPropertiesData::userProperties
extern "C" Q_DECL_EXPORT
QMqttUserProperties *ritual_get_26QMqttPublishPropertiesData14userProperties(
    QMqttPublishPropertiesData *self) {
  return &self->userProperties;
}

//  writes the data member QMqttUserProperties
//      QMqttPublishPropertiesData::userProperties
extern "C" Q_DECL_EXPORT
void ritual_set_26QMqttPublishPropertiesData14userProperties(
    QMqttPublishPropertiesData *self,
    const QMqttUserProperties *value) {
  self->userProperties = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMqttPublishPropertiesData, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMqttPublishPropertiesData() {
  return new QMetaType(QMetaType::fromType<QMqttPublishPropertiesData>());
}
