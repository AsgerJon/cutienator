//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/qaxissetting_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/qaxissetting_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DInput::QAxisSettingData::~QAxisSettingData()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput16QAxisSettingDataD1Ev(
    Qt3DInput::QAxisSettingData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  Qt3DInput::QAxisSettingData::QAxisSettingData()
extern "C" Q_DECL_EXPORT
Qt3DInput::QAxisSettingData *ritual_ZN9Qt3DInput16QAxisSettingDataC1Ev() {
  return new Qt3DInput::QAxisSettingData();
}

//  Qt3DInput::QAxisSettingData::QAxisSettingData(const
//      Qt3DInput::QAxisSettingData &other)
extern "C" Q_DECL_EXPORT
Qt3DInput::QAxisSettingData *ritual_ZN9Qt3DInput16QAxisSettingDataC1ERKS0_(
    const Qt3DInput::QAxisSettingData *other) {
  return new Qt3DInput::QAxisSettingData(*other);
}

//  reads the data member float Qt3DInput::QAxisSettingData::deadZoneRadius
extern "C" Q_DECL_EXPORT
float ritual_get_9Qt3DInput16QAxisSettingData14deadZoneRadius(
    Qt3DInput::QAxisSettingData *self) {
  return self->deadZoneRadius;
}

//  writes the data member float Qt3DInput::QAxisSettingData::deadZoneRadius
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput16QAxisSettingData14deadZoneRadius(
    Qt3DInput::QAxisSettingData *self,
    float value) {
  self->deadZoneRadius = value;
}

//  reads the data member QList<int> Qt3DInput::QAxisSettingData::axes
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_9Qt3DInput16QAxisSettingData4axes(
    Qt3DInput::QAxisSettingData *self) {
  return &self->axes;
}

//  writes the data member QList<int> Qt3DInput::QAxisSettingData::axes
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput16QAxisSettingData4axes(
    Qt3DInput::QAxisSettingData *self,
    const QList<int> *value) {
  self->axes = *value;
}

//  reads the data member bool Qt3DInput::QAxisSettingData::smooth
extern "C" Q_DECL_EXPORT
bool ritual_get_9Qt3DInput16QAxisSettingData6smooth(
    Qt3DInput::QAxisSettingData *self) {
  return self->smooth;
}

//  writes the data member bool Qt3DInput::QAxisSettingData::smooth
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput16QAxisSettingData6smooth(
    Qt3DInput::QAxisSettingData *self,
    bool value) {
  self->smooth = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::QAxisSettingData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_QAxisSettingData() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::QAxisSettingData>());
}
