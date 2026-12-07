//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qgraphicsscenebsptreeindex_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qgraphicsscenebsptreeindex_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qgraphicsscene_bsp_p.h>
#include <QtCore/qstring.h>
#include <QtWidgets/private/qgraphicsitem_p.h>
#include <QtCore/qdebug.h>
#include <QtWidgets/qgraphicsscene.h>
#include <QtWidgets/private/qgraphicsitem_p.h>
#include <QtWidgets/private/qgraphicsscene_p.h>
#include <QtWidgets/qgraphicswidget.h>
#include <QtWidgets/private/qgraphicssceneindex_p.h>
#include <QtWidgets/private/qgraphicsscenebsptreeindex_p.h>
#include <QtGui/qpainterpath.h>
#include <QtCore/qglobal.h>
#include <QtWidgets/private/qgraphicsscene_p.h>
#include <QtWidgets/private/qgraphicsscenebsptreeindex_p.h>
#include <QtWidgets/private/qgraphicssceneindex_p.h>
#include <QtCore/qmath.h>
#include <QtCore/qdebug.h>
#include <algorithm>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/widgets/graphicsview/qgraphicsscenebsptreeindex.cpp, line 55, as local:qgraphicsscenebsptreeindex.cpp:intmaxlog
static inline int intmaxlog(int n)
{
    return  (n > 0 ? qMax(qCeil(qLn(qreal(n)) / qLn(qreal(2))), 5) : 0);
}

//  from src/widgets/graphicsview/qgraphicsscene_bsp.cpp, line 13, as _ZN21QGraphicsSceneBspTreeC1Ev
inline QGraphicsSceneBspTree::QGraphicsSceneBspTree()
    : leafCnt(0)
{
}

//  from src/widgets/graphicsview/qgraphicsscene_bsp.cpp, line 18, as _ZN21QGraphicsSceneBspTreeD1Ev
inline QGraphicsSceneBspTree::~QGraphicsSceneBspTree()
{
}

//  from src/widgets/graphicsview/qgraphicssceneindex.cpp, line 179, as _ZN26QGraphicsSceneIndexPrivateC2EP14QGraphicsScene
inline QGraphicsSceneIndexPrivate::QGraphicsSceneIndexPrivate(QGraphicsScene *scene) : scene(scene)
{
}

//  from src/widgets/graphicsview/qgraphicssceneindex.cpp, line 186, as _ZN26QGraphicsSceneIndexPrivateD2Ev
inline QGraphicsSceneIndexPrivate::~QGraphicsSceneIndexPrivate()
{
}

//  from src/widgets/graphicsview/qgraphicsscene_bsp.cpp, line 55, as _ZN21QGraphicsSceneBspTree11removeItemsERK4QSetIP13QGraphicsItemE
inline void QGraphicsSceneBspTree::removeItems(const QSet<QGraphicsItem *> &items)
{
    for (int i = 0; i < leaves.size(); ++i) {
        QList<QGraphicsItem *> newItemList;
        const QList<QGraphicsItem *> &oldItemList = leaves[i];
        for (int j = 0; j < oldItemList.size(); ++j) {
            QGraphicsItem *item = oldItemList.at(j);
            if (!items.contains(item))
                newItemList << item;
        }
        leaves[i] = newItemList;
    }
}

