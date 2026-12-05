//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/scatterchartitem_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/qchartglobal.h>
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_scatter_chart)
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/scatterchartitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtGui/qpen.h>
#include <QtGui/qbrush.h>

//  Only a class built on ScatterChartItem may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnScatterChartItem : ScatterChartItem {
  using ScatterChartItem::updateGeometry;
  using ScatterChartItem::mousePressEvent;
  using ScatterChartItem::hoverMoveEvent;
  using ScatterChartItem::mouseReleaseEvent;
  using ScatterChartItem::mouseDoubleClickEvent;
};

//  const QMetaObject *ScatterChartItem::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16ScatterChartItem10metaObjectEv(
    const ScatterChartItem *self) {
  return self->metaObject();
}

//  void *ScatterChartItem::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16ScatterChartItem11qt_metacastEPKc(
    ScatterChartItem *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int ScatterChartItem::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16ScatterChartItem11qt_metacallEN11QMetaObject4CallEiPPv(
    ScatterChartItem *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString ScatterChartItem::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16ScatterChartItem2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(ScatterChartItem::tr(s, c, n));
}

//  ScatterChartItem::ScatterChartItem(QScatterSeries *series, QGraphicsItem
//      *item)
extern "C" Q_DECL_EXPORT
ScatterChartItem *ritual_ZN16ScatterChartItemC1EP14QScatterSeriesP13QGraphicsItem(
    QScatterSeries *series,
    QGraphicsItem *item) {
  return new ScatterChartItem(series, item);
}

//  QRectF ScatterChartItem::boundingRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK16ScatterChartItem12boundingRectEv(
    const ScatterChartItem *self) {
  return new QRectF(self->boundingRect());
}

//  void ScatterChartItem::paint(QPainter *painter, const
//      QStyleOptionGraphicsItem *option, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN16ScatterChartItem5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget(
    ScatterChartItem *self,
    QPainter *painter,
    const QStyleOptionGraphicsItem *option,
    QWidget *widget) {
  self->paint(painter, option, widget);
}

//  void ScatterChartItem::setPen(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_ZN16ScatterChartItem6setPenERK4QPen(
    ScatterChartItem *self,
    const QPen *pen) {
  self->setPen(*pen);
}

//  void ScatterChartItem::setBrush(const QBrush &brush)
extern "C" Q_DECL_EXPORT
void ritual_ZN16ScatterChartItem8setBrushERK6QBrush(
    ScatterChartItem *self,
    const QBrush *brush) {
  self->setBrush(*brush);
}

//  void ScatterChartItem::markerSelected(QGraphicsItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN16ScatterChartItem14markerSelectedEP13QGraphicsItem(
    ScatterChartItem *self,
    QGraphicsItem *item) {
  self->markerSelected(item);
}

//  void ScatterChartItem::markerHovered(QGraphicsItem *item, bool state)
extern "C" Q_DECL_EXPORT
void ritual_ZN16ScatterChartItem13markerHoveredEP13QGraphicsItemb(
    ScatterChartItem *self,
    QGraphicsItem *item,
    bool state) {
  self->markerHovered(item, state);
}

//  void ScatterChartItem::markerPressed(QGraphicsItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN16ScatterChartItem13markerPressedEP13QGraphicsItem(
    ScatterChartItem *self,
    QGraphicsItem *item) {
  self->markerPressed(item);
}

//  void ScatterChartItem::markerReleased(QGraphicsItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN16ScatterChartItem14markerReleasedEP13QGraphicsItem(
    ScatterChartItem *self,
    QGraphicsItem *item) {
  self->markerReleased(item);
}

//  void ScatterChartItem::markerDoubleClicked(QGraphicsItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN16ScatterChartItem19markerDoubleClickedEP13QGraphicsItem(
    ScatterChartItem *self,
    QGraphicsItem *item) {
  self->markerDoubleClicked(item);
}

//  void ScatterChartItem::handleMarkerMouseReleaseEvent(QGraphicsItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN16ScatterChartItem29handleMarkerMouseReleaseEventEP13QGraphicsItem(
    ScatterChartItem *self,
    QGraphicsItem *item) {
  self->handleMarkerMouseReleaseEvent(item);
}

//  void ScatterChartItem::setMousePressed(bool pressed)
extern "C" Q_DECL_EXPORT
void ritual_ZN16ScatterChartItem15setMousePressedEb(
    ScatterChartItem *self,
    bool pressed) {
  self->setMousePressed(pressed);
}

