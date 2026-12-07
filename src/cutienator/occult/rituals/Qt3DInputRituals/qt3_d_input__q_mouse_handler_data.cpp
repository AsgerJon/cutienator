//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/qmousehandler_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/qmousehandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DInput::QMouseHandlerData::~QMouseHandlerData()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput17QMouseHandlerDataD1Ev(
    Qt3DInput::QMouseHandlerData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>

//  Qt3DInput::QMouseHandlerData::QMouseHandlerData()
extern "C" Q_DECL_EXPORT
Qt3DInput::QMouseHandlerData *ritual_ZN9Qt3DInput17QMouseHandlerDataC1Ev() {
  return new Qt3DInput::QMouseHandlerData();
}

//  Qt3DInput::QMouseHandlerData::QMouseHandlerData(const
//      Qt3DInput::QMouseHandlerData &other)
extern "C" Q_DECL_EXPORT
Qt3DInput::QMouseHandlerData *ritual_ZN9Qt3DInput17QMouseHandlerDataC1ERKS0_(
    const Qt3DInput::QMouseHandlerData *other) {
  return new Qt3DInput::QMouseHandlerData(*other);
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DInput::QMouseHandlerData::mouseDeviceId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_9Qt3DInput17QMouseHandlerData13mouseDeviceId(
    Qt3DInput::QMouseHandlerData *self) {
  return &self->mouseDeviceId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DInput::QMouseHandlerData::mouseDeviceId
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput17QMouseHandlerData13mouseDeviceId(
    Qt3DInput::QMouseHandlerData *self,
    const Qt3DCore::QNodeId *value) {
  self->mouseDeviceId = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::QMouseHandlerData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_QMouseHandlerData() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::QMouseHandlerData>());
}
