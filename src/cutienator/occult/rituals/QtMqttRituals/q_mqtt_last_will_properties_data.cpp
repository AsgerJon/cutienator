//  Written by dev_tooling.RitualGenerator from the records of
//  QtMqtt/6.12.0/QtMqtt/private/qmqttconnectionproperties_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMqtt/private/qmqttglobal_p.h>
#include <QtMqtt/QtMqtt>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMqtt/private/qmqttconnectionproperties_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QMqttLastWillPropertiesData::~QMqttLastWillPropertiesData()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QMqttLastWillPropertiesDataD1Ev(
    QMqttLastWillPropertiesData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtMqtt/qmqtttype.h>

//  QMqttLastWillPropertiesData::QMqttLastWillPropertiesData()
extern "C" Q_DECL_EXPORT
QMqttLastWillPropertiesData *ritual_ZN27QMqttLastWillPropertiesDataC1Ev() {
  return new QMqttLastWillPropertiesData();
}

//  QMqttLastWillPropertiesData::QMqttLastWillPropertiesData(const
//      QMqttLastWillPropertiesData &other)
extern "C" Q_DECL_EXPORT
QMqttLastWillPropertiesData *ritual_ZN27QMqttLastWillPropertiesDataC1ERKS_(
    const QMqttLastWillPropertiesData *other) {
  return new QMqttLastWillPropertiesData(*other);
}

//  reads the data member QString QMqttLastWillPropertiesData::contentType
extern "C" Q_DECL_EXPORT
QString *ritual_get_27QMqttLastWillPropertiesData11contentType(
    QMqttLastWillPropertiesData *self) {
  return new QString(self->contentType);
}

//  writes the data member QString QMqttLastWillPropertiesData::contentType
extern "C" Q_DECL_EXPORT
void ritual_set_27QMqttLastWillPropertiesData11contentType(
    QMqttLastWillPropertiesData *self,
    const QString *value) {
  self->contentType = *value;
}

//  reads the data member QString QMqttLastWillPropertiesData::responseTopic
extern "C" Q_DECL_EXPORT
QString *ritual_get_27QMqttLastWillPropertiesData13responseTopic(
    QMqttLastWillPropertiesData *self) {
  return new QString(self->responseTopic);
}

//  writes the data member QString QMqttLastWillPropertiesData::responseTopic
extern "C" Q_DECL_EXPORT
void ritual_set_27QMqttLastWillPropertiesData13responseTopic(
    QMqttLastWillPropertiesData *self,
    const QString *value) {
  self->responseTopic = *value;
}

//  reads the data member QByteArray
//      QMqttLastWillPropertiesData::correlationData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_27QMqttLastWillPropertiesData15correlationData(
    QMqttLastWillPropertiesData *self) {
  return &self->correlationData;
}

//  writes the data member QByteArray
//      QMqttLastWillPropertiesData::correlationData
extern "C" Q_DECL_EXPORT
void ritual_set_27QMqttLastWillPropertiesData15correlationData(
    QMqttLastWillPropertiesData *self,
    const QByteArray *value) {
  self->correlationData = *value;
}

//  reads the data member QMqttUserProperties
//      QMqttLastWillPropertiesData::userProperties
extern "C" Q_DECL_EXPORT
QMqttUserProperties *ritual_get_27QMqttLastWillPropertiesData14userProperties(
    QMqttLastWillPropertiesData *self) {
  return &self->userProperties;
}

//  writes the data member QMqttUserProperties
//      QMqttLastWillPropertiesData::userProperties
extern "C" Q_DECL_EXPORT
void ritual_set_27QMqttLastWillPropertiesData14userProperties(
    QMqttLastWillPropertiesData *self,
    const QMqttUserProperties *value) {
  self->userProperties = *value;
}

//  reads the data member quint32
//      QMqttLastWillPropertiesData::willDelayInterval
extern "C" Q_DECL_EXPORT
quint32 ritual_get_27QMqttLastWillPropertiesData17willDelayInterval(
    QMqttLastWillPropertiesData *self) {
  return self->willDelayInterval;
}

//  writes the data member quint32
//      QMqttLastWillPropertiesData::willDelayInterval
extern "C" Q_DECL_EXPORT
void ritual_set_27QMqttLastWillPropertiesData17willDelayInterval(
    QMqttLastWillPropertiesData *self,
    quint32 value) {
  self->willDelayInterval = value;
}

//  reads the data member quint32
//      QMqttLastWillPropertiesData::messageExpiryInterval
extern "C" Q_DECL_EXPORT
quint32 ritual_get_27QMqttLastWillPropertiesData21messageExpiryInterval(
    QMqttLastWillPropertiesData *self) {
  return self->messageExpiryInterval;
}

//  writes the data member quint32
//      QMqttLastWillPropertiesData::messageExpiryInterval
extern "C" Q_DECL_EXPORT
void ritual_set_27QMqttLastWillPropertiesData21messageExpiryInterval(
    QMqttLastWillPropertiesData *self,
    quint32 value) {
  self->messageExpiryInterval = value;
}

//  reads the data member QMqtt::PayloadFormatIndicator
//      QMqttLastWillPropertiesData::formatIndicator
extern "C" Q_DECL_EXPORT
QMqtt::PayloadFormatIndicator ritual_get_27QMqttLastWillPropertiesData15formatIndicator(
    QMqttLastWillPropertiesData *self) {
  return self->formatIndicator;
}

//  writes the data member QMqtt::PayloadFormatIndicator
//      QMqttLastWillPropertiesData::formatIndicator
extern "C" Q_DECL_EXPORT
void ritual_set_27QMqttLastWillPropertiesData15formatIndicator(
    QMqttLastWillPropertiesData *self,
    QMqtt::PayloadFormatIndicator value) {
  self->formatIndicator = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMqttLastWillPropertiesData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMqttLastWillPropertiesData() {
  return new QMetaType(QMetaType::fromType<QMqttLastWillPropertiesData>());
}
