//  Written by dev_tooling.RitualGenerator from the records of
//  QtMqtt/qmqttpublishproperties.h, Qt 6.12.0. Changes made here are lost.
#include <QtMqtt/qmqttpublishproperties.h>
#include <QtCore/qstring.h>
#include <QtMqtt/qmqtttype.h>

//  QMqttMessageStatusProperties::QMqttMessageStatusProperties()
extern "C" Q_DECL_EXPORT
QMqttMessageStatusProperties *ritual_ZN28QMqttMessageStatusPropertiesC1Ev() {
  return new QMqttMessageStatusProperties();
}

//  QMqttMessageStatusProperties::QMqttMessageStatusProperties(const
//      QMqttMessageStatusProperties &a0)
extern "C" Q_DECL_EXPORT
QMqttMessageStatusProperties *ritual_ZN28QMqttMessageStatusPropertiesC1ERKS_(
    const QMqttMessageStatusProperties *a0) {
  return new QMqttMessageStatusProperties(*a0);
}

//  QMqttMessageStatusProperties
//      &QMqttMessageStatusProperties::operator=(const
//      QMqttMessageStatusProperties &a0)
extern "C" Q_DECL_EXPORT
QMqttMessageStatusProperties *ritual_ZN28QMqttMessageStatusPropertiesaSERKS_(
    QMqttMessageStatusProperties *self,
    const QMqttMessageStatusProperties *a0) {
  return &(self->operator=(*a0));
}

//  QMqttMessageStatusProperties::~QMqttMessageStatusProperties()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QMqttMessageStatusPropertiesD1Ev(
    QMqttMessageStatusProperties *self) {
  delete self;
}

//  QMqtt::ReasonCode QMqttMessageStatusProperties::reasonCode() const
extern "C" Q_DECL_EXPORT
QMqtt::ReasonCode ritual_ZNK28QMqttMessageStatusProperties10reasonCodeEv(
    const QMqttMessageStatusProperties *self) {
  return self->reasonCode();
}

//  QString QMqttMessageStatusProperties::reason() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK28QMqttMessageStatusProperties6reasonEv(
    const QMqttMessageStatusProperties *self) {
  return new QString(self->reason());
}

//  QMqttUserProperties QMqttMessageStatusProperties::userProperties() const
extern "C" Q_DECL_EXPORT
QMqttUserProperties *ritual_ZNK28QMqttMessageStatusProperties14userPropertiesEv(
    const QMqttMessageStatusProperties *self) {
  return new QMqttUserProperties(self->userProperties());
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMqttMessageStatusProperties, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMqttMessageStatusProperties() {
  return new QMetaType(QMetaType::fromType<QMqttMessageStatusProperties>());
}
