//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qgraphicssceneindex_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qgraphicssceneindex_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/qgraphicsitem.h>
#include <QtCore/qpoint.h>
#include <QtGui/qtransform.h>
#include <QtCore/qrect.h>
#include <QtGui/qpolygon.h>
#include <QtGui/qpainterpath.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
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

//  from src/widgets/graphicsview/qgraphicssceneindex.cpp, line 521, as _ZN19QGraphicsSceneIndex15updateSceneRectERK6QRectF
inline void QGraphicsSceneIndex::updateSceneRect(const QRectF &rect)
{
    Q_UNUSED(rect);
}

//  from src/widgets/graphicsview/qgraphicssceneindex.cpp, line 529, as _ZN19QGraphicsSceneIndex5clearEv
inline void QGraphicsSceneIndex::clear()
{
    const QList<QGraphicsItem *> allItems = items();
    for (int i = 0 ; i < allItems.size(); ++i)
        removeItem(allItems.at(i));
}

//  from src/widgets/graphicsview/qgraphicssceneindex.cpp, line 561, as _ZN19QGraphicsSceneIndex10deleteItemEP13QGraphicsItem
inline void QGraphicsSceneIndex::deleteItem(QGraphicsItem *item)
{
    removeItem(item);
}

//  from src/widgets/graphicsview/qgraphicssceneindex.cpp, line 591, as _ZN19QGraphicsSceneIndex25prepareBoundingRectChangeEPK13QGraphicsItem
inline void QGraphicsSceneIndex::prepareBoundingRectChange(const QGraphicsItem *item)
{
    Q_UNUSED(item);
}

//  from src/widgets/graphicsview/qgraphicssceneindex.cpp, line 344, as _ZNK19QGraphicsSceneIndex5sceneEv
inline QGraphicsScene* QGraphicsSceneIndex::scene() const
{
    Q_D(const QGraphicsSceneIndex);
    return d->scene;
}

//  from src/widgets/graphicsview/qgraphicssceneindex.cpp, line 35, as local:qgraphicssceneindex.cpp:intersect_rect
namespace QtPrivate {
static bool intersect_rect(const QGraphicsItem *item, const QRectF &exposeRect, Qt::ItemSelectionMode mode,
                               const QTransform &deviceTransform, const void *intersectData)
    {
        const QRectF sceneRect = *static_cast<const QRectF *>(intersectData);

        QRectF brect = item->boundingRect();
        _q_adjustRect(&brect);

        // ### Add test for this (without making things slower?)
        Q_UNUSED(exposeRect);

        bool keep = true;
        const QGraphicsItemPrivate *itemd = QGraphicsItemPrivate::get(item);
        if (itemd->itemIsUntransformable()) {
            // Untransformable items; map the scene rect to item coordinates.
            const QTransform transform = item->deviceTransform(deviceTransform);
            QRectF itemRect = (deviceTransform * transform.inverted()).mapRect(sceneRect);
            if (mode == Qt::ContainsItemShape || mode == Qt::ContainsItemBoundingRect)
                keep = itemRect.contains(brect) && itemRect != brect;
            else
                keep = itemRect.intersects(brect);
            if (keep && (mode == Qt::ContainsItemShape || mode == Qt::IntersectsItemShape)) {
                QPainterPath itemPath;
                itemPath.addRect(itemRect);
                keep = QGraphicsSceneIndexPrivate::itemCollidesWithPath(item, itemPath, mode);
            }
        } else {
            Q_ASSERT(!itemd->dirtySceneTransform);
            const QRectF itemSceneBoundingRect = itemd->sceneTransformTranslateOnly
                                               ? brect.translated(itemd->sceneTransform.dx(),
                                                                  itemd->sceneTransform.dy())
                                               : itemd->sceneTransform.mapRect(brect);
            if (mode == Qt::ContainsItemShape || mode == Qt::ContainsItemBoundingRect)
                keep = sceneRect != brect && sceneRect.contains(itemSceneBoundingRect);
            else
                keep = sceneRect.intersects(itemSceneBoundingRect);
            if (keep && (mode == Qt::ContainsItemShape || mode == Qt::IntersectsItemShape)) {
                QPainterPath rectPath;
                rectPath.addRect(sceneRect);
                if (itemd->sceneTransformTranslateOnly)
                    rectPath.translate(-itemd->sceneTransform.dx(), -itemd->sceneTransform.dy());
                else
                    rectPath = itemd->sceneTransform.inverted().map(rectPath);
                keep = QGraphicsSceneIndexPrivate::itemCollidesWithPath(item, rectPath, mode);
            }
        }
        return keep;
    }
}  // namespace QtPrivate

//  from src/widgets/graphicsview/qgraphicssceneindex.cpp, line 84, as local:qgraphicssceneindex.cpp:intersect_point
namespace QtPrivate {
static bool intersect_point(const QGraphicsItem *item, const QRectF &exposeRect, Qt::ItemSelectionMode mode,
                                const QTransform &deviceTransform, const void *intersectData)
    {
        const QPointF scenePoint = *static_cast<const QPointF *>(intersectData);

        QRectF brect = item->boundingRect();
        _q_adjustRect(&brect);

        // ### Add test for this (without making things slower?)
        Q_UNUSED(exposeRect);

        bool keep = false;
        const QGraphicsItemPrivate *itemd = QGraphicsItemPrivate::get(item);
        if (itemd->itemIsUntransformable()) {
            // Untransformable items; map the scene point to item coordinates.
            const QTransform transform = item->deviceTransform(deviceTransform);
            QPointF itemPoint = (deviceTransform * transform.inverted()).map(scenePoint);
            keep = brect.contains(itemPoint);
            if (keep && (mode == Qt::ContainsItemShape || mode == Qt::IntersectsItemShape)) {
                QPainterPath pointPath;
                pointPath.addRect(QRectF(itemPoint, QSizeF(1, 1)));
                keep = QGraphicsSceneIndexPrivate::itemCollidesWithPath(item, pointPath, mode);
            }
        } else {
            Q_ASSERT(!itemd->dirtySceneTransform);
            QRectF sceneBoundingRect = itemd->sceneTransformTranslateOnly
                                     ? brect.translated(itemd->sceneTransform.dx(),
                                                        itemd->sceneTransform.dy())
                                     : itemd->sceneTransform.mapRect(brect);
            keep = sceneBoundingRect.intersects(QRectF(scenePoint, QSizeF(1, 1)));
            if (keep && (mode == Qt::ContainsItemShape || mode == Qt::IntersectsItemShape)) {
                QPointF p = itemd->sceneTransformTranslateOnly
                          ? QPointF(scenePoint.x() - itemd->sceneTransform.dx(),
                                    scenePoint.y() - itemd->sceneTransform.dy())
                          : itemd->sceneTransform.inverted().map(scenePoint);
                keep = item->contains(p);
            }
        }

        return keep;
    }
}  // namespace QtPrivate

