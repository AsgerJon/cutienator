//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/splinechartitem_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/qchartglobal.h>
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_spline_chart)
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/splinechartitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtGui/qpainterpath.h>
#include <QtCore/qpoint.h>
#include <QtCore/qlist.h>
#include <QtCore/QList>

//  Only a class built on SplineChartItem may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnSplineChartItem : SplineChartItem {
  using SplineChartItem::updateGeometry;
  using SplineChartItem::mousePressEvent;
  using SplineChartItem::hoverEnterEvent;
  using SplineChartItem::hoverMoveEvent;
  using SplineChartItem::hoverLeaveEvent;
  using SplineChartItem::mouseReleaseEvent;
  using SplineChartItem::mouseDoubleClickEvent;
};

//  const QMetaObject *SplineChartItem::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK15SplineChartItem10metaObjectEv(
    const SplineChartItem *self) {
  return self->metaObject();
}

//  void *SplineChartItem::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15SplineChartItem11qt_metacastEPKc(
    SplineChartItem *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int SplineChartItem::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN15SplineChartItem11qt_metacallEN11QMetaObject4CallEiPPv(
    SplineChartItem *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString SplineChartItem::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15SplineChartItem2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(SplineChartItem::tr(s, c, n));
}

//  SplineChartItem::SplineChartItem(QSplineSeries *series, QGraphicsItem
//      *item)
extern "C" Q_DECL_EXPORT
SplineChartItem *ritual_ZN15SplineChartItemC1EP13QSplineSeriesP13QGraphicsItem(
    QSplineSeries *series,
    QGraphicsItem *item) {
  return new SplineChartItem(series, item);
}

//  QRectF SplineChartItem::boundingRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK15SplineChartItem12boundingRectEv(
    const SplineChartItem *self) {
  return new QRectF(self->boundingRect());
}

//  void SplineChartItem::paint(QPainter *painter, const
//      QStyleOptionGraphicsItem *option, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN15SplineChartItem5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget(
    SplineChartItem *self,
    QPainter *painter,
    const QStyleOptionGraphicsItem *option,
    QWidget *widget) {
  self->paint(painter, option, widget);
}

//  QPainterPath SplineChartItem::shape() const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_ZNK15SplineChartItem5shapeEv(
    const SplineChartItem *self) {
  return new QPainterPath(self->shape());
}

//  void SplineChartItem::setControlGeometryPoints(const QList<QPointF>
//      &points)
extern "C" Q_DECL_EXPORT
void ritual_ZN15SplineChartItem24setControlGeometryPointsERK5QListI7QPointFE(
    SplineChartItem *self,
    const QList<QPointF> *points) {
  self->setControlGeometryPoints(*points);
}

//  QList<QPointF> SplineChartItem::controlGeometryPoints() const
extern "C" Q_DECL_EXPORT
QList<QPointF> *ritual_ZNK15SplineChartItem21controlGeometryPointsEv(
    const SplineChartItem *self) {
  return new QList<QPointF>(self->controlGeometryPoints());
}

//  void SplineChartItem::setAnimation(SplineAnimation *animation)
extern "C" Q_DECL_EXPORT
void ritual_ZN15SplineChartItem12setAnimationEP15SplineAnimation(
    SplineChartItem *self,
    SplineAnimation *animation) {
  self->setAnimation(animation);
}

//  ChartAnimation *SplineChartItem::animation() const
extern "C" Q_DECL_EXPORT
ChartAnimation *ritual_ZNK15SplineChartItem9animationEv(
    const SplineChartItem *self) {
  return self->animation();
}

//  void SplineChartItem::handleSeriesUpdated()
extern "C" Q_DECL_EXPORT
void ritual_ZN15SplineChartItem19handleSeriesUpdatedEv(
    SplineChartItem *self) {
  self->handleSeriesUpdated();
}

//  void SplineChartItem::updateGeometry()
extern "C" Q_DECL_EXPORT
void ritual_ZN15SplineChartItem14updateGeometryEv(SplineChartItem *self) {
  self->updateGeometry();
}

//  QList<QPointF> SplineChartItem::calculateControlPoints(const
//      QList<QPointF> &points)
extern "C" Q_DECL_EXPORT
QList<QPointF> *ritual_ZN15SplineChartItem22calculateControlPointsERK5QListI7QPointFE(
    SplineChartItem *self,
    const QList<QPointF> *points) {
  return new QList<QPointF>(self->calculateControlPoints(*points));
}

