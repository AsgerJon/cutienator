//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/qbuttonaxisinput_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/qbuttonaxisinput_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DInput::QButtonAxisInputData::~QButtonAxisInputData()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput20QButtonAxisInputDataD1Ev(
    Qt3DInput::QButtonAxisInputData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  Qt3DInput::QButtonAxisInputData::QButtonAxisInputData()
extern "C" Q_DECL_EXPORT
Qt3DInput::QButtonAxisInputData *ritual_ZN9Qt3DInput20QButtonAxisInputDataC1Ev() {
  return new Qt3DInput::QButtonAxisInputData();
}

//  Qt3DInput::QButtonAxisInputData::QButtonAxisInputData(const
//      Qt3DInput::QButtonAxisInputData &other)
extern "C" Q_DECL_EXPORT
Qt3DInput::QButtonAxisInputData *ritual_ZN9Qt3DInput20QButtonAxisInputDataC1ERKS0_(
    const Qt3DInput::QButtonAxisInputData *other) {
  return new Qt3DInput::QButtonAxisInputData(*other);
}

//  reads the data member QList<int> Qt3DInput::QButtonAxisInputData::buttons
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_9Qt3DInput20QButtonAxisInputData7buttons(
    Qt3DInput::QButtonAxisInputData *self) {
  return &self->buttons;
}

//  writes the data member QList<int>
//      Qt3DInput::QButtonAxisInputData::buttons
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput20QButtonAxisInputData7buttons(
    Qt3DInput::QButtonAxisInputData *self,
    const QList<int> *value) {
  self->buttons = *value;
}

//  reads the data member float Qt3DInput::QButtonAxisInputData::scale
extern "C" Q_DECL_EXPORT
float ritual_get_9Qt3DInput20QButtonAxisInputData5scale(
    Qt3DInput::QButtonAxisInputData *self) {
  return self->scale;
}

//  writes the data member float Qt3DInput::QButtonAxisInputData::scale
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput20QButtonAxisInputData5scale(
    Qt3DInput::QButtonAxisInputData *self,
    float value) {
  self->scale = value;
}

//  reads the data member float Qt3DInput::QButtonAxisInputData::acceleration
extern "C" Q_DECL_EXPORT
float ritual_get_9Qt3DInput20QButtonAxisInputData12acceleration(
    Qt3DInput::QButtonAxisInputData *self) {
  return self->acceleration;
}

//  writes the data member float
//      Qt3DInput::QButtonAxisInputData::acceleration
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput20QButtonAxisInputData12acceleration(
    Qt3DInput::QButtonAxisInputData *self,
    float value) {
  self->acceleration = value;
}

//  reads the data member float Qt3DInput::QButtonAxisInputData::deceleration
extern "C" Q_DECL_EXPORT
float ritual_get_9Qt3DInput20QButtonAxisInputData12deceleration(
    Qt3DInput::QButtonAxisInputData *self) {
  return self->deceleration;
}

//  writes the data member float
//      Qt3DInput::QButtonAxisInputData::deceleration
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput20QButtonAxisInputData12deceleration(
    Qt3DInput::QButtonAxisInputData *self,
    float value) {
  self->deceleration = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::QButtonAxisInputData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_QButtonAxisInputData() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::QButtonAxisInputData>());
}