//  from src/widgets/graphicsview/qgraphicssceneindex.cpp, line 126, as local:qgraphicssceneindex.cpp:intersect_path
namespace QtPrivate {
static bool intersect_path(const QGraphicsItem *item, const QRectF &exposeRect, Qt::ItemSelectionMode mode,
                               const QTransform &deviceTransform, const void *intersectData)
    {
        const QPainterPath scenePath = *static_cast<const QPainterPath *>(intersectData);

        QRectF brect = item->boundingRect();
        _q_adjustRect(&brect);

        // ### Add test for this (without making things slower?)
        Q_UNUSED(exposeRect);

        bool keep = true;
        const QGraphicsItemPrivate *itemd = QGraphicsItemPrivate::get(item);
        if (itemd->itemIsUntransformable()) {
            // Untransformable items; map the scene rect to item coordinates.
            const QTransform transform = item->deviceTransform(deviceTransform);
            QPainterPath itemPath = (deviceTransform * transform.inverted()).map(scenePath);
            if (mode == Qt::ContainsItemShape || mode == Qt::ContainsItemBoundingRect)
                keep = itemPath.contains(brect);
            else
                keep = itemPath.intersects(brect);
            if (keep && (mode == Qt::ContainsItemShape || mode == Qt::IntersectsItemShape))
                keep = QGraphicsSceneIndexPrivate::itemCollidesWithPath(item, itemPath, mode);
        } else {
            Q_ASSERT(!itemd->dirtySceneTransform);
            const QRectF itemSceneBoundingRect = itemd->sceneTransformTranslateOnly
                                               ? brect.translated(itemd->sceneTransform.dx(),
                                                                  itemd->sceneTransform.dy())
                                               : itemd->sceneTransform.mapRect(brect);
            if (mode == Qt::ContainsItemShape || mode == Qt::ContainsItemBoundingRect)
                keep = scenePath.contains(itemSceneBoundingRect);
            else
                keep = scenePath.intersects(itemSceneBoundingRect);
            if (keep && (mode == Qt::ContainsItemShape || mode == Qt::IntersectsItemShape)) {
                QPainterPath itemPath = itemd->sceneTransformTranslateOnly
                                      ? scenePath.translated(-itemd->sceneTransform.dx(),
                                                             -itemd->sceneTransform.dy())
                                      : itemd->sceneTransform.inverted().map(scenePath);
                keep = QGraphicsSceneIndexPrivate::itemCollidesWithPath(item, itemPath, mode);
            }
        }
        return keep;
    }
}  // namespace QtPrivate

//  from src/widgets/graphicsview/qgraphicssceneindex.cpp, line 370, as _ZNK19QGraphicsSceneIndex5itemsERK7QPointFN2Qt17ItemSelectionModeENS3_9SortOrderERK10QTransform
inline QList<QGraphicsItem *> QGraphicsSceneIndex::items(const QPointF &pos, Qt::ItemSelectionMode mode,
                                                  Qt::SortOrder order, const QTransform &deviceTransform) const
{

    Q_D(const QGraphicsSceneIndex);
    QList<QGraphicsItem *> itemList;
    d->items_helper(QRectF(pos, QSizeF(1, 1)), &QtPrivate::intersect_point, &itemList, deviceTransform, mode, order, &pos);
    return itemList;
}

//  from src/widgets/graphicsview/qgraphicssceneindex.cpp, line 402, as _ZNK19QGraphicsSceneIndex5itemsERK6QRectFN2Qt17ItemSelectionModeENS3_9SortOrderERK10QTransform
inline QList<QGraphicsItem *> QGraphicsSceneIndex::items(const QRectF &rect, Qt::ItemSelectionMode mode,
                                                  Qt::SortOrder order, const QTransform &deviceTransform) const
{
    Q_D(const QGraphicsSceneIndex);
    QRectF exposeRect = rect;
    _q_adjustRect(&exposeRect);
    QList<QGraphicsItem *> itemList;
    d->items_helper(exposeRect, &QtPrivate::intersect_rect, &itemList, deviceTransform, mode, order, &rect);
    return itemList;
}

//  from src/widgets/graphicsview/qgraphicssceneindex.cpp, line 435, as _ZNK19QGraphicsSceneIndex5itemsERK9QPolygonFN2Qt17ItemSelectionModeENS3_9SortOrderERK10QTransform
inline QList<QGraphicsItem *> QGraphicsSceneIndex::items(const QPolygonF &polygon, Qt::ItemSelectionMode mode,
                                                  Qt::SortOrder order, const QTransform &deviceTransform) const
{
    Q_D(const QGraphicsSceneIndex);
    QList<QGraphicsItem *> itemList;
    QRectF exposeRect = polygon.boundingRect();
    _q_adjustRect(&exposeRect);
    QPainterPath path;
    path.addPolygon(polygon);
    d->items_helper(exposeRect, &QtPrivate::intersect_path, &itemList, deviceTransform, mode, order, &path);
    return itemList;
}

