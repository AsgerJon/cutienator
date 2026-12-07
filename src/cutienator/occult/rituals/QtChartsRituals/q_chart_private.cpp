//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/qchart_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/qchart_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>

//  QChartPrivate::QChartPrivate(QChart *q, QChart::ChartType type)
extern "C" Q_DECL_EXPORT
QChartPrivate *ritual_ZN13QChartPrivateC1EP6QChartNS0_9ChartTypeE(
    QChart *q,
    QChart::ChartType type) {
  return new QChartPrivate(q, type);
}

//  QChartPrivate::~QChartPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QChartPrivateD1Ev(QChartPrivate *self) {
  delete self;
}

//  QPen &QChartPrivate::defaultPen()
extern "C" Q_DECL_EXPORT
QPen *ritual_ZN13QChartPrivate10defaultPenEv() {
  return &(QChartPrivate::defaultPen());
}

//  QBrush &QChartPrivate::defaultBrush()
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZN13QChartPrivate12defaultBrushEv() {
  return &(QChartPrivate::defaultBrush());
}

//  QFont &QChartPrivate::defaultFont()
extern "C" Q_DECL_EXPORT
QFont *ritual_ZN13QChartPrivate11defaultFontEv() {
  return &(QChartPrivate::defaultFont());
}

//  void QChartPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QChartPrivate4initEv(QChartPrivate *self) {
  self->init();
}

//  void QChartPrivate::zoomIn(qreal factor)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QChartPrivate6zoomInEd(QChartPrivate *self, qreal factor) {
  self->zoomIn(factor);
}

//  void QChartPrivate::zoomOut(qreal factor)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QChartPrivate7zoomOutEd(QChartPrivate *self, qreal factor) {
  self->zoomOut(factor);
}

//  void QChartPrivate::zoomIn(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QChartPrivate6zoomInERK6QRectF(
    QChartPrivate *self,
    const QRectF *rect) {
  self->zoomIn(*rect);
}

//  void QChartPrivate::zoomReset()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QChartPrivate9zoomResetEv(QChartPrivate *self) {
  self->zoomReset();
}

//  bool QChartPrivate::isZoomed()
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QChartPrivate8isZoomedEv(QChartPrivate *self) {
  return self->isZoomed();
}

//  void QChartPrivate::scroll(qreal dx, qreal dy)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QChartPrivate6scrollEdd(
    QChartPrivate *self,
    qreal dx,
    qreal dy) {
  self->scroll(dx, dy);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QChartPrivate::QChartPrivate(const QChartPrivate &other)
extern "C" Q_DECL_EXPORT
QChartPrivate *ritual_ZN13QChartPrivateC1ERKS_(const QChartPrivate *other) {
  return new QChartPrivate(*other);
}

//  reads the data member QChart * QChartPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QChart *ritual_get_13QChartPrivate5q_ptr(QChartPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QChart * QChartPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_13QChartPrivate5q_ptr(QChartPrivate *self, QChart *value) {
  self->q_ptr = value;
}

//  reads the data member QLegend * QChartPrivate::m_legend
extern "C" Q_DECL_EXPORT
QLegend *ritual_get_13QChartPrivate8m_legend(QChartPrivate *self) {
  return self->m_legend;
}

//  writes the data member QLegend * QChartPrivate::m_legend
extern "C" Q_DECL_EXPORT
void ritual_set_13QChartPrivate8m_legend(
    QChartPrivate *self,
    QLegend *value) {
  self->m_legend = value;
}

//  reads the data member ChartDataSet * QChartPrivate::m_dataset
extern "C" Q_DECL_EXPORT
ChartDataSet *ritual_get_13QChartPrivate9m_dataset(QChartPrivate *self) {
  return self->m_dataset;
}

//  writes the data member ChartDataSet * QChartPrivate::m_dataset
extern "C" Q_DECL_EXPORT
void ritual_set_13QChartPrivate9m_dataset(
    QChartPrivate *self,
    ChartDataSet *value) {
  self->m_dataset = value;
}

//  reads the data member ChartPresenter * QChartPrivate::m_presenter
extern "C" Q_DECL_EXPORT
ChartPresenter *ritual_get_13QChartPrivate11m_presenter(
    QChartPrivate *self) {
  return self->m_presenter;
}

//  writes the data member ChartPresenter * QChartPrivate::m_presenter
extern "C" Q_DECL_EXPORT
void ritual_set_13QChartPrivate11m_presenter(
    QChartPrivate *self,
    ChartPresenter *value) {
  self->m_presenter = value;
}

//  reads the data member ChartThemeManager * QChartPrivate::m_themeManager
extern "C" Q_DECL_EXPORT
ChartThemeManager *ritual_get_13QChartPrivate14m_themeManager(
    QChartPrivate *self) {
  return self->m_themeManager;
}

//  writes the data member ChartThemeManager * QChartPrivate::m_themeManager
extern "C" Q_DECL_EXPORT
void ritual_set_13QChartPrivate14m_themeManager(
    QChartPrivate *self,
    ChartThemeManager *value) {
  self->m_themeManager = value;
}

//  reads the data member QChart::ChartType QChartPrivate::m_type
extern "C" Q_DECL_EXPORT
QChart::ChartType ritual_get_13QChartPrivate6m_type(QChartPrivate *self) {
  return self->m_type;
}

//  writes the data member QChart::ChartType QChartPrivate::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_13QChartPrivate6m_type(
    QChartPrivate *self,
    QChart::ChartType value) {
  self->m_type = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QChartPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QChartPrivate() {
  return new QMetaType(QMetaType::fromType<QChartPrivate>());
}
