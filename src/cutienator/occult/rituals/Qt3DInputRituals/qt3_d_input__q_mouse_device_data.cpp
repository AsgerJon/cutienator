//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/qmousedevice_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/qmousedevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DInput::QMouseDeviceData::~QMouseDeviceData()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput16QMouseDeviceDataD1Ev(
    Qt3DInput::QMouseDeviceData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DInput::QMouseDeviceData::QMouseDeviceData()
extern "C" Q_DECL_EXPORT
Qt3DInput::QMouseDeviceData *ritual_ZN9Qt3DInput16QMouseDeviceDataC1Ev() {
  return new Qt3DInput::QMouseDeviceData();
}

//  Qt3DInput::QMouseDeviceData::QMouseDeviceData(const
//      Qt3DInput::QMouseDeviceData &other)
extern "C" Q_DECL_EXPORT
Qt3DInput::QMouseDeviceData *ritual_ZN9Qt3DInput16QMouseDeviceDataC1ERKS0_(
    const Qt3DInput::QMouseDeviceData *other) {
  return new Qt3DInput::QMouseDeviceData(*other);
}

//  reads the data member float Qt3DInput::QMouseDeviceData::sensitivity
extern "C" Q_DECL_EXPORT
float ritual_get_9Qt3DInput16QMouseDeviceData11sensitivity(
    Qt3DInput::QMouseDeviceData *self) {
  return self->sensitivity;
}

//  writes the data member float Qt3DInput::QMouseDeviceData::sensitivity
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput16QMouseDeviceData11sensitivity(
    Qt3DInput::QMouseDeviceData *self,
    float value) {
  self->sensitivity = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::QMouseDeviceData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_QMouseDeviceData() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::QMouseDeviceData>());
}