//  from src/widgets/graphicsview/qgraphicssceneindex.cpp, line 470, as _ZNK19QGraphicsSceneIndex5itemsERK12QPainterPathN2Qt17ItemSelectionModeENS3_9SortOrderERK10QTransform
inline QList<QGraphicsItem *> QGraphicsSceneIndex::items(const QPainterPath &path, Qt::ItemSelectionMode mode,
                                                  Qt::SortOrder order, const QTransform &deviceTransform) const
{
    Q_D(const QGraphicsSceneIndex);
    QList<QGraphicsItem *> itemList;
    QRectF exposeRect = path.controlPointRect();
    _q_adjustRect(&exposeRect);
    d->items_helper(exposeRect, &QtPrivate::intersect_path, &itemList, deviceTransform, mode, order, &path);
    return itemList;
}

//  from src/widgets/graphicsview/qgraphicssceneindex.cpp, line 485, as _ZNK19QGraphicsSceneIndex13estimateItemsERK7QPointFN2Qt9SortOrderE
inline QList<QGraphicsItem *> QGraphicsSceneIndex::estimateItems(const QPointF &point, Qt::SortOrder order) const
{
    return estimateItems(QRectF(point, QSize(1, 1)), order);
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

//  from src/widgets/graphicsview/qgraphicssceneindex.cpp, line 196, as _ZN26QGraphicsSceneIndexPrivate20itemCollidesWithPathEPK13QGraphicsItemRK12QPainterPathN2Qt17ItemSelectionModeE
inline bool QGraphicsSceneIndexPrivate::itemCollidesWithPath(const QGraphicsItem *item,
                                                      const QPainterPath &path,
                                                      Qt::ItemSelectionMode mode)
{
    if (item->collidesWithPath(path, mode))
        return true;
    if (item->isWidget()) {
        // Check if this is a window, and if its frame rect collides.
        const QGraphicsWidget *widget = static_cast<const QGraphicsWidget *>(item);
        if (widget->isWindow()) {
            QRectF frameRect = widget->windowFrameRect();
            QPainterPath framePath;
            framePath.addRect(frameRect);
            bool intersects = path.intersects(frameRect);
            if (mode == Qt::IntersectsItemShape || mode == Qt::IntersectsItemBoundingRect)
                return intersects || path.contains(frameRect.topLeft())
                    || framePath.contains(path.elementAt(0));
            return !intersects && path.contains(frameRect.topLeft());
        }
    }
    return false;
}

//  from src/widgets/graphicsview/qgraphicssceneindex.cpp, line 223, as _ZNK26QGraphicsSceneIndexPrivate22recursive_items_helperEP13QGraphicsItem6QRectFPFbPKS0_RKS2_N2Qt17ItemSelectionModeERK10QTransformPKvEP5QListIS1_ESB_S8_dSD_
inline void QGraphicsSceneIndexPrivate::recursive_items_helper(QGraphicsItem *item, QRectF exposeRect,
                                                        QGraphicsSceneIndexIntersector intersect,
                                                        QList<QGraphicsItem *> *items,
                                                        const QTransform &viewTransform,
                                                        Qt::ItemSelectionMode mode,
                                                        qreal parentOpacity, const void *intersectData) const
{
    Q_ASSERT(item);
    if (!item->d_ptr->visible)
        return;

    const qreal opacity = item->d_ptr->combineOpacityFromParent(parentOpacity);
    const bool itemIsFullyTransparent = QGraphicsItemPrivate::isOpacityNull(opacity);
    const bool itemHasChildren = !item->d_ptr->children.isEmpty();
    if (itemIsFullyTransparent && (!itemHasChildren || item->d_ptr->childrenCombineOpacity()))
        return;

    // Update the item's scene transform if dirty.
    const bool itemIsUntransformable = item->d_ptr->itemIsUntransformable();
    const bool wasDirtyParentSceneTransform = item->d_ptr->dirtySceneTransform && !itemIsUntransformable;
    if (wasDirtyParentSceneTransform) {
        item->d_ptr->updateSceneTransformFromParent();
        Q_ASSERT(!item->d_ptr->dirtySceneTransform);
    }

    const bool itemClipsChildrenToShape = (item->d_ptr->flags & QGraphicsItem::ItemClipsChildrenToShape
                                           || item->d_ptr->flags & QGraphicsItem::ItemContainsChildrenInShape);
    bool processItem = !itemIsFullyTransparent;
    if (processItem) {
        processItem = intersect(item, exposeRect, mode, viewTransform, intersectData);
        if (!processItem && (!itemHasChildren || itemClipsChildrenToShape)) {
            if (wasDirtyParentSceneTransform)
                item->d_ptr->invalidateChildrenSceneTransform();
            return;
        }
    } // else we know for sure this item has children we must process.

    int i = 0;
    if (itemHasChildren) {
        // Sort children.
        item->d_ptr->ensureSortedChildren();

        // Clip to shape.
        if (itemClipsChildrenToShape && !itemIsUntransformable) {
            QPainterPath mappedShape = item->d_ptr->sceneTransformTranslateOnly
                                     ? item->shape().translated(item->d_ptr->sceneTransform.dx(),
                                                                item->d_ptr->sceneTransform.dy())
                                     : item->d_ptr->sceneTransform.map(item->shape());
            exposeRect &= mappedShape.controlPointRect();
        }

        // Process children behind
        for (i = 0; i < item->d_ptr->children.size(); ++i) {
            QGraphicsItem *child = item->d_ptr->children.at(i);
            if (wasDirtyParentSceneTransform)
                child->d_ptr->dirtySceneTransform = 1;
            if (!(child->d_ptr->flags & QGraphicsItem::ItemStacksBehindParent))
                break;
            if (itemIsFullyTransparent && !(child->d_ptr->flags & QGraphicsItem::ItemIgnoresParentOpacity))
                continue;
            recursive_items_helper(child, exposeRect, intersect, items, viewTransform,
                                   mode, opacity, intersectData);
        }
    }

    // Process item
    if (processItem)
        items->append(item);

    // Process children in front
    if (itemHasChildren) {
        for (; i < item->d_ptr->children.size(); ++i) {
            QGraphicsItem *child = item->d_ptr->children.at(i);
            if (wasDirtyParentSceneTransform)
                child->d_ptr->dirtySceneTransform = 1;
            if (itemIsFullyTransparent && !(child->d_ptr->flags & QGraphicsItem::ItemIgnoresParentOpacity))
                continue;
            recursive_items_helper(child, exposeRect, intersect, items, viewTransform,
                                   mode, opacity, intersectData);
        }
    }
}

//  from src/widgets/graphicsview/qgraphicssceneindex.cpp, line 579, as _ZN19QGraphicsSceneIndex10itemChangeEPK13QGraphicsItemNS0_18GraphicsItemChangeEPKv
inline void QGraphicsSceneIndex::itemChange(const QGraphicsItem *item, QGraphicsItem::GraphicsItemChange change, const void *const value)
{
    Q_UNUSED(item);
    Q_UNUSED(change);
    Q_UNUSED(value);
}
//  -----------------------------------------------------------------------

//  Only a class built on QGraphicsSceneIndex may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQGraphicsSceneIndex : QGraphicsSceneIndex {
  using QGraphicsSceneIndex::updateSceneRect;
  using QGraphicsSceneIndex::clear;
  using QGraphicsSceneIndex::deleteItem;
  using QGraphicsSceneIndex::itemChange;
  using QGraphicsSceneIndex::prepareBoundingRectChange;
};