//  QList<qreal> SplineChartItem::firstControlPoints(const QList<qreal>
//      &list)
extern "C" Q_DECL_EXPORT
QList<qreal> *ritual_ZN15SplineChartItem18firstControlPointsERK5QListIdE(
    SplineChartItem *self,
    const QList<qreal> *list) {
  return new QList<qreal>(self->firstControlPoints(*list));
}

//  void SplineChartItem::updateChart(const QList<QPointF> &oldPoints, const
//      QList<QPointF> &newPoints, int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN15SplineChartItem11updateChartERK5QListI7QPointFES4_i(
    SplineChartItem *self,
    const QList<QPointF> *oldPoints,
    const QList<QPointF> *newPoints,
    int index) {
  self->updateChart(*oldPoints, *newPoints, index);
}

//  void SplineChartItem::mousePressEvent(QGraphicsSceneMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15SplineChartItem15mousePressEventEP24QGraphicsSceneMouseEvent(
    SplineChartItem *self,
    QGraphicsSceneMouseEvent *event) {
  self->mousePressEvent(event);
}

//  void SplineChartItem::hoverEnterEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15SplineChartItem15hoverEnterEventEP24QGraphicsSceneHoverEvent(
    SplineChartItem *self,
    QGraphicsSceneHoverEvent *event) {
  self->hoverEnterEvent(event);
}

//  void SplineChartItem::hoverMoveEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15SplineChartItem14hoverMoveEventEP24QGraphicsSceneHoverEvent(
    SplineChartItem *self,
    QGraphicsSceneHoverEvent *event) {
  self->hoverMoveEvent(event);
}

//  void SplineChartItem::hoverLeaveEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15SplineChartItem15hoverLeaveEventEP24QGraphicsSceneHoverEvent(
    SplineChartItem *self,
    QGraphicsSceneHoverEvent *event) {
  self->hoverLeaveEvent(event);
}

//  void SplineChartItem::mouseReleaseEvent(QGraphicsSceneMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15SplineChartItem17mouseReleaseEventEP24QGraphicsSceneMouseEvent(
    SplineChartItem *self,
    QGraphicsSceneMouseEvent *event) {
  self->mouseReleaseEvent(event);
}

//  void SplineChartItem::mouseDoubleClickEvent(QGraphicsSceneMouseEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15SplineChartItem21mouseDoubleClickEventEP24QGraphicsSceneMouseEvent(
    SplineChartItem *self,
    QGraphicsSceneMouseEvent *event) {
  self->mouseDoubleClickEvent(event);
}

//  QRectF SplineChartItem::boundingRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK15SplineChartItem12boundingRectEv(
    const SplineChartItem *self) {
  return new QRectF(self->SplineChartItem::boundingRect());
}

//  void SplineChartItem::paint(QPainter *painter, const
//      QStyleOptionGraphicsItem *option, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15SplineChartItem5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget(
    SplineChartItem *self,
    QPainter *painter,
    const QStyleOptionGraphicsItem *option,
    QWidget *widget) {
  self->SplineChartItem::paint(painter, option, widget);
}

//  QPainterPath SplineChartItem::shape() const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_own_ZNK15SplineChartItem5shapeEv(
    const SplineChartItem *self) {
  return new QPainterPath(self->SplineChartItem::shape());
}

//  ChartAnimation *SplineChartItem::animation() const
extern "C" Q_DECL_EXPORT
ChartAnimation *ritual_own_ZNK15SplineChartItem9animationEv(
    const SplineChartItem *self) {
  return self->SplineChartItem::animation();
}

//  void SplineChartItem::handleSeriesUpdated()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15SplineChartItem19handleSeriesUpdatedEv(
    SplineChartItem *self) {
  self->SplineChartItem::handleSeriesUpdated();
}

//  void SplineChartItem::updateGeometry()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15SplineChartItem14updateGeometryEv(
    SplineChartItem *self) {
  static_cast<OwnSplineChartItem *>(self)->OwnSplineChartItem::updateGeometry();
}

//  void SplineChartItem::mousePressEvent(QGraphicsSceneMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15SplineChartItem15mousePressEventEP24QGraphicsSceneMouseEvent(
    SplineChartItem *self,
    QGraphicsSceneMouseEvent *event) {
  static_cast<OwnSplineChartItem *>(self)->OwnSplineChartItem::mousePressEvent(
      event);
}

