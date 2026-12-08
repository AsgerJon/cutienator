//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/axisrenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/axisrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/QtQuick>
#include <QtQuick/qquickitem.h>
#include <QtCore/qrect.h>
#include <QtCore/qlist.h>

//  AxisRenderer::AxisProperties::AxisProperties()
extern "C" Q_DECL_EXPORT
AxisRenderer::AxisProperties *ritual_ZN12AxisRenderer14AxisPropertiesC1Ev() {
  return new AxisRenderer::AxisProperties();
}

//  reads the data member qreal AxisRenderer::AxisProperties::x
extern "C" Q_DECL_EXPORT
qreal ritual_get_12AxisRenderer14AxisProperties1x(
    AxisRenderer::AxisProperties *self) {
  return self->x;
}

//  writes the data member qreal AxisRenderer::AxisProperties::x
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer14AxisProperties1x(
    AxisRenderer::AxisProperties *self,
    qreal value) {
  self->x = value;
}

//  reads the data member qreal AxisRenderer::AxisProperties::y
extern "C" Q_DECL_EXPORT
qreal ritual_get_12AxisRenderer14AxisProperties1y(
    AxisRenderer::AxisProperties *self) {
  return self->y;
}

//  writes the data member qreal AxisRenderer::AxisProperties::y
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer14AxisProperties1y(
    AxisRenderer::AxisProperties *self,
    qreal value) {
  self->y = value;
}

//  reads the data member QAbstractAxis * AxisRenderer::AxisProperties::axis
extern "C" Q_DECL_EXPORT
QAbstractAxis *ritual_get_12AxisRenderer14AxisProperties4axis(
    AxisRenderer::AxisProperties *self) {
  return self->axis;
}

//  writes the data member QAbstractAxis * AxisRenderer::AxisProperties::axis
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer14AxisProperties4axis(
    AxisRenderer::AxisProperties *self,
    QAbstractAxis *value) {
  self->axis = value;
}

//  reads the data member QList<QQuickItem *>
//      AxisRenderer::AxisProperties::textItems
extern "C" Q_DECL_EXPORT
QList<QQuickItem *> *ritual_get_12AxisRenderer14AxisProperties9textItems(
    AxisRenderer::AxisProperties *self) {
  return &self->textItems;
}

//  writes the data member QList<QQuickItem *>
//      AxisRenderer::AxisProperties::textItems
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer14AxisProperties9textItems(
    AxisRenderer::AxisProperties *self,
    const QList<QQuickItem *> *value) {
  self->textItems = *value;
}

//  reads the data member QQuickText * AxisRenderer::AxisProperties::title
extern "C" Q_DECL_EXPORT
QQuickText *ritual_get_12AxisRenderer14AxisProperties5title(
    AxisRenderer::AxisProperties *self) {
  return self->title;
}

//  writes the data member QQuickText * AxisRenderer::AxisProperties::title
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer14AxisProperties5title(
    AxisRenderer::AxisProperties *self,
    QQuickText *value) {
  self->title = value;
}

//  reads the data member AxisTicker * AxisRenderer::AxisProperties::ticker
extern "C" Q_DECL_EXPORT
AxisTicker *ritual_get_12AxisRenderer14AxisProperties6ticker(
    AxisRenderer::AxisProperties *self) {
  return self->ticker;
}

//  writes the data member AxisTicker * AxisRenderer::AxisProperties::ticker
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer14AxisProperties6ticker(
    AxisRenderer::AxisProperties *self,
    AxisTicker *value) {
  self->ticker = value;
}

//  reads the data member AxisLine * AxisRenderer::AxisProperties::line
extern "C" Q_DECL_EXPORT
AxisLine *ritual_get_12AxisRenderer14AxisProperties4line(
    AxisRenderer::AxisProperties *self) {
  return self->line;
}

//  writes the data member AxisLine * AxisRenderer::AxisProperties::line
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer14AxisProperties4line(
    AxisRenderer::AxisProperties *self,
    AxisLine *value) {
  self->line = value;
}

//  reads the data member AxisTicker *
//      AxisRenderer::AxisProperties::tickerShadow
extern "C" Q_DECL_EXPORT
AxisTicker *ritual_get_12AxisRenderer14AxisProperties12tickerShadow(
    AxisRenderer::AxisProperties *self) {
  return self->tickerShadow;
}

//  writes the data member AxisTicker *
//      AxisRenderer::AxisProperties::tickerShadow
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer14AxisProperties12tickerShadow(
    AxisRenderer::AxisProperties *self,
    AxisTicker *value) {
  self->tickerShadow = value;
}

//  reads the data member AxisLine * AxisRenderer::AxisProperties::lineShadow
extern "C" Q_DECL_EXPORT
AxisLine *ritual_get_12AxisRenderer14AxisProperties10lineShadow(
    AxisRenderer::AxisProperties *self) {
  return self->lineShadow;
}

