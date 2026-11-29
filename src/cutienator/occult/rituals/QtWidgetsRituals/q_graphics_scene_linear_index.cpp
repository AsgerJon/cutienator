//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qgraphicsscenelinearindex_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qgraphicsscenelinearindex_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/qgraphicsitem.h>
#include <QtCore/qrect.h>
#include <QtCore/qlist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdebug.h>
#include <QtWidgets/qgraphicsscene.h>
#include <QtWidgets/private/qgraphicsitem_p.h>
#include <QtWidgets/private/qgraphicsscene_p.h>
#include <QtWidgets/qgraphicswidget.h>
#include <QtWidgets/private/qgraphicssceneindex_p.h>
#include <QtWidgets/private/qgraphicsscenebsptreeindex_p.h>
#include <QtGui/qpainterpath.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/widgets/graphicsview/qgraphicssceneindex.cpp, line 318, as _ZN19QGraphicsSceneIndexC2EP14QGraphicsScene
inline QGraphicsSceneIndex::QGraphicsSceneIndex(QGraphicsScene *scene)
: QObject(*new QGraphicsSceneIndexPrivate(scene), scene)
{
    d_func()->init();
}
//  -----------------------------------------------------------------------

//  Only a class built on QGraphicsSceneLinearIndex may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQGraphicsSceneLinearIndex : QGraphicsSceneLinearIndex {
  using QGraphicsSceneLinearIndex::clear;
  using QGraphicsSceneLinearIndex::addItem;
  using QGraphicsSceneLinearIndex::removeItem;
};

//  const QMetaObject *QGraphicsSceneLinearIndex::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK25QGraphicsSceneLinearIndex10metaObjectEv(
    const QGraphicsSceneLinearIndex *self) {
  return self->metaObject();
}

//  void *QGraphicsSceneLinearIndex::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN25QGraphicsSceneLinearIndex11qt_metacastEPKc(
    QGraphicsSceneLinearIndex *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QGraphicsSceneLinearIndex::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN25QGraphicsSceneLinearIndex11qt_metacallEN11QMetaObject4CallEiPPv(
    QGraphicsSceneLinearIndex *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QList<QGraphicsItem *> QGraphicsSceneLinearIndex::items(Qt::SortOrder
//      order) const
extern "C" Q_DECL_EXPORT
QList<QGraphicsItem *> *ritual_ZNK25QGraphicsSceneLinearIndex5itemsEN2Qt9SortOrderE(
    const QGraphicsSceneLinearIndex *self,
    Qt::SortOrder order) {
  return new QList<QGraphicsItem *>(self->items(order));
}

//  QList<QGraphicsItem *> QGraphicsSceneLinearIndex::estimateItems(const
//      QRectF &rect, Qt::SortOrder order) const
extern "C" Q_DECL_EXPORT
QList<QGraphicsItem *> *ritual_ZNK25QGraphicsSceneLinearIndex13estimateItemsERK6QRectFN2Qt9SortOrderE(
    const QGraphicsSceneLinearIndex *self,
    const QRectF *rect,
    Qt::SortOrder order) {
  return new QList<QGraphicsItem *>(self->estimateItems(*rect, order));
}

//  void QGraphicsSceneLinearIndex::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QGraphicsSceneLinearIndex5clearEv(
    QGraphicsSceneLinearIndex *self) {
  self->clear();
}

//  void QGraphicsSceneLinearIndex::addItem(QGraphicsItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QGraphicsSceneLinearIndex7addItemEP13QGraphicsItem(
    QGraphicsSceneLinearIndex *self,
    QGraphicsItem *item) {
  self->addItem(item);
}

//  void QGraphicsSceneLinearIndex::removeItem(QGraphicsItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QGraphicsSceneLinearIndex10removeItemEP13QGraphicsItem(
    QGraphicsSceneLinearIndex *self,
    QGraphicsItem *item) {
  self->removeItem(item);
}

//  void QGraphicsSceneLinearIndex::clear()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN25QGraphicsSceneLinearIndex5clearEv(
    QGraphicsSceneLinearIndex *self) {
  static_cast<OwnQGraphicsSceneLinearIndex *>(self)->OwnQGraphicsSceneLinearIndex::clear();
}

//  void QGraphicsSceneLinearIndex::addItem(QGraphicsItem *item)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN25QGraphicsSceneLinearIndex7addItemEP13QGraphicsItem(
    QGraphicsSceneLinearIndex *self,
    QGraphicsItem *item) {
  static_cast<OwnQGraphicsSceneLinearIndex *>(self)->OwnQGraphicsSceneLinearIndex::addItem(
      item);
}

//  void QGraphicsSceneLinearIndex::removeItem(QGraphicsItem *item)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN25QGraphicsSceneLinearIndex10removeItemEP13QGraphicsItem(
    QGraphicsSceneLinearIndex *self,
    QGraphicsItem *item) {
  static_cast<OwnQGraphicsSceneLinearIndex *>(self)->OwnQGraphicsSceneLinearIndex::removeItem(
      item);
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  reads the data member QList<QGraphicsItem *>
//      QGraphicsSceneLinearIndex::m_items
extern "C" Q_DECL_EXPORT
QList<QGraphicsItem *> *ritual_get_25QGraphicsSceneLinearIndex7m_items(
    QGraphicsSceneLinearIndex *self) {
  return &self->m_items;
}

//  writes the data member QList<QGraphicsItem *>
//      QGraphicsSceneLinearIndex::m_items
extern "C" Q_DECL_EXPORT
void ritual_set_25QGraphicsSceneLinearIndex7m_items(
    QGraphicsSceneLinearIndex *self,
    const QList<QGraphicsItem *> *value) {
  self->m_items = *value;
}

//  reads the data member int QGraphicsSceneLinearIndex::m_numSortedElements
extern "C" Q_DECL_EXPORT
int ritual_get_25QGraphicsSceneLinearIndex19m_numSortedElements(
    QGraphicsSceneLinearIndex *self) {
  return self->m_numSortedElements;
}

//  writes the data member int QGraphicsSceneLinearIndex::m_numSortedElements
extern "C" Q_DECL_EXPORT
void ritual_set_25QGraphicsSceneLinearIndex19m_numSortedElements(
    QGraphicsSceneLinearIndex *self,
    int value) {
  self->m_numSortedElements = value;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
