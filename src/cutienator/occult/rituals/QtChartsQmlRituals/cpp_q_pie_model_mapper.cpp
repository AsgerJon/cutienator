//  Written by dev_tooling.RitualGenerator from the records of
//  QtChartsQml/6.12.0/QtChartsQml/private/declarativeforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCharts/qchartglobal.h>
#include <QtChartsQml/qtchartsqmlexports.h>
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#if QT_CONFIG(charts_pie_chart)
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#include <QtChartsQml/QtChartsQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativeforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void CppQPieModelMapper::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18CppQPieModelMapper20qt_qmlMarker_foreignEv(
    CppQPieModelMapper *self) {
  self->qt_qmlMarker_foreign();
}

//  void CppQPieModelMapper::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN18CppQPieModelMapper24qt_qmlMarker_uncreatableEv(
    CppQPieModelMapper *self) {
  self->qt_qmlMarker_uncreatable();
}

//  CppQPieModelMapper::~CppQPieModelMapper()
extern "C" Q_DECL_EXPORT
void ritual_ZN18CppQPieModelMapperD1Ev(CppQPieModelMapper *self) {
  delete self;
}

#endif  // QT_CONFIG(charts_pie_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_pie_chart)

//  CppQPieModelMapper::CppQPieModelMapper()
extern "C" Q_DECL_EXPORT
CppQPieModelMapper *ritual_ZN18CppQPieModelMapperC1Ev() {
  return new CppQPieModelMapper();
}

//  CppQPieModelMapper::CppQPieModelMapper(const CppQPieModelMapper &other)
extern "C" Q_DECL_EXPORT
CppQPieModelMapper *ritual_ZN18CppQPieModelMapperC1ERKS_(
    const CppQPieModelMapper *other) {
  return new CppQPieModelMapper(*other);
}

#endif  // QT_CONFIG(charts_pie_chart)