//  from src/widgets/graphicsview/qgraphicsscenebsptreeindex.cpp, line 88, as _ZN33QGraphicsSceneBspTreeIndexPrivate14_q_updateIndexEv
inline void QGraphicsSceneBspTreeIndexPrivate::_q_updateIndex()
{
    if (!indexTimer.isActive())
        return;

    indexTimer.stop();

    purgeRemovedItems();

     // Add unindexedItems to indexedItems
    for (int i = 0; i < unindexedItems.size(); ++i) {
        if (QGraphicsItem *item = unindexedItems.at(i)) {
            Q_ASSERT(!item->d_ptr->itemDiscovered);
            if (!freeItemIndexes.isEmpty()) {
                int freeIndex = freeItemIndexes.takeFirst();
                item->d_func()->index = freeIndex;
                indexedItems[freeIndex] = item;
            } else {
                item->d_func()->index = indexedItems.size();
                indexedItems << item;
            }
        }
    }

    // Determine whether we should regenerate the BSP tree.
    if (bspTreeDepth == 0) {
        int oldDepth = intmaxlog(lastItemCount);
        bspTreeDepth = intmaxlog(indexedItems.size());
        static const int slack = 100;
        if (bsp.leafCount() == 0 || (oldDepth != bspTreeDepth && qAbs(lastItemCount - indexedItems.size()) > slack)) {
            // ### Crude algorithm.
            regenerateIndex = true;
        }
    }

    // Regenerate the tree.
    if (regenerateIndex) {
        regenerateIndex = false;
        bsp.initialize(sceneRect, bspTreeDepth);
        unindexedItems = indexedItems;
        lastItemCount = indexedItems.size();
    }

    // Insert all unindexed items into the tree.
    for (int i = 0; i < unindexedItems.size(); ++i) {
        if (QGraphicsItem *item = unindexedItems.at(i)) {
            if (item->d_ptr->itemIsUntransformable()) {
                untransformableItems << item;
                continue;
            }
            if (item->d_ptr->ancestorFlags & QGraphicsItemPrivate::AncestorClipsChildren
                || item->d_ptr->ancestorFlags & QGraphicsItemPrivate::AncestorContainsChildren)
                continue;

            bsp.insertItem(item, item->d_ptr->sceneEffectiveBoundingRect());
        }
    }
    unindexedItems.clear();
}

//  from src/widgets/graphicsview/qgraphicsscene_bsp.cpp, line 48, as _ZN21QGraphicsSceneBspTree10removeItemEP13QGraphicsItemRK6QRectF
inline void QGraphicsSceneBspTree::removeItem(QGraphicsItem *item, const QRectF &rect)
{
    climbTree([item](QList<QGraphicsItem *> *items){
        items->removeAll(item);
    }, rect);
}

//  from src/widgets/graphicsview/qgraphicssceneindex.cpp, line 490, as _ZNK19QGraphicsSceneIndex21estimateTopLevelItemsERK6QRectFN2Qt9SortOrderE
inline QList<QGraphicsItem *> QGraphicsSceneIndex::estimateTopLevelItems(const QRectF &rect, Qt::SortOrder order) const
{
    Q_D(const QGraphicsSceneIndex);
    Q_UNUSED(rect);
    QGraphicsScenePrivate *scened = d->scene->d_func();
    scened->ensureSortedTopLevelItems();
    if (order == Qt::DescendingOrder) {
        QList<QGraphicsItem *> sorted;
        const int numTopLevelItems = scened->topLevelItems.size();
        sorted.reserve(numTopLevelItems);
        for (int i = numTopLevelItems - 1; i >= 0; --i)
            sorted << scened->topLevelItems.at(i);
        return sorted;
    }
    return scened->topLevelItems;
}

//  from src/widgets/graphicsview/qgraphicsscene_bsp.cpp, line 69, as _ZNK21QGraphicsSceneBspTree5itemsERK6QRectFb
inline QList<QGraphicsItem *> QGraphicsSceneBspTree::items(const QRectF &rect, bool onlyTopLevelItems) const
{
    QList<QGraphicsItem *> foundItems;
    climbTree([&foundItems, onlyTopLevelItems](QList<QGraphicsItem *> *items) {
        for (int i = 0; i < items->size(); ++i) {
            QGraphicsItem *item = items->at(i);
            if (onlyTopLevelItems && item->d_ptr->parent)
                item = item->topLevelItem();
            if (!item->d_func()->itemDiscovered && item->d_ptr->visible) {
                item->d_func()->itemDiscovered = 1;
                foundItems.prepend(item);
            }
        }
    }, rect);
    // Reset discovery bits.
    for (const auto &foundItem : std::as_const(foundItems))
        foundItem->d_ptr->itemDiscovered = 0;
    return foundItems;
}

