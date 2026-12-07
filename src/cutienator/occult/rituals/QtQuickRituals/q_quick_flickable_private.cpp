//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickflickable_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickflickable_p.h>
#include <QtQuick/private/qquickflickable_p_p.h>
#include <QtQuick/private/qquickitemchangelistener_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <QtGui/qvectornd.h>

//  QQuickFlickable *QQuickFlickablePrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickFlickable *ritual_ZN22QQuickFlickablePrivate6q_funcEv(
    QQuickFlickablePrivate *self) {
  return self->q_func();
}

//  const QQuickFlickable *QQuickFlickablePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickFlickable *ritual_ZNK22QQuickFlickablePrivate6q_funcEv(
    const QQuickFlickablePrivate *self) {
  return self->q_func();
}

//  QQuickFlickablePrivate *QQuickFlickablePrivate::get(QQuickFlickable *o)
extern "C" Q_DECL_EXPORT
QQuickFlickablePrivate *ritual_ZN22QQuickFlickablePrivate3getEP15QQuickFlickable(
    QQuickFlickable *o) {
  return QQuickFlickablePrivate::get(o);
}

//  QQuickFlickablePrivate::QQuickFlickablePrivate()
extern "C" Q_DECL_EXPORT
QQuickFlickablePrivate *ritual_ZN22QQuickFlickablePrivateC1Ev() {
  return new QQuickFlickablePrivate();
}

//  void QQuickFlickablePrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate4initEv(QQuickFlickablePrivate *self) {
  self->init();
}

//  bool QQuickFlickablePrivate::flickX(QEvent::Type eventType, qreal
//      velocity)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QQuickFlickablePrivate6flickXEN6QEvent4TypeEd(
    QQuickFlickablePrivate *self,
    QEvent::Type eventType,
    qreal velocity) {
  return self->flickX(eventType, velocity);
}

//  bool QQuickFlickablePrivate::flickY(QEvent::Type eventType, qreal
//      velocity)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QQuickFlickablePrivate6flickYEN6QEvent4TypeEd(
    QQuickFlickablePrivate *self,
    QEvent::Type eventType,
    qreal velocity) {
  return self->flickY(eventType, velocity);
}

//  bool QQuickFlickablePrivate::flick(AxisData &data, qreal minExtent, qreal
//      maxExtent, qreal vSize, QQuickTimeLineCallback::Callback
//      fixupCallback, QEvent::Type eventType, qreal velocity)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QQuickFlickablePrivate5flickERNS_8AxisDataEdddPFvPvEN6QEvent4TypeEd(
    QQuickFlickablePrivate *self,
    QQuickFlickablePrivate::AxisData *data,
    qreal minExtent,
    qreal maxExtent,
    qreal vSize,
    void *fixupCallback,
    QEvent::Type eventType,
    qreal velocity) {
  return self->flick(
      *data,
      minExtent,
      maxExtent,
      vSize,
      reinterpret_cast<QQuickTimeLineCallback::Callback>(fixupCallback),
      eventType,
      velocity);
}

//  void QQuickFlickablePrivate::flickingStarted(bool flickingH, bool
//      flickingV)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate15flickingStartedEbb(
    QQuickFlickablePrivate *self,
    bool flickingH,
    bool flickingV) {
  self->flickingStarted(flickingH, flickingV);
}

//  void QQuickFlickablePrivate::fixupX()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate6fixupXEv(
    QQuickFlickablePrivate *self) {
  self->fixupX();
}

//  void QQuickFlickablePrivate::fixupY()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate6fixupYEv(
    QQuickFlickablePrivate *self) {
  self->fixupY();
}

//  void QQuickFlickablePrivate::fixup(AxisData &data, qreal minExtent, qreal
//      maxExtent)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate5fixupERNS_8AxisDataEdd(
    QQuickFlickablePrivate *self,
    QQuickFlickablePrivate::AxisData *data,
    qreal minExtent,
    qreal maxExtent) {
  self->fixup(*data, minExtent, maxExtent);
}

