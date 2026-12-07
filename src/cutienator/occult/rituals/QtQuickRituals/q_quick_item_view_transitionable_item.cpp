//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickitemviewtransition_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_viewtransitions)
#if QT_CONFIG(quick_viewtransitions)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickitemviewtransition_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>
#include <QtCore/qrect.h>

//  QQuickItemViewTransitionableItem::QQuickItemViewTransitionableItem(QQuick
//      Item *i)
extern "C" Q_DECL_EXPORT
QQuickItemViewTransitionableItem *ritual_ZN32QQuickItemViewTransitionableItemC1EP10QQuickItem(
    QQuickItem *i) {
  return new QQuickItemViewTransitionableItem(i);
}

//  QQuickItemViewTransitionableItem::~QQuickItemViewTransitionableItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QQuickItemViewTransitionableItemD1Ev(
    QQuickItemViewTransitionableItem *self) {
  delete self;
}

//  qreal QQuickItemViewTransitionableItem::itemX() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK32QQuickItemViewTransitionableItem5itemXEv(
    const QQuickItemViewTransitionableItem *self) {
  return self->itemX();
}

//  qreal QQuickItemViewTransitionableItem::itemY() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK32QQuickItemViewTransitionableItem5itemYEv(
    const QQuickItemViewTransitionableItem *self) {
  return self->itemY();
}

//  void QQuickItemViewTransitionableItem::moveTo(const QPointF &pos, bool
//      immediate)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QQuickItemViewTransitionableItem6moveToERK7QPointFb(
    QQuickItemViewTransitionableItem *self,
    const QPointF *pos,
    bool immediate) {
  self->moveTo(*pos, immediate);
}

//  bool QQuickItemViewTransitionableItem::transitionScheduledOrRunning()
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK32QQuickItemViewTransitionableItem28transitionScheduledOrRunningEv(
    const QQuickItemViewTransitionableItem *self) {
  return self->transitionScheduledOrRunning();
}

//  bool QQuickItemViewTransitionableItem::transitionRunning() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK32QQuickItemViewTransitionableItem17transitionRunningEv(
    const QQuickItemViewTransitionableItem *self) {
  return self->transitionRunning();
}

//  bool QQuickItemViewTransitionableItem::isPendingRemoval() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK32QQuickItemViewTransitionableItem16isPendingRemovalEv(
    const QQuickItemViewTransitionableItem *self) {
  return self->isPendingRemoval();
}

//  bool QQuickItemViewTransitionableItem::prepareTransition(QQuickItemViewTr
//      ansitioner *transitioner, int index, const QRectF &viewBounds)
extern "C" Q_DECL_EXPORT
bool ritual_ZN32QQuickItemViewTransitionableItem17prepareTransitionEP26QQuickItemViewTransitioneriRK6QRectF(
    QQuickItemViewTransitionableItem *self,
    QQuickItemViewTransitioner *transitioner,
    int index,
    const QRectF *viewBounds) {
  return self->prepareTransition(transitioner, index, *viewBounds);
}

//  void QQuickItemViewTransitionableItem::startTransition(QQuickItemViewTran
//      sitioner *transitioner, int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QQuickItemViewTransitionableItem15startTransitionEP26QQuickItemViewTransitioneri(
    QQuickItemViewTransitionableItem *self,
    QQuickItemViewTransitioner *transitioner,
    int index) {
  self->startTransition(transitioner, index);
}

//  void
//      QQuickItemViewTransitionableItem::completeTransition(QQuickTransition
//      *quickTransition)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QQuickItemViewTransitionableItem18completeTransitionEP16QQuickTransition(
    QQuickItemViewTransitionableItem *self,
    QQuickTransition *quickTransition) {
  self->completeTransition(quickTransition);
}

//  void QQuickItemViewTransitionableItem::setNextTransition(QQuickItemViewTr
//      ansitioner::TransitionType a0, bool isTargetItem)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QQuickItemViewTransitionableItem17setNextTransitionEN26QQuickItemViewTransitioner14TransitionTypeEb(
    QQuickItemViewTransitionableItem *self,
    QQuickItemViewTransitioner::TransitionType a0,
    bool isTargetItem) {
  self->setNextTransition(a0, isTargetItem);
}

//  bool QQuickItemViewTransitionableItem::transitionWillChangePosition()
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK32QQuickItemViewTransitionableItem28transitionWillChangePositionEv(
    const QQuickItemViewTransitionableItem *self) {
  return self->transitionWillChangePosition();
}

//  void QQuickItemViewTransitionableItem::finishedTransition()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QQuickItemViewTransitionableItem18finishedTransitionEv(
    QQuickItemViewTransitionableItem *self) {
  self->finishedTransition();
}

//  void QQuickItemViewTransitionableItem::resetNextTransitionPos()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QQuickItemViewTransitionableItem22resetNextTransitionPosEv(
    QQuickItemViewTransitionableItem *self) {
  self->resetNextTransitionPos();
}

