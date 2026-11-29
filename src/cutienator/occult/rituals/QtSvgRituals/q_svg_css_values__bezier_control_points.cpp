//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgcssvalues_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtSvg/qtsvgglobal.h>
#include <QtSvg/6.12.0/QtSvg/private/qtsvgglobal_p.h>
#if QT_CONFIG(cssparser)
#include <QtSvg/6.12.0/QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/6.12.0/QtSvg/private/qsvgcssvalues_p.h>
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