//  void QQuickFlickablePrivate::adjustContentPos(AxisData &data, qreal
//      toPos)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate16adjustContentPosERNS_8AxisDataEd(
    QQuickFlickablePrivate *self,
    QQuickFlickablePrivate::AxisData *data,
    qreal toPos) {
  self->adjustContentPos(*data, toPos);
}

//  void QQuickFlickablePrivate::resetTimeline(AxisData &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate13resetTimelineERNS_8AxisDataE(
    QQuickFlickablePrivate *self,
    QQuickFlickablePrivate::AxisData *data) {
  self->resetTimeline(*data);
}

//  void QQuickFlickablePrivate::clearTimeline()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate13clearTimelineEv(
    QQuickFlickablePrivate *self) {
  self->clearTimeline();
}

//  void QQuickFlickablePrivate::updateBeginningEnd()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate18updateBeginningEndEv(
    QQuickFlickablePrivate *self) {
  self->updateBeginningEnd();
}

//  bool QQuickFlickablePrivate::isInnermostPressDelay(QQuickItem *item)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QQuickFlickablePrivate21isInnermostPressDelayEP10QQuickItem(
    const QQuickFlickablePrivate *self,
    QQuickItem *item) {
  return self->isInnermostPressDelay(item);
}

//  void QQuickFlickablePrivate::captureDelayedPress(QQuickItem *item,
//      QPointerEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate19captureDelayedPressEP10QQuickItemP13QPointerEvent(
    QQuickFlickablePrivate *self,
    QQuickItem *item,
    QPointerEvent *event) {
  self->captureDelayedPress(item, event);
}

//  void QQuickFlickablePrivate::clearDelayedPress()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate17clearDelayedPressEv(
    QQuickFlickablePrivate *self) {
  self->clearDelayedPress();
}

//  void QQuickFlickablePrivate::replayDelayedPress()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate18replayDelayedPressEv(
    QQuickFlickablePrivate *self) {
  self->replayDelayedPress();
}

//  void QQuickFlickablePrivate::setViewportX(qreal x)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate12setViewportXEd(
    QQuickFlickablePrivate *self,
    qreal x) {
  self->setViewportX(x);
}

//  void QQuickFlickablePrivate::setViewportY(qreal y)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate12setViewportYEd(
    QQuickFlickablePrivate *self,
    qreal y) {
  self->setViewportY(y);
}

//  qreal QQuickFlickablePrivate::overShootDistance(qreal velocity) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK22QQuickFlickablePrivate17overShootDistanceEd(
    const QQuickFlickablePrivate *self,
    qreal velocity) {
  return self->overShootDistance(velocity);
}

//  void QQuickFlickablePrivate::itemGeometryChanged(QQuickItem *a0,
//      QQuickGeometryChange a1, const QRectF &a2)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate19itemGeometryChangedEP10QQuickItem20QQuickGeometryChangeRK6QRectF(
    QQuickFlickablePrivate *self,
    QQuickItem *a0,
    const QQuickGeometryChange *a1,
    const QRectF *a2) {
  self->itemGeometryChanged(a0, *a1, *a2);
}

//  void QQuickFlickablePrivate::draggingStarting()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate16draggingStartingEv(
    QQuickFlickablePrivate *self) {
  self->draggingStarting();
}

//  void QQuickFlickablePrivate::draggingEnding()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate14draggingEndingEv(
    QQuickFlickablePrivate *self) {
  self->draggingEnding();
}

//  bool QQuickFlickablePrivate::isViewMoving() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QQuickFlickablePrivate12isViewMovingEv(
    const QQuickFlickablePrivate *self) {
  return self->isViewMoving();
}

//  void QQuickFlickablePrivate::cancelInteraction()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate17cancelInteractionEv(
    QQuickFlickablePrivate *self) {
  self->cancelInteraction();
}

