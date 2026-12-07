//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qgraphicssceneindex_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(graphicsview)
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qgraphicssceneindex_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif
#include <QtGui/qpainterpath.h>
#include <QtCore/qrect.h>
#include <QtGui/qtransform.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdebug.h>
#include <QtWidgets/qgraphicsscene.h>
#include <QtWidgets/private/qgraphicsitem_p.h>
#include <QtWidgets/private/qgraphicsscene_p.h>
#include <QtWidgets/qgraphicswidget.h>
#include <QtWidgets/private/qgraphicssceneindex_p.h>
#include <QtWidgets/private/qgraphicsscenebsptreeindex_p.h>
#include <QtGui/qpainterpath.h>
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

//  from src/widgets/graphicsview/qgraphicssceneindex.cpp, line 179, as _ZN26QGraphicsSceneIndexPrivateC1EP14QGraphicsScene
inline QGraphicsSceneIndexPrivate::QGraphicsSceneIndexPrivate(QGraphicsScene *scene) : scene(scene)
{
}

//  from src/widgets/graphicsview/qgraphicssceneindex.cpp, line 186, as _ZN26QGraphicsSceneIndexPrivateD1Ev
inline QGraphicsSceneIndexPrivate::~QGraphicsSceneIndexPrivate()
{
}

//  from src/widgets/graphicsview/qgraphicssceneindex.cpp, line 306, as _ZN26QGraphicsSceneIndexPrivate4initEv
inline void QGraphicsSceneIndexPrivate::init()
{
    if (!scene)
        return;

    QObject::connect(scene, SIGNAL(sceneRectChanged(QRectF)),
                     q_func(), SLOT(updateSceneRect(QRectF)));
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
//  -----------------------------------------------------------------------

//  A QGraphicsSceneIndexPrivate that Python can take functions over in. Every QGraphicsSceneIndexPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQGraphicsSceneIndexPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQGraphicsSceneIndexPrivate : public QGraphicsSceneIndexPrivate {
public:
  using QGraphicsSceneIndexPrivate::QGraphicsSceneIndexPrivate;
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
      CuteQGraphicsSceneIndexPrivateCall0 cuteCall = reinterpret_cast<CuteQGraphicsSceneIndexPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QGraphicsSceneIndex *QGraphicsSceneIndexPrivate::q_func()
extern "C" Q_DECL_EXPORT
QGraphicsSceneIndex *ritual_ZN26QGraphicsSceneIndexPrivate6q_funcEv(
    QGraphicsSceneIndexPrivate *self) {
  return self->q_func();
}

//  const QGraphicsSceneIndex *QGraphicsSceneIndexPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QGraphicsSceneIndex *ritual_ZNK26QGraphicsSceneIndexPrivate6q_funcEv(
    const QGraphicsSceneIndexPrivate *self) {
  return self->q_func();
}

//  QGraphicsSceneIndexPrivate::QGraphicsSceneIndexPrivate(QGraphicsScene
//      *scene)
extern "C" Q_DECL_EXPORT
QGraphicsSceneIndexPrivate *ritual_ZN26QGraphicsSceneIndexPrivateC1EP14QGraphicsScene(
    QGraphicsScene *scene) {
  return new CuteQGraphicsSceneIndexPrivate(scene);
}

//  QGraphicsSceneIndexPrivate::~QGraphicsSceneIndexPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QGraphicsSceneIndexPrivateD1Ev(
    QGraphicsSceneIndexPrivate *self) {
  delete self;
}

//  void QGraphicsSceneIndexPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QGraphicsSceneIndexPrivate4initEv(
    QGraphicsSceneIndexPrivate *self) {
  self->init();
}

//  bool QGraphicsSceneIndexPrivate::itemCollidesWithPath(const QGraphicsItem
//      *item, const QPainterPath &path, Qt::ItemSelectionMode mode)
extern "C" Q_DECL_EXPORT
bool ritual_ZN26QGraphicsSceneIndexPrivate20itemCollidesWithPathEPK13QGraphicsItemRK12QPainterPathN2Qt17ItemSelectionModeE(
    const QGraphicsItem *item,
    const QPainterPath *path,
    Qt::ItemSelectionMode mode) {
  return QGraphicsSceneIndexPrivate::itemCollidesWithPath(item, *path, mode);
}

//  void QGraphicsSceneIndexPrivate::recursive_items_helper(QGraphicsItem
//      *item, QRectF exposeRect, QGraphicsSceneIndexIntersector intersect,
//      QList<QGraphicsItem *> *items, const QTransform &viewTransform,
//      Qt::ItemSelectionMode mode, qreal parentOpacity, const void
//      *intersectData) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK26QGraphicsSceneIndexPrivate22recursive_items_helperEP13QGraphicsItem6QRectFPFbPKS0_RKS2_N2Qt17ItemSelectionModeERK10QTransformPKvEP5QListIS1_ESB_S8_dSD_(
    const QGraphicsSceneIndexPrivate *self,
    QGraphicsItem *item,
    const QRectF *exposeRect,
    void *intersect,
    QList<QGraphicsItem *> *items,
    const QTransform *viewTransform,
    Qt::ItemSelectionMode mode,
    qreal parentOpacity,
    const void *intersectData) {
  self->recursive_items_helper(
      item,
      *exposeRect,
      reinterpret_cast<QGraphicsSceneIndexIntersector>(intersect),
      items,
      *viewTransform,
      mode,
      parentOpacity,
      intersectData);
}

//  void QGraphicsSceneIndexPrivate::items_helper(const QRectF &rect,
//      QGraphicsSceneIndexIntersector intersect, QList<QGraphicsItem *>
//      *items, const QTransform &viewTransform, Qt::ItemSelectionMode mode,
//      Qt::SortOrder order, const void *intersectData) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK26QGraphicsSceneIndexPrivate12items_helperERK6QRectFPFbPK13QGraphicsItemS2_N2Qt17ItemSelectionModeERK10QTransformPKvEP5QListIPS3_ESA_S7_NS6_9SortOrderESC_(
    const QGraphicsSceneIndexPrivate *self,
    const QRectF *rect,
    void *intersect,
    QList<QGraphicsItem *> *items,
    const QTransform *viewTransform,
    Qt::ItemSelectionMode mode,
    Qt::SortOrder order,
    const void *intersectData) {
  self->items_helper(
      *rect,
      reinterpret_cast<QGraphicsSceneIndexIntersector>(intersect),
      items,
      *viewTransform,
      mode,
      order,
      intersectData);
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  reads the data member QGraphicsScene * QGraphicsSceneIndexPrivate::scene
extern "C" Q_DECL_EXPORT
QGraphicsScene *ritual_get_26QGraphicsSceneIndexPrivate5scene(
    QGraphicsSceneIndexPrivate *self) {
  return self->scene;
}

//  writes the data member QGraphicsScene * QGraphicsSceneIndexPrivate::scene
extern "C" Q_DECL_EXPORT
void ritual_set_26QGraphicsSceneIndexPrivate5scene(
    QGraphicsSceneIndexPrivate *self,
    QGraphicsScene *value) {
  self->scene = value;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  a Python function taken by a CuteQGraphicsSceneIndexPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGraphicsSceneIndexPrivate(
    QGraphicsSceneIndexPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGraphicsSceneIndexPrivate *>(self)->take(key, call);
}

//  the QMetaType of QGraphicsSceneIndexPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGraphicsSceneIndexPrivate() {
  return new QMetaType(QMetaType::fromType<QGraphicsSceneIndexPrivate>());
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
