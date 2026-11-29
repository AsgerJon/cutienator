//  Written by dev_tooling.RitualGenerator from the records of
//  QtChartsQml/6.12.0/QtChartsQml/private/declarativeforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCharts/qchartglobal.h>
#include <QtChartsQml/qtchartsqmlexports.h>
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#if QT_CONFIG(charts_bar_chart)
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#include <QtChartsQml/QtChartsQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativeforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void CppQVBarModelMapper::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19CppQVBarModelMapper20qt_qmlMarker_foreignEv(
    CppQVBarModelMapper *self) {
  self->qt_qmlMarker_foreign();
}

//  CppQVBarModelMapper::~CppQVBarModelMapper()
extern "C" Q_DECL_EXPORT
void ritual_ZN19CppQVBarModelMapperD1Ev(CppQVBarModelMapper *self) {
  delete self;
}

#endif  // QT_CONFIG(charts_bar_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_bar_chart)

//  CppQVBarModelMapper::CppQVBarModelMapper()
extern "C" Q_DECL_EXPORT
CppQVBarModelMapper *ritual_ZN19CppQVBarModelMapperC1Ev() {
  return new CppQVBarModelMapper();
}

//  CppQVBarModelMapper::CppQVBarModelMapper(const CppQVBarModelMapper
//      &other)
extern "C" Q_DECL_EXPORT
CppQVBarModelMapper *ritual_ZN19CppQVBarModelMapperC1ERKS_(
    const CppQVBarModelMapper *other) {
  return new CppQVBarModelMapper(*other);
}

#endif  // QT_CONFIG(charts_bar_chart)