//  void QQuickFlickablePrivate::addPointerHandler(QQuickPointerHandler *h)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate17addPointerHandlerEP20QQuickPointerHandler(
    QQuickFlickablePrivate *self,
    QQuickPointerHandler *h) {
  self->addPointerHandler(h);
}

//  bool QQuickFlickablePrivate::wantsPointerEvent(const QPointerEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QQuickFlickablePrivate17wantsPointerEventEPK13QPointerEvent(
    QQuickFlickablePrivate *self,
    const QPointerEvent *a0) {
  return self->wantsPointerEvent(a0);
}

//  void QQuickFlickablePrivate::fixupY_callback(void *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate15fixupY_callbackEPv(void *a0) {
  QQuickFlickablePrivate::fixupY_callback(a0);
}

//  void QQuickFlickablePrivate::fixupX_callback(void *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate15fixupX_callbackEPv(void *a0) {
  QQuickFlickablePrivate::fixupX_callback(a0);
}

//  void QQuickFlickablePrivate::updateVelocity()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate14updateVelocityEv(
    QQuickFlickablePrivate *self) {
  self->updateVelocity();
}

//  void QQuickFlickablePrivate::viewportAxisMoved(AxisData &data, qreal
//      minExtent, qreal maxExtent, QQuickTimeLineCallback::Callback
//      fixupCallback)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate17viewportAxisMovedERNS_8AxisDataEddPFvPvE(
    QQuickFlickablePrivate *self,
    QQuickFlickablePrivate::AxisData *data,
    qreal minExtent,
    qreal maxExtent,
    void *fixupCallback) {
  self->viewportAxisMoved(
      *data,
      minExtent,
      maxExtent,
      reinterpret_cast<QQuickTimeLineCallback::Callback>(fixupCallback));
}

//  void QQuickFlickablePrivate::handlePressEvent(QPointerEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate16handlePressEventEP13QPointerEvent(
    QQuickFlickablePrivate *self,
    QPointerEvent *a0) {
  self->handlePressEvent(a0);
}

//  void QQuickFlickablePrivate::handleMoveEvent(QPointerEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate15handleMoveEventEP13QPointerEvent(
    QQuickFlickablePrivate *self,
    QPointerEvent *a0) {
  self->handleMoveEvent(a0);
}

//  void QQuickFlickablePrivate::handleReleaseEvent(QPointerEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate18handleReleaseEventEP13QPointerEvent(
    QQuickFlickablePrivate *self,
    QPointerEvent *a0) {
  self->handleReleaseEvent(a0);
}

//  bool QQuickFlickablePrivate::buttonsAccepted(const QSinglePointEvent
//      *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QQuickFlickablePrivate15buttonsAcceptedEPK17QSinglePointEvent(
    QQuickFlickablePrivate *self,
    const QSinglePointEvent *event) {
  return self->buttonsAccepted(event);
}

//  void QQuickFlickablePrivate::maybeBeginDrag(qint64 currentTimestamp,
//      const QPointF &pressPosn, Qt::MouseButtons buttons)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate14maybeBeginDragExRK7QPointF6QFlagsIN2Qt11MouseButtonEE(
    QQuickFlickablePrivate *self,
    qint64 currentTimestamp,
    const QPointF *pressPosn,
    int buttons) {
  self->maybeBeginDrag(
      currentTimestamp,
      *pressPosn,
      QFlags<Qt::MouseButton>::fromInt(buttons));
}

//  void QQuickFlickablePrivate::drag(qint64 currentTimestamp, QEvent::Type
//      eventType, const QPointF &localPos, const QVector2D &deltas, bool
//      overThreshold, bool momentum, bool velocitySensitiveOverBounds, const
//      QVector2D &velocity)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate4dragExN6QEvent4TypeERK7QPointFRK9QVector2DbbbS7_(
    QQuickFlickablePrivate *self,
    qint64 currentTimestamp,
    QEvent::Type eventType,
    const QPointF *localPos,
    const QVector2D *deltas,
    bool overThreshold,
    bool momentum,
    bool velocitySensitiveOverBounds,
    const QVector2D *velocity) {
  self->drag(
      currentTimestamp,
      eventType,
      *localPos,
      *deltas,
      overThreshold,
      momentum,
      velocitySensitiveOverBounds,
      *velocity);
}

