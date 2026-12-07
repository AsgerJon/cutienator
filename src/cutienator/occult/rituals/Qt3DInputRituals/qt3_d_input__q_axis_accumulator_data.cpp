//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/qaxisaccumulator_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/qaxisaccumulator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DInput::QAxisAccumulatorData::~QAxisAccumulatorData()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput20QAxisAccumulatorDataD1Ev(
    Qt3DInput::QAxisAccumulatorData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>

//  Qt3DInput::QAxisAccumulatorData::QAxisAccumulatorData()
extern "C" Q_DECL_EXPORT
Qt3DInput::QAxisAccumulatorData *ritual_ZN9Qt3DInput20QAxisAccumulatorDataC1Ev() {
  return new Qt3DInput::QAxisAccumulatorData();
}

//  Qt3DInput::QAxisAccumulatorData::QAxisAccumulatorData(const
//      Qt3DInput::QAxisAccumulatorData &other)
extern "C" Q_DECL_EXPORT
Qt3DInput::QAxisAccumulatorData *ritual_ZN9Qt3DInput20QAxisAccumulatorDataC1ERKS0_(
    const Qt3DInput::QAxisAccumulatorData *other) {
  return new Qt3DInput::QAxisAccumulatorData(*other);
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DInput::QAxisAccumulatorData::sourceAxisId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_9Qt3DInput20QAxisAccumulatorData12sourceAxisId(
    Qt3DInput::QAxisAccumulatorData *self) {
  return &self->sourceAxisId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DInput::QAxisAccumulatorData::sourceAxisId
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput20QAxisAccumulatorData12sourceAxisId(
    Qt3DInput::QAxisAccumulatorData *self,
    const Qt3DCore::QNodeId *value) {
  self->sourceAxisId = *value;
}

//  reads the data member QAxisAccumulator::SourceAxisType
//      Qt3DInput::QAxisAccumulatorData::sourceAxisType
extern "C" Q_DECL_EXPORT
Qt3DInput::QAxisAccumulator::SourceAxisType ritual_get_9Qt3DInput20QAxisAccumulatorData14sourceAxisType(
    Qt3DInput::QAxisAccumulatorData *self) {
  return self->sourceAxisType;
}

//  writes the data member QAxisAccumulator::SourceAxisType
//      Qt3DInput::QAxisAccumulatorData::sourceAxisType
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput20QAxisAccumulatorData14sourceAxisType(
    Qt3DInput::QAxisAccumulatorData *self,
    Qt3DInput::QAxisAccumulator::SourceAxisType value) {
  self->sourceAxisType = value;
}

//  reads the data member float Qt3DInput::QAxisAccumulatorData::scale
extern "C" Q_DECL_EXPORT
float ritual_get_9Qt3DInput20QAxisAccumulatorData5scale(
    Qt3DInput::QAxisAccumulatorData *self) {
  return self->scale;
}

//  writes the data member float Qt3DInput::QAxisAccumulatorData::scale
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput20QAxisAccumulatorData5scale(
    Qt3DInput::QAxisAccumulatorData *self,
    float value) {
  self->scale = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::QAxisAccumulatorData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_QAxisAccumulatorData() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::QAxisAccumulatorData>());
}
