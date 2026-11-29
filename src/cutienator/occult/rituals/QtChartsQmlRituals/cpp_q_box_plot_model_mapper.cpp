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

//  void CppQBoxPlotModelMapper::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN22CppQBoxPlotModelMapper20qt_qmlMarker_foreignEv(
    CppQBoxPlotModelMapper *self) {
  self->qt_qmlMarker_foreign();
}

//  void CppQBoxPlotModelMapper::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN22CppQBoxPlotModelMapper24qt_qmlMarker_uncreatableEv(
    CppQBoxPlotModelMapper *self) {
  self->qt_qmlMarker_uncreatable();
}

//  CppQBoxPlotModelMapper::~CppQBoxPlotModelMapper()
extern "C" Q_DECL_EXPORT
void ritual_ZN22CppQBoxPlotModelMapperD1Ev(CppQBoxPlotModelMapper *self) {
  delete self;
}

#endif  // QT_CONFIG(charts_boxplot_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_boxplot_chart)

//  CppQBoxPlotModelMapper::CppQBoxPlotModelMapper()
extern "C" Q_DECL_EXPORT
CppQBoxPlotModelMapper *ritual_ZN22CppQBoxPlotModelMapperC1Ev() {
  return new CppQBoxPlotModelMapper();
}

//  CppQBoxPlotModelMapper::CppQBoxPlotModelMapper(const
//      CppQBoxPlotModelMapper &other)
extern "C" Q_DECL_EXPORT
CppQBoxPlotModelMapper *ritual_ZN22CppQBoxPlotModelMapperC1ERKS_(
    const CppQBoxPlotModelMapper *other) {
  return new CppQBoxPlotModelMapper(*other);
}

#endif  // QT_CONFIG(charts_boxplot_chart)