//  from src/widgets/graphicsview/qgraphicsscene_bsp.cpp, line 22, as _ZN21QGraphicsSceneBspTree10initializeERK6QRectFi
inline void QGraphicsSceneBspTree::initialize(const QRectF &rect, int depth)
{
    this->rect = rect;
    leafCnt = 0;
    nodes.resize((1 << (depth + 1)) - 1);
    nodes.fill(Node());
    leaves.resize(1ll << depth);
    leaves.fill(QList<QGraphicsItem *>());

    initialize(rect, depth, 0);
}

//  from src/widgets/graphicsview/qgraphicsscene_bsp.cpp, line 41, as _ZN21QGraphicsSceneBspTree10insertItemEP13QGraphicsItemRK6QRectF
inline void QGraphicsSceneBspTree::insertItem(QGraphicsItem *item, const QRectF &rect)
{
    climbTree([item](QList<QGraphicsItem *> *items){
        items->prepend(item);
    }, rect);
}

//  from src/widgets/graphicsview/qgraphicsscene_bsp.cpp, line 89, as _ZNK21QGraphicsSceneBspTree9leafCountEv
inline int QGraphicsSceneBspTree::leafCount() const
{
    return leafCnt;
}

//  from src/widgets/graphicsview/qgraphicsscene_bsp.cpp, line 120, as _ZN21QGraphicsSceneBspTree10initializeERK6QRectFii
inline void QGraphicsSceneBspTree::initialize(const QRectF &rect, int depth, int index)
{
    Node *node = &nodes[index];
    if (index == 0) {
        node->type = Node::Horizontal;
        node->offset = rect.center().y();
    }

    if (depth) {
        Node::Type type;
        QRectF rect1, rect2;
        qreal offset1, offset2;

        if (node->type == Node::Horizontal) {
            type = Node::Vertical;
            rect1.setRect(rect.left(), rect.top(), rect.width(), rect.height() / 2);
            rect2.setRect(rect1.left(), rect1.bottom(), rect1.width(), rect.height() - rect1.height());
            offset1 = rect1.center().x();
            offset2 = rect2.center().x();
        } else {
            type = Node::Horizontal;
            rect1.setRect(rect.left(), rect.top(), rect.width() / 2, rect.height());
            rect2.setRect(rect1.right(), rect1.top(), rect.width() - rect1.width(), rect1.height());
            offset1 = rect1.center().y();
            offset2 = rect2.center().y();
        }

        int childIndex = firstChildIndex(index);

        Node *child = &nodes[childIndex];
        child->offset = offset1;
        child->type = type;

        child = &nodes[childIndex + 1];
        child->offset = offset2;
        child->type = type;

        initialize(rect1, depth - 1, childIndex);
        initialize(rect2, depth - 1, childIndex + 1);
    } else {
        node->type = Node::Leaf;
        node->leafIndex = leafCnt++;
    }
}

//  from src/widgets/graphicsview/qgraphicsscenebsptreeindex.cpp, line 67, as _ZN33QGraphicsSceneBspTreeIndexPrivateC1EP14QGraphicsScene
inline QGraphicsSceneBspTreeIndexPrivate::QGraphicsSceneBspTreeIndexPrivate(QGraphicsScene *scene)
    : QGraphicsSceneIndexPrivate(scene),
    bspTreeDepth(0),
    restartIndexTimer(false),
    regenerateIndex(true),
    lastItemCount(0),
    purgePending(false),
    sortCacheEnabled(false),
    updatingSortCache(false)
{
}

