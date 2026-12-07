//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickpositioners_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_positioners)
#if QT_CONFIG(quick_positioners)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickpositioners_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>
#include <QtCore/qrect.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickpositioners_p.h>
#include <QtQuick/private/qquickpositioners_p_p.h>
#include <QtQml/qqml.h>
#include <QtQml/qqmlinfo.h>
#include <QtCore/qcoreapplication.h>
#include <QtQuick/private/qquicktransition_p.h>
#include <algorithm>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/items/qquickpositioners.cpp, line 37, as _ZN20QQuickBasePositioner14PositionedItemC1EP10QQuickItem
inline QQuickBasePositioner::PositionedItem::PositionedItem(QQuickItem *i)
    : item(i)
#if QT_CONFIG(quick_viewtransitions)
    , transitionableItem(nullptr)
#endif
    , index(-1)
    , isNew(false)
    , isVisible(true)
    , topPadding(0)
    , leftPadding(0)
    , rightPadding(0)
    , bottomPadding(0)
{
}

//  from ../qtdeclarative/src/quick/items/qquickpositioners.cpp, line 52, as _ZNK20QQuickBasePositioner14PositionedItem5itemXEv
inline qreal QQuickBasePositioner::PositionedItem::itemX() const
{
    return
#if QT_CONFIG(quick_viewtransitions)
            transitionableItem ? transitionableItem->itemX() :
#endif
            item->x();
}

//  from ../qtdeclarative/src/quick/items/qquickpositioners.cpp, line 61, as _ZNK20QQuickBasePositioner14PositionedItem5itemYEv
inline qreal QQuickBasePositioner::PositionedItem::itemY() const
{
    return
#if QT_CONFIG(quick_viewtransitions)
            transitionableItem ? transitionableItem->itemY() :
#endif
            item->y();
}

//  from ../qtdeclarative/src/quick/items/qquickpositioners.cpp, line 70, as _ZN20QQuickBasePositioner14PositionedItem6moveToERK7QPointF
inline void QQuickBasePositioner::PositionedItem::moveTo(const QPointF &pos)
{
#if QT_CONFIG(quick_viewtransitions)
    if (transitionableItem)
        transitionableItem->moveTo(pos);
    else
#endif
        item->setPosition(pos);
}

//  from ../qtdeclarative/src/quick/items/qquickpositioners.cpp, line 81, as _ZN20QQuickBasePositioner14PositionedItem24transitionNextRepositionEP26QQuickItemViewTransitionerNS1_14TransitionTypeEb
#if QT_CONFIG(quick_viewtransitions)
inline void QQuickBasePositioner::PositionedItem::transitionNextReposition(QQuickItemViewTransitioner *transitioner, QQuickItemViewTransitioner::TransitionType type, bool asTarget)
{
    if (!transitioner)
        return;
    if (!transitionableItem)
        transitionableItem = std::make_unique<QQuickItemViewTransitionableItem>(item);
    transitioner->transitionNextReposition(transitionableItem.get(), type, asTarget);
}
#endif  // QT_CONFIG(quick_viewtransitions)

//  from ../qtdeclarative/src/quick/items/qquickpositioners.cpp, line 90, as _ZN20QQuickBasePositioner14PositionedItem17prepareTransitionEP26QQuickItemViewTransitionerRK6QRectF
#if QT_CONFIG(quick_viewtransitions)
inline bool QQuickBasePositioner::PositionedItem::prepareTransition(QQuickItemViewTransitioner *transitioner, const QRectF &viewBounds)
{
    return transitionableItem ? transitionableItem->prepareTransition(transitioner, index, viewBounds) : false;
}
#endif  // QT_CONFIG(quick_viewtransitions)

//  from ../qtdeclarative/src/quick/items/qquickpositioners.cpp, line 95, as _ZN20QQuickBasePositioner14PositionedItem15startTransitionEP26QQuickItemViewTransitioner
#if QT_CONFIG(quick_viewtransitions)
inline void QQuickBasePositioner::PositionedItem::startTransition(QQuickItemViewTransitioner *transitioner)
{
    if (transitionableItem)
        transitionableItem->startTransition(transitioner, index);
}
#endif  // QT_CONFIG(quick_viewtransitions)

