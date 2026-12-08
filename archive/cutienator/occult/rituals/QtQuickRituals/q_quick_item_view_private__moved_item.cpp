//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickitemview_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_itemview)
#if QT_CONFIG(quick_itemview)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickitemview_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmlchangeset_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_itemview)
#if QT_CONFIG(quick_itemview)

//  the QMetaType of QQuickItemViewPrivate::MovedItem, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickItemViewPrivate_MovedItem() {
  return new QMetaType(QMetaType::fromType<QQuickItemViewPrivate::MovedItem>());
}

#endif  // QT_CONFIG(quick_itemview)
#endif  // QT_CONFIG(quick_itemview)
