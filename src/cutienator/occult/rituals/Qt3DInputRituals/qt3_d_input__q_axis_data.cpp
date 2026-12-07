//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/qaxis_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/qaxis_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DInput::QAxisData::~QAxisData()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput9QAxisDataD1Ev(Qt3DInput::QAxisData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>
#include <QtCore/qlist.h>

//  Qt3DInput::QAxisData::QAxisData()
extern "C" Q_DECL_EXPORT
Qt3DInput::QAxisData *ritual_ZN9Qt3DInput9QAxisDataC1Ev() {
  return new Qt3DInput::QAxisData();
}

//  Qt3DInput::QAxisData::QAxisData(const Qt3DInput::QAxisData &other)
extern "C" Q_DECL_EXPORT
Qt3DInput::QAxisData *ritual_ZN9Qt3DInput9QAxisDataC1ERKS0_(
    const Qt3DInput::QAxisData *other) {
  return new Qt3DInput::QAxisData(*other);
}

//  reads the data member QList<Qt3DCore::QNodeId>
//      Qt3DInput::QAxisData::inputIds
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_get_9Qt3DInput9QAxisData8inputIds(
    Qt3DInput::QAxisData *self) {
  return &self->inputIds;
}

//  writes the data member QList<Qt3DCore::QNodeId>
//      Qt3DInput::QAxisData::inputIds
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput9QAxisData8inputIds(
    Qt3DInput::QAxisData *self,
    const QList<Qt3DCore::QNodeId> *value) {
  self->inputIds = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::QAxisData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_QAxisData() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::QAxisData>());
}