//  void QQuickItemViewTransitionableItem::clearCurrentScheduledTransition()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QQuickItemViewTransitionableItem31clearCurrentScheduledTransitionEv(
    QQuickItemViewTransitionableItem *self) {
  self->clearCurrentScheduledTransition();
}

//  void QQuickItemViewTransitionableItem::stopTransition()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QQuickItemViewTransitionableItem14stopTransitionEv(
    QQuickItemViewTransitionableItem *self) {
  self->stopTransition();
}

#endif  // QT_CONFIG(quick_viewtransitions)
#endif  // QT_CONFIG(quick_viewtransitions)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_viewtransitions)
#if QT_CONFIG(quick_viewtransitions)
#include <QtQml/QtQml>
#include <QtQml/private/qanimationjobutil_p.h>

//  QQuickItemViewTransitionableItem::QQuickItemViewTransitionableItem(const
//      QQuickItemViewTransitionableItem &other)
extern "C" Q_DECL_EXPORT
QQuickItemViewTransitionableItem *ritual_ZN32QQuickItemViewTransitionableItemC1ERKS_(
    const QQuickItemViewTransitionableItem *other) {
  return new QQuickItemViewTransitionableItem(*other);
}

//  reads the data member SelfDeletable
//      QQuickItemViewTransitionableItem::m_selfDeletable
extern "C" Q_DECL_EXPORT
SelfDeletable *ritual_get_32QQuickItemViewTransitionableItem15m_selfDeletable(
    QQuickItemViewTransitionableItem *self) {
  return &self->m_selfDeletable;
}

//  writes the data member SelfDeletable
//      QQuickItemViewTransitionableItem::m_selfDeletable
extern "C" Q_DECL_EXPORT
void ritual_set_32QQuickItemViewTransitionableItem15m_selfDeletable(
    QQuickItemViewTransitionableItem *self,
    const SelfDeletable *value) {
  self->m_selfDeletable = *value;
}

//  reads the data member QPointF
//      QQuickItemViewTransitionableItem::nextTransitionTo
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_32QQuickItemViewTransitionableItem16nextTransitionTo(
    QQuickItemViewTransitionableItem *self) {
  return &self->nextTransitionTo;
}

//  writes the data member QPointF
//      QQuickItemViewTransitionableItem::nextTransitionTo
extern "C" Q_DECL_EXPORT
void ritual_set_32QQuickItemViewTransitionableItem16nextTransitionTo(
    QQuickItemViewTransitionableItem *self,
    const QPointF *value) {
  self->nextTransitionTo = *value;
}

//  reads the data member QPointF
//      QQuickItemViewTransitionableItem::lastMovedTo
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_32QQuickItemViewTransitionableItem11lastMovedTo(
    QQuickItemViewTransitionableItem *self) {
  return &self->lastMovedTo;
}

//  writes the data member QPointF
//      QQuickItemViewTransitionableItem::lastMovedTo
extern "C" Q_DECL_EXPORT
void ritual_set_32QQuickItemViewTransitionableItem11lastMovedTo(
    QQuickItemViewTransitionableItem *self,
    const QPointF *value) {
  self->lastMovedTo = *value;
}

//  reads the data member QPointF
//      QQuickItemViewTransitionableItem::nextTransitionFrom
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_32QQuickItemViewTransitionableItem18nextTransitionFrom(
    QQuickItemViewTransitionableItem *self) {
  return &self->nextTransitionFrom;
}

//  writes the data member QPointF
//      QQuickItemViewTransitionableItem::nextTransitionFrom
extern "C" Q_DECL_EXPORT
void ritual_set_32QQuickItemViewTransitionableItem18nextTransitionFrom(
    QQuickItemViewTransitionableItem *self,
    const QPointF *value) {
  self->nextTransitionFrom = *value;
}

//  reads the data member QQuickItem * QQuickItemViewTransitionableItem::item
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_32QQuickItemViewTransitionableItem4item(
    QQuickItemViewTransitionableItem *self) {
  return self->item;
}

//  writes the data member QQuickItem *
//      QQuickItemViewTransitionableItem::item
extern "C" Q_DECL_EXPORT
void ritual_set_32QQuickItemViewTransitionableItem4item(
    QQuickItemViewTransitionableItem *self,
    QQuickItem *value) {
  self->item = value;
}

//  reads the data member QQuickItemViewTransitionJob *
//      QQuickItemViewTransitionableItem::transition
extern "C" Q_DECL_EXPORT
QQuickItemViewTransitionJob *ritual_get_32QQuickItemViewTransitionableItem10transition(
    QQuickItemViewTransitionableItem *self) {
  return self->transition;
}

