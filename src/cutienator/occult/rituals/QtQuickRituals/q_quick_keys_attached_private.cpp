//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickitem_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickKeysAttachedPrivate::QQuickKeysAttachedPrivate()
extern "C" Q_DECL_EXPORT
QQuickKeysAttachedPrivate *ritual_ZN25QQuickKeysAttachedPrivateC1Ev() {
  return new QQuickKeysAttachedPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick/qquickitem.h>
#include <QtCore/qlist.h>

//  reads the data member bool QQuickKeysAttachedPrivate::inPress
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQuickKeysAttachedPrivate7inPress(
    QQuickKeysAttachedPrivate *self) {
  return self->inPress;
}

//  writes the data member bool QQuickKeysAttachedPrivate::inPress
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickKeysAttachedPrivate7inPress(
    QQuickKeysAttachedPrivate *self,
    bool value) {
  self->inPress = value;
}

//  reads the data member bool QQuickKeysAttachedPrivate::inRelease
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQuickKeysAttachedPrivate9inRelease(
    QQuickKeysAttachedPrivate *self) {
  return self->inRelease;
}

//  writes the data member bool QQuickKeysAttachedPrivate::inRelease
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickKeysAttachedPrivate9inRelease(
    QQuickKeysAttachedPrivate *self,
    bool value) {
  self->inRelease = value;
}

//  reads the data member bool QQuickKeysAttachedPrivate::inIM
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQuickKeysAttachedPrivate4inIM(
    QQuickKeysAttachedPrivate *self) {
  return self->inIM;
}

//  writes the data member bool QQuickKeysAttachedPrivate::inIM
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickKeysAttachedPrivate4inIM(
    QQuickKeysAttachedPrivate *self,
    bool value) {
  self->inIM = value;
}

//  reads the data member bool QQuickKeysAttachedPrivate::enabled
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQuickKeysAttachedPrivate7enabled(
    QQuickKeysAttachedPrivate *self) {
  return self->enabled;
}

//  writes the data member bool QQuickKeysAttachedPrivate::enabled
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickKeysAttachedPrivate7enabled(
    QQuickKeysAttachedPrivate *self,
    bool value) {
  self->enabled = value;
}

//  reads the data member QQuickItem * QQuickKeysAttachedPrivate::imeItem
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_25QQuickKeysAttachedPrivate7imeItem(
    QQuickKeysAttachedPrivate *self) {
  return self->imeItem;
}

//  writes the data member QQuickItem * QQuickKeysAttachedPrivate::imeItem
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickKeysAttachedPrivate7imeItem(
    QQuickKeysAttachedPrivate *self,
    QQuickItem *value) {
  self->imeItem = value;
}

//  reads the data member QList<QQuickItem *>
//      QQuickKeysAttachedPrivate::targets
extern "C" Q_DECL_EXPORT
QList<QQuickItem *> *ritual_get_25QQuickKeysAttachedPrivate7targets(
    QQuickKeysAttachedPrivate *self) {
  return &self->targets;
}

//  writes the data member QList<QQuickItem *>
//      QQuickKeysAttachedPrivate::targets
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickKeysAttachedPrivate7targets(
    QQuickKeysAttachedPrivate *self,
    const QList<QQuickItem *> *value) {
  self->targets = *value;
}

//  reads the data member QQuickItem * QQuickKeysAttachedPrivate::item
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_25QQuickKeysAttachedPrivate4item(
    QQuickKeysAttachedPrivate *self) {
  return self->item;
}

//  writes the data member QQuickItem * QQuickKeysAttachedPrivate::item
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickKeysAttachedPrivate4item(
    QQuickKeysAttachedPrivate *self,
    QQuickItem *value) {
  self->item = value;
}
