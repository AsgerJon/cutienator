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

//  void CppQHPieModelMapper::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19CppQHPieModelMapper20qt_qmlMarker_foreignEv(
    CppQHPieModelMapper *self) {
  self->qt_qmlMarker_foreign();
}

//  CppQHPieModelMapper::~CppQHPieModelMapper()
extern "C" Q_DECL_EXPORT
void ritual_ZN19CppQHPieModelMapperD1Ev(CppQHPieModelMapper *self) {
  delete self;
}

#endif  // QT_CONFIG(charts_pie_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_pie_chart)

//  CppQHPieModelMapper::CppQHPieModelMapper()
extern "C" Q_DECL_EXPORT
CppQHPieModelMapper *ritual_ZN19CppQHPieModelMapperC1Ev() {
  return new CppQHPieModelMapper();
}

//  CppQHPieModelMapper::CppQHPieModelMapper(const CppQHPieModelMapper
//      &other)
extern "C" Q_DECL_EXPORT
CppQHPieModelMapper *ritual_ZN19CppQHPieModelMapperC1ERKS_(
    const CppQHPieModelMapper *other) {
  return new CppQHPieModelMapper(*other);
}

#endif  // QT_CONFIG(charts_pie_chart)
