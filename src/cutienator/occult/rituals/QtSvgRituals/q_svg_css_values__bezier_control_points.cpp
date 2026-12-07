//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgcssvalues_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtSvg/qtsvgglobal.h>
#include <QtSvg/private/qtsvgglobal_p.h>
#if QT_CONFIG(cssparser)
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgcssvalues_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSvgCssValues::BezierControlPoints::~BezierControlPoints()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSvgCssValues19BezierControlPointsD1Ev(
    QSvgCssValues::BezierControlPoints *self) {
  delete self;
}

#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(cssparser)
#include <QtCore/qpoint.h>

//  QSvgCssValues::BezierControlPoints::BezierControlPoints()
extern "C" Q_DECL_EXPORT
QSvgCssValues::BezierControlPoints *ritual_ZN13QSvgCssValues19BezierControlPointsC1Ev() {
  return new QSvgCssValues::BezierControlPoints();
}

//  QSvgCssValues::BezierControlPoints::BezierControlPoints(const
//      QSvgCssValues::BezierControlPoints &other)
extern "C" Q_DECL_EXPORT
QSvgCssValues::BezierControlPoints *ritual_ZN13QSvgCssValues19BezierControlPointsC1ERKS0_(
    const QSvgCssValues::BezierControlPoints *other) {
  return new QSvgCssValues::BezierControlPoints(*other);
}

//  reads the data member QPointF QSvgCssValues::BezierControlPoints::c1
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_13QSvgCssValues19BezierControlPoints2c1(
    QSvgCssValues::BezierControlPoints *self) {
  return &self->c1;
}

//  writes the data member QPointF QSvgCssValues::BezierControlPoints::c1
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgCssValues19BezierControlPoints2c1(
    QSvgCssValues::BezierControlPoints *self,
    const QPointF *value) {
  self->c1 = *value;
}

//  reads the data member QPointF QSvgCssValues::BezierControlPoints::c2
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_13QSvgCssValues19BezierControlPoints2c2(
    QSvgCssValues::BezierControlPoints *self) {
  return &self->c2;
}

//  writes the data member QPointF QSvgCssValues::BezierControlPoints::c2
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgCssValues19BezierControlPoints2c2(
    QSvgCssValues::BezierControlPoints *self,
    const QPointF *value) {
  self->c2 = *value;
}

#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(cssparser)

//  the QMetaType of QSvgCssValues::BezierControlPoints, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgCssValues_BezierControlPoints() {
  return new QMetaType(QMetaType::fromType<QSvgCssValues::BezierControlPoints>());
}

#endif  // QT_CONFIG(cssparser)
