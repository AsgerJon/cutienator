//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickitemview_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_itemview)
#if QT_CONFIG(quick_itemview)
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickitemview_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/6.12.0/QtQmlModels/private/qqmlchangeset_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickItemViewPrivate::MovedItem::MovedItem(FxViewItem *i,
//      QQmlChangeSet::MoveKey k)
extern "C" Q_DECL_EXPORT
QQuickItemViewPrivate::MovedItem *ritual_ZN21QQuickItemViewPrivate9MovedItemC1EP10FxViewItemN13QQmlChangeSet7MoveKeyE(
    FxViewItem *i,
    const QQmlChangeSet::MoveKey *k) {
  return new QQuickItemViewPrivate::MovedItem(i, *k);
}

//  QQuickItemViewPrivate::MovedItem::~MovedItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickItemViewPrivate9MovedItemD1Ev(
    QQuickItemViewPrivate::MovedItem *self) {
  delete self;
}

#endif  // QT_CONFIG(quick_itemview)
#endif  // QT_CONFIG(quick_itemview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_itemview)
#if QT_CONFIG(quick_itemview)

//  QQuickItemViewPrivate::MovedItem::MovedItem(const
//      QQuickItemViewPrivate::MovedItem &other)
extern "C" Q_DECL_EXPORT
QQuickItemViewPrivate::MovedItem *ritual_ZN21QQuickItemViewPrivate9MovedItemC1ERKS0_(
    const QQuickItemViewPrivate::MovedItem *other) {
  return new QQuickItemViewPrivate::MovedItem(*other);
}

//  reads the data member FxViewItem * QQuickItemViewPrivate::MovedItem::item
extern "C" Q_DECL_EXPORT
FxViewItem *ritual_get_21QQuickItemViewPrivate9MovedItem4item(
    QQuickItemViewPrivate::MovedItem *self) {
  return self->item;
}

//  writes the data member FxViewItem *
//      QQuickItemViewPrivate::MovedItem::item
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickItemViewPrivate9MovedItem4item(
    QQuickItemViewPrivate::MovedItem *self,
    FxViewItem *value) {
  self->item = value;
}

//  reads the data member QQmlChangeSet::MoveKey
//      QQuickItemViewPrivate::MovedItem::moveKey
extern "C" Q_DECL_EXPORT
QQmlChangeSet::MoveKey *ritual_get_21QQuickItemViewPrivate9MovedItem7moveKey(
    QQuickItemViewPrivate::MovedItem *self) {
  return &self->moveKey;
}

//  writes the data member QQmlChangeSet::MoveKey
//      QQuickItemViewPrivate::MovedItem::moveKey
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickItemViewPrivate9MovedItem7moveKey(
    QQuickItemViewPrivate::MovedItem *self,
    const QQmlChangeSet::MoveKey *value) {
  self->moveKey = *value;
}

#endif  // QT_CONFIG(quick_itemview)
#endif  // QT_CONFIG(quick_itemview)