//  writes the data member AxisLine *
//      AxisRenderer::AxisProperties::lineShadow
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer14AxisProperties10lineShadow(
    AxisRenderer::AxisProperties *self,
    AxisLine *value) {
  self->lineShadow = value;
}

//  reads the data member double AxisRenderer::AxisProperties::maxValue
extern "C" Q_DECL_EXPORT
double ritual_get_12AxisRenderer14AxisProperties8maxValue(
    AxisRenderer::AxisProperties *self) {
  return self->maxValue;
}

//  writes the data member double AxisRenderer::AxisProperties::maxValue
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer14AxisProperties8maxValue(
    AxisRenderer::AxisProperties *self,
    double value) {
  self->maxValue = value;
}

//  reads the data member double AxisRenderer::AxisProperties::minValue
extern "C" Q_DECL_EXPORT
double ritual_get_12AxisRenderer14AxisProperties8minValue(
    AxisRenderer::AxisProperties *self) {
  return self->minValue;
}

//  writes the data member double AxisRenderer::AxisProperties::minValue
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer14AxisProperties8minValue(
    AxisRenderer::AxisProperties *self,
    double value) {
  self->minValue = value;
}

//  reads the data member double AxisRenderer::AxisProperties::valueRange
extern "C" Q_DECL_EXPORT
double ritual_get_12AxisRenderer14AxisProperties10valueRange(
    AxisRenderer::AxisProperties *self) {
  return self->valueRange;
}

//  writes the data member double AxisRenderer::AxisProperties::valueRange
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer14AxisProperties10valueRange(
    AxisRenderer::AxisProperties *self,
    double value) {
  self->valueRange = value;
}

//  reads the data member double
//      AxisRenderer::AxisProperties::valueRangeZoomless
extern "C" Q_DECL_EXPORT
double ritual_get_12AxisRenderer14AxisProperties18valueRangeZoomless(
    AxisRenderer::AxisProperties *self) {
  return self->valueRangeZoomless;
}

//  writes the data member double
//      AxisRenderer::AxisProperties::valueRangeZoomless
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer14AxisProperties18valueRangeZoomless(
    AxisRenderer::AxisProperties *self,
    double value) {
  self->valueRangeZoomless = value;
}

//  reads the data member double AxisRenderer::AxisProperties::valueStep
extern "C" Q_DECL_EXPORT
double ritual_get_12AxisRenderer14AxisProperties9valueStep(
    AxisRenderer::AxisProperties *self) {
  return self->valueStep;
}

//  writes the data member double AxisRenderer::AxisProperties::valueStep
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer14AxisProperties9valueStep(
    AxisRenderer::AxisProperties *self,
    double value) {
  self->valueStep = value;
}

//  reads the data member double AxisRenderer::AxisProperties::stepPx
extern "C" Q_DECL_EXPORT
double ritual_get_12AxisRenderer14AxisProperties6stepPx(
    AxisRenderer::AxisProperties *self) {
  return self->stepPx;
}

//  writes the data member double AxisRenderer::AxisProperties::stepPx
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer14AxisProperties6stepPx(
    AxisRenderer::AxisProperties *self,
    double value) {
  self->stepPx = value;
}

//  reads the data member double AxisRenderer::AxisProperties::displacement
extern "C" Q_DECL_EXPORT
double ritual_get_12AxisRenderer14AxisProperties12displacement(
    AxisRenderer::AxisProperties *self) {
  return self->displacement;
}

//  writes the data member double AxisRenderer::AxisProperties::displacement
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer14AxisProperties12displacement(
    AxisRenderer::AxisProperties *self,
    double value) {
  self->displacement = value;
}

//  reads the data member double AxisRenderer::AxisProperties::minLabel
extern "C" Q_DECL_EXPORT
double ritual_get_12AxisRenderer14AxisProperties8minLabel(
    AxisRenderer::AxisProperties *self) {
  return self->minLabel;
}

//  writes the data member double AxisRenderer::AxisProperties::minLabel
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer14AxisProperties8minLabel(
    AxisRenderer::AxisProperties *self,
    double value) {
  self->minLabel = value;
}

//  reads the data member double AxisRenderer::AxisProperties::subGridScale
extern "C" Q_DECL_EXPORT
double ritual_get_12AxisRenderer14AxisProperties12subGridScale(
    AxisRenderer::AxisProperties *self) {
  return self->subGridScale;
}

//  writes the data member double AxisRenderer::AxisProperties::subGridScale
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer14AxisProperties12subGridScale(
    AxisRenderer::AxisProperties *self,
    double value) {
  self->subGridScale = value;
}

//  reads the data member double AxisRenderer::AxisProperties::tickCount
extern "C" Q_DECL_EXPORT
double ritual_get_12AxisRenderer14AxisProperties9tickCount(
    AxisRenderer::AxisProperties *self) {
  return self->tickCount;
}

//  writes the data member double AxisRenderer::AxisProperties::tickCount
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer14AxisProperties9tickCount(
    AxisRenderer::AxisProperties *self,
    double value) {
  self->tickCount = value;
}

