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

//  void CppQBarModelMapper::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18CppQBarModelMapper20qt_qmlMarker_foreignEv(
    CppQBarModelMapper *self) {
  self->qt_qmlMarker_foreign();
}

//  void CppQBarModelMapper::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN18CppQBarModelMapper24qt_qmlMarker_uncreatableEv(
    CppQBarModelMapper *self) {
  self->qt_qmlMarker_uncreatable();
}

//  CppQBarModelMapper::~CppQBarModelMapper()
extern "C" Q_DECL_EXPORT
void ritual_ZN18CppQBarModelMapperD1Ev(CppQBarModelMapper *self) {
  delete self;
}

#endif  // QT_CONFIG(charts_bar_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_bar_chart)

//  CppQBarModelMapper::CppQBarModelMapper()
extern "C" Q_DECL_EXPORT
CppQBarModelMapper *ritual_ZN18CppQBarModelMapperC1Ev() {
  return new CppQBarModelMapper();
}

//  CppQBarModelMapper::CppQBarModelMapper(const CppQBarModelMapper &other)
extern "C" Q_DECL_EXPORT
CppQBarModelMapper *ritual_ZN18CppQBarModelMapperC1ERKS_(
    const CppQBarModelMapper *other) {
  return new CppQBarModelMapper(*other);
}

#endif  // QT_CONFIG(charts_bar_chart)