//  bool ScatterChartItem::mousePressed()
extern "C" Q_DECL_EXPORT
bool ritual_ZN16ScatterChartItem12mousePressedEv(ScatterChartItem *self) {
  return self->mousePressed();
}

//  void ScatterChartItem::handleSeriesUpdated()
extern "C" Q_DECL_EXPORT
void ritual_ZN16ScatterChartItem19handleSeriesUpdatedEv(
    ScatterChartItem *self) {
  self->handleSeriesUpdated();
}

//  void ScatterChartItem::createPoints(int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN16ScatterChartItem12createPointsEi(
    ScatterChartItem *self,
    int count) {
  self->createPoints(count);
}

//  void ScatterChartItem::deletePoints(int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN16ScatterChartItem12deletePointsEi(
    ScatterChartItem *self,
    int count) {
  self->deletePoints(count);
}

//  void ScatterChartItem::resizeMarker(QGraphicsItem *marker, const int
//      size)
extern "C" Q_DECL_EXPORT
void ritual_ZN16ScatterChartItem12resizeMarkerEP13QGraphicsItemi(
    ScatterChartItem *self,
    QGraphicsItem *marker,
    int size) {
  self->resizeMarker(marker, size);
}

//  void ScatterChartItem::updateGeometry()
extern "C" Q_DECL_EXPORT
void ritual_ZN16ScatterChartItem14updateGeometryEv(ScatterChartItem *self) {
  self->updateGeometry();
}

//  void ScatterChartItem::mousePressEvent(QGraphicsSceneMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN16ScatterChartItem15mousePressEventEP24QGraphicsSceneMouseEvent(
    ScatterChartItem *self,
    QGraphicsSceneMouseEvent *event) {
  self->mousePressEvent(event);
}

//  void ScatterChartItem::hoverMoveEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN16ScatterChartItem14hoverMoveEventEP24QGraphicsSceneHoverEvent(
    ScatterChartItem *self,
    QGraphicsSceneHoverEvent *event) {
  self->hoverMoveEvent(event);
}

//  void ScatterChartItem::mouseReleaseEvent(QGraphicsSceneMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN16ScatterChartItem17mouseReleaseEventEP24QGraphicsSceneMouseEvent(
    ScatterChartItem *self,
    QGraphicsSceneMouseEvent *event) {
  self->mouseReleaseEvent(event);
}

//  void ScatterChartItem::mouseDoubleClickEvent(QGraphicsSceneMouseEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN16ScatterChartItem21mouseDoubleClickEventEP24QGraphicsSceneMouseEvent(
    ScatterChartItem *self,
    QGraphicsSceneMouseEvent *event) {
  self->mouseDoubleClickEvent(event);
}

//  QRectF ScatterChartItem::boundingRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK16ScatterChartItem12boundingRectEv(
    const ScatterChartItem *self) {
  return new QRectF(self->ScatterChartItem::boundingRect());
}

//  void ScatterChartItem::paint(QPainter *painter, const
//      QStyleOptionGraphicsItem *option, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16ScatterChartItem5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget(
    ScatterChartItem *self,
    QPainter *painter,
    const QStyleOptionGraphicsItem *option,
    QWidget *widget) {
  self->ScatterChartItem::paint(painter, option, widget);
}

//  void ScatterChartItem::handleSeriesUpdated()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16ScatterChartItem19handleSeriesUpdatedEv(
    ScatterChartItem *self) {
  self->ScatterChartItem::handleSeriesUpdated();
}

//  void ScatterChartItem::updateGeometry()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16ScatterChartItem14updateGeometryEv(
    ScatterChartItem *self) {
  static_cast<OwnScatterChartItem *>(self)->OwnScatterChartItem::updateGeometry();
}

//  void ScatterChartItem::mousePressEvent(QGraphicsSceneMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16ScatterChartItem15mousePressEventEP24QGraphicsSceneMouseEvent(
    ScatterChartItem *self,
    QGraphicsSceneMouseEvent *event) {
  static_cast<OwnScatterChartItem *>(self)->OwnScatterChartItem::mousePressEvent(
      event);
}

//  void ScatterChartItem::hoverMoveEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16ScatterChartItem14hoverMoveEventEP24QGraphicsSceneHoverEvent(
    ScatterChartItem *self,
    QGraphicsSceneHoverEvent *event) {
  static_cast<OwnScatterChartItem *>(self)->OwnScatterChartItem::hoverMoveEvent(
      event);
}