//  from ../qtdeclarative/src/quick/items/qquickpositioners.cpp, line 102, as _ZN20QQuickBasePositioner14PositionedItem13updatePaddingEdddd
inline void QQuickBasePositioner::PositionedItem::updatePadding(qreal lp, qreal tp, qreal rp, qreal bp)
{
    leftPadding = lp;
    topPadding = tp;
    rightPadding = rp;
    bottomPadding = bp;
}
//  -----------------------------------------------------------------------

//  QQuickBasePositioner::PositionedItem::PositionedItem(QQuickItem *i)
extern "C" Q_DECL_EXPORT
QQuickBasePositioner::PositionedItem *ritual_ZN20QQuickBasePositioner14PositionedItemC1EP10QQuickItem(
    QQuickItem *i) {
  return new QQuickBasePositioner::PositionedItem(i);
}

//  bool QQuickBasePositioner::PositionedItem::operator==(const
//      PositionedItem &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QQuickBasePositioner14PositionedItemeqERKS0_(
    const QQuickBasePositioner::PositionedItem *self,
    const QQuickBasePositioner::PositionedItem *other) {
  return self->operator==(*other);
}

//  bool QQuickBasePositioner::PositionedItem::operator==(const QQuickItem
//      *other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QQuickBasePositioner14PositionedItemeqEPK10QQuickItem(
    const QQuickBasePositioner::PositionedItem *self,
    const QQuickItem *other) {
  return self->operator==(other);
}

//  qreal QQuickBasePositioner::PositionedItem::itemX() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK20QQuickBasePositioner14PositionedItem5itemXEv(
    const QQuickBasePositioner::PositionedItem *self) {
  return self->itemX();
}

//  qreal QQuickBasePositioner::PositionedItem::itemY() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK20QQuickBasePositioner14PositionedItem5itemYEv(
    const QQuickBasePositioner::PositionedItem *self) {
  return self->itemY();
}

//  void QQuickBasePositioner::PositionedItem::moveTo(const QPointF &pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickBasePositioner14PositionedItem6moveToERK7QPointF(
    QQuickBasePositioner::PositionedItem *self,
    const QPointF *pos) {
  self->moveTo(*pos);
}

#if QT_CONFIG(quick_viewtransitions)
//  void QQuickBasePositioner::PositionedItem::transitionNextReposition(QQuic
//      kItemViewTransitioner *transitioner,
//      QQuickItemViewTransitioner::TransitionType type, bool asTarget)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickBasePositioner14PositionedItem24transitionNextRepositionEP26QQuickItemViewTransitionerNS1_14TransitionTypeEb(
    QQuickBasePositioner::PositionedItem *self,
    QQuickItemViewTransitioner *transitioner,
    QQuickItemViewTransitioner::TransitionType type,
    bool asTarget) {
  self->transitionNextReposition(transitioner, type, asTarget);
}
#endif  // QT_CONFIG(quick_viewtransitions)

#if QT_CONFIG(quick_viewtransitions)
//  bool QQuickBasePositioner::PositionedItem::prepareTransition(QQuickItemVi
//      ewTransitioner *transitioner, const QRectF &viewBounds)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QQuickBasePositioner14PositionedItem17prepareTransitionEP26QQuickItemViewTransitionerRK6QRectF(
    QQuickBasePositioner::PositionedItem *self,
    QQuickItemViewTransitioner *transitioner,
    const QRectF *viewBounds) {
  return self->prepareTransition(transitioner, *viewBounds);
}
#endif  // QT_CONFIG(quick_viewtransitions)

#if QT_CONFIG(quick_viewtransitions)
//  void QQuickBasePositioner::PositionedItem::startTransition(QQuickItemView
//      Transitioner *transitioner)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickBasePositioner14PositionedItem15startTransitionEP26QQuickItemViewTransitioner(
    QQuickBasePositioner::PositionedItem *self,
    QQuickItemViewTransitioner *transitioner) {
  self->startTransition(transitioner);
}
#endif  // QT_CONFIG(quick_viewtransitions)

//  void QQuickBasePositioner::PositionedItem::updatePadding(qreal lp, qreal
//      tp, qreal rp, qreal bp)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickBasePositioner14PositionedItem13updatePaddingEdddd(
    QQuickBasePositioner::PositionedItem *self,
    qreal lp,
    qreal tp,
    qreal rp,
    qreal bp) {
  self->updatePadding(lp, tp, rp, bp);
}

//  reads the data member QQuickItem *
//      QQuickBasePositioner::PositionedItem::item
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_20QQuickBasePositioner14PositionedItem4item(
    QQuickBasePositioner::PositionedItem *self) {
  return self->item;
}

