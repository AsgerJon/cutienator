//  Written by dev_tooling.RitualGenerator from the records of
//  QtChartsQml/6.12.0/QtChartsQml/private/declarativeforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCharts/qchartglobal.h>
#include <QtChartsQml/qtchartsqmlexports.h>
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#if QT_CONFIG(charts_boxplot_chart)
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#include <QtChartsQml/QtChartsQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativeforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void CppQVBoxPlotModelMapper::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN23CppQVBoxPlotModelMapper20qt_qmlMarker_foreignEv(
    CppQVBoxPlotModelMapper *self) {
  self->qt_qmlMarker_foreign();
}

//  CppQVBoxPlotModelMapper::~CppQVBoxPlotModelMapper()
extern "C" Q_DECL_EXPORT
void ritual_ZN23CppQVBoxPlotModelMapperD1Ev(CppQVBoxPlotModelMapper *self) {
  delete self;
}

#endif  // QT_CONFIG(charts_boxplot_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_boxplot_chart)

//  CppQVBoxPlotModelMapper::CppQVBoxPlotModelMapper()
extern "C" Q_DECL_EXPORT
CppQVBoxPlotModelMapper *ritual_ZN23CppQVBoxPlotModelMapperC1Ev() {
  return new CppQVBoxPlotModelMapper();
}

//  CppQVBoxPlotModelMapper::CppQVBoxPlotModelMapper(const
//      CppQVBoxPlotModelMapper &other)
extern "C" Q_DECL_EXPORT
CppQVBoxPlotModelMapper *ritual_ZN23CppQVBoxPlotModelMapperC1ERKS_(
    const CppQVBoxPlotModelMapper *other) {
  return new CppQVBoxPlotModelMapper(*other);
}

#endif  // QT_CONFIG(charts_boxplot_chart)
