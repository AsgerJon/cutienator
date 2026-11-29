//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcanvasgradient_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcanvasgradient_p.h>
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
