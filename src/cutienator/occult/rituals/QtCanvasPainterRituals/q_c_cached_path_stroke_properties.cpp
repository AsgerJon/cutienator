//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterengineutils_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcpainterengineutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCCachedPathStrokeProperties::~QCCachedPathStrokeProperties()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QCCachedPathStrokePropertiesD1Ev(
    QCCachedPathStrokeProperties *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCCachedPathStrokeProperties::QCCachedPathStrokeProperties()
extern "C" Q_DECL_EXPORT
QCCachedPathStrokeProperties *ritual_ZN28QCCachedPathStrokePropertiesC1Ev() {
  return new QCCachedPathStrokeProperties();
}

//  QCCachedPathStrokeProperties::QCCachedPathStrokeProperties(const
//      QCCachedPathStrokeProperties &other)
extern "C" Q_DECL_EXPORT
QCCachedPathStrokeProperties *ritual_ZN28QCCachedPathStrokePropertiesC1ERKS_(
    const QCCachedPathStrokeProperties *other) {
  return new QCCachedPathStrokeProperties(*other);
}

//  reads the data member float QCCachedPathStrokeProperties::antialias
extern "C" Q_DECL_EXPORT
float ritual_get_28QCCachedPathStrokeProperties9antialias(
    QCCachedPathStrokeProperties *self) {
  return self->antialias;
}

//  writes the data member float QCCachedPathStrokeProperties::antialias
extern "C" Q_DECL_EXPORT
void ritual_set_28QCCachedPathStrokeProperties9antialias(
    QCCachedPathStrokeProperties *self,
    float value) {
  self->antialias = value;
}

//  reads the data member float QCCachedPathStrokeProperties::strokeWidth
extern "C" Q_DECL_EXPORT
float ritual_get_28QCCachedPathStrokeProperties11strokeWidth(
    QCCachedPathStrokeProperties *self) {
  return self->strokeWidth;
}

//  writes the data member float QCCachedPathStrokeProperties::strokeWidth
extern "C" Q_DECL_EXPORT
void ritual_set_28QCCachedPathStrokeProperties11strokeWidth(
    QCCachedPathStrokeProperties *self,
    float value) {
  self->strokeWidth = value;
}

//  reads the data member QCanvasPainter::LineCap
//      QCCachedPathStrokeProperties::lineCap
extern "C" Q_DECL_EXPORT
QCanvasPainter::LineCap ritual_get_28QCCachedPathStrokeProperties7lineCap(
    QCCachedPathStrokeProperties *self) {
  return self->lineCap;
}

//  writes the data member QCanvasPainter::LineCap
//      QCCachedPathStrokeProperties::lineCap
extern "C" Q_DECL_EXPORT
void ritual_set_28QCCachedPathStrokeProperties7lineCap(
    QCCachedPathStrokeProperties *self,
    QCanvasPainter::LineCap value) {
  self->lineCap = value;
}

//  reads the data member QCanvasPainter::LineJoin
//      QCCachedPathStrokeProperties::lineJoin
extern "C" Q_DECL_EXPORT
QCanvasPainter::LineJoin ritual_get_28QCCachedPathStrokeProperties8lineJoin(
    QCCachedPathStrokeProperties *self) {
  return self->lineJoin;
}

//  writes the data member QCanvasPainter::LineJoin
//      QCCachedPathStrokeProperties::lineJoin
extern "C" Q_DECL_EXPORT
void ritual_set_28QCCachedPathStrokeProperties8lineJoin(
    QCCachedPathStrokeProperties *self,
    QCanvasPainter::LineJoin value) {
  self->lineJoin = value;
}

//  reads the data member int QCCachedPathStrokeProperties::renderHints
extern "C" Q_DECL_EXPORT
int ritual_get_28QCCachedPathStrokeProperties11renderHints(
    QCCachedPathStrokeProperties *self) {
  return self->renderHints;
}

//  writes the data member int QCCachedPathStrokeProperties::renderHints
extern "C" Q_DECL_EXPORT
void ritual_set_28QCCachedPathStrokeProperties11renderHints(
    QCCachedPathStrokeProperties *self,
    int value) {
  self->renderHints = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCCachedPathStrokeProperties, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCCachedPathStrokeProperties() {
  return new QMetaType(QMetaType::fromType<QCCachedPathStrokeProperties>());
}