//  from src/widgets/graphicsview/qgraphicsscenebsptreeindex.cpp, line 154, as _ZN33QGraphicsSceneBspTreeIndexPrivate17purgeRemovedItemsEv
inline void QGraphicsSceneBspTreeIndexPrivate::purgeRemovedItems()
{
    if (!purgePending && removedItems.isEmpty())
        return;

    // Remove stale items from the BSP tree.
    bsp.removeItems(removedItems);
    // Purge this list.
    removedItems.clear();
    freeItemIndexes.clear();
    for (int i = 0; i < indexedItems.size(); ++i) {
        if (!indexedItems.at(i))
            freeItemIndexes << i;
    }
    purgePending = false;
}

//  from src/widgets/graphicsview/qgraphicsscenebsptreeindex.cpp, line 260, as _ZN33QGraphicsSceneBspTreeIndexPrivate19invalidateSortCacheEv
inline void QGraphicsSceneBspTreeIndexPrivate::invalidateSortCache()
{
    Q_Q(QGraphicsSceneBspTreeIndex);
    if (!sortCacheEnabled || updatingSortCache)
        return;

    updatingSortCache = true;
    QMetaObject::invokeMethod(q, "_q_updateSortCache", Qt::QueuedConnection);
}

//  from src/widgets/graphicsview/qgraphicsscenebsptreeindex.cpp, line 209, as _ZN33QGraphicsSceneBspTreeIndexPrivate9climbTreeEP13QGraphicsItemPi
inline void QGraphicsSceneBspTreeIndexPrivate::climbTree(QGraphicsItem *item, int *stackingOrder)
{
    if (!item->d_ptr->children.isEmpty()) {
        QList<QGraphicsItem *> childList = item->d_ptr->children;
        std::sort(childList.begin(), childList.end(), qt_closestLeaf);
        for (int i = 0; i < childList.size(); ++i) {
            QGraphicsItem *item = childList.at(i);
            if (!(item->flags() & QGraphicsItem::ItemStacksBehindParent))
                climbTree(childList.at(i), stackingOrder);
        }
        item->d_ptr->globalStackingOrder = (*stackingOrder)++;
        for (int i = 0; i < childList.size(); ++i) {
            QGraphicsItem *item = childList.at(i);
            if (item->flags() & QGraphicsItem::ItemStacksBehindParent)
                climbTree(childList.at(i), stackingOrder);
        }
    } else {
        item->d_ptr->globalStackingOrder = (*stackingOrder)++;
    }
}

//  from src/widgets/graphicsview/qgraphicsscenebsptreeindex.cpp, line 380, as _ZN33QGraphicsSceneBspTreeIndexPrivate9sortItemsEP5QListIP13QGraphicsItemEN2Qt9SortOrderEbb
inline void QGraphicsSceneBspTreeIndexPrivate::sortItems(QList<QGraphicsItem *> *itemList, Qt::SortOrder order,
                                                  bool sortCacheEnabled, bool onlyTopLevelItems)
{
    if (order == Qt::SortOrder(-1))
        return;

    if (onlyTopLevelItems) {
        if (order == Qt::DescendingOrder)
            std::sort(itemList->begin(), itemList->end(), qt_closestLeaf);
        else if (order == Qt::AscendingOrder)
            std::sort(itemList->begin(), itemList->end(), qt_notclosestLeaf);
        return;
    }

    if (sortCacheEnabled) {
        if (order == Qt::DescendingOrder) {
            std::sort(itemList->begin(), itemList->end(), closestItemFirst_withCache);
        } else if (order == Qt::AscendingOrder) {
            std::sort(itemList->begin(), itemList->end(), closestItemLast_withCache);
        }
    } else {
        if (order == Qt::DescendingOrder) {
            std::sort(itemList->begin(), itemList->end(), qt_closestItemFirst);
        } else if (order == Qt::AscendingOrder) {
            std::sort(itemList->begin(), itemList->end(), qt_closestItemLast);
        }
    }
}
//  -----------------------------------------------------------------------

