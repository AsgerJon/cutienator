//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/scatterchartitem_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/qchartglobal.h>
#include <QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_scatter_chart)
#include <QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/scatterchartitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpolygon.h>

//  TriangleMarker::TriangleMarker(qreal x, qreal y, qreal w, qreal h,
//      ScatterChartItem *parent)
extern "C" Q_DECL_EXPORT
TriangleMarker *ritual_ZN14TriangleMarkerC1EddddP16ScatterChartItem(
    qreal x,
    qreal y,
    qreal w,
    qreal h,
    ScatterChartItem *parent) {
  return new TriangleMarker(x, y, w, h, parent);
}

//  QPolygonF TriangleMarker::polygon(qreal x, qreal y, qreal w, qreal h)
extern "C" Q_DECL_EXPORT
QPolygonF *ritual_ZN14TriangleMarker7polygonEdddd(
    qreal x,
    qreal y,
    qreal w,
    qreal h) {
  return new QPolygonF(TriangleMarker::polygon(x, y, w, h));
}

#endif  // QT_CONFIG(charts_scatter_chart)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(charts_scatter_chart)

//  the QMetaType of TriangleMarker, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_TriangleMarker() {
  return new QMetaType(QMetaType::fromType<TriangleMarker>());
}

#endif  // QT_CONFIG(charts_scatter_chart)
