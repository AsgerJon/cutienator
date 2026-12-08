//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/qchartview_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/qchartview_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QChartViewPrivate::QChartViewPrivate(QChartView *q, QChart *chart)
extern "C" Q_DECL_EXPORT
QChartViewPrivate *ritual_ZN17QChartViewPrivateC1EP10QChartViewP6QChart(
    QChartView *q,
    QChart *chart) {
  return new QChartViewPrivate(q, chart);
}

//  QChartViewPrivate::~QChartViewPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QChartViewPrivateD1Ev(QChartViewPrivate *self) {
  delete self;
}

//  void QChartViewPrivate::setChart(QChart *chart)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QChartViewPrivate8setChartEP6QChart(
    QChartViewPrivate *self,
    QChart *chart) {
  self->setChart(chart);
}

//  void QChartViewPrivate::resize()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QChartViewPrivate6resizeEv(QChartViewPrivate *self) {
  self->resize();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qpoint.h>

//  QChartViewPrivate::QChartViewPrivate(const QChartViewPrivate &other)
extern "C" Q_DECL_EXPORT
QChartViewPrivate *ritual_ZN17QChartViewPrivateC1ERKS_(
    const QChartViewPrivate *other) {
  return new QChartViewPrivate(*other);
}

//  reads the data member QChartView * QChartViewPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QChartView *ritual_get_17QChartViewPrivate5q_ptr(QChartViewPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QChartView * QChartViewPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_17QChartViewPrivate5q_ptr(
    QChartViewPrivate *self,
    QChartView *value) {
  self->q_ptr = value;
}

//  reads the data member QGraphicsScene * QChartViewPrivate::m_scene
extern "C" Q_DECL_EXPORT
QGraphicsScene *ritual_get_17QChartViewPrivate7m_scene(
    QChartViewPrivate *self) {
  return self->m_scene;
}

//  writes the data member QGraphicsScene * QChartViewPrivate::m_scene
extern "C" Q_DECL_EXPORT
void ritual_set_17QChartViewPrivate7m_scene(
    QChartViewPrivate *self,
    QGraphicsScene *value) {
  self->m_scene = value;
}

//  reads the data member QChart * QChartViewPrivate::m_chart
extern "C" Q_DECL_EXPORT
QChart *ritual_get_17QChartViewPrivate7m_chart(QChartViewPrivate *self) {
  return self->m_chart;
}

//  writes the data member QChart * QChartViewPrivate::m_chart
extern "C" Q_DECL_EXPORT
void ritual_set_17QChartViewPrivate7m_chart(
    QChartViewPrivate *self,
    QChart *value) {
  self->m_chart = value;
}

//  reads the data member QPoint QChartViewPrivate::m_rubberBandOrigin
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_17QChartViewPrivate18m_rubberBandOrigin(
    QChartViewPrivate *self) {
  return &self->m_rubberBandOrigin;
}

//  writes the data member QPoint QChartViewPrivate::m_rubberBandOrigin
extern "C" Q_DECL_EXPORT
void ritual_set_17QChartViewPrivate18m_rubberBandOrigin(
    QChartViewPrivate *self,
    const QPoint *value) {
  self->m_rubberBandOrigin = *value;
}

#if !defined(QT_NO_RUBBERBAND)
//  reads the data member QRubberBand * QChartViewPrivate::m_rubberBand
extern "C" Q_DECL_EXPORT
QRubberBand *ritual_get_17QChartViewPrivate12m_rubberBand(
    QChartViewPrivate *self) {
  return self->m_rubberBand;
}
#endif  // !defined(QT_NO_RUBBERBAND)

#if !defined(QT_NO_RUBBERBAND)
//  writes the data member QRubberBand * QChartViewPrivate::m_rubberBand
extern "C" Q_DECL_EXPORT
void ritual_set_17QChartViewPrivate12m_rubberBand(
    QChartViewPrivate *self,
    QRubberBand *value) {
  self->m_rubberBand = value;
}
#endif  // !defined(QT_NO_RUBBERBAND)

//  reads the data member QChartView::RubberBands
//      QChartViewPrivate::m_rubberBandFlags
extern "C" Q_DECL_EXPORT
int ritual_get_17QChartViewPrivate17m_rubberBandFlags(
    QChartViewPrivate *self) {
  return static_cast<int>(self->m_rubberBandFlags.toInt());
}

//  writes the data member QChartView::RubberBands
//      QChartViewPrivate::m_rubberBandFlags
extern "C" Q_DECL_EXPORT
void ritual_set_17QChartViewPrivate17m_rubberBandFlags(
    QChartViewPrivate *self,
    int value) {
  self->m_rubberBandFlags = QFlags<QChartView::RubberBand>::fromInt(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QChartViewPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QChartViewPrivate() {
  return new QMetaType(QMetaType::fromType<QChartViewPrivate>());
}