//  void ScatterChartItem::mouseReleaseEvent(QGraphicsSceneMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16ScatterChartItem17mouseReleaseEventEP24QGraphicsSceneMouseEvent(
    ScatterChartItem *self,
    QGraphicsSceneMouseEvent *event) {
  static_cast<OwnScatterChartItem *>(self)->OwnScatterChartItem::mouseReleaseEvent(
      event);
}

//  void ScatterChartItem::mouseDoubleClickEvent(QGraphicsSceneMouseEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16ScatterChartItem21mouseDoubleClickEventEP24QGraphicsSceneMouseEvent(
    ScatterChartItem *self,
    QGraphicsSceneMouseEvent *event) {
  static_cast<OwnScatterChartItem *>(self)->OwnScatterChartItem::mouseDoubleClickEvent(
      event);
}

#endif  // QT_CONFIG(charts_scatter_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_scatter_chart)
#include <QtGui/qfont.h>
#include <QtGui/qcolor.h>
#include <QtCore/qpoint.h>

//  reads the data member QScatterSeries * ScatterChartItem::m_series
extern "C" Q_DECL_EXPORT
QScatterSeries *ritual_get_16ScatterChartItem8m_series(
    ScatterChartItem *self) {
  return self->m_series;
}

//  writes the data member QScatterSeries * ScatterChartItem::m_series
extern "C" Q_DECL_EXPORT
void ritual_set_16ScatterChartItem8m_series(
    ScatterChartItem *self,
    QScatterSeries *value) {
  self->m_series = value;
}

//  reads the data member bool ScatterChartItem::m_visible
extern "C" Q_DECL_EXPORT
bool ritual_get_16ScatterChartItem9m_visible(ScatterChartItem *self) {
  return self->m_visible;
}

//  writes the data member bool ScatterChartItem::m_visible
extern "C" Q_DECL_EXPORT
void ritual_set_16ScatterChartItem9m_visible(
    ScatterChartItem *self,
    bool value) {
  self->m_visible = value;
}

//  reads the data member int ScatterChartItem::m_markerShape
extern "C" Q_DECL_EXPORT
int ritual_get_16ScatterChartItem13m_markerShape(ScatterChartItem *self) {
  return self->m_markerShape;
}

//  writes the data member int ScatterChartItem::m_markerShape
extern "C" Q_DECL_EXPORT
void ritual_set_16ScatterChartItem13m_markerShape(
    ScatterChartItem *self,
    int value) {
  self->m_markerShape = value;
}

//  reads the data member QRectF ScatterChartItem::m_rect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_16ScatterChartItem6m_rect(ScatterChartItem *self) {
  return &self->m_rect;
}

//  writes the data member QRectF ScatterChartItem::m_rect
extern "C" Q_DECL_EXPORT
void ritual_set_16ScatterChartItem6m_rect(
    ScatterChartItem *self,
    const QRectF *value) {
  self->m_rect = *value;
}

//  reads the data member bool ScatterChartItem::m_pointsVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_16ScatterChartItem15m_pointsVisible(ScatterChartItem *self) {
  return self->m_pointsVisible;
}

//  writes the data member bool ScatterChartItem::m_pointsVisible
extern "C" Q_DECL_EXPORT
void ritual_set_16ScatterChartItem15m_pointsVisible(
    ScatterChartItem *self,
    bool value) {
  self->m_pointsVisible = value;
}

//  reads the data member bool ScatterChartItem::m_pointLabelsVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_16ScatterChartItem20m_pointLabelsVisible(
    ScatterChartItem *self) {
  return self->m_pointLabelsVisible;
}

//  writes the data member bool ScatterChartItem::m_pointLabelsVisible
extern "C" Q_DECL_EXPORT
void ritual_set_16ScatterChartItem20m_pointLabelsVisible(
    ScatterChartItem *self,
    bool value) {
  self->m_pointLabelsVisible = value;
}

//  reads the data member qreal ScatterChartItem::m_markerSize
extern "C" Q_DECL_EXPORT
qreal ritual_get_16ScatterChartItem12m_markerSize(ScatterChartItem *self) {
  return self->m_markerSize;
}

//  writes the data member qreal ScatterChartItem::m_markerSize
extern "C" Q_DECL_EXPORT
void ritual_set_16ScatterChartItem12m_markerSize(
    ScatterChartItem *self,
    qreal value) {
  self->m_markerSize = value;
}

