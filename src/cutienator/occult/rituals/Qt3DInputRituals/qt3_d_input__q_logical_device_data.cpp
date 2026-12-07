//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/qlogicaldevice_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/qlogicaldevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DInput::QLogicalDeviceData::~QLogicalDeviceData()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput18QLogicalDeviceDataD1Ev(
    Qt3DInput::QLogicalDeviceData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>
#include <QtCore/qlist.h>

//  Qt3DInput::QLogicalDeviceData::QLogicalDeviceData()
extern "C" Q_DECL_EXPORT
Qt3DInput::QLogicalDeviceData *ritual_ZN9Qt3DInput18QLogicalDeviceDataC1Ev() {
  return new Qt3DInput::QLogicalDeviceData();
}

//  Qt3DInput::QLogicalDeviceData::QLogicalDeviceData(const
//      Qt3DInput::QLogicalDeviceData &other)
extern "C" Q_DECL_EXPORT
Qt3DInput::QLogicalDeviceData *ritual_ZN9Qt3DInput18QLogicalDeviceDataC1ERKS0_(
    const Qt3DInput::QLogicalDeviceData *other) {
  return new Qt3DInput::QLogicalDeviceData(*other);
}

//  reads the data member QList<Qt3DCore::QNodeId>
//      Qt3DInput::QLogicalDeviceData::actionIds
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_get_9Qt3DInput18QLogicalDeviceData9actionIds(
    Qt3DInput::QLogicalDeviceData *self) {
  return &self->actionIds;
}

//  writes the data member QList<Qt3DCore::QNodeId>
//      Qt3DInput::QLogicalDeviceData::actionIds
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput18QLogicalDeviceData9actionIds(
    Qt3DInput::QLogicalDeviceData *self,
    const QList<Qt3DCore::QNodeId> *value) {
  self->actionIds = *value;
}

//  reads the data member QList<Qt3DCore::QNodeId>
//      Qt3DInput::QLogicalDeviceData::axisIds
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_get_9Qt3DInput18QLogicalDeviceData7axisIds(
    Qt3DInput::QLogicalDeviceData *self) {
  return &self->axisIds;
}

//  writes the data member QList<Qt3DCore::QNodeId>
//      Qt3DInput::QLogicalDeviceData::axisIds
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput18QLogicalDeviceData7axisIds(
    Qt3DInput::QLogicalDeviceData *self,
    const QList<Qt3DCore::QNodeId> *value) {
  self->axisIds = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::QLogicalDeviceData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_QLogicalDeviceData() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::QLogicalDeviceData>());
}
