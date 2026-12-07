//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qstenciltestarguments_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qstenciltestarguments_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::QStencilTestArgumentsData::~QStencilTestArgumentsData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender25QStencilTestArgumentsDataD1Ev(
    Qt3DRender::QStencilTestArgumentsData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::QStencilTestArgumentsData::QStencilTestArgumentsData()
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilTestArgumentsData *ritual_ZN10Qt3DRender25QStencilTestArgumentsDataC1Ev() {
  return new Qt3DRender::QStencilTestArgumentsData();
}

//  Qt3DRender::QStencilTestArgumentsData::QStencilTestArgumentsData(const
//      Qt3DRender::QStencilTestArgumentsData &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilTestArgumentsData *ritual_ZN10Qt3DRender25QStencilTestArgumentsDataC1ERKS0_(
    const Qt3DRender::QStencilTestArgumentsData *other) {
  return new Qt3DRender::QStencilTestArgumentsData(*other);
}

//  reads the data member QStencilTestArguments::StencilFaceMode
//      Qt3DRender::QStencilTestArgumentsData::face
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilTestArguments::StencilFaceMode ritual_get_10Qt3DRender25QStencilTestArgumentsData4face(
    Qt3DRender::QStencilTestArgumentsData *self) {
  return self->face;
}

//  writes the data member QStencilTestArguments::StencilFaceMode
//      Qt3DRender::QStencilTestArgumentsData::face
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QStencilTestArgumentsData4face(
    Qt3DRender::QStencilTestArgumentsData *self,
    Qt3DRender::QStencilTestArguments::StencilFaceMode value) {
  self->face = value;
}

//  reads the data member uint
//      Qt3DRender::QStencilTestArgumentsData::comparisonMask
extern "C" Q_DECL_EXPORT
uint ritual_get_10Qt3DRender25QStencilTestArgumentsData14comparisonMask(
    Qt3DRender::QStencilTestArgumentsData *self) {
  return self->comparisonMask;
}

//  writes the data member uint
//      Qt3DRender::QStencilTestArgumentsData::comparisonMask
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QStencilTestArgumentsData14comparisonMask(
    Qt3DRender::QStencilTestArgumentsData *self,
    uint value) {
  self->comparisonMask = value;
}

//  reads the data member int
//      Qt3DRender::QStencilTestArgumentsData::referenceValue
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender25QStencilTestArgumentsData14referenceValue(
    Qt3DRender::QStencilTestArgumentsData *self) {
  return self->referenceValue;
}

//  writes the data member int
//      Qt3DRender::QStencilTestArgumentsData::referenceValue
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QStencilTestArgumentsData14referenceValue(
    Qt3DRender::QStencilTestArgumentsData *self,
    int value) {
  self->referenceValue = value;
}

//  reads the data member QStencilTestArguments::StencilFunction
//      Qt3DRender::QStencilTestArgumentsData::stencilFunction
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilTestArguments::StencilFunction ritual_get_10Qt3DRender25QStencilTestArgumentsData15stencilFunction(
    Qt3DRender::QStencilTestArgumentsData *self) {
  return self->stencilFunction;
}

//  writes the data member QStencilTestArguments::StencilFunction
//      Qt3DRender::QStencilTestArgumentsData::stencilFunction
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QStencilTestArgumentsData15stencilFunction(
    Qt3DRender::QStencilTestArgumentsData *self,
    Qt3DRender::QStencilTestArguments::StencilFunction value) {
  self->stencilFunction = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QStencilTestArgumentsData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QStencilTestArgumentsData() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QStencilTestArgumentsData>());
}