//  QVector2D QQuickFlickablePrivate::firstPointLocalVelocity(QPointerEvent
//      *event)
extern "C" Q_DECL_EXPORT
QVector2D *ritual_ZN22QQuickFlickablePrivate23firstPointLocalVelocityEP13QPointerEvent(
    QQuickFlickablePrivate *self,
    QPointerEvent *event) {
  return new QVector2D(self->firstPointLocalVelocity(event));
}

//  qint64 QQuickFlickablePrivate::computeCurrentTime(QInputEvent *event)
//      const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK22QQuickFlickablePrivate18computeCurrentTimeEP11QInputEvent(
    const QQuickFlickablePrivate *self,
    QInputEvent *event) {
  return self->computeCurrentTime(event);
}

//  void QQuickFlickablePrivate::data_append(QQmlListProperty<QObject> *a0,
//      QObject *a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate11data_appendEP16QQmlListPropertyI7QObjectEPS1_(
    QQmlListProperty<QObject> *a0,
    QObject *a1) {
  QQuickFlickablePrivate::data_append(a0, a1);
}

//  qsizetype QQuickFlickablePrivate::data_count(QQmlListProperty<QObject>
//      *a0)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN22QQuickFlickablePrivate10data_countEP16QQmlListPropertyI7QObjectE(
    QQmlListProperty<QObject> *a0) {
  return QQuickFlickablePrivate::data_count(a0);
}

//  QObject *QQuickFlickablePrivate::data_at(QQmlListProperty<QObject> *a0,
//      qsizetype a1)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN22QQuickFlickablePrivate7data_atEP16QQmlListPropertyI7QObjectEx(
    QQmlListProperty<QObject> *a0,
    qsizetype a1) {
  return QQuickFlickablePrivate::data_at(a0, a1);
}

//  void QQuickFlickablePrivate::data_clear(QQmlListProperty<QObject> *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate10data_clearEP16QQmlListPropertyI7QObjectE(
    QQmlListProperty<QObject> *a0) {
  QQuickFlickablePrivate::data_clear(a0);
}

//  void QQuickFlickablePrivate::itemGeometryChanged(QQuickItem *a0,
//      QQuickGeometryChange a1, const QRectF &a2)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQuickFlickablePrivate19itemGeometryChangedEP10QQuickItem20QQuickGeometryChangeRK6QRectF(
    QQuickFlickablePrivate *self,
    QQuickItem *a0,
    const QQuickGeometryChange *a1,
    const QRectF *a2) {
  self->QQuickFlickablePrivate::itemGeometryChanged(a0, *a1, *a2);
}

//  void QQuickFlickablePrivate::addPointerHandler(QQuickPointerHandler *h)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQuickFlickablePrivate17addPointerHandlerEP20QQuickPointerHandler(
    QQuickFlickablePrivate *self,
    QQuickPointerHandler *h) {
  self->QQuickFlickablePrivate::addPointerHandler(h);
}