//  writes the data member QQuickItem *
//      QQuickBasePositioner::PositionedItem::item
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickBasePositioner14PositionedItem4item(
    QQuickBasePositioner::PositionedItem *self,
    QQuickItem *value) {
  self->item = value;
}

//  reads the data member int QQuickBasePositioner::PositionedItem::index
extern "C" Q_DECL_EXPORT
int ritual_get_20QQuickBasePositioner14PositionedItem5index(
    QQuickBasePositioner::PositionedItem *self) {
  return self->index;
}

//  writes the data member int QQuickBasePositioner::PositionedItem::index
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickBasePositioner14PositionedItem5index(
    QQuickBasePositioner::PositionedItem *self,
    int value) {
  self->index = value;
}

//  reads the data member bool QQuickBasePositioner::PositionedItem::isNew
extern "C" Q_DECL_EXPORT
bool ritual_get_20QQuickBasePositioner14PositionedItem5isNew(
    QQuickBasePositioner::PositionedItem *self) {
  return self->isNew;
}

//  writes the data member bool QQuickBasePositioner::PositionedItem::isNew
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickBasePositioner14PositionedItem5isNew(
    QQuickBasePositioner::PositionedItem *self,
    bool value) {
  self->isNew = value;
}

//  reads the data member bool
//      QQuickBasePositioner::PositionedItem::isVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_20QQuickBasePositioner14PositionedItem9isVisible(
    QQuickBasePositioner::PositionedItem *self) {
  return self->isVisible;
}

//  writes the data member bool
//      QQuickBasePositioner::PositionedItem::isVisible
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickBasePositioner14PositionedItem9isVisible(
    QQuickBasePositioner::PositionedItem *self,
    bool value) {
  self->isVisible = value;
}

//  reads the data member qreal
//      QQuickBasePositioner::PositionedItem::topPadding
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QQuickBasePositioner14PositionedItem10topPadding(
    QQuickBasePositioner::PositionedItem *self) {
  return self->topPadding;
}

//  writes the data member qreal
//      QQuickBasePositioner::PositionedItem::topPadding
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickBasePositioner14PositionedItem10topPadding(
    QQuickBasePositioner::PositionedItem *self,
    qreal value) {
  self->topPadding = value;
}

//  reads the data member qreal
//      QQuickBasePositioner::PositionedItem::leftPadding
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QQuickBasePositioner14PositionedItem11leftPadding(
    QQuickBasePositioner::PositionedItem *self) {
  return self->leftPadding;
}

//  writes the data member qreal
//      QQuickBasePositioner::PositionedItem::leftPadding
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickBasePositioner14PositionedItem11leftPadding(
    QQuickBasePositioner::PositionedItem *self,
    qreal value) {
  self->leftPadding = value;
}

//  reads the data member qreal
//      QQuickBasePositioner::PositionedItem::rightPadding
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QQuickBasePositioner14PositionedItem12rightPadding(
    QQuickBasePositioner::PositionedItem *self) {
  return self->rightPadding;
}

//  writes the data member qreal
//      QQuickBasePositioner::PositionedItem::rightPadding
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickBasePositioner14PositionedItem12rightPadding(
    QQuickBasePositioner::PositionedItem *self,
    qreal value) {
  self->rightPadding = value;
}

//  reads the data member qreal
//      QQuickBasePositioner::PositionedItem::bottomPadding
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QQuickBasePositioner14PositionedItem13bottomPadding(
    QQuickBasePositioner::PositionedItem *self) {
  return self->bottomPadding;
}

//  writes the data member qreal
//      QQuickBasePositioner::PositionedItem::bottomPadding
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickBasePositioner14PositionedItem13bottomPadding(
    QQuickBasePositioner::PositionedItem *self,
    qreal value) {
  self->bottomPadding = value;
}

#endif  // QT_CONFIG(quick_positioners)
#endif  // QT_CONFIG(quick_positioners)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_positioners)
#if QT_CONFIG(quick_positioners)

//  the QMetaType of QQuickBasePositioner::PositionedItem, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickBasePositioner_PositionedItem() {
  return new QMetaType(QMetaType::fromType<QQuickBasePositioner::PositionedItem>());
}

#endif  // QT_CONFIG(quick_positioners)
#endif  // QT_CONFIG(quick_positioners)
