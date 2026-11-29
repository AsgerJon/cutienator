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

//  void CppQVPieModelMapper::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19CppQVPieModelMapper20qt_qmlMarker_foreignEv(
    CppQVPieModelMapper *self) {
  self->qt_qmlMarker_foreign();
}

//  CppQVPieModelMapper::~CppQVPieModelMapper()
extern "C" Q_DECL_EXPORT
void ritual_ZN19CppQVPieModelMapperD1Ev(CppQVPieModelMapper *self) {
  delete self;
}

#endif  // QT_CONFIG(charts_pie_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_pie_chart)

//  CppQVPieModelMapper::CppQVPieModelMapper()
extern "C" Q_DECL_EXPORT
CppQVPieModelMapper *ritual_ZN19CppQVPieModelMapperC1Ev() {
  return new CppQVPieModelMapper();
}

//  CppQVPieModelMapper::CppQVPieModelMapper(const CppQVPieModelMapper
//      &other)
extern "C" Q_DECL_EXPORT
CppQVPieModelMapper *ritual_ZN19CppQVPieModelMapperC1ERKS_(
    const CppQVPieModelMapper *other) {
  return new CppQVPieModelMapper(*other);
}

#endif  // QT_CONFIG(charts_pie_chart)