//  bool QQuickFlickablePrivate::wantsPointerEvent(const QPointerEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN22QQuickFlickablePrivate17wantsPointerEventEPK13QPointerEvent(
    QQuickFlickablePrivate *self,
    const QPointerEvent *a0) {
  return self->QQuickFlickablePrivate::wantsPointerEvent(a0);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qelapsedtimer.h>

//  reads the data member QQuickItem * QQuickFlickablePrivate::contentItem
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_22QQuickFlickablePrivate11contentItem(
    QQuickFlickablePrivate *self) {
  return self->contentItem;
}

//  writes the data member QQuickItem * QQuickFlickablePrivate::contentItem
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate11contentItem(
    QQuickFlickablePrivate *self,
    QQuickItem *value) {
  self->contentItem = value;
}

//  reads the data member MovementReason QQuickFlickablePrivate::moveReason
extern "C" Q_DECL_EXPORT
QQuickFlickablePrivate::MovementReason ritual_get_22QQuickFlickablePrivate10moveReason(
    QQuickFlickablePrivate *self) {
  return self->moveReason;
}

//  writes the data member MovementReason QQuickFlickablePrivate::moveReason
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate10moveReason(
    QQuickFlickablePrivate *self,
    QQuickFlickablePrivate::MovementReason value) {
  self->moveReason = value;
}

//  reads the data member bool QQuickFlickablePrivate::hMoved
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickFlickablePrivate6hMoved(
    QQuickFlickablePrivate *self) {
  return self->hMoved;
}

//  writes the data member bool QQuickFlickablePrivate::hMoved
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate6hMoved(
    QQuickFlickablePrivate *self,
    bool value) {
  self->hMoved = value;
}

//  reads the data member bool QQuickFlickablePrivate::vMoved
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickFlickablePrivate6vMoved(
    QQuickFlickablePrivate *self) {
  return self->vMoved;
}

//  writes the data member bool QQuickFlickablePrivate::vMoved
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate6vMoved(
    QQuickFlickablePrivate *self,
    bool value) {
  self->vMoved = value;
}

//  reads the data member bool QQuickFlickablePrivate::stealGrab
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickFlickablePrivate9stealGrab(
    QQuickFlickablePrivate *self) {
  return self->stealGrab;
}

//  writes the data member bool QQuickFlickablePrivate::stealGrab
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate9stealGrab(
    QQuickFlickablePrivate *self,
    bool value) {
  self->stealGrab = value;
}

//  reads the data member bool QQuickFlickablePrivate::pressed
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickFlickablePrivate7pressed(
    QQuickFlickablePrivate *self) {
  return self->pressed;
}

//  writes the data member bool QQuickFlickablePrivate::pressed
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate7pressed(
    QQuickFlickablePrivate *self,
    bool value) {
  self->pressed = value;
}

//  reads the data member bool QQuickFlickablePrivate::scrollingPhase
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickFlickablePrivate14scrollingPhase(
    QQuickFlickablePrivate *self) {
  return self->scrollingPhase;
}

//  writes the data member bool QQuickFlickablePrivate::scrollingPhase
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate14scrollingPhase(
    QQuickFlickablePrivate *self,
    bool value) {
  self->scrollingPhase = value;
}

//  reads the data member bool QQuickFlickablePrivate::interactive
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickFlickablePrivate11interactive(
    QQuickFlickablePrivate *self) {
  return self->interactive;
}

//  writes the data member bool QQuickFlickablePrivate::interactive
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate11interactive(
    QQuickFlickablePrivate *self,
    bool value) {
  self->interactive = value;
}

//  reads the data member bool QQuickFlickablePrivate::calcVelocity
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickFlickablePrivate12calcVelocity(
    QQuickFlickablePrivate *self) {
  return self->calcVelocity;
}

//  writes the data member bool QQuickFlickablePrivate::calcVelocity
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate12calcVelocity(
    QQuickFlickablePrivate *self,
    bool value) {
  self->calcVelocity = value;
}

//  reads the data member bool QQuickFlickablePrivate::pixelAligned
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickFlickablePrivate12pixelAligned(
    QQuickFlickablePrivate *self) {
  return self->pixelAligned;
}

//  writes the data member bool QQuickFlickablePrivate::pixelAligned
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate12pixelAligned(
    QQuickFlickablePrivate *self,
    bool value) {
  self->pixelAligned = value;
}

//  reads the data member bool QQuickFlickablePrivate::syncDrag
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickFlickablePrivate8syncDrag(
    QQuickFlickablePrivate *self) {
  return self->syncDrag;
}

//  writes the data member bool QQuickFlickablePrivate::syncDrag
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8syncDrag(
    QQuickFlickablePrivate *self,
    bool value) {
  self->syncDrag = value;
}

//  reads the data member Qt::MouseButtons
//      QQuickFlickablePrivate::acceptedButtons
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickFlickablePrivate15acceptedButtons(
    QQuickFlickablePrivate *self) {
  return static_cast<int>(self->acceptedButtons.toInt());
}

//  writes the data member Qt::MouseButtons
//      QQuickFlickablePrivate::acceptedButtons
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate15acceptedButtons(
    QQuickFlickablePrivate *self,
    int value) {
  self->acceptedButtons = QFlags<Qt::MouseButton>::fromInt(value);
}

//  reads the data member QElapsedTimer QQuickFlickablePrivate::timer
extern "C" Q_DECL_EXPORT
QElapsedTimer *ritual_get_22QQuickFlickablePrivate5timer(
    QQuickFlickablePrivate *self) {
  return &self->timer;
}

//  writes the data member QElapsedTimer QQuickFlickablePrivate::timer
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate5timer(
    QQuickFlickablePrivate *self,
    const QElapsedTimer *value) {
  self->timer = *value;
}

//  reads the data member qint64 QQuickFlickablePrivate::lastPosTime
extern "C" Q_DECL_EXPORT
qint64 ritual_get_22QQuickFlickablePrivate11lastPosTime(
    QQuickFlickablePrivate *self) {
  return self->lastPosTime;
}

//  writes the data member qint64 QQuickFlickablePrivate::lastPosTime
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate11lastPosTime(
    QQuickFlickablePrivate *self,
    qint64 value) {
  self->lastPosTime = value;
}

//  reads the data member qint64 QQuickFlickablePrivate::lastPressTime
extern "C" Q_DECL_EXPORT
qint64 ritual_get_22QQuickFlickablePrivate13lastPressTime(
    QQuickFlickablePrivate *self) {
  return self->lastPressTime;
}

//  writes the data member qint64 QQuickFlickablePrivate::lastPressTime
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate13lastPressTime(
    QQuickFlickablePrivate *self,
    qint64 value) {
  self->lastPressTime = value;
}

//  reads the data member QPointF QQuickFlickablePrivate::lastPos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_22QQuickFlickablePrivate7lastPos(
    QQuickFlickablePrivate *self) {
  return &self->lastPos;
}

