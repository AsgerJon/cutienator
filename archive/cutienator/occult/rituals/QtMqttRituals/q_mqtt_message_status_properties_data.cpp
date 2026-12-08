//  Written by dev_tooling.RitualGenerator from the records of
//  QtMqtt/6.12.0/QtMqtt/private/qmqttpublishproperties_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMqtt/private/qmqttglobal_p.h>
#include <QtMqtt/QtMqtt>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMqtt/private/qmqttpublishproperties_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QMqttMessageStatusPropertiesData::~QMqttMessageStatusPropertiesData()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QMqttMessageStatusPropertiesDataD1Ev(
    QMqttMessageStatusPropertiesData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtMqtt/qmqtttype.h>
#include <QtCore/qstring.h>

//  QMqttMessageStatusPropertiesData::QMqttMessageStatusPropertiesData()
extern "C" Q_DECL_EXPORT
QMqttMessageStatusPropertiesData *ritual_ZN32QMqttMessageStatusPropertiesDataC1Ev() {
  return new QMqttMessageStatusPropertiesData();
}

//  QMqttMessageStatusPropertiesData::QMqttMessageStatusPropertiesData(const
//      QMqttMessageStatusPropertiesData &other)
extern "C" Q_DECL_EXPORT
QMqttMessageStatusPropertiesData *ritual_ZN32QMqttMessageStatusPropertiesDataC1ERKS_(
    const QMqttMessageStatusPropertiesData *other) {
  return new QMqttMessageStatusPropertiesData(*other);
}

//  reads the data member QMqttUserProperties
//      QMqttMessageStatusPropertiesData::userProperties
extern "C" Q_DECL_EXPORT
QMqttUserProperties *ritual_get_32QMqttMessageStatusPropertiesData14userProperties(
    QMqttMessageStatusPropertiesData *self) {
  return &self->userProperties;
}

//  writes the data member QMqttUserProperties
//      QMqttMessageStatusPropertiesData::userProperties
extern "C" Q_DECL_EXPORT
void ritual_set_32QMqttMessageStatusPropertiesData14userProperties(
    QMqttMessageStatusPropertiesData *self,
    const QMqttUserProperties *value) {
  self->userProperties = *value;
}

//  reads the data member QString
//      QMqttMessageStatusPropertiesData::reasonString
extern "C" Q_DECL_EXPORT
QString *ritual_get_32QMqttMessageStatusPropertiesData12reasonString(
    QMqttMessageStatusPropertiesData *self) {
  return new QString(self->reasonString);
}

//  writes the data member QString
//      QMqttMessageStatusPropertiesData::reasonString
extern "C" Q_DECL_EXPORT
void ritual_set_32QMqttMessageStatusPropertiesData12reasonString(
    QMqttMessageStatusPropertiesData *self,
    const QString *value) {
  self->reasonString = *value;
}

//  reads the data member QMqtt::ReasonCode
//      QMqttMessageStatusPropertiesData::reasonCode
extern "C" Q_DECL_EXPORT
QMqtt::ReasonCode ritual_get_32QMqttMessageStatusPropertiesData10reasonCode(
    QMqttMessageStatusPropertiesData *self) {
  return self->reasonCode;
}

//  writes the data member QMqtt::ReasonCode
//      QMqttMessageStatusPropertiesData::reasonCode
extern "C" Q_DECL_EXPORT
void ritual_set_32QMqttMessageStatusPropertiesData10reasonCode(
    QMqttMessageStatusPropertiesData *self,
    QMqtt::ReasonCode value) {
  self->reasonCode = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMqttMessageStatusPropertiesData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMqttMessageStatusPropertiesData() {
  return new QMetaType(QMetaType::fromType<QMqttMessageStatusPropertiesData>());
}