//  void SplineChartItem::hoverEnterEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15SplineChartItem15hoverEnterEventEP24QGraphicsSceneHoverEvent(
    SplineChartItem *self,
    QGraphicsSceneHoverEvent *event) {
  static_cast<OwnSplineChartItem *>(self)->OwnSplineChartItem::hoverEnterEvent(
      event);
}

//  void SplineChartItem::hoverMoveEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15SplineChartItem14hoverMoveEventEP24QGraphicsSceneHoverEvent(
    SplineChartItem *self,
    QGraphicsSceneHoverEvent *event) {
  static_cast<OwnSplineChartItem *>(self)->OwnSplineChartItem::hoverMoveEvent(
      event);
}

//  void SplineChartItem::hoverLeaveEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15SplineChartItem15hoverLeaveEventEP24QGraphicsSceneHoverEvent(
    SplineChartItem *self,
    QGraphicsSceneHoverEvent *event) {
  static_cast<OwnSplineChartItem *>(self)->OwnSplineChartItem::hoverLeaveEvent(
      event);
}

//  void SplineChartItem::mouseReleaseEvent(QGraphicsSceneMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15SplineChartItem17mouseReleaseEventEP24QGraphicsSceneMouseEvent(
    SplineChartItem *self,
    QGraphicsSceneMouseEvent *event) {
  static_cast<OwnSplineChartItem *>(self)->OwnSplineChartItem::mouseReleaseEvent(
      event);
}

//  void SplineChartItem::mouseDoubleClickEvent(QGraphicsSceneMouseEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15SplineChartItem21mouseDoubleClickEventEP24QGraphicsSceneMouseEvent(
    SplineChartItem *self,
    QGraphicsSceneMouseEvent *event) {
  static_cast<OwnSplineChartItem *>(self)->OwnSplineChartItem::mouseDoubleClickEvent(
      event);
}

//  a QList<qreal> a ritual of SplineChartItem gave
extern "C" Q_DECL_EXPORT
void ritual_drop_SplineChartItem__QList_qreal(QList<qreal> *self) {
  delete self;
}

#endif  // QT_CONFIG(charts_spline_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_spline_chart)
#include <QtGui/qpen.h>
#include <QtGui/qfont.h>
#include <QtGui/qcolor.h>

//  reads the data member QSplineSeries * SplineChartItem::m_series
extern "C" Q_DECL_EXPORT
QSplineSeries *ritual_get_15SplineChartItem8m_series(SplineChartItem *self) {
  return self->m_series;
}

//  writes the data member QSplineSeries * SplineChartItem::m_series
extern "C" Q_DECL_EXPORT
void ritual_set_15SplineChartItem8m_series(
    SplineChartItem *self,
    QSplineSeries *value) {
  self->m_series = value;
}

//  reads the data member QPainterPath SplineChartItem::m_path
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_15SplineChartItem6m_path(SplineChartItem *self) {
  return &self->m_path;
}

//  writes the data member QPainterPath SplineChartItem::m_path
extern "C" Q_DECL_EXPORT
void ritual_set_15SplineChartItem6m_path(
    SplineChartItem *self,
    const QPainterPath *value) {
  self->m_path = *value;
}

//  reads the data member QPainterPath SplineChartItem::m_pathPolarRight
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_15SplineChartItem16m_pathPolarRight(
    SplineChartItem *self) {
  return &self->m_pathPolarRight;
}

//  writes the data member QPainterPath SplineChartItem::m_pathPolarRight
extern "C" Q_DECL_EXPORT
void ritual_set_15SplineChartItem16m_pathPolarRight(
    SplineChartItem *self,
    const QPainterPath *value) {
  self->m_pathPolarRight = *value;
}

//  reads the data member QPainterPath SplineChartItem::m_pathPolarLeft
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_15SplineChartItem15m_pathPolarLeft(
    SplineChartItem *self) {
  return &self->m_pathPolarLeft;
}

//  writes the data member QPainterPath SplineChartItem::m_pathPolarLeft
extern "C" Q_DECL_EXPORT
void ritual_set_15SplineChartItem15m_pathPolarLeft(
    SplineChartItem *self,
    const QPainterPath *value) {
  self->m_pathPolarLeft = *value;
}