//  reads the data member QString ScatterChartItem::m_pointLabelsFormat
extern "C" Q_DECL_EXPORT
QString *ritual_get_16ScatterChartItem19m_pointLabelsFormat(
    ScatterChartItem *self) {
  return new QString(self->m_pointLabelsFormat);
}

//  writes the data member QString ScatterChartItem::m_pointLabelsFormat
extern "C" Q_DECL_EXPORT
void ritual_set_16ScatterChartItem19m_pointLabelsFormat(
    ScatterChartItem *self,
    const QString *value) {
  self->m_pointLabelsFormat = *value;
}

//  reads the data member QFont ScatterChartItem::m_pointLabelsFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_16ScatterChartItem17m_pointLabelsFont(
    ScatterChartItem *self) {
  return &self->m_pointLabelsFont;
}

//  writes the data member QFont ScatterChartItem::m_pointLabelsFont
extern "C" Q_DECL_EXPORT
void ritual_set_16ScatterChartItem17m_pointLabelsFont(
    ScatterChartItem *self,
    const QFont *value) {
  self->m_pointLabelsFont = *value;
}

//  reads the data member QColor ScatterChartItem::m_pointLabelsColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_16ScatterChartItem18m_pointLabelsColor(
    ScatterChartItem *self) {
  return &self->m_pointLabelsColor;
}

//  writes the data member QColor ScatterChartItem::m_pointLabelsColor
extern "C" Q_DECL_EXPORT
void ritual_set_16ScatterChartItem18m_pointLabelsColor(
    ScatterChartItem *self,
    const QColor *value) {
  self->m_pointLabelsColor = *value;
}

//  reads the data member bool ScatterChartItem::m_pointLabelsClipping
extern "C" Q_DECL_EXPORT
bool ritual_get_16ScatterChartItem21m_pointLabelsClipping(
    ScatterChartItem *self) {
  return self->m_pointLabelsClipping;
}

//  writes the data member bool ScatterChartItem::m_pointLabelsClipping
extern "C" Q_DECL_EXPORT
void ritual_set_16ScatterChartItem21m_pointLabelsClipping(
    ScatterChartItem *self,
    bool value) {
  self->m_pointLabelsClipping = value;
}

//  reads the data member QPointF ScatterChartItem::m_lastHoveredPoint
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_16ScatterChartItem18m_lastHoveredPoint(
    ScatterChartItem *self) {
  return &self->m_lastHoveredPoint;
}

//  writes the data member QPointF ScatterChartItem::m_lastHoveredPoint
extern "C" Q_DECL_EXPORT
void ritual_set_16ScatterChartItem18m_lastHoveredPoint(
    ScatterChartItem *self,
    const QPointF *value) {
  self->m_lastHoveredPoint = *value;
}

//  reads the data member QPointF ScatterChartItem::m_lastMousePos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_16ScatterChartItem14m_lastMousePos(
    ScatterChartItem *self) {
  return &self->m_lastMousePos;
}

//  writes the data member QPointF ScatterChartItem::m_lastMousePos
extern "C" Q_DECL_EXPORT
void ritual_set_16ScatterChartItem14m_lastMousePos(
    ScatterChartItem *self,
    const QPointF *value) {
  self->m_lastMousePos = *value;
}

//  reads the data member bool ScatterChartItem::m_mousePressed
extern "C" Q_DECL_EXPORT
bool ritual_get_16ScatterChartItem14m_mousePressed(ScatterChartItem *self) {
  return self->m_mousePressed;
}

//  writes the data member bool ScatterChartItem::m_mousePressed
extern "C" Q_DECL_EXPORT
void ritual_set_16ScatterChartItem14m_mousePressed(
    ScatterChartItem *self,
    bool value) {
  self->m_mousePressed = value;
}

#endif  // QT_CONFIG(charts_scatter_chart)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(charts_scatter_chart)

//  reads the data member QHash<QGraphicsItem *, QPointF>
//      ScatterChartItem::m_markerMap
extern "C" Q_DECL_EXPORT
QHash<QGraphicsItem *, QPointF> *ritual_get_16ScatterChartItem11m_markerMap(
    ScatterChartItem *self) {
  return &self->m_markerMap;
}

//  writes the data member QHash<QGraphicsItem *, QPointF>
//      ScatterChartItem::m_markerMap
extern "C" Q_DECL_EXPORT
void ritual_set_16ScatterChartItem11m_markerMap(
    ScatterChartItem *self,
    const QHash<QGraphicsItem *, QPointF> *value) {
  self->m_markerMap = *value;
}

#endif  // QT_CONFIG(charts_scatter_chart)
