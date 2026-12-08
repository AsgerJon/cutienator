//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcanvasgradient_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcanvasgradient_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCanvasGradientBrushPrivate::QCanvasGradientData::QCanvasGradientData()
extern "C" Q_DECL_EXPORT
QCanvasGradientBrushPrivate::QCanvasGradientData *ritual_ZN27QCanvasGradientBrushPrivate19QCanvasGradientDataC1Ev() {
  return new QCanvasGradientBrushPrivate::QCanvasGradientData();
}

//  QCanvasGradientBrushPrivate::QCanvasGradientData::~QCanvasGradientData()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QCanvasGradientBrushPrivate19QCanvasGradientDataD1Ev(
    QCanvasGradientBrushPrivate::QCanvasGradientData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCanvasGradientBrushPrivate::QCanvasGradientData::QCanvasGradientData(con
//      st QCanvasGradientBrushPrivate::QCanvasGradientData &other)
extern "C" Q_DECL_EXPORT
QCanvasGradientBrushPrivate::QCanvasGradientData *ritual_ZN27QCanvasGradientBrushPrivate19QCanvasGradientDataC1ERKS0_(
    const QCanvasGradientBrushPrivate::QCanvasGradientData *other) {
  return new QCanvasGradientBrushPrivate::QCanvasGradientData(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCanvasGradientBrushPrivate::QCanvasGradientData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanvasGradientBrushPrivate_QCanvasGradientData() {
  return new QMetaType(QMetaType::fromType<QCanvasGradientBrushPrivate::QCanvasGradientData>());
}