//  writes the data member QQuickItemViewTransitionJob *
//      QQuickItemViewTransitionableItem::transition
extern "C" Q_DECL_EXPORT
void ritual_set_32QQuickItemViewTransitionableItem10transition(
    QQuickItemViewTransitionableItem *self,
    QQuickItemViewTransitionJob *value) {
  self->transition = value;
}

//  reads the data member QQuickItemViewTransitioner::TransitionType
//      QQuickItemViewTransitionableItem::nextTransitionType
extern "C" Q_DECL_EXPORT
QQuickItemViewTransitioner::TransitionType ritual_get_32QQuickItemViewTransitionableItem18nextTransitionType(
    QQuickItemViewTransitionableItem *self) {
  return self->nextTransitionType;
}

//  writes the data member QQuickItemViewTransitioner::TransitionType
//      QQuickItemViewTransitionableItem::nextTransitionType
extern "C" Q_DECL_EXPORT
void ritual_set_32QQuickItemViewTransitionableItem18nextTransitionType(
    QQuickItemViewTransitionableItem *self,
    QQuickItemViewTransitioner::TransitionType value) {
  self->nextTransitionType = value;
}

//  reads the data member bool
//      QQuickItemViewTransitionableItem::isTransitionTarget
extern "C" Q_DECL_EXPORT
bool ritual_get_32QQuickItemViewTransitionableItem18isTransitionTarget(
    QQuickItemViewTransitionableItem *self) {
  return self->isTransitionTarget;
}

//  writes the data member bool
//      QQuickItemViewTransitionableItem::isTransitionTarget
extern "C" Q_DECL_EXPORT
void ritual_set_32QQuickItemViewTransitionableItem18isTransitionTarget(
    QQuickItemViewTransitionableItem *self,
    bool value) {
  self->isTransitionTarget = value;
}

//  reads the data member bool
//      QQuickItemViewTransitionableItem::nextTransitionToSet
extern "C" Q_DECL_EXPORT
bool ritual_get_32QQuickItemViewTransitionableItem19nextTransitionToSet(
    QQuickItemViewTransitionableItem *self) {
  return self->nextTransitionToSet;
}

//  writes the data member bool
//      QQuickItemViewTransitionableItem::nextTransitionToSet
extern "C" Q_DECL_EXPORT
void ritual_set_32QQuickItemViewTransitionableItem19nextTransitionToSet(
    QQuickItemViewTransitionableItem *self,
    bool value) {
  self->nextTransitionToSet = value;
}

//  reads the data member bool
//      QQuickItemViewTransitionableItem::nextTransitionFromSet
extern "C" Q_DECL_EXPORT
bool ritual_get_32QQuickItemViewTransitionableItem21nextTransitionFromSet(
    QQuickItemViewTransitionableItem *self) {
  return self->nextTransitionFromSet;
}

//  writes the data member bool
//      QQuickItemViewTransitionableItem::nextTransitionFromSet
extern "C" Q_DECL_EXPORT
void ritual_set_32QQuickItemViewTransitionableItem21nextTransitionFromSet(
    QQuickItemViewTransitionableItem *self,
    bool value) {
  self->nextTransitionFromSet = value;
}

//  reads the data member bool
//      QQuickItemViewTransitionableItem::lastMovedToSet
extern "C" Q_DECL_EXPORT
bool ritual_get_32QQuickItemViewTransitionableItem14lastMovedToSet(
    QQuickItemViewTransitionableItem *self) {
  return self->lastMovedToSet;
}

//  writes the data member bool
//      QQuickItemViewTransitionableItem::lastMovedToSet
extern "C" Q_DECL_EXPORT
void ritual_set_32QQuickItemViewTransitionableItem14lastMovedToSet(
    QQuickItemViewTransitionableItem *self,
    bool value) {
  self->lastMovedToSet = value;
}

//  reads the data member bool QQuickItemViewTransitionableItem::prepared
extern "C" Q_DECL_EXPORT
bool ritual_get_32QQuickItemViewTransitionableItem8prepared(
    QQuickItemViewTransitionableItem *self) {
  return self->prepared;
}

//  writes the data member bool QQuickItemViewTransitionableItem::prepared
extern "C" Q_DECL_EXPORT
void ritual_set_32QQuickItemViewTransitionableItem8prepared(
    QQuickItemViewTransitionableItem *self,
    bool value) {
  self->prepared = value;
}

#endif  // QT_CONFIG(quick_viewtransitions)
#endif  // QT_CONFIG(quick_viewtransitions)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_viewtransitions)
#if QT_CONFIG(quick_viewtransitions)

//  the QMetaType of QQuickItemViewTransitionableItem, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickItemViewTransitionableItem() {
  return new QMetaType(QMetaType::fromType<QQuickItemViewTransitionableItem>());
}

#endif  // QT_CONFIG(quick_viewtransitions)
#endif  // QT_CONFIG(quick_viewtransitions)