//  reads the data member QPainterPath SplineChartItem::m_fullPath
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_15SplineChartItem10m_fullPath(
    SplineChartItem *self) {
  return &self->m_fullPath;
}

//  writes the data member QPainterPath SplineChartItem::m_fullPath
extern "C" Q_DECL_EXPORT
void ritual_set_15SplineChartItem10m_fullPath(
    SplineChartItem *self,
    const QPainterPath *value) {
  self->m_fullPath = *value;
}

//  reads the data member QRectF SplineChartItem::m_rect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_15SplineChartItem6m_rect(SplineChartItem *self) {
  return &self->m_rect;
}

//  writes the data member QRectF SplineChartItem::m_rect
extern "C" Q_DECL_EXPORT
void ritual_set_15SplineChartItem6m_rect(
    SplineChartItem *self,
    const QRectF *value) {
  self->m_rect = *value;
}

//  reads the data member QPen SplineChartItem::m_linePen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_15SplineChartItem9m_linePen(SplineChartItem *self) {
  return &self->m_linePen;
}

//  writes the data member QPen SplineChartItem::m_linePen
extern "C" Q_DECL_EXPORT
void ritual_set_15SplineChartItem9m_linePen(
    SplineChartItem *self,
    const QPen *value) {
  self->m_linePen = *value;
}

//  reads the data member QPen SplineChartItem::m_pointPen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_15SplineChartItem10m_pointPen(SplineChartItem *self) {
  return &self->m_pointPen;
}

//  writes the data member QPen SplineChartItem::m_pointPen
extern "C" Q_DECL_EXPORT
void ritual_set_15SplineChartItem10m_pointPen(
    SplineChartItem *self,
    const QPen *value) {
  self->m_pointPen = *value;
}

//  reads the data member bool SplineChartItem::m_pointsVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_15SplineChartItem15m_pointsVisible(SplineChartItem *self) {
  return self->m_pointsVisible;
}

//  writes the data member bool SplineChartItem::m_pointsVisible
extern "C" Q_DECL_EXPORT
void ritual_set_15SplineChartItem15m_pointsVisible(
    SplineChartItem *self,
    bool value) {
  self->m_pointsVisible = value;
}

//  reads the data member QList<QPointF> SplineChartItem::m_controlPoints
extern "C" Q_DECL_EXPORT
QList<QPointF> *ritual_get_15SplineChartItem15m_controlPoints(
    SplineChartItem *self) {
  return &self->m_controlPoints;
}

//  writes the data member QList<QPointF> SplineChartItem::m_controlPoints
extern "C" Q_DECL_EXPORT
void ritual_set_15SplineChartItem15m_controlPoints(
    SplineChartItem *self,
    const QList<QPointF> *value) {
  self->m_controlPoints = *value;
}

//  reads the data member QList<QPointF> SplineChartItem::m_visiblePoints
extern "C" Q_DECL_EXPORT
QList<QPointF> *ritual_get_15SplineChartItem15m_visiblePoints(
    SplineChartItem *self) {
  return &self->m_visiblePoints;
}

//  writes the data member QList<QPointF> SplineChartItem::m_visiblePoints
extern "C" Q_DECL_EXPORT
void ritual_set_15SplineChartItem15m_visiblePoints(
    SplineChartItem *self,
    const QList<QPointF> *value) {
  self->m_visiblePoints = *value;
}

//  reads the data member SplineAnimation * SplineChartItem::m_animation
extern "C" Q_DECL_EXPORT
SplineAnimation *ritual_get_15SplineChartItem11m_animation(
    SplineChartItem *self) {
  return self->m_animation;
}

//  writes the data member SplineAnimation * SplineChartItem::m_animation
extern "C" Q_DECL_EXPORT
void ritual_set_15SplineChartItem11m_animation(
    SplineChartItem *self,
    SplineAnimation *value) {
  self->m_animation = value;
}

//  reads the data member bool SplineChartItem::m_pointLabelsVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_15SplineChartItem20m_pointLabelsVisible(
    SplineChartItem *self) {
  return self->m_pointLabelsVisible;
}

//  writes the data member bool SplineChartItem::m_pointLabelsVisible
extern "C" Q_DECL_EXPORT
void ritual_set_15SplineChartItem20m_pointLabelsVisible(
    SplineChartItem *self,
    bool value) {
  self->m_pointLabelsVisible = value;
}

