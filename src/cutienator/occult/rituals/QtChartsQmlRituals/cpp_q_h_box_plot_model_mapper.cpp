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

//  void CppQHBoxPlotModelMapper::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN23CppQHBoxPlotModelMapper20qt_qmlMarker_foreignEv(
    CppQHBoxPlotModelMapper *self) {
  self->qt_qmlMarker_foreign();
}

//  CppQHBoxPlotModelMapper::~CppQHBoxPlotModelMapper()
extern "C" Q_DECL_EXPORT
void ritual_ZN23CppQHBoxPlotModelMapperD1Ev(CppQHBoxPlotModelMapper *self) {
  delete self;
}

#endif  // QT_CONFIG(charts_boxplot_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_boxplot_chart)

//  CppQHBoxPlotModelMapper::CppQHBoxPlotModelMapper()
extern "C" Q_DECL_EXPORT
CppQHBoxPlotModelMapper *ritual_ZN23CppQHBoxPlotModelMapperC1Ev() {
  return new CppQHBoxPlotModelMapper();
}

//  CppQHBoxPlotModelMapper::CppQHBoxPlotModelMapper(const
//      CppQHBoxPlotModelMapper &other)
extern "C" Q_DECL_EXPORT
CppQHBoxPlotModelMapper *ritual_ZN23CppQHBoxPlotModelMapperC1ERKS_(
    const CppQHBoxPlotModelMapper *other) {
  return new CppQHBoxPlotModelMapper(*other);
}

#endif  // QT_CONFIG(charts_boxplot_chart)