//  writes the data member QPointF QQuickFlickablePrivate::lastPos
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate7lastPos(
    QQuickFlickablePrivate *self,
    const QPointF *value) {
  self->lastPos = *value;
}

//  reads the data member QPointF QQuickFlickablePrivate::pressPos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_22QQuickFlickablePrivate8pressPos(
    QQuickFlickablePrivate *self) {
  return &self->pressPos;
}

//  writes the data member QPointF QQuickFlickablePrivate::pressPos
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8pressPos(
    QQuickFlickablePrivate *self,
    const QPointF *value) {
  self->pressPos = *value;
}

//  reads the data member QVector2D
//      QQuickFlickablePrivate::accumulatedWheelPixelDelta
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_22QQuickFlickablePrivate26accumulatedWheelPixelDelta(
    QQuickFlickablePrivate *self) {
  return &self->accumulatedWheelPixelDelta;
}

//  writes the data member QVector2D
//      QQuickFlickablePrivate::accumulatedWheelPixelDelta
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate26accumulatedWheelPixelDelta(
    QQuickFlickablePrivate *self,
    const QVector2D *value) {
  self->accumulatedWheelPixelDelta = *value;
}

//  reads the data member qreal QQuickFlickablePrivate::deceleration
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickFlickablePrivate12deceleration(
    QQuickFlickablePrivate *self) {
  return self->deceleration;
}

//  writes the data member qreal QQuickFlickablePrivate::deceleration
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate12deceleration(
    QQuickFlickablePrivate *self,
    qreal value) {
  self->deceleration = value;
}

