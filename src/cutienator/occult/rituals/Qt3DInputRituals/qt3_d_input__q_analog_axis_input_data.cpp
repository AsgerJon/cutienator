//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/qanalogaxisinput_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/qanalogaxisinput_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DInput::QAnalogAxisInputData::~QAnalogAxisInputData()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput20QAnalogAxisInputDataD1Ev(
    Qt3DInput::QAnalogAxisInputData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DInput::QAnalogAxisInputData::QAnalogAxisInputData()
extern "C" Q_DECL_EXPORT
Qt3DInput::QAnalogAxisInputData *ritual_ZN9Qt3DInput20QAnalogAxisInputDataC1Ev() {
  return new Qt3DInput::QAnalogAxisInputData();
}

//  Qt3DInput::QAnalogAxisInputData::QAnalogAxisInputData(const
//      Qt3DInput::QAnalogAxisInputData &other)
extern "C" Q_DECL_EXPORT
Qt3DInput::QAnalogAxisInputData *ritual_ZN9Qt3DInput20QAnalogAxisInputDataC1ERKS0_(
    const Qt3DInput::QAnalogAxisInputData *other) {
  return new Qt3DInput::QAnalogAxisInputData(*other);
}

//  reads the data member int Qt3DInput::QAnalogAxisInputData::axis
extern "C" Q_DECL_EXPORT
int ritual_get_9Qt3DInput20QAnalogAxisInputData4axis(
    Qt3DInput::QAnalogAxisInputData *self) {
  return self->axis;
}

//  writes the data member int Qt3DInput::QAnalogAxisInputData::axis
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput20QAnalogAxisInputData4axis(
    Qt3DInput::QAnalogAxisInputData *self,
    int value) {
  self->axis = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::QAnalogAxisInputData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_QAnalogAxisInputData() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::QAnalogAxisInputData>());
}