//  A QGraphicsSceneIndex that Python can take functions over in. Every QGraphicsSceneIndex
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(graphicsview)
typedef const QList<QGraphicsItem *> * (*CuteQGraphicsSceneIndexCall0)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QList<QGraphicsItem *> * (*CuteQGraphicsSceneIndexCall1)(const void *, const QPointF *, int, int, const QTransform *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QList<QGraphicsItem *> * (*CuteQGraphicsSceneIndexCall2)(const void *, const QRectF *, int, int, const QTransform *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QList<QGraphicsItem *> * (*CuteQGraphicsSceneIndexCall3)(const void *, const QPolygonF *, int, int, const QTransform *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QList<QGraphicsItem *> * (*CuteQGraphicsSceneIndexCall4)(const void *, const QPainterPath *, int, int, const QTransform *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QList<QGraphicsItem *> * (*CuteQGraphicsSceneIndexCall5)(const void *, const QPointF *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QList<QGraphicsItem *> * (*CuteQGraphicsSceneIndexCall6)(const void *, const QRectF *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QList<QGraphicsItem *> * (*CuteQGraphicsSceneIndexCall7)(const void *, const QRectF *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsSceneIndexCall8)(const void *, const QRectF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsSceneIndexCall9)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsSceneIndexCall10)(const void *, QGraphicsItem *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsSceneIndexCall11)(const void *, QGraphicsItem *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsSceneIndexCall12)(const void *, QGraphicsItem *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsSceneIndexCall13)(const void *, const QGraphicsItem *, int, const void *const, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsSceneIndexCall14)(const void *, const QGraphicsItem *, int *);
#endif  // QT_CONFIG(graphicsview)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGraphicsSceneIndexCall15)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGraphicsSceneIndexCall16)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsSceneIndexCall17)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsSceneIndexCall18)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsSceneIndexCall19)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsSceneIndexCall20)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsSceneIndexCall21)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQGraphicsSceneIndex : public QGraphicsSceneIndex {
public:
  using QGraphicsSceneIndex::QGraphicsSceneIndex;
  void *taken[22] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsSceneIndex5itemsEN2Qt9SortOrderE")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsSceneIndex5itemsERK7QPointFN2Qt17ItemSelectionModeENS3_9SortOrderERK10QTransform")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsSceneIndex5itemsERK6QRectFN2Qt17ItemSelectionModeENS3_9SortOrderERK10QTransform")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsSceneIndex5itemsERK9QPolygonFN2Qt17ItemSelectionModeENS3_9SortOrderERK10QTransform")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsSceneIndex5itemsERK12QPainterPathN2Qt17ItemSelectionModeENS3_9SortOrderERK10QTransform")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsSceneIndex13estimateItemsERK7QPointFN2Qt9SortOrderE")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsSceneIndex13estimateItemsERK6QRectFN2Qt9SortOrderE")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsSceneIndex21estimateTopLevelItemsERK6QRectFN2Qt9SortOrderE")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN19QGraphicsSceneIndex15updateSceneRectERK6QRectF")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN19QGraphicsSceneIndex5clearEv")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN19QGraphicsSceneIndex7addItemEP13QGraphicsItem")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN19QGraphicsSceneIndex10removeItemEP13QGraphicsItem")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN19QGraphicsSceneIndex10deleteItemEP13QGraphicsItem")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN19QGraphicsSceneIndex10itemChangeEPK13QGraphicsItemNS0_18GraphicsItemChangeEPKv")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN19QGraphicsSceneIndex25prepareBoundingRectChangeEPK13QGraphicsItem")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[20] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(graphicsview)
  //  QList<QGraphicsItem *> QGraphicsSceneIndex::items(Qt::SortOrder
  //      order) const
  QList<QGraphicsItem *> items(Qt::SortOrder order) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGraphicsSceneIndexCall0 cuteCall = reinterpret_cast<CuteQGraphicsSceneIndexCall0>(taken[0]);
      const QList<QGraphicsItem *> * cuteGiven = cuteCall(this, static_cast<int>(order), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return {};
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QList<QGraphicsItem *> QGraphicsSceneIndex::items(const QPointF &pos,
  //      Qt::ItemSelectionMode mode, Qt::SortOrder order, const QTransform
  //      &deviceTransform) const
  QList<QGraphicsItem *> items(
      const QPointF &pos,
      Qt::ItemSelectionMode mode,
      Qt::SortOrder order,
      const QTransform &deviceTransform) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQGraphicsSceneIndexCall1 cuteCall = reinterpret_cast<CuteQGraphicsSceneIndexCall1>(taken[1]);
      const QList<QGraphicsItem *> * cuteGiven = cuteCall(this, &pos, static_cast<int>(mode), static_cast<int>(order), &deviceTransform, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsSceneIndex::items(pos, mode, order, deviceTransform);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QList<QGraphicsItem *> QGraphicsSceneIndex::items(const QRectF &rect,
  //      Qt::ItemSelectionMode mode, Qt::SortOrder order, const QTransform
  //      &deviceTransform) const
  QList<QGraphicsItem *> items(
      const QRectF &rect,
      Qt::ItemSelectionMode mode,
      Qt::SortOrder order,
      const QTransform &deviceTransform) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQGraphicsSceneIndexCall2 cuteCall = reinterpret_cast<CuteQGraphicsSceneIndexCall2>(taken[2]);
      const QList<QGraphicsItem *> * cuteGiven = cuteCall(this, &rect, static_cast<int>(mode), static_cast<int>(order), &deviceTransform, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsSceneIndex::items(rect, mode, order, deviceTransform);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QList<QGraphicsItem *> QGraphicsSceneIndex::items(const QPolygonF
  //      &polygon, Qt::ItemSelectionMode mode, Qt::SortOrder order, const
  //      QTransform &deviceTransform) const
  QList<QGraphicsItem *> items(
      const QPolygonF &polygon,
      Qt::ItemSelectionMode mode,
      Qt::SortOrder order,
      const QTransform &deviceTransform) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQGraphicsSceneIndexCall3 cuteCall = reinterpret_cast<CuteQGraphicsSceneIndexCall3>(taken[3]);
      const QList<QGraphicsItem *> * cuteGiven = cuteCall(this, &polygon, static_cast<int>(mode), static_cast<int>(order), &deviceTransform, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsSceneIndex::items(polygon, mode, order, deviceTransform);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QList<QGraphicsItem *> QGraphicsSceneIndex::items(const QPainterPath
  //      &path, Qt::ItemSelectionMode mode, Qt::SortOrder order, const
  //      QTransform &deviceTransform) const
  QList<QGraphicsItem *> items(
      const QPainterPath &path,
      Qt::ItemSelectionMode mode,
      Qt::SortOrder order,
      const QTransform &deviceTransform) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQGraphicsSceneIndexCall4 cuteCall = reinterpret_cast<CuteQGraphicsSceneIndexCall4>(taken[4]);
      const QList<QGraphicsItem *> * cuteGiven = cuteCall(this, &path, static_cast<int>(mode), static_cast<int>(order), &deviceTransform, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsSceneIndex::items(path, mode, order, deviceTransform);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QList<QGraphicsItem *> QGraphicsSceneIndex::estimateItems(const
  //      QPointF &point, Qt::SortOrder order) const
  QList<QGraphicsItem *> estimateItems(
      const QPointF &point,
      Qt::SortOrder order) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQGraphicsSceneIndexCall5 cuteCall = reinterpret_cast<CuteQGraphicsSceneIndexCall5>(taken[5]);
      const QList<QGraphicsItem *> * cuteGiven = cuteCall(this, &point, static_cast<int>(order), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsSceneIndex::estimateItems(point, order);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QList<QGraphicsItem *> QGraphicsSceneIndex::estimateItems(const
  //      QRectF &rect, Qt::SortOrder order) const
  QList<QGraphicsItem *> estimateItems(
      const QRectF &rect,
      Qt::SortOrder order) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQGraphicsSceneIndexCall6 cuteCall = reinterpret_cast<CuteQGraphicsSceneIndexCall6>(taken[6]);
      const QList<QGraphicsItem *> * cuteGiven = cuteCall(this, &rect, static_cast<int>(order), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return {};
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QList<QGraphicsItem *>
  //      QGraphicsSceneIndex::estimateTopLevelItems(const QRectF &a0,
  //      Qt::SortOrder order) const
  QList<QGraphicsItem *> estimateTopLevelItems(
      const QRectF &a0,
      Qt::SortOrder order) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQGraphicsSceneIndexCall7 cuteCall = reinterpret_cast<CuteQGraphicsSceneIndexCall7>(taken[7]);
      const QList<QGraphicsItem *> * cuteGiven = cuteCall(this, &a0, static_cast<int>(order), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsSceneIndex::estimateTopLevelItems(a0, order);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsSceneIndex::updateSceneRect(const QRectF &rect)
  void updateSceneRect(const QRectF &rect) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQGraphicsSceneIndexCall8 cuteCall = reinterpret_cast<CuteQGraphicsSceneIndexCall8>(taken[8]);
      cuteCall(this, &rect, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsSceneIndex::updateSceneRect(rect);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsSceneIndex::clear()
  void clear() override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQGraphicsSceneIndexCall9 cuteCall = reinterpret_cast<CuteQGraphicsSceneIndexCall9>(taken[9]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsSceneIndex::clear();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsSceneIndex::addItem(QGraphicsItem *item)
  void addItem(QGraphicsItem *item) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQGraphicsSceneIndexCall10 cuteCall = reinterpret_cast<CuteQGraphicsSceneIndexCall10>(taken[10]);
      cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsSceneIndex::removeItem(QGraphicsItem *item)
  void removeItem(QGraphicsItem *item) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQGraphicsSceneIndexCall11 cuteCall = reinterpret_cast<CuteQGraphicsSceneIndexCall11>(taken[11]);
      cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsSceneIndex::deleteItem(QGraphicsItem *item)
  void deleteItem(QGraphicsItem *item) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQGraphicsSceneIndexCall12 cuteCall = reinterpret_cast<CuteQGraphicsSceneIndexCall12>(taken[12]);
      cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsSceneIndex::deleteItem(item);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsSceneIndex::itemChange(const QGraphicsItem *item,
  //      QGraphicsItem::GraphicsItemChange a1, const void *const value)
  void itemChange(
      const QGraphicsItem *item,
      QGraphicsItem::GraphicsItemChange a1,
      const void *const value) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQGraphicsSceneIndexCall13 cuteCall = reinterpret_cast<CuteQGraphicsSceneIndexCall13>(taken[13]);
      cuteCall(this, item, static_cast<int>(a1), value, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsSceneIndex::itemChange(item, a1, value);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsSceneIndex::prepareBoundingRectChange(const
  //      QGraphicsItem *item)
  void prepareBoundingRectChange(const QGraphicsItem *item) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQGraphicsSceneIndexCall14 cuteCall = reinterpret_cast<CuteQGraphicsSceneIndexCall14>(taken[14]);
      cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsSceneIndex::prepareBoundingRectChange(item);
  }
#endif  // QT_CONFIG(graphicsview)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQGraphicsSceneIndexCall15 cuteCall = reinterpret_cast<CuteQGraphicsSceneIndexCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQGraphicsSceneIndexCall16 cuteCall = reinterpret_cast<CuteQGraphicsSceneIndexCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQGraphicsSceneIndexCall17 cuteCall = reinterpret_cast<CuteQGraphicsSceneIndexCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQGraphicsSceneIndexCall18 cuteCall = reinterpret_cast<CuteQGraphicsSceneIndexCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQGraphicsSceneIndexCall19 cuteCall = reinterpret_cast<CuteQGraphicsSceneIndexCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQGraphicsSceneIndexCall20 cuteCall = reinterpret_cast<CuteQGraphicsSceneIndexCall20>(taken[20]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQGraphicsSceneIndexCall21 cuteCall = reinterpret_cast<CuteQGraphicsSceneIndexCall21>(taken[21]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QGraphicsSceneIndex::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QGraphicsSceneIndex::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QGraphicsSceneIndex::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19QGraphicsSceneIndex10metaObjectEv(
    const QGraphicsSceneIndex *self) {
  return self->metaObject();
}

//  void *QGraphicsSceneIndex::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19QGraphicsSceneIndex11qt_metacastEPKc(
    QGraphicsSceneIndex *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QGraphicsSceneIndex::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QGraphicsSceneIndex11qt_metacallEN11QMetaObject4CallEiPPv(
    QGraphicsSceneIndex *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QGraphicsSceneIndex::~QGraphicsSceneIndex()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGraphicsSceneIndexD1Ev(QGraphicsSceneIndex *self) {
  delete self;
}

//  QGraphicsScene *QGraphicsSceneIndex::scene() const
extern "C" Q_DECL_EXPORT
QGraphicsScene *ritual_ZNK19QGraphicsSceneIndex5sceneEv(
    const QGraphicsSceneIndex *self) {
  return self->scene();
}

//  QList<QGraphicsItem *> QGraphicsSceneIndex::items(Qt::SortOrder order)
//      const
extern "C" Q_DECL_EXPORT
QList<QGraphicsItem *> *ritual_ZNK19QGraphicsSceneIndex5itemsEN2Qt9SortOrderE(
    const QGraphicsSceneIndex *self,
    Qt::SortOrder order) {
  return new QList<QGraphicsItem *>(self->items(order));
}

//  QList<QGraphicsItem *> QGraphicsSceneIndex::items(const QPointF &pos,
//      Qt::ItemSelectionMode mode, Qt::SortOrder order, const QTransform
//      &deviceTransform) const
extern "C" Q_DECL_EXPORT
QList<QGraphicsItem *> *ritual_ZNK19QGraphicsSceneIndex5itemsERK7QPointFN2Qt17ItemSelectionModeENS3_9SortOrderERK10QTransform(
    const QGraphicsSceneIndex *self,
    const QPointF *pos,
    Qt::ItemSelectionMode mode,
    Qt::SortOrder order,
    const QTransform *deviceTransform) {
  return new QList<QGraphicsItem *>(
      self->items(
          *pos,
          mode,
          order,
          *deviceTransform));
}

//  QList<QGraphicsItem *> QGraphicsSceneIndex::items(const QRectF &rect,
//      Qt::ItemSelectionMode mode, Qt::SortOrder order, const QTransform
//      &deviceTransform) const
extern "C" Q_DECL_EXPORT
QList<QGraphicsItem *> *ritual_ZNK19QGraphicsSceneIndex5itemsERK6QRectFN2Qt17ItemSelectionModeENS3_9SortOrderERK10QTransform(
    const QGraphicsSceneIndex *self,
    const QRectF *rect,
    Qt::ItemSelectionMode mode,
    Qt::SortOrder order,
    const QTransform *deviceTransform) {
  return new QList<QGraphicsItem *>(
      self->items(
          *rect,
          mode,
          order,
          *deviceTransform));
}

//  QList<QGraphicsItem *> QGraphicsSceneIndex::items(const QPolygonF
//      &polygon, Qt::ItemSelectionMode mode, Qt::SortOrder order, const
//      QTransform &deviceTransform) const
extern "C" Q_DECL_EXPORT
QList<QGraphicsItem *> *ritual_ZNK19QGraphicsSceneIndex5itemsERK9QPolygonFN2Qt17ItemSelectionModeENS3_9SortOrderERK10QTransform(
    const QGraphicsSceneIndex *self,
    const QPolygonF *polygon,
    Qt::ItemSelectionMode mode,
    Qt::SortOrder order,
    const QTransform *deviceTransform) {
  return new QList<QGraphicsItem *>(
      self->items(
          *polygon,
          mode,
          order,
          *deviceTransform));
}

//  QList<QGraphicsItem *> QGraphicsSceneIndex::items(const QPainterPath
//      &path, Qt::ItemSelectionMode mode, Qt::SortOrder order, const
//      QTransform &deviceTransform) const
extern "C" Q_DECL_EXPORT
QList<QGraphicsItem *> *ritual_ZNK19QGraphicsSceneIndex5itemsERK12QPainterPathN2Qt17ItemSelectionModeENS3_9SortOrderERK10QTransform(
    const QGraphicsSceneIndex *self,
    const QPainterPath *path,
    Qt::ItemSelectionMode mode,
    Qt::SortOrder order,
    const QTransform *deviceTransform) {
  return new QList<QGraphicsItem *>(
      self->items(
          *path,
          mode,
          order,
          *deviceTransform));
}

//  QList<QGraphicsItem *> QGraphicsSceneIndex::estimateItems(const QPointF
//      &point, Qt::SortOrder order) const
extern "C" Q_DECL_EXPORT
QList<QGraphicsItem *> *ritual_ZNK19QGraphicsSceneIndex13estimateItemsERK7QPointFN2Qt9SortOrderE(
    const QGraphicsSceneIndex *self,
    const QPointF *point,
    Qt::SortOrder order) {
  return new QList<QGraphicsItem *>(self->estimateItems(*point, order));
}

//  QList<QGraphicsItem *> QGraphicsSceneIndex::estimateItems(const QRectF
//      &rect, Qt::SortOrder order) const
extern "C" Q_DECL_EXPORT
QList<QGraphicsItem *> *ritual_ZNK19QGraphicsSceneIndex13estimateItemsERK6QRectFN2Qt9SortOrderE(
    const QGraphicsSceneIndex *self,
    const QRectF *rect,
    Qt::SortOrder order) {
  return new QList<QGraphicsItem *>(self->estimateItems(*rect, order));
}

//  QList<QGraphicsItem *> QGraphicsSceneIndex::estimateTopLevelItems(const
//      QRectF &a0, Qt::SortOrder order) const
extern "C" Q_DECL_EXPORT
QList<QGraphicsItem *> *ritual_ZNK19QGraphicsSceneIndex21estimateTopLevelItemsERK6QRectFN2Qt9SortOrderE(
    const QGraphicsSceneIndex *self,
    const QRectF *a0,
    Qt::SortOrder order) {
  return new QList<QGraphicsItem *>(self->estimateTopLevelItems(*a0, order));
}

//  void QGraphicsSceneIndex::updateSceneRect(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGraphicsSceneIndex15updateSceneRectERK6QRectF(
    QGraphicsSceneIndex *self,
    const QRectF *rect) {
  self->updateSceneRect(*rect);
}

//  void QGraphicsSceneIndex::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGraphicsSceneIndex5clearEv(QGraphicsSceneIndex *self) {
  self->clear();
}

//  void QGraphicsSceneIndex::addItem(QGraphicsItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGraphicsSceneIndex7addItemEP13QGraphicsItem(
    QGraphicsSceneIndex *self,
    QGraphicsItem *item) {
  self->addItem(item);
}

//  void QGraphicsSceneIndex::removeItem(QGraphicsItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGraphicsSceneIndex10removeItemEP13QGraphicsItem(
    QGraphicsSceneIndex *self,
    QGraphicsItem *item) {
  self->removeItem(item);
}

//  void QGraphicsSceneIndex::deleteItem(QGraphicsItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGraphicsSceneIndex10deleteItemEP13QGraphicsItem(
    QGraphicsSceneIndex *self,
    QGraphicsItem *item) {
  self->deleteItem(item);
}

//  void QGraphicsSceneIndex::itemChange(const QGraphicsItem *item,
//      QGraphicsItem::GraphicsItemChange a1, const void *const value)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGraphicsSceneIndex10itemChangeEPK13QGraphicsItemNS0_18GraphicsItemChangeEPKv(
    QGraphicsSceneIndex *self,
    const QGraphicsItem *item,
    QGraphicsItem::GraphicsItemChange a1,
    const void *const value) {
  self->itemChange(item, a1, value);
}

//  void QGraphicsSceneIndex::prepareBoundingRectChange(const QGraphicsItem
//      *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGraphicsSceneIndex25prepareBoundingRectChangeEPK13QGraphicsItem(
    QGraphicsSceneIndex *self,
    const QGraphicsItem *item) {
  self->prepareBoundingRectChange(item);
}

//  QGraphicsSceneIndexPrivate *QGraphicsSceneIndex::d_func()
extern "C" Q_DECL_EXPORT
QGraphicsSceneIndexPrivate *ritual_ZN19QGraphicsSceneIndex6d_funcEv(
    QGraphicsSceneIndex *self) {
  return self->d_func();
}

//  const QGraphicsSceneIndexPrivate *QGraphicsSceneIndex::d_func() const
extern "C" Q_DECL_EXPORT
const QGraphicsSceneIndexPrivate *ritual_ZNK19QGraphicsSceneIndex6d_funcEv(
    const QGraphicsSceneIndex *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQGraphicsSceneIndex, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGraphicsSceneIndex(
    QGraphicsSceneIndex *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGraphicsSceneIndex *>(self)->take(key, call);
}

//  the method list moc wrote for QGraphicsSceneIndex, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QGraphicsSceneIndex() {
  return &QGraphicsSceneIndex::staticMetaObject;
}

//  void QGraphicsSceneIndex::updateSceneRect(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QGraphicsSceneIndex15updateSceneRectERK6QRectF(
    QGraphicsSceneIndex *self,
    const QRectF *rect) {
  static_cast<OwnQGraphicsSceneIndex *>(self)->OwnQGraphicsSceneIndex::updateSceneRect(
      *rect);
}

//  void QGraphicsSceneIndex::clear()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QGraphicsSceneIndex5clearEv(QGraphicsSceneIndex *self) {
  static_cast<OwnQGraphicsSceneIndex *>(self)->OwnQGraphicsSceneIndex::clear();
}

//  void QGraphicsSceneIndex::deleteItem(QGraphicsItem *item)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QGraphicsSceneIndex10deleteItemEP13QGraphicsItem(
    QGraphicsSceneIndex *self,
    QGraphicsItem *item) {
  static_cast<OwnQGraphicsSceneIndex *>(self)->OwnQGraphicsSceneIndex::deleteItem(
      item);
}

//  void QGraphicsSceneIndex::prepareBoundingRectChange(const QGraphicsItem
//      *item)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QGraphicsSceneIndex25prepareBoundingRectChangeEPK13QGraphicsItem(
    QGraphicsSceneIndex *self,
    const QGraphicsItem *item) {
  static_cast<OwnQGraphicsSceneIndex *>(self)->OwnQGraphicsSceneIndex::prepareBoundingRectChange(
      item);
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  QList<QGraphicsItem *> QGraphicsSceneIndex::items(const QPointF &pos,
//      Qt::ItemSelectionMode mode, Qt::SortOrder order, const QTransform
//      &deviceTransform) const
extern "C" Q_DECL_EXPORT
QList<QGraphicsItem *> *ritual_own_ZNK19QGraphicsSceneIndex5itemsERK7QPointFN2Qt17ItemSelectionModeENS3_9SortOrderERK10QTransform(
    const QGraphicsSceneIndex *self,
    const QPointF *pos,
    Qt::ItemSelectionMode mode,
    Qt::SortOrder order,
    const QTransform *deviceTransform) {
  return new QList<QGraphicsItem *>(
      self->QGraphicsSceneIndex::items(
          *pos,
          mode,
          order,
          *deviceTransform));
}

//  QList<QGraphicsItem *> QGraphicsSceneIndex::items(const QRectF &rect,
//      Qt::ItemSelectionMode mode, Qt::SortOrder order, const QTransform
//      &deviceTransform) const
extern "C" Q_DECL_EXPORT
QList<QGraphicsItem *> *ritual_own_ZNK19QGraphicsSceneIndex5itemsERK6QRectFN2Qt17ItemSelectionModeENS3_9SortOrderERK10QTransform(
    const QGraphicsSceneIndex *self,
    const QRectF *rect,
    Qt::ItemSelectionMode mode,
    Qt::SortOrder order,
    const QTransform *deviceTransform) {
  return new QList<QGraphicsItem *>(
      self->QGraphicsSceneIndex::items(
          *rect,
          mode,
          order,
          *deviceTransform));
}

//  QList<QGraphicsItem *> QGraphicsSceneIndex::items(const QPolygonF
//      &polygon, Qt::ItemSelectionMode mode, Qt::SortOrder order, const
//      QTransform &deviceTransform) const
extern "C" Q_DECL_EXPORT
QList<QGraphicsItem *> *ritual_own_ZNK19QGraphicsSceneIndex5itemsERK9QPolygonFN2Qt17ItemSelectionModeENS3_9SortOrderERK10QTransform(
    const QGraphicsSceneIndex *self,
    const QPolygonF *polygon,
    Qt::ItemSelectionMode mode,
    Qt::SortOrder order,
    const QTransform *deviceTransform) {
  return new QList<QGraphicsItem *>(
      self->QGraphicsSceneIndex::items(
          *polygon,
          mode,
          order,
          *deviceTransform));
}

//  QList<QGraphicsItem *> QGraphicsSceneIndex::items(const QPainterPath
//      &path, Qt::ItemSelectionMode mode, Qt::SortOrder order, const
//      QTransform &deviceTransform) const
extern "C" Q_DECL_EXPORT
QList<QGraphicsItem *> *ritual_own_ZNK19QGraphicsSceneIndex5itemsERK12QPainterPathN2Qt17ItemSelectionModeENS3_9SortOrderERK10QTransform(
    const QGraphicsSceneIndex *self,
    const QPainterPath *path,
    Qt::ItemSelectionMode mode,
    Qt::SortOrder order,
    const QTransform *deviceTransform) {
  return new QList<QGraphicsItem *>(
      self->QGraphicsSceneIndex::items(
          *path,
          mode,
          order,
          *deviceTransform));
}

//  QList<QGraphicsItem *> QGraphicsSceneIndex::estimateItems(const QPointF
//      &point, Qt::SortOrder order) const
extern "C" Q_DECL_EXPORT
QList<QGraphicsItem *> *ritual_own_ZNK19QGraphicsSceneIndex13estimateItemsERK7QPointFN2Qt9SortOrderE(
    const QGraphicsSceneIndex *self,
    const QPointF *point,
    Qt::SortOrder order) {
  return new QList<QGraphicsItem *>(
      self->QGraphicsSceneIndex::estimateItems(
          *point,
          order));
}

//  QList<QGraphicsItem *> QGraphicsSceneIndex::estimateTopLevelItems(const
//      QRectF &a0, Qt::SortOrder order) const
extern "C" Q_DECL_EXPORT
QList<QGraphicsItem *> *ritual_own_ZNK19QGraphicsSceneIndex21estimateTopLevelItemsERK6QRectFN2Qt9SortOrderE(
    const QGraphicsSceneIndex *self,
    const QRectF *a0,
    Qt::SortOrder order) {
  return new QList<QGraphicsItem *>(
      self->QGraphicsSceneIndex::estimateTopLevelItems(
          *a0,
          order));
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  void QGraphicsSceneIndex::itemChange(const QGraphicsItem *item,
//      QGraphicsItem::GraphicsItemChange a1, const void *const value)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QGraphicsSceneIndex10itemChangeEPK13QGraphicsItemNS0_18GraphicsItemChangeEPKv(
    QGraphicsSceneIndex *self,
    const QGraphicsItem *item,
    QGraphicsItem::GraphicsItemChange a1,
    const void *const value) {
  static_cast<OwnQGraphicsSceneIndex *>(self)->OwnQGraphicsSceneIndex::itemChange(
      item,
      a1,
      value);
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
