//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qstenciloperationarguments_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qstenciloperationarguments_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::QStencilOperationArgumentsData::~QStencilOperationArgumentsDa
//      ta()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender30QStencilOperationArgumentsDataD1Ev(
    Qt3DRender::QStencilOperationArgumentsData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::QStencilOperationArgumentsData::QStencilOperationArgumentsDat
//      a()
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilOperationArgumentsData *ritual_ZN10Qt3DRender30QStencilOperationArgumentsDataC1Ev() {
  return new Qt3DRender::QStencilOperationArgumentsData();
}

//  Qt3DRender::QStencilOperationArgumentsData::QStencilOperationArgumentsDat
//      a(const Qt3DRender::QStencilOperationArgumentsData &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilOperationArgumentsData *ritual_ZN10Qt3DRender30QStencilOperationArgumentsDataC1ERKS0_(
    const Qt3DRender::QStencilOperationArgumentsData *other) {
  return new Qt3DRender::QStencilOperationArgumentsData(*other);
}

//  reads the data member QStencilOperationArguments::FaceMode
//      Qt3DRender::QStencilOperationArgumentsData::face
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilOperationArguments::FaceMode ritual_get_10Qt3DRender30QStencilOperationArgumentsData4face(
    Qt3DRender::QStencilOperationArgumentsData *self) {
  return self->face;
}

//  writes the data member QStencilOperationArguments::FaceMode
//      Qt3DRender::QStencilOperationArgumentsData::face
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender30QStencilOperationArgumentsData4face(
    Qt3DRender::QStencilOperationArgumentsData *self,
    Qt3DRender::QStencilOperationArguments::FaceMode value) {
  self->face = value;
}

//  reads the data member QStencilOperationArguments::Operation
//      Qt3DRender::QStencilOperationArgumentsData::stencilTestFailureOperati
//      on
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilOperationArguments::Operation ritual_get_10Qt3DRender30QStencilOperationArgumentsData27stencilTestFailureOperation(
    Qt3DRender::QStencilOperationArgumentsData *self) {
  return self->stencilTestFailureOperation;
}

//  writes the data member QStencilOperationArguments::Operation
//      Qt3DRender::QStencilOperationArgumentsData::stencilTestFailureOperati
//      on
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender30QStencilOperationArgumentsData27stencilTestFailureOperation(
    Qt3DRender::QStencilOperationArgumentsData *self,
    Qt3DRender::QStencilOperationArguments::Operation value) {
  self->stencilTestFailureOperation = value;
}

//  reads the data member QStencilOperationArguments::Operation
//      Qt3DRender::QStencilOperationArgumentsData::depthTestFailureOperation
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilOperationArguments::Operation ritual_get_10Qt3DRender30QStencilOperationArgumentsData25depthTestFailureOperation(
    Qt3DRender::QStencilOperationArgumentsData *self) {
  return self->depthTestFailureOperation;
}

//  writes the data member QStencilOperationArguments::Operation
//      Qt3DRender::QStencilOperationArgumentsData::depthTestFailureOperation
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender30QStencilOperationArgumentsData25depthTestFailureOperation(
    Qt3DRender::QStencilOperationArgumentsData *self,
    Qt3DRender::QStencilOperationArguments::Operation value) {
  self->depthTestFailureOperation = value;
}

//  reads the data member QStencilOperationArguments::Operation
//      Qt3DRender::QStencilOperationArgumentsData::allTestsPassOperation
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilOperationArguments::Operation ritual_get_10Qt3DRender30QStencilOperationArgumentsData21allTestsPassOperation(
    Qt3DRender::QStencilOperationArgumentsData *self) {
  return self->allTestsPassOperation;
}

//  writes the data member QStencilOperationArguments::Operation
//      Qt3DRender::QStencilOperationArgumentsData::allTestsPassOperation
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender30QStencilOperationArgumentsData21allTestsPassOperation(
    Qt3DRender::QStencilOperationArgumentsData *self,
    Qt3DRender::QStencilOperationArguments::Operation value) {
  self->allTestsPassOperation = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QStencilOperationArgumentsData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QStencilOperationArgumentsData() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QStencilOperationArgumentsData>());
}