//  A QGraphicsSceneBspTreeIndexPrivate that Python can take functions over in. Every QGraphicsSceneBspTreeIndexPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQGraphicsSceneBspTreeIndexPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQGraphicsSceneBspTreeIndexPrivate : public QGraphicsSceneBspTreeIndexPrivate {
public:
  using QGraphicsSceneBspTreeIndexPrivate::QGraphicsSceneBspTreeIndexPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGraphicsSceneBspTreeIndexPrivateCall0 cuteCall = reinterpret_cast<CuteQGraphicsSceneBspTreeIndexPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QGraphicsSceneBspTreeIndex *QGraphicsSceneBspTreeIndexPrivate::q_func()
extern "C" Q_DECL_EXPORT
QGraphicsSceneBspTreeIndex *ritual_ZN33QGraphicsSceneBspTreeIndexPrivate6q_funcEv(
    QGraphicsSceneBspTreeIndexPrivate *self) {
  return self->q_func();
}

//  const QGraphicsSceneBspTreeIndex
//      *QGraphicsSceneBspTreeIndexPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QGraphicsSceneBspTreeIndex *ritual_ZNK33QGraphicsSceneBspTreeIndexPrivate6q_funcEv(
    const QGraphicsSceneBspTreeIndexPrivate *self) {
  return self->q_func();
}

//  QGraphicsSceneBspTreeIndexPrivate::QGraphicsSceneBspTreeIndexPrivate(QGra
//      phicsScene *scene)
extern "C" Q_DECL_EXPORT
QGraphicsSceneBspTreeIndexPrivate *ritual_ZN33QGraphicsSceneBspTreeIndexPrivateC1EP14QGraphicsScene(
    QGraphicsScene *scene) {
  return new CuteQGraphicsSceneBspTreeIndexPrivate(scene);
}

//  void QGraphicsSceneBspTreeIndexPrivate::purgeRemovedItems()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QGraphicsSceneBspTreeIndexPrivate17purgeRemovedItemsEv(
    QGraphicsSceneBspTreeIndexPrivate *self) {
  self->purgeRemovedItems();
}

//  void QGraphicsSceneBspTreeIndexPrivate::invalidateSortCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QGraphicsSceneBspTreeIndexPrivate19invalidateSortCacheEv(
    QGraphicsSceneBspTreeIndexPrivate *self) {
  self->invalidateSortCache();
}

//  void QGraphicsSceneBspTreeIndexPrivate::climbTree(QGraphicsItem *item,
//      int *stackingOrder)
extern "C" Q_DECL_EXPORT
void ritual_ZN33QGraphicsSceneBspTreeIndexPrivate9climbTreeEP13QGraphicsItemPi(
    QGraphicsItem *item,
    int *stackingOrder) {
  QGraphicsSceneBspTreeIndexPrivate::climbTree(item, stackingOrder);
}

//  bool QGraphicsSceneBspTreeIndexPrivate::closestItemFirst_withCache(const
//      QGraphicsItem *item1, const QGraphicsItem *item2)
extern "C" Q_DECL_EXPORT
bool ritual_ZN33QGraphicsSceneBspTreeIndexPrivate26closestItemFirst_withCacheEPK13QGraphicsItemS2_(
    const QGraphicsItem *item1,
    const QGraphicsItem *item2) {
  return QGraphicsSceneBspTreeIndexPrivate::closestItemFirst_withCache(
      item1,
      item2);
}

//  bool QGraphicsSceneBspTreeIndexPrivate::closestItemLast_withCache(const
//      QGraphicsItem *item1, const QGraphicsItem *item2)
extern "C" Q_DECL_EXPORT
bool ritual_ZN33QGraphicsSceneBspTreeIndexPrivate25closestItemLast_withCacheEPK13QGraphicsItemS2_(
    const QGraphicsItem *item1,
    const QGraphicsItem *item2) {
  return QGraphicsSceneBspTreeIndexPrivate::closestItemLast_withCache(
      item1,
      item2);
}