//  reads the data member qreal QQuickFlickablePrivate::wheelDeceleration
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickFlickablePrivate17wheelDeceleration(
    QQuickFlickablePrivate *self) {
  return self->wheelDeceleration;
}

//  writes the data member qreal QQuickFlickablePrivate::wheelDeceleration
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate17wheelDeceleration(
    QQuickFlickablePrivate *self,
    qreal value) {
  self->wheelDeceleration = value;
}

//  reads the data member qreal QQuickFlickablePrivate::maxVelocity
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickFlickablePrivate11maxVelocity(
    QQuickFlickablePrivate *self) {
  return self->maxVelocity;
}

//  writes the data member qreal QQuickFlickablePrivate::maxVelocity
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate11maxVelocity(
    QQuickFlickablePrivate *self,
    qreal value) {
  self->maxVelocity = value;
}

//  reads the data member QPointerEvent *
//      QQuickFlickablePrivate::delayedPressEvent
extern "C" Q_DECL_EXPORT
QPointerEvent *ritual_get_22QQuickFlickablePrivate17delayedPressEvent(
    QQuickFlickablePrivate *self) {
  return self->delayedPressEvent;
}

//  writes the data member QPointerEvent *
//      QQuickFlickablePrivate::delayedPressEvent
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate17delayedPressEvent(
    QQuickFlickablePrivate *self,
    QPointerEvent *value) {
  self->delayedPressEvent = value;
}

//  reads the data member int QQuickFlickablePrivate::pressDelay
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickFlickablePrivate10pressDelay(
    QQuickFlickablePrivate *self) {
  return self->pressDelay;
}

//  writes the data member int QQuickFlickablePrivate::pressDelay
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate10pressDelay(
    QQuickFlickablePrivate *self,
    int value) {
  self->pressDelay = value;
}

//  reads the data member int QQuickFlickablePrivate::fixupDuration
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickFlickablePrivate13fixupDuration(
    QQuickFlickablePrivate *self) {
  return self->fixupDuration;
}

//  writes the data member int QQuickFlickablePrivate::fixupDuration
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate13fixupDuration(
    QQuickFlickablePrivate *self,
    int value) {
  self->fixupDuration = value;
}

//  reads the data member qreal QQuickFlickablePrivate::flickBoost
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickFlickablePrivate10flickBoost(
    QQuickFlickablePrivate *self) {
  return self->flickBoost;
}

//  writes the data member qreal QQuickFlickablePrivate::flickBoost
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate10flickBoost(
    QQuickFlickablePrivate *self,
    qreal value) {
  self->flickBoost = value;
}

//  reads the data member qreal
//      QQuickFlickablePrivate::initialWheelFlickDistance
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickFlickablePrivate25initialWheelFlickDistance(
    QQuickFlickablePrivate *self) {
  return self->initialWheelFlickDistance;
}

//  writes the data member qreal
//      QQuickFlickablePrivate::initialWheelFlickDistance
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate25initialWheelFlickDistance(
    QQuickFlickablePrivate *self,
    qreal value) {
  self->initialWheelFlickDistance = value;
}

//  reads the data member FixupMode QQuickFlickablePrivate::fixupMode
extern "C" Q_DECL_EXPORT
QQuickFlickablePrivate::FixupMode ritual_get_22QQuickFlickablePrivate9fixupMode(
    QQuickFlickablePrivate *self) {
  return self->fixupMode;
}

//  writes the data member FixupMode QQuickFlickablePrivate::fixupMode
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate9fixupMode(
    QQuickFlickablePrivate *self,
    QQuickFlickablePrivate::FixupMode value) {
  self->fixupMode = value;
}

//  reads the data member int QQuickFlickablePrivate::vTime
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickFlickablePrivate5vTime(QQuickFlickablePrivate *self) {
  return self->vTime;
}

