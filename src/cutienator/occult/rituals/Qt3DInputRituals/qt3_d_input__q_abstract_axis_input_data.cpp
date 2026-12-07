//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/qabstractaxisinput_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/qabstractaxisinput_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DInput::QAbstractAxisInputData::~QAbstractAxisInputData()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput22QAbstractAxisInputDataD1Ev(
    Qt3DInput::QAbstractAxisInputData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>

//  Qt3DInput::QAbstractAxisInputData::QAbstractAxisInputData()
extern "C" Q_DECL_EXPORT
Qt3DInput::QAbstractAxisInputData *ritual_ZN9Qt3DInput22QAbstractAxisInputDataC1Ev() {
  return new Qt3DInput::QAbstractAxisInputData();
}

//  Qt3DInput::QAbstractAxisInputData::QAbstractAxisInputData(const
//      Qt3DInput::QAbstractAxisInputData &other)
extern "C" Q_DECL_EXPORT
Qt3DInput::QAbstractAxisInputData *ritual_ZN9Qt3DInput22QAbstractAxisInputDataC1ERKS0_(
    const Qt3DInput::QAbstractAxisInputData *other) {
  return new Qt3DInput::QAbstractAxisInputData(*other);
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DInput::QAbstractAxisInputData::sourceDeviceId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_9Qt3DInput22QAbstractAxisInputData14sourceDeviceId(
    Qt3DInput::QAbstractAxisInputData *self) {
  return &self->sourceDeviceId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DInput::QAbstractAxisInputData::sourceDeviceId
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput22QAbstractAxisInputData14sourceDeviceId(
    Qt3DInput::QAbstractAxisInputData *self,
    const Qt3DCore::QNodeId *value) {
  self->sourceDeviceId = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::QAbstractAxisInputData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_QAbstractAxisInputData() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::QAbstractAxisInputData>());
}