//  void QGraphicsSceneBspTreeIndexPrivate::sortItems(QList<QGraphicsItem *>
//      *itemList, Qt::SortOrder order, bool cached, bool onlyTopLevelItems)
extern "C" Q_DECL_EXPORT
void ritual_ZN33QGraphicsSceneBspTreeIndexPrivate9sortItemsEP5QListIP13QGraphicsItemEN2Qt9SortOrderEbb(
    QList<QGraphicsItem *> *itemList,
    Qt::SortOrder order,
    bool cached,
    bool onlyTopLevelItems) {
  QGraphicsSceneBspTreeIndexPrivate::sortItems(
      itemList,
      order,
      cached,
      onlyTopLevelItems);
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/private/qgraphicsscene_bsp_p.h>
#include <QtCore/qrect.h>
#include <QtWidgets/qgraphicsitem.h>
#include <QtCore/qlist.h>

//  reads the data member QGraphicsSceneBspTree
//      QGraphicsSceneBspTreeIndexPrivate::bsp
extern "C" Q_DECL_EXPORT
QGraphicsSceneBspTree *ritual_get_33QGraphicsSceneBspTreeIndexPrivate3bsp(
    QGraphicsSceneBspTreeIndexPrivate *self) {
  return &self->bsp;
}

//  writes the data member QGraphicsSceneBspTree
//      QGraphicsSceneBspTreeIndexPrivate::bsp
extern "C" Q_DECL_EXPORT
void ritual_set_33QGraphicsSceneBspTreeIndexPrivate3bsp(
    QGraphicsSceneBspTreeIndexPrivate *self,
    const QGraphicsSceneBspTree *value) {
  self->bsp = *value;
}

//  reads the data member QRectF QGraphicsSceneBspTreeIndexPrivate::sceneRect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_33QGraphicsSceneBspTreeIndexPrivate9sceneRect(
    QGraphicsSceneBspTreeIndexPrivate *self) {
  return &self->sceneRect;
}

//  writes the data member QRectF
//      QGraphicsSceneBspTreeIndexPrivate::sceneRect
extern "C" Q_DECL_EXPORT
void ritual_set_33QGraphicsSceneBspTreeIndexPrivate9sceneRect(
    QGraphicsSceneBspTreeIndexPrivate *self,
    const QRectF *value) {
  self->sceneRect = *value;
}

//  reads the data member int QGraphicsSceneBspTreeIndexPrivate::bspTreeDepth
extern "C" Q_DECL_EXPORT
int ritual_get_33QGraphicsSceneBspTreeIndexPrivate12bspTreeDepth(
    QGraphicsSceneBspTreeIndexPrivate *self) {
  return self->bspTreeDepth;
}

//  writes the data member int
//      QGraphicsSceneBspTreeIndexPrivate::bspTreeDepth
extern "C" Q_DECL_EXPORT
void ritual_set_33QGraphicsSceneBspTreeIndexPrivate12bspTreeDepth(
    QGraphicsSceneBspTreeIndexPrivate *self,
    int value) {
  self->bspTreeDepth = value;
}

//  reads the data member bool
//      QGraphicsSceneBspTreeIndexPrivate::restartIndexTimer
extern "C" Q_DECL_EXPORT
bool ritual_get_33QGraphicsSceneBspTreeIndexPrivate17restartIndexTimer(
    QGraphicsSceneBspTreeIndexPrivate *self) {
  return self->restartIndexTimer;
}

//  writes the data member bool
//      QGraphicsSceneBspTreeIndexPrivate::restartIndexTimer
extern "C" Q_DECL_EXPORT
void ritual_set_33QGraphicsSceneBspTreeIndexPrivate17restartIndexTimer(
    QGraphicsSceneBspTreeIndexPrivate *self,
    bool value) {
  self->restartIndexTimer = value;
}

