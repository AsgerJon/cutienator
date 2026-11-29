//  Written by dev_tooling.RitualGenerator from the records of
//  QtMqtt/qmqtttype.h, Qt 6.12.0. Changes made here are lost.
#include <QtMqtt/qmqtttype.h>

//  QMqttUserProperties::~QMqttUserProperties()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QMqttUserPropertiesD1Ev(QMqttUserProperties *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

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
