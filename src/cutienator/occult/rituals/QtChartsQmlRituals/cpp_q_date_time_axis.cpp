//  Written by dev_tooling.RitualGenerator from the records of
//  QtChartsQml/6.12.0/QtChartsQml/private/declarativeforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCharts/qchartglobal.h>
#include <QtChartsQml/qtchartsqmlexports.h>
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#if QT_CONFIG(charts_datetime_axis)
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#include <QtChartsQml/QtChartsQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativeforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void CppQDateTimeAxis::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN16CppQDateTimeAxis20qt_qmlMarker_foreignEv(
    CppQDateTimeAxis *self) {
  self->qt_qmlMarker_foreign();
}

//  CppQDateTimeAxis::~CppQDateTimeAxis()
extern "C" Q_DECL_EXPORT
void ritual_ZN16CppQDateTimeAxisD1Ev(CppQDateTimeAxis *self) {
  delete self;
}

#endif  // QT_CONFIG(charts_datetime_axis)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_datetime_axis)

//  CppQDateTimeAxis::CppQDateTimeAxis()
extern "C" Q_DECL_EXPORT
CppQDateTimeAxis *ritual_ZN16CppQDateTimeAxisC1Ev() {
  return new CppQDateTimeAxis();
}

//  CppQDateTimeAxis::CppQDateTimeAxis(const CppQDateTimeAxis &other)
extern "C" Q_DECL_EXPORT
CppQDateTimeAxis *ritual_ZN16CppQDateTimeAxisC1ERKS_(
    const CppQDateTimeAxis *other) {
  return new CppQDateTimeAxis(*other);
}

#endif  // QT_CONFIG(charts_datetime_axis)