//  reads the data member bool
//      QGraphicsSceneBspTreeIndexPrivate::regenerateIndex
extern "C" Q_DECL_EXPORT
bool ritual_get_33QGraphicsSceneBspTreeIndexPrivate15regenerateIndex(
    QGraphicsSceneBspTreeIndexPrivate *self) {
  return self->regenerateIndex;
}

//  writes the data member bool
//      QGraphicsSceneBspTreeIndexPrivate::regenerateIndex
extern "C" Q_DECL_EXPORT
void ritual_set_33QGraphicsSceneBspTreeIndexPrivate15regenerateIndex(
    QGraphicsSceneBspTreeIndexPrivate *self,
    bool value) {
  self->regenerateIndex = value;
}

//  reads the data member int
//      QGraphicsSceneBspTreeIndexPrivate::lastItemCount
extern "C" Q_DECL_EXPORT
int ritual_get_33QGraphicsSceneBspTreeIndexPrivate13lastItemCount(
    QGraphicsSceneBspTreeIndexPrivate *self) {
  return self->lastItemCount;
}

//  writes the data member int
//      QGraphicsSceneBspTreeIndexPrivate::lastItemCount
extern "C" Q_DECL_EXPORT
void ritual_set_33QGraphicsSceneBspTreeIndexPrivate13lastItemCount(
    QGraphicsSceneBspTreeIndexPrivate *self,
    int value) {
  self->lastItemCount = value;
}

//  reads the data member QList<QGraphicsItem *>
//      QGraphicsSceneBspTreeIndexPrivate::indexedItems
extern "C" Q_DECL_EXPORT
QList<QGraphicsItem *> *ritual_get_33QGraphicsSceneBspTreeIndexPrivate12indexedItems(
    QGraphicsSceneBspTreeIndexPrivate *self) {
  return &self->indexedItems;
}

//  writes the data member QList<QGraphicsItem *>
//      QGraphicsSceneBspTreeIndexPrivate::indexedItems
extern "C" Q_DECL_EXPORT
void ritual_set_33QGraphicsSceneBspTreeIndexPrivate12indexedItems(
    QGraphicsSceneBspTreeIndexPrivate *self,
    const QList<QGraphicsItem *> *value) {
  self->indexedItems = *value;
}

//  reads the data member QList<QGraphicsItem *>
//      QGraphicsSceneBspTreeIndexPrivate::unindexedItems
extern "C" Q_DECL_EXPORT
QList<QGraphicsItem *> *ritual_get_33QGraphicsSceneBspTreeIndexPrivate14unindexedItems(
    QGraphicsSceneBspTreeIndexPrivate *self) {
  return &self->unindexedItems;
}

//  writes the data member QList<QGraphicsItem *>
//      QGraphicsSceneBspTreeIndexPrivate::unindexedItems
extern "C" Q_DECL_EXPORT
void ritual_set_33QGraphicsSceneBspTreeIndexPrivate14unindexedItems(
    QGraphicsSceneBspTreeIndexPrivate *self,
    const QList<QGraphicsItem *> *value) {
  self->unindexedItems = *value;
}

//  reads the data member QList<QGraphicsItem *>
//      QGraphicsSceneBspTreeIndexPrivate::untransformableItems
extern "C" Q_DECL_EXPORT
QList<QGraphicsItem *> *ritual_get_33QGraphicsSceneBspTreeIndexPrivate20untransformableItems(
    QGraphicsSceneBspTreeIndexPrivate *self) {
  return &self->untransformableItems;
}

//  writes the data member QList<QGraphicsItem *>
//      QGraphicsSceneBspTreeIndexPrivate::untransformableItems
extern "C" Q_DECL_EXPORT
void ritual_set_33QGraphicsSceneBspTreeIndexPrivate20untransformableItems(
    QGraphicsSceneBspTreeIndexPrivate *self,
    const QList<QGraphicsItem *> *value) {
  self->untransformableItems = *value;
}

