//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/qscatterseries_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/qchartglobal.h>
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_scatter_chart)
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_scatter_chart)
#include <QtCharts/qscatterseries.h>
#endif
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/qscatterseries_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QScatterSeriesPrivate::QScatterSeriesPrivate(QScatterSeries *q)
extern "C" Q_DECL_EXPORT
QScatterSeriesPrivate *ritual_ZN21QScatterSeriesPrivateC1EP14QScatterSeries(
    QScatterSeries *q) {
  return new QScatterSeriesPrivate(q);
}

//  void QScatterSeriesPrivate::initializeGraphics(QGraphicsItem *parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QScatterSeriesPrivate18initializeGraphicsEP13QGraphicsItem(
    QScatterSeriesPrivate *self,
    QGraphicsItem *parent) {
  self->initializeGraphics(parent);
}

//  void QScatterSeriesPrivate::initializeTheme(int index, ChartTheme *theme,
//      bool forced)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QScatterSeriesPrivate15initializeThemeEiP10ChartThemeb(
    QScatterSeriesPrivate *self,
    int index,
    ChartTheme *theme,
    bool forced) {
  self->initializeTheme(index, theme, forced);
}

//  void QScatterSeriesPrivate::initializeAnimations(QChart::AnimationOptions
//      options, int duration, QEasingCurve &curve)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QScatterSeriesPrivate20initializeAnimationsE6QFlagsIN6QChart15AnimationOptionEEiR12QEasingCurve(
    QScatterSeriesPrivate *self,
    int options,
    int duration,
    QEasingCurve *curve) {
  self->initializeAnimations(
      QFlags<QChart::AnimationOption>::fromInt(options),
      duration,
      *curve);
}

//  QScatterSeries *QScatterSeriesPrivate::q_func()
extern "C" Q_DECL_EXPORT
QScatterSeries *ritual_ZN21QScatterSeriesPrivate6q_funcEv(
    QScatterSeriesPrivate *self) {
  return self->q_func();
}

//  const QScatterSeries *QScatterSeriesPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QScatterSeries *ritual_ZNK21QScatterSeriesPrivate6q_funcEv(
    const QScatterSeriesPrivate *self) {
  return self->q_func();
}

//  void QScatterSeriesPrivate::initializeGraphics(QGraphicsItem *parent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QScatterSeriesPrivate18initializeGraphicsEP13QGraphicsItem(
    QScatterSeriesPrivate *self,
    QGraphicsItem *parent) {
  self->QScatterSeriesPrivate::initializeGraphics(parent);
}

//  void QScatterSeriesPrivate::initializeTheme(int index, ChartTheme *theme,
//      bool forced)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QScatterSeriesPrivate15initializeThemeEiP10ChartThemeb(
    QScatterSeriesPrivate *self,
    int index,
    ChartTheme *theme,
    bool forced) {
  self->QScatterSeriesPrivate::initializeTheme(index, theme, forced);
}

#endif  // QT_CONFIG(charts_scatter_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_scatter_chart)

//  reads the data member QScatterSeries::MarkerShape
//      QScatterSeriesPrivate::m_shape
extern "C" Q_DECL_EXPORT
QScatterSeries::MarkerShape ritual_get_21QScatterSeriesPrivate7m_shape(
    QScatterSeriesPrivate *self) {
  return self->m_shape;
}

//  writes the data member QScatterSeries::MarkerShape
//      QScatterSeriesPrivate::m_shape
extern "C" Q_DECL_EXPORT
void ritual_set_21QScatterSeriesPrivate7m_shape(
    QScatterSeriesPrivate *self,
    QScatterSeries::MarkerShape value) {
  self->m_shape = value;
}

#endif  // QT_CONFIG(charts_scatter_chart)
