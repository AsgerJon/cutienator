//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qblendequation_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qblendequation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::QBlendEquationData::~QBlendEquationData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender18QBlendEquationDataD1Ev(
    Qt3DRender::QBlendEquationData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::QBlendEquationData::QBlendEquationData()
extern "C" Q_DECL_EXPORT
Qt3DRender::QBlendEquationData *ritual_ZN10Qt3DRender18QBlendEquationDataC1Ev() {
  return new Qt3DRender::QBlendEquationData();
}

//  Qt3DRender::QBlendEquationData::QBlendEquationData(const
//      Qt3DRender::QBlendEquationData &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QBlendEquationData *ritual_ZN10Qt3DRender18QBlendEquationDataC1ERKS0_(
    const Qt3DRender::QBlendEquationData *other) {
  return new Qt3DRender::QBlendEquationData(*other);
}

//  reads the data member QBlendEquation::BlendFunction
//      Qt3DRender::QBlendEquationData::blendFunction
extern "C" Q_DECL_EXPORT
Qt3DRender::QBlendEquation::BlendFunction ritual_get_10Qt3DRender18QBlendEquationData13blendFunction(
    Qt3DRender::QBlendEquationData *self) {
  return self->blendFunction;
}

//  writes the data member QBlendEquation::BlendFunction
//      Qt3DRender::QBlendEquationData::blendFunction
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender18QBlendEquationData13blendFunction(
    Qt3DRender::QBlendEquationData *self,
    Qt3DRender::QBlendEquation::BlendFunction value) {
  self->blendFunction = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QBlendEquationData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QBlendEquationData() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QBlendEquationData>());
}
