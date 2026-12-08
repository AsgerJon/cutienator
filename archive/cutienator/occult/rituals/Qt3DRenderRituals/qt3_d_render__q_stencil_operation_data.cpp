//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qstenciloperation_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qstenciloperation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::QStencilOperationData::~QStencilOperationData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender21QStencilOperationDataD1Ev(
    Qt3DRender::QStencilOperationData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DRender/private/qstenciloperationarguments_p.h>

//  Qt3DRender::QStencilOperationData::QStencilOperationData()
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilOperationData *ritual_ZN10Qt3DRender21QStencilOperationDataC1Ev() {
  return new Qt3DRender::QStencilOperationData();
}

//  Qt3DRender::QStencilOperationData::QStencilOperationData(const
//      Qt3DRender::QStencilOperationData &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilOperationData *ritual_ZN10Qt3DRender21QStencilOperationDataC1ERKS0_(
    const Qt3DRender::QStencilOperationData *other) {
  return new Qt3DRender::QStencilOperationData(*other);
}

//  reads the data member QStencilOperationArgumentsData
//      Qt3DRender::QStencilOperationData::front
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilOperationArgumentsData *ritual_get_10Qt3DRender21QStencilOperationData5front(
    Qt3DRender::QStencilOperationData *self) {
  return &self->front;
}

//  writes the data member QStencilOperationArgumentsData
//      Qt3DRender::QStencilOperationData::front
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender21QStencilOperationData5front(
    Qt3DRender::QStencilOperationData *self,
    const Qt3DRender::QStencilOperationArgumentsData *value) {
  self->front = *value;
}

//  reads the data member QStencilOperationArgumentsData
//      Qt3DRender::QStencilOperationData::back
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilOperationArgumentsData *ritual_get_10Qt3DRender21QStencilOperationData4back(
    Qt3DRender::QStencilOperationData *self) {
  return &self->back;
}

//  writes the data member QStencilOperationArgumentsData
//      Qt3DRender::QStencilOperationData::back
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender21QStencilOperationData4back(
    Qt3DRender::QStencilOperationData *self,
    const Qt3DRender::QStencilOperationArgumentsData *value) {
  self->back = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QStencilOperationData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QStencilOperationData() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QStencilOperationData>());
}