//  reads the data member qreal SplineChartItem::m_markerSize
extern "C" Q_DECL_EXPORT
qreal ritual_get_15SplineChartItem12m_markerSize(SplineChartItem *self) {
  return self->m_markerSize;
}

//  writes the data member qreal SplineChartItem::m_markerSize
extern "C" Q_DECL_EXPORT
void ritual_set_15SplineChartItem12m_markerSize(
    SplineChartItem *self,
    qreal value) {
  self->m_markerSize = value;
}

//  reads the data member QString SplineChartItem::m_pointLabelsFormat
extern "C" Q_DECL_EXPORT
QString *ritual_get_15SplineChartItem19m_pointLabelsFormat(
    SplineChartItem *self) {
  return new QString(self->m_pointLabelsFormat);
}

//  writes the data member QString SplineChartItem::m_pointLabelsFormat
extern "C" Q_DECL_EXPORT
void ritual_set_15SplineChartItem19m_pointLabelsFormat(
    SplineChartItem *self,
    const QString *value) {
  self->m_pointLabelsFormat = *value;
}

//  reads the data member QFont SplineChartItem::m_pointLabelsFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_15SplineChartItem17m_pointLabelsFont(
    SplineChartItem *self) {
  return &self->m_pointLabelsFont;
}

//  writes the data member QFont SplineChartItem::m_pointLabelsFont
extern "C" Q_DECL_EXPORT
void ritual_set_15SplineChartItem17m_pointLabelsFont(
    SplineChartItem *self,
    const QFont *value) {
  self->m_pointLabelsFont = *value;
}

//  reads the data member QColor SplineChartItem::m_pointLabelsColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_15SplineChartItem18m_pointLabelsColor(
    SplineChartItem *self) {
  return &self->m_pointLabelsColor;
}

//  writes the data member QColor SplineChartItem::m_pointLabelsColor
extern "C" Q_DECL_EXPORT
void ritual_set_15SplineChartItem18m_pointLabelsColor(
    SplineChartItem *self,
    const QColor *value) {
  self->m_pointLabelsColor = *value;
}

//  reads the data member bool SplineChartItem::m_pointLabelsClipping
extern "C" Q_DECL_EXPORT
bool ritual_get_15SplineChartItem21m_pointLabelsClipping(
    SplineChartItem *self) {
  return self->m_pointLabelsClipping;
}

//  writes the data member bool SplineChartItem::m_pointLabelsClipping
extern "C" Q_DECL_EXPORT
void ritual_set_15SplineChartItem21m_pointLabelsClipping(
    SplineChartItem *self,
    bool value) {
  self->m_pointLabelsClipping = value;
}

//  reads the data member QPointF SplineChartItem::m_lastMousePos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_15SplineChartItem14m_lastMousePos(
    SplineChartItem *self) {
  return &self->m_lastMousePos;
}

//  writes the data member QPointF SplineChartItem::m_lastMousePos
extern "C" Q_DECL_EXPORT
void ritual_set_15SplineChartItem14m_lastMousePos(
    SplineChartItem *self,
    const QPointF *value) {
  self->m_lastMousePos = *value;
}

//  reads the data member QPointF SplineChartItem::m_lastHoveredMatchedPos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_15SplineChartItem23m_lastHoveredMatchedPos(
    SplineChartItem *self) {
  return &self->m_lastHoveredMatchedPos;
}

//  writes the data member QPointF SplineChartItem::m_lastHoveredMatchedPos
extern "C" Q_DECL_EXPORT
void ritual_set_15SplineChartItem23m_lastHoveredMatchedPos(
    SplineChartItem *self,
    const QPointF *value) {
  self->m_lastHoveredMatchedPos = *value;
}

//  reads the data member bool SplineChartItem::m_mousePressed
extern "C" Q_DECL_EXPORT
bool ritual_get_15SplineChartItem14m_mousePressed(SplineChartItem *self) {
  return self->m_mousePressed;
}

//  writes the data member bool SplineChartItem::m_mousePressed
extern "C" Q_DECL_EXPORT
void ritual_set_15SplineChartItem14m_mousePressed(
    SplineChartItem *self,
    bool value) {
  self->m_mousePressed = value;
}

#endif  // QT_CONFIG(charts_spline_chart)
