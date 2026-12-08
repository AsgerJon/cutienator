//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/qactioninput_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/qactioninput_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DInput::QActionInputData::~QActionInputData()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput16QActionInputDataD1Ev(
    Qt3DInput::QActionInputData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>
#include <QtCore/qlist.h>

//  Qt3DInput::QActionInputData::QActionInputData()
extern "C" Q_DECL_EXPORT
Qt3DInput::QActionInputData *ritual_ZN9Qt3DInput16QActionInputDataC1Ev() {
  return new Qt3DInput::QActionInputData();
}

//  Qt3DInput::QActionInputData::QActionInputData(const
//      Qt3DInput::QActionInputData &other)
extern "C" Q_DECL_EXPORT
Qt3DInput::QActionInputData *ritual_ZN9Qt3DInput16QActionInputDataC1ERKS0_(
    const Qt3DInput::QActionInputData *other) {
  return new Qt3DInput::QActionInputData(*other);
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DInput::QActionInputData::sourceDeviceId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_9Qt3DInput16QActionInputData14sourceDeviceId(
    Qt3DInput::QActionInputData *self) {
  return &self->sourceDeviceId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DInput::QActionInputData::sourceDeviceId
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput16QActionInputData14sourceDeviceId(
    Qt3DInput::QActionInputData *self,
    const Qt3DCore::QNodeId *value) {
  self->sourceDeviceId = *value;
}

//  reads the data member QList<int> Qt3DInput::QActionInputData::buttons
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_9Qt3DInput16QActionInputData7buttons(
    Qt3DInput::QActionInputData *self) {
  return &self->buttons;
}

//  writes the data member QList<int> Qt3DInput::QActionInputData::buttons
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput16QActionInputData7buttons(
    Qt3DInput::QActionInputData *self,
    const QList<int> *value) {
  self->buttons = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::QActionInputData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_QActionInputData() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::QActionInputData>());
}