//  reads the data member qreal AxisRenderer::AxisProperties::labelSize
extern "C" Q_DECL_EXPORT
qreal ritual_get_12AxisRenderer14AxisProperties9labelSize(
    AxisRenderer::AxisProperties *self) {
  return self->labelSize;
}

//  writes the data member qreal AxisRenderer::AxisProperties::labelSize
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer14AxisProperties9labelSize(
    AxisRenderer::AxisProperties *self,
    qreal value) {
  self->labelSize = value;
}

//  reads the data member qreal AxisRenderer::AxisProperties::size
extern "C" Q_DECL_EXPORT
qreal ritual_get_12AxisRenderer14AxisProperties4size(
    AxisRenderer::AxisProperties *self) {
  return self->size;
}

//  writes the data member qreal AxisRenderer::AxisProperties::size
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer14AxisProperties4size(
    AxisRenderer::AxisProperties *self,
    qreal value) {
  self->size = value;
}

//  reads the data member QRectF AxisRenderer::AxisProperties::labelsRect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_12AxisRenderer14AxisProperties10labelsRect(
    AxisRenderer::AxisProperties *self) {
  return &self->labelsRect;
}

//  writes the data member QRectF AxisRenderer::AxisProperties::labelsRect
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer14AxisProperties10labelsRect(
    AxisRenderer::AxisProperties *self,
    const QRectF *value) {
  self->labelsRect = *value;
}

//  reads the data member QRectF AxisRenderer::AxisProperties::tickersRect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_12AxisRenderer14AxisProperties11tickersRect(
    AxisRenderer::AxisProperties *self) {
  return &self->tickersRect;
}

//  writes the data member QRectF AxisRenderer::AxisProperties::tickersRect
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer14AxisProperties11tickersRect(
    AxisRenderer::AxisProperties *self,
    const QRectF *value) {
  self->tickersRect = *value;
}

//  reads the data member bool AxisRenderer::AxisProperties::isLogarithmic
extern "C" Q_DECL_EXPORT
bool ritual_get_12AxisRenderer14AxisProperties13isLogarithmic(
    AxisRenderer::AxisProperties *self) {
  return self->isLogarithmic;
}

//  writes the data member bool AxisRenderer::AxisProperties::isLogarithmic
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer14AxisProperties13isLogarithmic(
    AxisRenderer::AxisProperties *self,
    bool value) {
  self->isLogarithmic = value;
}

//  reads the data member double AxisRenderer::AxisProperties::logBase
extern "C" Q_DECL_EXPORT
double ritual_get_12AxisRenderer14AxisProperties7logBase(
    AxisRenderer::AxisProperties *self) {
  return self->logBase;
}

//  writes the data member double AxisRenderer::AxisProperties::logBase
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer14AxisProperties7logBase(
    AxisRenderer::AxisProperties *self,
    double value) {
  self->logBase = value;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))

//  QList<AxisRenderer::AxisProperties>::QList()
extern "C" Q_DECL_EXPORT
QList<AxisRenderer::AxisProperties> *ritual_list_make_AxisRenderer__AxisProperties() {
  return new QList<AxisRenderer::AxisProperties>();
}

//  void QList<AxisRenderer::AxisProperties>::append(const
//      AxisRenderer::AxisProperties &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_AxisRenderer__AxisProperties(
    QList<AxisRenderer::AxisProperties> *self,
    const AxisRenderer::AxisProperties *element) {
  self->append(*element);
}

//  qsizetype QList<AxisRenderer::AxisProperties>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_AxisRenderer__AxisProperties(
    const QList<AxisRenderer::AxisProperties> *self) {
  return self->size();
}

//  const AxisRenderer::AxisProperties
//      &QList<AxisRenderer::AxisProperties>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
AxisRenderer::AxisProperties *ritual_list_at_AxisRenderer__AxisProperties(
    const QList<AxisRenderer::AxisProperties> *self,
    long long index) {
  return new AxisRenderer::AxisProperties(self->at(index));
}

//  QList<AxisRenderer::AxisProperties>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_AxisRenderer__AxisProperties(
    QList<AxisRenderer::AxisProperties> *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))

//  AxisRenderer::AxisProperties::~AxisProperties()
extern "C" Q_DECL_EXPORT
void ritual_ZN12AxisRenderer14AxisPropertiesD1Ev(
    AxisRenderer::AxisProperties *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))

//  the QMetaType of AxisRenderer::AxisProperties, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_AxisRenderer_AxisProperties() {
  return new QMetaType(QMetaType::fromType<AxisRenderer::AxisProperties>());
}

//  the QMetaType of QList<AxisRenderer::AxisProperties>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_AxisRenderer__AxisProperties() {
  return new QMetaType(QMetaType::fromType<QList<AxisRenderer::AxisProperties>>());
}

//  the QMetaSequence of QList<AxisRenderer::AxisProperties>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_AxisRenderer__AxisProperties() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<AxisRenderer::AxisProperties>>());
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))
