//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpdf_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_PDF)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpdf_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPdfEnginePrivate::ShadingFunctionResult::ShadingFunctionResult()
extern "C" Q_DECL_EXPORT
QPdfEnginePrivate::ShadingFunctionResult *ritual_ZN17QPdfEnginePrivate21ShadingFunctionResultC1Ev() {
  return new QPdfEnginePrivate::ShadingFunctionResult();
}

//  reads the data member int
//      QPdfEnginePrivate::ShadingFunctionResult::function
extern "C" Q_DECL_EXPORT
int ritual_get_17QPdfEnginePrivate21ShadingFunctionResult8function(
    QPdfEnginePrivate::ShadingFunctionResult *self) {
  return self->function;
}

//  writes the data member int
//      QPdfEnginePrivate::ShadingFunctionResult::function
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate21ShadingFunctionResult8function(
    QPdfEnginePrivate::ShadingFunctionResult *self,
    int value) {
  self->function = value;
}

//  reads the data member QPdfEngine::ColorModel
//      QPdfEnginePrivate::ShadingFunctionResult::colorModel
extern "C" Q_DECL_EXPORT
QPdfEngine::ColorModel ritual_get_17QPdfEnginePrivate21ShadingFunctionResult10colorModel(
    QPdfEnginePrivate::ShadingFunctionResult *self) {
  return self->colorModel;
}

//  writes the data member QPdfEngine::ColorModel
//      QPdfEnginePrivate::ShadingFunctionResult::colorModel
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate21ShadingFunctionResult10colorModel(
    QPdfEnginePrivate::ShadingFunctionResult *self,
    QPdfEngine::ColorModel value) {
  self->colorModel = value;
}

#endif  // !defined(QT_NO_PDF)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_PDF)

//  QPdfEnginePrivate::ShadingFunctionResult::~ShadingFunctionResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QPdfEnginePrivate21ShadingFunctionResultD1Ev(
    QPdfEnginePrivate::ShadingFunctionResult *self) {
  delete self;
}

#endif  // !defined(QT_NO_PDF)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_PDF)

//  the QMetaType of QPdfEnginePrivate::ShadingFunctionResult, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPdfEnginePrivate_ShadingFunctionResult() {
  return new QMetaType(QMetaType::fromType<QPdfEnginePrivate::ShadingFunctionResult>());
}

#endif  // !defined(QT_NO_PDF)
