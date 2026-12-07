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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMqttUserProperties, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMqttUserProperties() {
  return new QMetaType(QMetaType::fromType<QMqttUserProperties>());
}