//  writes the data member int QQuickFlickablePrivate::vTime
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate5vTime(
    QQuickFlickablePrivate *self,
    int value) {
  self->vTime = value;
}

//  reads the data member QQuickFlickableVisibleArea *
//      QQuickFlickablePrivate::visibleArea
extern "C" Q_DECL_EXPORT
QQuickFlickableVisibleArea *ritual_get_22QQuickFlickablePrivate11visibleArea(
    QQuickFlickablePrivate *self) {
  return self->visibleArea;
}

//  writes the data member QQuickFlickableVisibleArea *
//      QQuickFlickablePrivate::visibleArea
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate11visibleArea(
    QQuickFlickablePrivate *self,
    QQuickFlickableVisibleArea *value) {
  self->visibleArea = value;
}

//  reads the data member QQuickFlickable::FlickableDirection
//      QQuickFlickablePrivate::flickableDirection
extern "C" Q_DECL_EXPORT
QQuickFlickable::FlickableDirection ritual_get_22QQuickFlickablePrivate18flickableDirection(
    QQuickFlickablePrivate *self) {
  return self->flickableDirection;
}

//  writes the data member QQuickFlickable::FlickableDirection
//      QQuickFlickablePrivate::flickableDirection
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate18flickableDirection(
    QQuickFlickablePrivate *self,
    QQuickFlickable::FlickableDirection value) {
  self->flickableDirection = value;
}

//  reads the data member QQuickFlickable::BoundsBehavior
//      QQuickFlickablePrivate::boundsBehavior
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickFlickablePrivate14boundsBehavior(
    QQuickFlickablePrivate *self) {
  return static_cast<int>(self->boundsBehavior.toInt());
}

//  writes the data member QQuickFlickable::BoundsBehavior
//      QQuickFlickablePrivate::boundsBehavior
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate14boundsBehavior(
    QQuickFlickablePrivate *self,
    int value) {
  self->boundsBehavior = QFlags<QQuickFlickable::BoundsBehaviorFlag>::fromInt(value);
}

//  reads the data member QQuickFlickable::BoundsMovement
//      QQuickFlickablePrivate::boundsMovement
extern "C" Q_DECL_EXPORT
QQuickFlickable::BoundsMovement ritual_get_22QQuickFlickablePrivate14boundsMovement(
    QQuickFlickablePrivate *self) {
  return self->boundsMovement;
}

//  writes the data member QQuickFlickable::BoundsMovement
//      QQuickFlickablePrivate::boundsMovement
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate14boundsMovement(
    QQuickFlickablePrivate *self,
    QQuickFlickable::BoundsMovement value) {
  self->boundsMovement = value;
}

//  reads the data member QQuickTransition * QQuickFlickablePrivate::rebound
extern "C" Q_DECL_EXPORT
QQuickTransition *ritual_get_22QQuickFlickablePrivate7rebound(
    QQuickFlickablePrivate *self) {
  return self->rebound;
}

//  writes the data member QQuickTransition * QQuickFlickablePrivate::rebound
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate7rebound(
    QQuickFlickablePrivate *self,
    QQuickTransition *value) {
  self->rebound = value;
}

#if QT_CONFIG(accessibility)
//  reads the data member QElapsedTimer
//      QQuickFlickablePrivate::m_scrollEventTimer
extern "C" Q_DECL_EXPORT
QElapsedTimer *ritual_get_22QQuickFlickablePrivate18m_scrollEventTimer(
    QQuickFlickablePrivate *self) {
  return &self->m_scrollEventTimer;
}
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
//  writes the data member QElapsedTimer
//      QQuickFlickablePrivate::m_scrollEventTimer
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate18m_scrollEventTimer(
    QQuickFlickablePrivate *self,
    const QElapsedTimer *value) {
  self->m_scrollEventTimer = *value;
}
#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickFlickablePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickFlickablePrivate() {
  return new QMetaType(QMetaType::fromType<QQuickFlickablePrivate>());
}
