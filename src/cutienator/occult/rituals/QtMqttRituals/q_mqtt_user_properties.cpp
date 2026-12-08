//  Written by dev_tooling.RitualGenerator from the records of
//  QtMqtt/qmqtttype.h, Qt 6.12.0. Changes made here are lost.
#include <QtMqtt/qmqtttype.h>
#include <QtCore/qmetatype.h>

//  QMqttUserProperties::QMqttUserProperties()
extern "C" Q_DECL_EXPORT
QMqttUserProperties *ritual_ZN19QMqttUserPropertiesC1Ev() {
  return new QMqttUserProperties();
}

//  QMqttUserProperties::QMqttUserProperties(const QMqttUserProperties
//      &other)
extern "C" Q_DECL_EXPORT
QMqttUserProperties *ritual_ZN19QMqttUserPropertiesC1ERKS_(
    const QMqttUserProperties *other) {
  return new QMqttUserProperties(*other);
}

//  QMqttUserProperties::~QMqttUserProperties()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QMqttUserPropertiesD1Ev(QMqttUserProperties *self) {
  delete self;
}

//  the QMetaType of QMqttUserProperties, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMqttUserProperties() {
  return new QMetaType(QMetaType::fromType<QMqttUserProperties>());
}