//  reads the data member QList<int>
//      QGraphicsSceneBspTreeIndexPrivate::freeItemIndexes
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_33QGraphicsSceneBspTreeIndexPrivate15freeItemIndexes(
    QGraphicsSceneBspTreeIndexPrivate *self) {
  return &self->freeItemIndexes;
}

//  writes the data member QList<int>
//      QGraphicsSceneBspTreeIndexPrivate::freeItemIndexes
extern "C" Q_DECL_EXPORT
void ritual_set_33QGraphicsSceneBspTreeIndexPrivate15freeItemIndexes(
    QGraphicsSceneBspTreeIndexPrivate *self,
    const QList<int> *value) {
  self->freeItemIndexes = *value;
}

//  reads the data member bool
//      QGraphicsSceneBspTreeIndexPrivate::purgePending
extern "C" Q_DECL_EXPORT
bool ritual_get_33QGraphicsSceneBspTreeIndexPrivate12purgePending(
    QGraphicsSceneBspTreeIndexPrivate *self) {
  return self->purgePending;
}

//  writes the data member bool
//      QGraphicsSceneBspTreeIndexPrivate::purgePending
extern "C" Q_DECL_EXPORT
void ritual_set_33QGraphicsSceneBspTreeIndexPrivate12purgePending(
    QGraphicsSceneBspTreeIndexPrivate *self,
    bool value) {
  self->purgePending = value;
}

//  reads the data member bool
//      QGraphicsSceneBspTreeIndexPrivate::sortCacheEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_33QGraphicsSceneBspTreeIndexPrivate16sortCacheEnabled(
    QGraphicsSceneBspTreeIndexPrivate *self) {
  return self->sortCacheEnabled;
}

//  writes the data member bool
//      QGraphicsSceneBspTreeIndexPrivate::sortCacheEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_33QGraphicsSceneBspTreeIndexPrivate16sortCacheEnabled(
    QGraphicsSceneBspTreeIndexPrivate *self,
    bool value) {
  self->sortCacheEnabled = value;
}

//  reads the data member bool
//      QGraphicsSceneBspTreeIndexPrivate::updatingSortCache
extern "C" Q_DECL_EXPORT
bool ritual_get_33QGraphicsSceneBspTreeIndexPrivate17updatingSortCache(
    QGraphicsSceneBspTreeIndexPrivate *self) {
  return self->updatingSortCache;
}

//  writes the data member bool
//      QGraphicsSceneBspTreeIndexPrivate::updatingSortCache
extern "C" Q_DECL_EXPORT
void ritual_set_33QGraphicsSceneBspTreeIndexPrivate17updatingSortCache(
    QGraphicsSceneBspTreeIndexPrivate *self,
    bool value) {
  self->updatingSortCache = value;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  reads the data member QSet<QGraphicsItem *>
//      QGraphicsSceneBspTreeIndexPrivate::removedItems
extern "C" Q_DECL_EXPORT
QSet<QGraphicsItem *> *ritual_get_33QGraphicsSceneBspTreeIndexPrivate12removedItems(
    QGraphicsSceneBspTreeIndexPrivate *self) {
  return &self->removedItems;
}

//  writes the data member QSet<QGraphicsItem *>
//      QGraphicsSceneBspTreeIndexPrivate::removedItems
extern "C" Q_DECL_EXPORT
void ritual_set_33QGraphicsSceneBspTreeIndexPrivate12removedItems(
    QGraphicsSceneBspTreeIndexPrivate *self,
    const QSet<QGraphicsItem *> *value) {
  self->removedItems = *value;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  a Python function taken by a CuteQGraphicsSceneBspTreeIndexPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGraphicsSceneBspTreeIndexPrivate(
    QGraphicsSceneBspTreeIndexPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGraphicsSceneBspTreeIndexPrivate *>(self)->take(key, call);
}

//  the QMetaType of QGraphicsSceneBspTreeIndexPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGraphicsSceneBspTreeIndexPrivate() {
  return new QMetaType(QMetaType::fromType<QGraphicsSceneBspTreeIndexPrivate>());
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
