//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qgraphicsitem_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicseffect)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpathclipper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qgraphicsitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtGui/qpixmap.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qgraphicseffect_p.h>
#include <QtWidgets/private/qgraphicsitem_p.h>
#include <QtWidgets/qgraphicsitem.h>
#include <QtGui/qimage.h>
#include <QtGui/qpainter.h>
#include <QtGui/qpaintengine.h>
#include <QtCore/qrect.h>
#include <QtCore/qdebug.h>
#include <QtGui/private/qdrawhelper_p.h>
#include <QtWidgets/qgraphicsitem.h>
#include <QtWidgets/qgraphicsscene.h>
#include <QtWidgets/private/qgraphicsscene_p.h>
#include <QtWidgets/qgraphicssceneevent.h>
#include <QtWidgets/qgraphicsview.h>
#include <QtWidgets/qgraphicswidget.h>
#include <QtWidgets/qgraphicsproxywidget.h>
#include <QtWidgets/private/qgraphicsscenebsptreeindex_p.h>
#include <QtCore/qbitarray.h>
#include <QtCore/qpoint.h>
#include <QtCore/qstack.h>
#include <QtCore/qvariant.h>
#include <QtCore/qvarlengtharray.h>
#include <QtCore/qnumeric.h>
#include <QtWidgets/qapplication.h>
#include <QtGui/qbitmap.h>
#include <QtGui/qpainter.h>
#include <QtGui/qpainterpath.h>
#include <QtGui/qpixmapcache.h>
#include <QtWidgets/qstyleoption.h>
#include <QtGui/qevent.h>
#include <QtGui/qinputmethod.h>
#if QT_CONFIG(graphicseffect)
#include <QtWidgets/qgraphicseffect.h>
#endif
#include <QtWidgets/private/qgraphicsitem_p.h>
#include <QtWidgets/private/qgraphicswidget_p.h>
#include <QtWidgets/private/qwidgettextcontrol_p.h>
#include <QtGui/private/qtextdocumentlayout_p.h>
#include <QtGui/private/qtextengine_p.h>
#include <QtWidgets/private/qwidget_p.h>
#include <QtWidgets/private/qapplication_p.h>
#include <QtWidgets/private/qgesturemanager_p.h>
#include <QtCore/private/qdebug_p.h>
#include <QtWidgets/qgraphicsscene.h>
#include <QtWidgets/qgraphicsitem.h>
#include <QtWidgets/private/qgraphicsitem_p.h>
#include <QtWidgets/qgraphicslayout.h>
#include <QtWidgets/private/qgraphicsscene_p.h>
#include <QtWidgets/qgraphicssceneevent.h>
#include <QtWidgets/qgraphicsview.h>
#include <QtWidgets/private/qgraphicsview_p.h>
#include <QtWidgets/qgraphicswidget.h>
#include <QtWidgets/private/qgraphicswidget_p.h>
#include <QtWidgets/private/qgraphicssceneindex_p.h>
#include <QtWidgets/private/qgraphicsscenebsptreeindex_p.h>
#include <QtWidgets/private/qgraphicsscenelinearindex_p.h>
#include <QtCore/qdebug.h>
#include <QtCore/qlist.h>
#include <QtCore/qmath.h>
#include <QtCore/qrect.h>
#include <QtCore/qset.h>
#include <QtCore/qstack.h>
#include <QtCore/qvarlengtharray.h>
#include <QtCore/QMetaMethod>
#include <QtWidgets/qapplication.h>
#include <QtGui/qevent.h>
#include <QtWidgets/qgraphicslayout.h>
#include <QtWidgets/qgraphicsproxywidget.h>
#include <QtWidgets/qgraphicswidget.h>
#include <QtGui/qpaintengine.h>
#include <QtGui/qpainter.h>
#include <QtGui/qpainterpath.h>
#include <QtGui/qpixmapcache.h>
#include <QtGui/qpolygon.h>
#include <QtGui/qpointingdevice.h>
#include <QtWidgets/qstyleoption.h>
#if QT_CONFIG(tooltip)
#include <QtWidgets/qtooltip.h>
#endif
#include <QtGui/qtransform.h>
#include <QtGui/qinputmethod.h>
#include <QtWidgets/private/qapplication_p.h>
#include <QtGui/private/qevent_p.h>
#include <QtGui/private/qeventpoint_p.h>
#include <QtCore/private/qobject_p.h>
#if QT_CONFIG(graphicseffect)
#include <QtWidgets/private/qgraphicseffect_p.h>
#endif
#include <QtWidgets/private/qgesturemanager_p.h>
#include <QtGui/private/qpathclipper_p.h>
#include <QtCore/qpointer.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/widgets/graphicsview/qgraphicsscene.cpp, line 4772, as local:qgraphicsscene.cpp:setClip
static inline void setClip(QPainter *painter, QGraphicsItem *item)
{
    painter->save();
    QRectF clipRect;
    const QPainterPath clipPath(item->shape());
    if (QPathClipper::pathToRect(clipPath, &clipRect))
        painter->setClipRect(clipRect.normalized(), Qt::IntersectClip);
    else
        painter->setClipPath(clipPath, Qt::IntersectClip);
}

//  from src/widgets/graphicsview/qgraphicsscene.cpp, line 4783, as local:qgraphicsscene.cpp:setWorldTransform
static inline void setWorldTransform(QPainter *painter, const QTransform *const transformPtr,
                                     const QTransform *effectTransform)
{
    Q_ASSERT(transformPtr);
    if (effectTransform)
        painter->setWorldTransform(*transformPtr * *effectTransform);
    else
        painter->setWorldTransform(*transformPtr);
}

//  from src/widgets/effects/qgraphicseffect.cpp, line 345, as _ZN28QGraphicsEffectSourcePrivateD2Ev
inline QGraphicsEffectSourcePrivate::~QGraphicsEffectSourcePrivate()
{
    invalidateCache();
}

//  from src/widgets/graphicsview/qgraphicsitem.cpp, line 11039, as _ZN32QGraphicsItemEffectSourcePrivate4drawEP8QPainter
#if QT_CONFIG(graphicseffect)
inline void QGraphicsItemEffectSourcePrivate::draw(QPainter *painter)
{
    if (!info) {
        qWarning("QGraphicsEffectSource::draw: Can only begin as a result of QGraphicsEffect::draw");
        return;
    }

    Q_ASSERT(item->d_ptr->scene);
    QGraphicsScenePrivate *scened = item->d_ptr->scene->d_func();
    if (painter == info->painter) {
        scened->draw(item, painter, info->viewTransform, info->transformPtr, info->exposedRegion,
                     info->widget, info->opacity, info->effectTransform, info->wasDirtySceneTransform,
                     info->drawItem);
    } else {
        QTransform effectTransform = info->painter->worldTransform().inverted();
        effectTransform *= painter->worldTransform();
        scened->draw(item, painter, info->viewTransform, info->transformPtr, info->exposedRegion,
                     info->widget, info->opacity, &effectTransform, info->wasDirtySceneTransform,
                     info->drawItem);
    }
}
#endif  // QT_CONFIG(graphicseffect)

//  from src/widgets/graphicsview/qgraphicsitem.cpp, line 11018, as _ZNK32QGraphicsItemEffectSourcePrivate12boundingRectEN2Qt16CoordinateSystemE
#if QT_CONFIG(graphicseffect)
inline QRectF QGraphicsItemEffectSourcePrivate::boundingRect(Qt::CoordinateSystem system) const
{
    const bool deviceCoordinates = (system == Qt::DeviceCoordinates);
    if (!info && deviceCoordinates) {
        // Device coordinates without info not yet supported.
        qWarning("QGraphicsEffectSource::boundingRect: Not yet implemented, lacking device context");
        return QRectF();
    }

    QRectF rect = item->boundingRect();
    if (!item->d_ptr->children.isEmpty())
        rect |= item->childrenBoundingRect();

    if (deviceCoordinates) {
        Q_ASSERT(info->painter);
        rect = info->painter->worldTransform().mapRect(rect);
    }

    return rect;
}
#endif  // QT_CONFIG(graphicseffect)

//  from src/widgets/graphicsview/qgraphicsitem.cpp, line 11093, as _ZNK32QGraphicsItemEffectSourcePrivate6pixmapEN2Qt16CoordinateSystemEP6QPointN15QGraphicsEffect13PixmapPadModeE
#if QT_CONFIG(graphicseffect)
inline QPixmap QGraphicsItemEffectSourcePrivate::pixmap(Qt::CoordinateSystem system, QPoint *offset,
                                                 QGraphicsEffect::PixmapPadMode mode) const
{
    const bool deviceCoordinates = (system == Qt::DeviceCoordinates);
    if (!info && deviceCoordinates) {
        // Device coordinates without info not yet supported.
        qWarning("QGraphicsEffectSource::pixmap: Not yet implemented, lacking device context");
        return QPixmap();
    }
    if (!item->d_ptr->scene)
        return QPixmap();
    QGraphicsScenePrivate *scened = item->d_ptr->scene->d_func();

    bool unpadded;
    const QRectF sourceRect = boundingRect(system);
    QRectF effectRectF = paddedEffectRect(system, mode, sourceRect, &unpadded);
    QRect effectRect = effectRectF.toAlignedRect();

    if (offset)
        *offset = effectRect.topLeft();

    bool untransformed = !deviceCoordinates
            || info->painter->worldTransform().type() <= QTransform::TxTranslate;
    if (untransformed && unpadded && isPixmap()) {
        if (offset)
            *offset = boundingRect(system).topLeft().toPoint();
        return static_cast<QGraphicsPixmapItem *>(item)->pixmap();
    }

    if (effectRect.isEmpty())
        return QPixmap();

    const auto dpr = info ? info->painter->device()->devicePixelRatio() : 1.0;
    QPixmap pixmap(QRectF(effectRectF.topLeft(), effectRectF.size() * dpr).toAlignedRect().size());
    pixmap.setDevicePixelRatio(dpr);
    pixmap.fill(Qt::transparent);
    QPainter pixmapPainter(&pixmap);
    pixmapPainter.setRenderHints(info ? info->painter->renderHints() : QPainter::TextAntialiasing);

    QTransform effectTransform = QTransform::fromTranslate(-effectRect.x(), -effectRect.y());
    if (deviceCoordinates && info->effectTransform)
        effectTransform *= *info->effectTransform;

    if (!info) {
        // Logical coordinates without info.
        QTransform sceneTransform = item->sceneTransform();
        QTransform newEffectTransform = sceneTransform.inverted();
        newEffectTransform *= effectTransform;
        scened->draw(item, &pixmapPainter, nullptr, &sceneTransform, nullptr, nullptr, qreal(1.0),
                     &newEffectTransform, false, true);
    } else if (deviceCoordinates) {
        // Device coordinates with info.
        scened->draw(item, &pixmapPainter, info->viewTransform, info->transformPtr, nullptr,
                     info->widget, info->opacity, &effectTransform, info->wasDirtySceneTransform,
                     info->drawItem);
    } else {
        // Item coordinates with info.
        QTransform newEffectTransform = info->transformPtr->inverted();
        newEffectTransform *= effectTransform;
        scened->draw(item, &pixmapPainter, info->viewTransform, info->transformPtr, nullptr,
                     info->widget, info->opacity, &newEffectTransform, info->wasDirtySceneTransform,
                     info->drawItem);
    }

    pixmapPainter.end();

    return pixmap;
}
#endif  // QT_CONFIG(graphicseffect)

//  from src/widgets/effects/qgraphicseffect.cpp, line 355, as _ZNK28QGraphicsEffectSourcePrivate15invalidateCacheENS_16InvalidateReasonE
inline void QGraphicsEffectSourcePrivate::invalidateCache(InvalidateReason reason) const
{
    if (m_cachedMode != QGraphicsEffect::PadToEffectiveBoundingRect
        && (reason == EffectRectChanged
            || (reason == TransformChanged && m_cachedSystem == Qt::LogicalCoordinates))) {
        return;
    }

    QPixmapCache::remove(m_cacheKey);
}

//  from src/widgets/graphicsview/qgraphicsitem.cpp, line 11062, as _ZNK32QGraphicsItemEffectSourcePrivate16paddedEffectRectEN2Qt16CoordinateSystemEN15QGraphicsEffect13PixmapPadModeERK6QRectFPb
#if QT_CONFIG(graphicseffect)
inline QRectF QGraphicsItemEffectSourcePrivate::paddedEffectRect(Qt::CoordinateSystem system, QGraphicsEffect::PixmapPadMode mode, const QRectF &sourceRect, bool *unpadded) const
{
    QRectF effectRectF;

    if (unpadded)
        *unpadded = false;

    if (mode == QGraphicsEffect::PadToEffectiveBoundingRect) {
        if (info) {
            QRectF deviceRect = system == Qt::DeviceCoordinates ? sourceRect : info->painter->worldTransform().mapRect(sourceRect);
            effectRectF = item->graphicsEffect()->boundingRectFor(deviceRect);
            if (unpadded)
                *unpadded = (effectRectF.size() == sourceRect.size());
            if (info && system == Qt::LogicalCoordinates)
                effectRectF = info->painter->worldTransform().inverted().mapRect(effectRectF);
        } else {
            // no choice but to send a logical coordinate bounding rect to boundingRectFor
            effectRectF = item->graphicsEffect()->boundingRectFor(sourceRect);
        }
    } else if (mode == QGraphicsEffect::PadToTransparentBorder) {
        // adjust by 1.5 to account for cosmetic pens
        effectRectF = sourceRect.adjusted(-1.5, -1.5, 1.5, 1.5);
    } else {
        effectRectF = sourceRect;
        if (unpadded)
            *unpadded = true;
    }

    return effectRectF;
}
#endif  // QT_CONFIG(graphicseffect)

//  from src/widgets/graphicsview/qgraphicsscene.cpp, line 4188, as local:qgraphicsscene.cpp:_q_paintItem
static void _q_paintItem(QGraphicsItem *item, QPainter *painter,
                         const QStyleOptionGraphicsItem *option, QWidget *widget,
                         bool useWindowOpacity, bool painterStateProtection)
{
    if (!item->isWidget()) {
        item->paint(painter, option, widget);
        return;
    }
    QGraphicsWidget *widgetItem = static_cast<QGraphicsWidget *>(item);
    QGraphicsProxyWidget *proxy = qobject_cast<QGraphicsProxyWidget *>(widgetItem);
    const qreal windowOpacity = (proxy && proxy->widget() && useWindowOpacity)
                                ? proxy->widget()->windowOpacity() : 1.0;
    const qreal oldPainterOpacity = painter->opacity();

    if (qFuzzyIsNull(windowOpacity))
        return;
    // Set new painter opacity.
    if (windowOpacity < 1.0)
        painter->setOpacity(oldPainterOpacity * windowOpacity);

    // set layoutdirection on the painter
    Qt::LayoutDirection oldLayoutDirection = painter->layoutDirection();
    painter->setLayoutDirection(widgetItem->layoutDirection());

    if (widgetItem->isWindow() && widgetItem->windowType() != Qt::Popup && widgetItem->windowType() != Qt::ToolTip
        && !(widgetItem->windowFlags() & Qt::FramelessWindowHint)) {
        if (painterStateProtection)
            painter->save();
        widgetItem->paintWindowFrame(painter, option, widget);
        if (painterStateProtection)
            painter->restore();
    } else if (widgetItem->autoFillBackground()) {
        painter->fillRect(option->exposedRect, widgetItem->palette().window());
    }

    widgetItem->paint(painter, option, widget);

    // Restore layoutdirection on the painter.
    painter->setLayoutDirection(oldLayoutDirection);
    // Restore painter opacity.
    if (windowOpacity < 1.0)
        painter->setOpacity(oldPainterOpacity);
}

//  from src/widgets/graphicsview/qgraphicsscene.cpp, line 4232, as local:qgraphicsscene.cpp:_q_paintIntoCache
static void _q_paintIntoCache(QPixmap *pix, QGraphicsItem *item, const QRegion &pixmapExposed,
                              const QTransform &itemToPixmap, QPainter::RenderHints renderHints,
                              const QStyleOptionGraphicsItem *option, bool painterStateProtection)
{
    QPixmap subPix;
    QPainter pixmapPainter;
    QRect br = pixmapExposed.boundingRect();

    // Don't use subpixmap if we get a full update.
    if (pixmapExposed.isEmpty() || (pixmapExposed.rectCount() == 1 && br.contains(pix->rect()))) {
        pix->fill(Qt::transparent);
        pixmapPainter.begin(pix);
    } else {
        subPix = QPixmap(br.size() * pix->devicePixelRatio());
        subPix.setDevicePixelRatio(pix->devicePixelRatio());
        subPix.fill(Qt::transparent);
        pixmapPainter.begin(&subPix);
        pixmapPainter.translate(-br.topLeft());
        if (!pixmapExposed.isEmpty()) {
            // Applied to subPix; paint is adjusted to the coordinate space is
            // correct.
            pixmapPainter.setClipRegion(pixmapExposed);
        }
    }

    pixmapPainter.setRenderHints(pixmapPainter.renderHints(), false);
    pixmapPainter.setRenderHints(renderHints, true);
    pixmapPainter.setWorldTransform(itemToPixmap, true);

    // Render.
    _q_paintItem(item, &pixmapPainter, option, nullptr, false, painterStateProtection);
    pixmapPainter.end();

    if (!subPix.isNull()) {
        // Blit the subpixmap into the main pixmap.
        pixmapPainter.begin(pix);
        pixmapPainter.setCompositionMode(QPainter::CompositionMode_Source);
        pixmapPainter.setClipRegion(pixmapExposed);
        pixmapPainter.drawPixmap(br.topLeft(), subPix);
        pixmapPainter.end();
    }
}

//  from src/widgets/graphicsview/qgraphicsscene.cpp, line 4277, as local:qgraphicsscene.cpp:transformIsSimple
static inline bool transformIsSimple(const QTransform& transform)
{
    QTransform::TransformationType type = transform.type();
    if (type <= QTransform::TxScale) {
        return true;
    } else if (type == QTransform::TxRotate) {
        // Check for 90, and 270 degree rotations.
        qreal m11 = transform.m11();
        qreal m12 = transform.m12();
        qreal m21 = transform.m21();
        qreal m22 = transform.m22();
        if (m11 == 0.0f && m22 == 0.0f) {
            if (m12 == 1.0f && m21 == -1.0f)
                return true; // 90 degrees.
            else if (m12 == -1.0f && m21 == 1.0f)
                return true; // 270 degrees.
            else if (m12 == -1.0f && m21 == -1.0f)
                return true; // 90 degrees inverted y.
            else if (m12 == 1.0f && m21 == 1.0f)
                return true; // 270 degrees inverted y.
        }
    }
    return false;
}

//  from src/widgets/graphicsview/qgraphicsscene.cpp, line 4793, as _ZN21QGraphicsScenePrivate4drawEP13QGraphicsItemP8QPainterPK10QTransformS6_P7QRegionP7QWidgetdS6_bb
inline void QGraphicsScenePrivate::draw(QGraphicsItem *item, QPainter *painter, const QTransform *const viewTransform,
                                 const QTransform *const transformPtr, QRegion *exposedRegion, QWidget *widget,
                                 qreal opacity, const QTransform *effectTransform,
                                 bool wasDirtyParentSceneTransform, bool drawItem)
{
    const auto &children = item->d_ptr->children;

    const bool itemIsFullyTransparent = QGraphicsItemPrivate::isOpacityNull(opacity);
    const bool itemClipsChildrenToShape = (item->d_ptr->flags & QGraphicsItem::ItemClipsChildrenToShape);
    const bool itemHasChildren = !children.isEmpty();
    bool setChildClip = itemClipsChildrenToShape;
    bool itemHasChildrenStackedBehind = false;

    int i = 0;
    if (itemHasChildren) {
        if (itemClipsChildrenToShape)
            setWorldTransform(painter, transformPtr, effectTransform);

        item->d_ptr->ensureSortedChildren();
        // Items with the 'ItemStacksBehindParent' flag are put in front of the list
        // so all we have to do is to check the first item.
        itemHasChildrenStackedBehind = (children.at(0)->d_ptr->flags
                                        & QGraphicsItem::ItemStacksBehindParent);

        if (itemHasChildrenStackedBehind) {
            if (itemClipsChildrenToShape) {
                setClip(painter, item);
                setChildClip = false;
            }

            // Draw children behind
            for (i = 0; i < children.size(); ++i) {
                QGraphicsItem *child = children.at(i);
                if (wasDirtyParentSceneTransform)
                    child->d_ptr->dirtySceneTransform = 1;
                if (!(child->d_ptr->flags & QGraphicsItem::ItemStacksBehindParent))
                    break;
                if (itemIsFullyTransparent && !(child->d_ptr->flags & QGraphicsItem::ItemIgnoresParentOpacity))
                    continue;
                drawSubtreeRecursive(child, painter, viewTransform, exposedRegion, widget, opacity, effectTransform);
            }
        }
    }

    // Draw item
    if (drawItem) {
        Q_ASSERT(!itemIsFullyTransparent);
        Q_ASSERT(!(item->d_ptr->flags & QGraphicsItem::ItemHasNoContents));
        Q_ASSERT(transformPtr);
        item->d_ptr->initStyleOption(&styleOptionTmp, *transformPtr, exposedRegion
                                     ? *exposedRegion : QRegion(), exposedRegion == nullptr);

        const bool itemClipsToShape = item->d_ptr->flags & QGraphicsItem::ItemClipsToShape;
        bool restorePainterClip = false;

        if (!itemHasChildren || !itemClipsChildrenToShape) {
            // Item does not have children or clip children to shape.
            setWorldTransform(painter, transformPtr, effectTransform);
            if ((restorePainterClip = itemClipsToShape))
                setClip(painter, item);
        } else if (itemHasChildrenStackedBehind){
            // Item clips children to shape and has children stacked behind, which means
            // the painter is already clipped to the item's shape.
            if (itemClipsToShape) {
                // The clip is already correct. Ensure correct world transform.
                setWorldTransform(painter, transformPtr, effectTransform);
            } else {
                // Remove clip (this also ensures correct world transform).
                painter->restore();
                setChildClip = true;
            }
        } else if (itemClipsToShape) {
            // Item clips children and itself to shape. It does not have hildren stacked
            // behind, which means the clip has not yet been set. We set it now and re-use it
            // for the children.
            setClip(painter, item);
            setChildClip = false;
        }

        if (painterStateProtection && !restorePainterClip)
            painter->save();

        painter->setOpacity(opacity);
        if (!item->d_ptr->cacheMode && !item->d_ptr->isWidget)
            item->paint(painter, &styleOptionTmp, widget);
        else
            drawItemHelper(item, painter, &styleOptionTmp, widget, painterStateProtection);

        if (painterStateProtection || restorePainterClip)
            painter->restore();

        static int drawRect = qEnvironmentVariableIntValue("QT_DRAW_SCENE_ITEM_RECTS");
        if (drawRect) {
            QPen oldPen = painter->pen();
            QBrush oldBrush = painter->brush();
            quintptr ptr = reinterpret_cast<quintptr>(item);
            const QColor color = QColor::fromHsv(ptr % 255, 255, 255);
            painter->setPen(color);
            painter->setBrush(Qt::NoBrush);
            painter->drawRect(adjustedItemBoundingRect(item));
            painter->setPen(oldPen);
            painter->setBrush(oldBrush);
        }
    }

    // Draw children in front
    if (itemHasChildren) {
        if (setChildClip)
            setClip(painter, item);

        for (; i < children.size(); ++i) {
            QGraphicsItem *child = children.at(i);
            if (wasDirtyParentSceneTransform)
                child->d_ptr->dirtySceneTransform = 1;
            if (itemIsFullyTransparent && !(child->d_ptr->flags & QGraphicsItem::ItemIgnoresParentOpacity))
                continue;
            drawSubtreeRecursive(child, painter, viewTransform, exposedRegion, widget, opacity, effectTransform);
        }

        // Restore child clip
        if (itemClipsChildrenToShape)
            painter->restore();
    }
}

//  from src/widgets/graphicsview/qgraphicsscene.cpp, line 4307, as _ZN21QGraphicsScenePrivate14drawItemHelperEP13QGraphicsItemP8QPainterPK24QStyleOptionGraphicsItemP7QWidgetb
inline void QGraphicsScenePrivate::drawItemHelper(QGraphicsItem *item, QPainter *painter,
                                           const QStyleOptionGraphicsItem *option, QWidget *widget,
                                           bool painterStateProtection)
{
    QGraphicsItemPrivate *itemd = item->d_ptr.data();
    QGraphicsItem::CacheMode cacheMode = QGraphicsItem::CacheMode(itemd->cacheMode);

    // Render directly, using no cache.
    if (cacheMode == QGraphicsItem::NoCache) {
        _q_paintItem(static_cast<QGraphicsWidget *>(item), painter, option, widget, true, painterStateProtection);
        return;
    }

    const qreal devicePixelRatio = painter->device()->devicePixelRatio();
    const qreal oldPainterOpacity = painter->opacity();
    qreal newPainterOpacity = oldPainterOpacity;
    QGraphicsProxyWidget *proxy = item->isWidget() ? qobject_cast<QGraphicsProxyWidget *>(static_cast<QGraphicsWidget *>(item)) : 0;
    if (proxy && proxy->widget()) {
        const qreal windowOpacity = proxy->widget()->windowOpacity();
        if (windowOpacity < 1.0)
            newPainterOpacity *= windowOpacity;
    }

    // Item's (local) bounding rect
    QRectF brect = item->boundingRect();
    QRectF adjustedBrect(brect);
    _q_adjustRect(&adjustedBrect);
    if (adjustedBrect.isEmpty())
        return;

    // Fetch the off-screen transparent buffer and exposed area info.
    QPixmapCache::Key pixmapKey;
    QPixmap pix;

    bool pixmapFound;
    QGraphicsItemCache *itemCache = itemd->extraItemCache();
    if (cacheMode == QGraphicsItem::ItemCoordinateCache) {
        pixmapKey = itemCache->key;
    } else {
        pixmapKey = itemCache->deviceData.value(widget).key;
    }

    // Find pixmap in cache.
    pixmapFound = QPixmapCache::find(pixmapKey, &pix);

    // Render using item coordinate cache mode.
    if (cacheMode == QGraphicsItem::ItemCoordinateCache) {
        QSize pixmapSize;
        bool fixedCacheSize = itemCache->fixedSize.isValid();
        QRect br = brect.toAlignedRect();
        if (fixedCacheSize) {
            pixmapSize = itemCache->fixedSize;
        } else {
            pixmapSize = br.size();
        }

        pixmapSize *= devicePixelRatio;

        // Create or recreate the pixmap.
        int adjust = itemCache->fixedSize.isValid() ? 0 : 2;
        QSize adjustSize(adjust*2, adjust*2);
        br.adjust(-adjust / devicePixelRatio, -adjust / devicePixelRatio, adjust / devicePixelRatio, adjust / devicePixelRatio);
        if (pix.isNull() || (!fixedCacheSize && (pixmapSize + adjustSize) != pix.size())) {
            pix = QPixmap(pixmapSize + adjustSize);
            itemCache->boundingRect = br;
            itemCache->exposed.clear();
            itemCache->allExposed = true;
        } else if (itemCache->boundingRect != br) {
            itemCache->boundingRect = br;
            itemCache->exposed.clear();
            itemCache->allExposed = true;
        }

        // Redraw any newly exposed areas.
        if (itemCache->allExposed || !itemCache->exposed.isEmpty()) {

            //We know that we will modify the pixmap, removing it from the cache
            //will detach the one we have and avoid a deep copy
            if (pixmapFound)
                QPixmapCache::remove(pixmapKey);

            // Fit the item's bounding rect into the pixmap's coordinates.
            QTransform itemToPixmap;
            if (fixedCacheSize) {
                const QPointF scale((pixmapSize.width() / devicePixelRatio) / brect.width(),
                                    (pixmapSize.height() / devicePixelRatio) / brect.height());
                itemToPixmap.scale(scale.x(), scale.y());
            }
            itemToPixmap.translate(-br.x(), -br.y());

            // Generate the item's exposedRect and map its list of expose
            // rects to device coordinates.
            styleOptionTmp = *option;
            QRegion pixmapExposed;
            QRectF exposedRect;
            if (!itemCache->allExposed) {
                for (const auto &rect : std::as_const(itemCache->exposed)) {
                    exposedRect |= rect;
                    pixmapExposed += itemToPixmap.mapRect(rect).toAlignedRect();
                }
            } else {
                exposedRect = brect;
            }
            styleOptionTmp.exposedRect = exposedRect;

            // Render.
            pix.setDevicePixelRatio(devicePixelRatio);
            _q_paintIntoCache(&pix, item, pixmapExposed, itemToPixmap, painter->renderHints(),
                              &styleOptionTmp, painterStateProtection);

            // insert this pixmap into the cache.
            itemCache->key = QPixmapCache::insert(pix);

            // Reset expose data.
            itemCache->allExposed = false;
            itemCache->exposed.clear();
        }

        // Redraw the exposed area using the transformed painter. Depending on
        // the hardware, this may be a server-side operation, or an expensive
        // qpixmap-image-transform-pixmap roundtrip.
        if (newPainterOpacity != oldPainterOpacity) {
            painter->setOpacity(newPainterOpacity);
            painter->drawPixmap(br.topLeft(), pix);
            painter->setOpacity(oldPainterOpacity);
        } else {
            painter->drawPixmap(br.topLeft(), pix);
        }
        return;
    }

    // Render using device coordinate cache mode.
    if (cacheMode == QGraphicsItem::DeviceCoordinateCache) {
        // Find the item's bounds in device coordinates.
        QRectF deviceBounds = painter->worldTransform().mapRect(brect);
        QRect deviceRect = deviceBounds.toRect().adjusted(-1, -1, 1, 1);
        if (deviceRect.isEmpty())
            return;
        QRect viewRect = widget ? widget->rect() : QRect();
        if (widget && !viewRect.intersects(deviceRect))
            return;

        // Resort to direct rendering if the device rect exceeds the
        // (optional) maximum bounds. (QGraphicsSvgItem uses this).
        QSize maximumCacheSize =
            itemd->extra(QGraphicsItemPrivate::ExtraMaxDeviceCoordCacheSize).toSize();
        if (!maximumCacheSize.isEmpty()
            && (deviceRect.width() > maximumCacheSize.width()
                || deviceRect.height() > maximumCacheSize.height())) {
            _q_paintItem(static_cast<QGraphicsWidget *>(item), painter, option, widget,
                         oldPainterOpacity != newPainterOpacity, painterStateProtection);
            return;
        }

        // Create or reuse offscreen pixmap, possibly scroll/blit from the old one.
        // If the world transform is rotated we always recreate the cache to avoid
        // wrong blending.
        bool pixModified = false;
        QGraphicsItemCache::DeviceData *deviceData = &itemCache->deviceData[widget];
        bool invertable = true;
        QTransform diff = deviceData->lastTransform.inverted(&invertable);
        if (invertable)
            diff *= painter->worldTransform();
        deviceData->lastTransform = painter->worldTransform();
        bool allowPartialCacheExposure = false;
        bool simpleTransform = invertable && diff.type() <= QTransform::TxTranslate
                               && transformIsSimple(painter->worldTransform());
        if (!simpleTransform) {
            pixModified = true;
            itemCache->allExposed = true;
            itemCache->exposed.clear();
            deviceData->cacheIndent = QPoint();
            pix = QPixmap();
        } else if (!viewRect.isNull()) {
            allowPartialCacheExposure = deviceData->cacheIndent != QPoint();
        }

        // Allow partial cache exposure if the device rect isn't fully contained and
        // deviceRect is 20% taller or wider than the viewRect.
        if (!allowPartialCacheExposure && !viewRect.isNull() && !viewRect.contains(deviceRect)) {
            allowPartialCacheExposure = (viewRect.width() * 1.2 < deviceRect.width())
                                         || (viewRect.height() * 1.2 < deviceRect.height());
        }

        QRegion scrollExposure;
        if (allowPartialCacheExposure) {
            // Part of pixmap is drawn. Either device contains viewrect (big
            // item covers whole screen) or parts of device are outside the
            // viewport. In either case the device rect must be the intersect
            // between the two.
            int dx = deviceRect.left() < viewRect.left() ? viewRect.left() - deviceRect.left() : 0;
            int dy = deviceRect.top() < viewRect.top() ? viewRect.top() - deviceRect.top() : 0;
            QPoint newCacheIndent(dx, dy);
            deviceRect &= viewRect;

            if (pix.isNull()) {
                deviceData->cacheIndent = QPoint();
                itemCache->allExposed = true;
                itemCache->exposed.clear();
                pixModified = true;
            }

            // Copy / "scroll" the old pixmap onto the new ole and calculate
            // scrolled exposure.
            if (newCacheIndent != deviceData->cacheIndent || deviceRect.size() != pix.size() / devicePixelRatio) {
                QPoint diff = newCacheIndent - deviceData->cacheIndent;
                QPixmap newPix(deviceRect.size() * devicePixelRatio);
                // ### Investigate removing this fill (test with Plasma and
                // graphicssystem raster).
                newPix.fill(Qt::transparent);
                if (!pix.isNull()) {
                    newPix.setDevicePixelRatio(devicePixelRatio);
                    QPainter newPixPainter(&newPix);
                    newPixPainter.drawPixmap(-diff, pix);
                    newPixPainter.end();
                }
                QRegion exposed;
                exposed += QRect(QPoint(0,0), newPix.size() / devicePixelRatio);
                if (!pix.isNull())
                    exposed -= QRect(-diff, pix.size() / devicePixelRatio);
                scrollExposure = exposed;

                pix = newPix;
                pixModified = true;
            }
            deviceData->cacheIndent = newCacheIndent;
        } else {
            // Full pixmap is drawn.
            deviceData->cacheIndent = QPoint();

            // Auto-adjust the pixmap size.
            if (deviceRect.size() != pix.size() / devicePixelRatio) {
                // exposed needs to cover the whole pixmap
                pix = QPixmap(deviceRect.size() * devicePixelRatio);
                pixModified = true;
                itemCache->allExposed = true;
                itemCache->exposed.clear();
            }
        }

        // Check for newly invalidated areas.
        if (itemCache->allExposed || !itemCache->exposed.isEmpty() || !scrollExposure.isEmpty()) {
            //We know that we will modify the pixmap, removing it from the cache
            //will detach the one we have and avoid a deep copy
            if (pixmapFound)
                QPixmapCache::remove(pixmapKey);

            // Construct an item-to-pixmap transform.
            QPointF p = deviceRect.topLeft();
            QTransform itemToPixmap = painter->worldTransform();
            if (!p.isNull())
                itemToPixmap *= QTransform::fromTranslate(-p.x(), -p.y());

            // Map the item's logical expose to pixmap coordinates.
            QRegion pixmapExposed = scrollExposure;
            if (!itemCache->allExposed) {
                for (const auto &rect : std::as_const(itemCache->exposed))
                    pixmapExposed += itemToPixmap.mapRect(rect).toRect().adjusted(-1, -1, 1, 1);
            }

            // Calculate the style option's exposedRect.
            QRectF br;
            if (itemCache->allExposed) {
                br = item->boundingRect();
            } else {
                for (const auto &rect : std::as_const(itemCache->exposed))
                    br |= rect;
                QTransform pixmapToItem = itemToPixmap.inverted();
                for (const QRect &r : std::as_const(scrollExposure))
                    br |= pixmapToItem.mapRect(r);
            }
            styleOptionTmp = *option;
            styleOptionTmp.exposedRect = br.adjusted(-1, -1, 1, 1);

            // Render the exposed areas.
            pix.setDevicePixelRatio(devicePixelRatio);
            _q_paintIntoCache(&pix, item, pixmapExposed, itemToPixmap, painter->renderHints(),
                              &styleOptionTmp, painterStateProtection);

            // Reset expose data.
            pixModified = true;
            itemCache->allExposed = false;
            itemCache->exposed.clear();
        }

        if (pixModified) {
            // Insert this pixmap into the cache.
            deviceData->key = QPixmapCache::insert(pix);
        }

        // Redraw the exposed area using an untransformed painter. This
        // effectively becomes a bitblit that does not transform the cache.
        QTransform restoreTransform = painter->worldTransform();
        painter->setWorldTransform(QTransform());
        if (newPainterOpacity != oldPainterOpacity) {
            painter->setOpacity(newPainterOpacity);
            painter->drawPixmap(deviceRect.topLeft(), pix);
            painter->setOpacity(oldPainterOpacity);
        } else {
            painter->drawPixmap(deviceRect.topLeft(), pix);
        }
        painter->setWorldTransform(restoreTransform);
        return;
    }
}

//  from src/widgets/graphicsview/qgraphicsscene.cpp, line 4632, as _ZN21QGraphicsScenePrivate20drawSubtreeRecursiveEP13QGraphicsItemP8QPainterPK10QTransformP7QRegionP7QWidgetdS6_
inline void QGraphicsScenePrivate::drawSubtreeRecursive(QGraphicsItem *item, QPainter *painter,
                                                 const QTransform *const viewTransform,
                                                 QRegion *exposedRegion, QWidget *widget,
                                                 qreal parentOpacity, const QTransform *const effectTransform)
{
    Q_ASSERT(item);

    if (!item->d_ptr->visible)
        return;

    const bool itemHasContents = !(item->d_ptr->flags & QGraphicsItem::ItemHasNoContents);
    const bool itemHasChildren = !item->d_ptr->children.isEmpty();
    if (!itemHasContents && !itemHasChildren)
        return; // Item has neither contents nor children!(?)

    const qreal opacity = item->d_ptr->combineOpacityFromParent(parentOpacity);
    const bool itemIsFullyTransparent = QGraphicsItemPrivate::isOpacityNull(opacity);
    if (itemIsFullyTransparent && (!itemHasChildren || item->d_ptr->childrenCombineOpacity()))
        return;

    QTransform transform(Qt::Uninitialized);
    QTransform *transformPtr = nullptr;
    bool translateOnlyTransform = false;
#define ENSURE_TRANSFORM_PTR \
    if (!transformPtr) { \
        Q_ASSERT(!itemIsUntransformable); \
        if (viewTransform) { \
            transform = item->d_ptr->sceneTransform; \
            transform *= *viewTransform; \
            transformPtr = &transform; \
        } else { \
            transformPtr = &item->d_ptr->sceneTransform; \
            translateOnlyTransform = item->d_ptr->sceneTransformTranslateOnly; \
        } \
    }

    // Update the item's scene transform if the item is transformable;
    // otherwise calculate the full transform,
    bool wasDirtyParentSceneTransform = false;
    const bool itemIsUntransformable = item->d_ptr->itemIsUntransformable();
    if (itemIsUntransformable) {
        transform = item->deviceTransform(viewTransform ? *viewTransform : QTransform());
        transformPtr = &transform;
    } else if (item->d_ptr->dirtySceneTransform) {
        item->d_ptr->updateSceneTransformFromParent();
        Q_ASSERT(!item->d_ptr->dirtySceneTransform);
        wasDirtyParentSceneTransform = true;
    }

    const bool itemClipsChildrenToShape = (item->d_ptr->flags & QGraphicsItem::ItemClipsChildrenToShape
                                           || item->d_ptr->flags & QGraphicsItem::ItemContainsChildrenInShape);
    bool drawItem = itemHasContents && !itemIsFullyTransparent;
    if (drawItem || minimumRenderSize > 0.0) {
        const QRectF brect = adjustedItemEffectiveBoundingRect(item);
        ENSURE_TRANSFORM_PTR
        QRectF preciseViewBoundingRect = translateOnlyTransform ? brect.translated(transformPtr->dx(), transformPtr->dy())
                                                                : transformPtr->mapRect(brect);

        bool itemIsTooSmallToRender = false;
        if (minimumRenderSize > 0.0
            && (preciseViewBoundingRect.width() < minimumRenderSize
                || preciseViewBoundingRect.height() < minimumRenderSize)) {
           itemIsTooSmallToRender = true;
           drawItem = false;
        }

        bool itemIsOutsideVisibleRect = false;
        if (drawItem) {
            QRect viewBoundingRect = preciseViewBoundingRect.toAlignedRect();
            viewBoundingRect.adjust(-int(rectAdjust), -int(rectAdjust), rectAdjust, rectAdjust);
            if (widget)
                item->d_ptr->paintedViewBoundingRects.insert(widget, viewBoundingRect);
            drawItem = exposedRegion ? exposedRegion->intersects(viewBoundingRect)
                                     : !viewBoundingRect.normalized().isEmpty();
            itemIsOutsideVisibleRect = !drawItem;
        }

        if (itemIsTooSmallToRender || itemIsOutsideVisibleRect) {
            // We cannot simply use !drawItem here. If we did it is possible
            // to enter the outer if statement with drawItem == false and minimumRenderSize > 0
            // and finally end up inside this inner if, even though none of the above two
            // conditions are met. In that case we should not return from this function
            // but call draw() instead.
            if (!itemHasChildren)
                return;
            if (itemClipsChildrenToShape) {
                if (wasDirtyParentSceneTransform)
                    item->d_ptr->invalidateChildrenSceneTransform();
                return;
            }
        }
    } // else we know for sure this item has children we must process.

    if (itemHasChildren && itemClipsChildrenToShape)
        ENSURE_TRANSFORM_PTR;

#if QT_CONFIG(graphicseffect)
    if (item->d_ptr->graphicsEffect && item->d_ptr->graphicsEffect->isEnabled()) {
        ENSURE_TRANSFORM_PTR;
        QGraphicsItemPaintInfo info(viewTransform, transformPtr, effectTransform, exposedRegion, widget, &styleOptionTmp,
                                    painter, opacity, wasDirtyParentSceneTransform, itemHasContents && !itemIsFullyTransparent);
        QGraphicsEffectSource *source = item->d_ptr->graphicsEffect->d_func()->source;
        QGraphicsItemEffectSourcePrivate *sourced = static_cast<QGraphicsItemEffectSourcePrivate *>
                                                    (source->d_func());
        sourced->info = &info;
        const QTransform restoreTransform = painter->worldTransform();
        if (effectTransform)
            painter->setWorldTransform(*transformPtr * *effectTransform);
        else
            painter->setWorldTransform(*transformPtr);
        painter->setOpacity(opacity);

        if (sourced->currentCachedSystem() != Qt::LogicalCoordinates
            && sourced->lastEffectTransform != painter->worldTransform())
        {
            if (sourced->lastEffectTransform.type() <= QTransform::TxTranslate
                && painter->worldTransform().type() <= QTransform::TxTranslate)
            {
                QRectF sourceRect = sourced->boundingRect(Qt::DeviceCoordinates);
                QRect effectRect = sourced->paddedEffectRect(Qt::DeviceCoordinates, sourced->currentCachedMode(), sourceRect).toAlignedRect();

                sourced->setCachedOffset(effectRect.topLeft());
            } else {
                sourced->invalidateCache(QGraphicsEffectSourcePrivate::TransformChanged);
            }

            sourced->lastEffectTransform = painter->worldTransform();
        }

        item->d_ptr->graphicsEffect->draw(painter);
        painter->setWorldTransform(restoreTransform);
        sourced->info = nullptr;
    } else
#endif // QT_CONFIG(graphicseffect)
    {
        draw(item, painter, viewTransform, transformPtr, exposedRegion, widget, opacity,
             effectTransform, wasDirtyParentSceneTransform, drawItem);
    }
}

//  from src/widgets/effects/qgraphicseffect.cpp, line 350, as _ZN28QGraphicsEffectSourcePrivate15setCachedOffsetERK6QPoint
inline void QGraphicsEffectSourcePrivate::setCachedOffset(const QPoint &offset)
{
    m_cachedOffset = offset;
}
//  -----------------------------------------------------------------------

//  A QGraphicsItemEffectSourcePrivate that Python can take functions over in. Every QGraphicsItemEffectSourcePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsItemEffectSourcePrivateCall0)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
typedef void * (*CuteQGraphicsItemEffectSourcePrivateCall1)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
typedef void * (*CuteQGraphicsItemEffectSourcePrivateCall2)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsItemEffectSourcePrivateCall3)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsItemEffectSourcePrivateCall4)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsItemEffectSourcePrivateCall5)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
typedef void * (*CuteQGraphicsItemEffectSourcePrivateCall6)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
typedef const QRect * (*CuteQGraphicsItemEffectSourcePrivateCall7)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
typedef const QRectF * (*CuteQGraphicsItemEffectSourcePrivateCall8)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsItemEffectSourcePrivateCall9)(const void *, QPainter *, int *);
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
typedef const QPixmap * (*CuteQGraphicsItemEffectSourcePrivateCall10)(const void *, int, QPoint *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQGraphicsItemEffectSourcePrivateCall11)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQGraphicsItemEffectSourcePrivate : public QGraphicsItemEffectSourcePrivate {
public:
  using QGraphicsItemEffectSourcePrivate::QGraphicsItemEffectSourcePrivate;
  void *taken[12] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN28QGraphicsEffectSourcePrivate6detachEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK28QGraphicsEffectSourcePrivate12graphicsItemEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK28QGraphicsEffectSourcePrivate6widgetEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN28QGraphicsEffectSourcePrivate6updateEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN28QGraphicsEffectSourcePrivate25effectBoundingRectChangedEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK28QGraphicsEffectSourcePrivate8isPixmapEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK28QGraphicsEffectSourcePrivate11styleOptionEv")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK28QGraphicsEffectSourcePrivate10deviceRectEv")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK28QGraphicsEffectSourcePrivate12boundingRectEN2Qt16CoordinateSystemE")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN28QGraphicsEffectSourcePrivate4drawEP8QPainter")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK28QGraphicsEffectSourcePrivate6pixmapEN2Qt16CoordinateSystemEP6QPointN15QGraphicsEffect13PixmapPadModeE")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
  //  void QGraphicsItemEffectSourcePrivate::detach()
  void detach() override {
    if (taken[0]) {
      int handled = 0;
      CuteQGraphicsItemEffectSourcePrivateCall0 call = reinterpret_cast<CuteQGraphicsItemEffectSourcePrivateCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QGraphicsItemEffectSourcePrivate::detach();
  }
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)

#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
  //  const QGraphicsItem *QGraphicsItemEffectSourcePrivate::graphicsItem()
  //      const
  const QGraphicsItem *graphicsItem() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQGraphicsItemEffectSourcePrivateCall1 call = reinterpret_cast<CuteQGraphicsItemEffectSourcePrivateCall1>(taken[1]);
      void * given = call(this, &handled);
      if (handled) return static_cast<const QGraphicsItem *>(given);
    }
    return QGraphicsItemEffectSourcePrivate::graphicsItem();
  }
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)

#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
  //  const QWidget *QGraphicsItemEffectSourcePrivate::widget() const
  const QWidget *widget() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQGraphicsItemEffectSourcePrivateCall2 call = reinterpret_cast<CuteQGraphicsItemEffectSourcePrivateCall2>(taken[2]);
      void * given = call(this, &handled);
      if (handled) return static_cast<const QWidget *>(given);
    }
    return QGraphicsItemEffectSourcePrivate::widget();
  }
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)

#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
  //  void QGraphicsItemEffectSourcePrivate::update()
  void update() override {
    if (taken[3]) {
      int handled = 0;
      CuteQGraphicsItemEffectSourcePrivateCall3 call = reinterpret_cast<CuteQGraphicsItemEffectSourcePrivateCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
    QGraphicsItemEffectSourcePrivate::update();
  }
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)

#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
  //  void QGraphicsItemEffectSourcePrivate::effectBoundingRectChanged()
  void effectBoundingRectChanged() override {
    if (taken[4]) {
      int handled = 0;
      CuteQGraphicsItemEffectSourcePrivateCall4 call = reinterpret_cast<CuteQGraphicsItemEffectSourcePrivateCall4>(taken[4]);
      call(this, &handled);
      if (handled) return;
    }
    QGraphicsItemEffectSourcePrivate::effectBoundingRectChanged();
  }
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)

#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItemEffectSourcePrivate::isPixmap() const
  bool isPixmap() const override {
    if (taken[5]) {
      int handled = 0;
      CuteQGraphicsItemEffectSourcePrivateCall5 call = reinterpret_cast<CuteQGraphicsItemEffectSourcePrivateCall5>(taken[5]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QGraphicsItemEffectSourcePrivate::isPixmap();
  }
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)

#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
  //  const QStyleOption *QGraphicsItemEffectSourcePrivate::styleOption()
  //      const
  const QStyleOption *styleOption() const override {
    if (taken[6]) {
      int handled = 0;
      CuteQGraphicsItemEffectSourcePrivateCall6 call = reinterpret_cast<CuteQGraphicsItemEffectSourcePrivateCall6>(taken[6]);
      void * given = call(this, &handled);
      if (handled) return static_cast<const QStyleOption *>(given);
    }
    return QGraphicsItemEffectSourcePrivate::styleOption();
  }
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)

#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
  //  QRect QGraphicsItemEffectSourcePrivate::deviceRect() const
  QRect deviceRect() const override {
    if (taken[7]) {
      int handled = 0;
      CuteQGraphicsItemEffectSourcePrivateCall7 call = reinterpret_cast<CuteQGraphicsItemEffectSourcePrivateCall7>(taken[7]);
      const QRect * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QGraphicsItemEffectSourcePrivate::deviceRect();
  }
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)

#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
  //  QRectF
  //      QGraphicsItemEffectSourcePrivate::boundingRect(Qt::CoordinateSyst
  //      em system) const
  QRectF boundingRect(Qt::CoordinateSystem system) const override {
    if (taken[8]) {
      int handled = 0;
      CuteQGraphicsItemEffectSourcePrivateCall8 call = reinterpret_cast<CuteQGraphicsItemEffectSourcePrivateCall8>(taken[8]);
      const QRectF * given = call(this, static_cast<int>(system), &handled);
      if (handled && given) return *given;
    }
    return QGraphicsItemEffectSourcePrivate::boundingRect(system);
  }
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)

#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
  //  void QGraphicsItemEffectSourcePrivate::draw(QPainter *a0)
  void draw(QPainter *a0) override {
    if (taken[9]) {
      int handled = 0;
      CuteQGraphicsItemEffectSourcePrivateCall9 call = reinterpret_cast<CuteQGraphicsItemEffectSourcePrivateCall9>(taken[9]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QGraphicsItemEffectSourcePrivate::draw(a0);
  }
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)

#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicsview)
  //  QPixmap QGraphicsItemEffectSourcePrivate::pixmap(Qt::CoordinateSystem
  //      system, QPoint *offset, QGraphicsEffect::PixmapPadMode mode)
  //      const
  QPixmap pixmap(
      Qt::CoordinateSystem system,
      QPoint *offset,
      QGraphicsEffect::PixmapPadMode mode) const override {
    if (taken[10]) {
      int handled = 0;
      CuteQGraphicsItemEffectSourcePrivateCall10 call = reinterpret_cast<CuteQGraphicsItemEffectSourcePrivateCall10>(taken[10]);
      const QPixmap * given = call(this, static_cast<int>(system), offset, static_cast<int>(mode), &handled);
      if (handled && given) return *given;
    }
    return QGraphicsItemEffectSourcePrivate::pixmap(system, offset, mode);
  }
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicseffect)

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[11]) {
      int handled = 0;
      CuteQGraphicsItemEffectSourcePrivateCall11 call = reinterpret_cast<CuteQGraphicsItemEffectSourcePrivateCall11>(taken[11]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  void QGraphicsItemEffectSourcePrivate::detach()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QGraphicsItemEffectSourcePrivate6detachEv(
    QGraphicsItemEffectSourcePrivate *self) {
  self->detach();
}

//  const QGraphicsItem *QGraphicsItemEffectSourcePrivate::graphicsItem()
//      const
extern "C" Q_DECL_EXPORT
const QGraphicsItem *ritual_ZNK32QGraphicsItemEffectSourcePrivate12graphicsItemEv(
    const QGraphicsItemEffectSourcePrivate *self) {
  return self->graphicsItem();
}

//  const QWidget *QGraphicsItemEffectSourcePrivate::widget() const
extern "C" Q_DECL_EXPORT
const QWidget *ritual_ZNK32QGraphicsItemEffectSourcePrivate6widgetEv(
    const QGraphicsItemEffectSourcePrivate *self) {
  return self->widget();
}

//  void QGraphicsItemEffectSourcePrivate::update()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QGraphicsItemEffectSourcePrivate6updateEv(
    QGraphicsItemEffectSourcePrivate *self) {
  self->update();
}

//  void QGraphicsItemEffectSourcePrivate::effectBoundingRectChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QGraphicsItemEffectSourcePrivate25effectBoundingRectChangedEv(
    QGraphicsItemEffectSourcePrivate *self) {
  self->effectBoundingRectChanged();
}

//  bool QGraphicsItemEffectSourcePrivate::isPixmap() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK32QGraphicsItemEffectSourcePrivate8isPixmapEv(
    const QGraphicsItemEffectSourcePrivate *self) {
  return self->isPixmap();
}

//  const QStyleOption *QGraphicsItemEffectSourcePrivate::styleOption() const
extern "C" Q_DECL_EXPORT
const QStyleOption *ritual_ZNK32QGraphicsItemEffectSourcePrivate11styleOptionEv(
    const QGraphicsItemEffectSourcePrivate *self) {
  return self->styleOption();
}

//  QRect QGraphicsItemEffectSourcePrivate::deviceRect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK32QGraphicsItemEffectSourcePrivate10deviceRectEv(
    const QGraphicsItemEffectSourcePrivate *self) {
  return new QRect(self->deviceRect());
}

//  QRectF
//      QGraphicsItemEffectSourcePrivate::boundingRect(Qt::CoordinateSystem
//      system) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK32QGraphicsItemEffectSourcePrivate12boundingRectEN2Qt16CoordinateSystemE(
    const QGraphicsItemEffectSourcePrivate *self,
    Qt::CoordinateSystem system) {
  return new QRectF(self->boundingRect(system));
}

//  void QGraphicsItemEffectSourcePrivate::draw(QPainter *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QGraphicsItemEffectSourcePrivate4drawEP8QPainter(
    QGraphicsItemEffectSourcePrivate *self,
    QPainter *a0) {
  self->draw(a0);
}

//  QPixmap QGraphicsItemEffectSourcePrivate::pixmap(Qt::CoordinateSystem
//      system, QPoint *offset, QGraphicsEffect::PixmapPadMode mode) const
extern "C" Q_DECL_EXPORT
QPixmap *ritual_ZNK32QGraphicsItemEffectSourcePrivate6pixmapEN2Qt16CoordinateSystemEP6QPointN15QGraphicsEffect13PixmapPadModeE(
    const QGraphicsItemEffectSourcePrivate *self,
    Qt::CoordinateSystem system,
    QPoint *offset,
    QGraphicsEffect::PixmapPadMode mode) {
  return new QPixmap(self->pixmap(system, offset, mode));
}

#if QT_CONFIG(graphicseffect)
//  QRectF
//      QGraphicsItemEffectSourcePrivate::paddedEffectRect(Qt::CoordinateSyst
//      em system, QGraphicsEffect::PixmapPadMode mode, const QRectF
//      &sourceRect, bool *unpadded) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK32QGraphicsItemEffectSourcePrivate16paddedEffectRectEN2Qt16CoordinateSystemEN15QGraphicsEffect13PixmapPadModeERK6QRectFPb(
    const QGraphicsItemEffectSourcePrivate *self,
    Qt::CoordinateSystem system,
    QGraphicsEffect::PixmapPadMode mode,
    const QRectF *sourceRect,
    bool *unpadded) {
  return new QRectF(
      self->paddedEffectRect(
          system,
          mode,
          *sourceRect,
          unpadded));
}
#endif  // QT_CONFIG(graphicseffect)

//  a Python function taken by a CuteQGraphicsItemEffectSourcePrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGraphicsItemEffectSourcePrivate(
    QGraphicsItemEffectSourcePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGraphicsItemEffectSourcePrivate *>(self)->take(key, call);
}

//  void QGraphicsItemEffectSourcePrivate::detach()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN32QGraphicsItemEffectSourcePrivate6detachEv(
    QGraphicsItemEffectSourcePrivate *self) {
  self->QGraphicsItemEffectSourcePrivate::detach();
}

//  const QGraphicsItem *QGraphicsItemEffectSourcePrivate::graphicsItem()
//      const
extern "C" Q_DECL_EXPORT
const QGraphicsItem *ritual_own_ZNK32QGraphicsItemEffectSourcePrivate12graphicsItemEv(
    const QGraphicsItemEffectSourcePrivate *self) {
  return self->QGraphicsItemEffectSourcePrivate::graphicsItem();
}

//  const QWidget *QGraphicsItemEffectSourcePrivate::widget() const
extern "C" Q_DECL_EXPORT
const QWidget *ritual_own_ZNK32QGraphicsItemEffectSourcePrivate6widgetEv(
    const QGraphicsItemEffectSourcePrivate *self) {
  return self->QGraphicsItemEffectSourcePrivate::widget();
}

//  void QGraphicsItemEffectSourcePrivate::update()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN32QGraphicsItemEffectSourcePrivate6updateEv(
    QGraphicsItemEffectSourcePrivate *self) {
  self->QGraphicsItemEffectSourcePrivate::update();
}

//  void QGraphicsItemEffectSourcePrivate::effectBoundingRectChanged()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN32QGraphicsItemEffectSourcePrivate25effectBoundingRectChangedEv(
    QGraphicsItemEffectSourcePrivate *self) {
  self->QGraphicsItemEffectSourcePrivate::effectBoundingRectChanged();
}

//  bool QGraphicsItemEffectSourcePrivate::isPixmap() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK32QGraphicsItemEffectSourcePrivate8isPixmapEv(
    const QGraphicsItemEffectSourcePrivate *self) {
  return self->QGraphicsItemEffectSourcePrivate::isPixmap();
}

//  const QStyleOption *QGraphicsItemEffectSourcePrivate::styleOption() const
extern "C" Q_DECL_EXPORT
const QStyleOption *ritual_own_ZNK32QGraphicsItemEffectSourcePrivate11styleOptionEv(
    const QGraphicsItemEffectSourcePrivate *self) {
  return self->QGraphicsItemEffectSourcePrivate::styleOption();
}

//  QRect QGraphicsItemEffectSourcePrivate::deviceRect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_own_ZNK32QGraphicsItemEffectSourcePrivate10deviceRectEv(
    const QGraphicsItemEffectSourcePrivate *self) {
  return new QRect(self->QGraphicsItemEffectSourcePrivate::deviceRect());
}

#if QT_CONFIG(graphicseffect)
//  QRectF
//      QGraphicsItemEffectSourcePrivate::boundingRect(Qt::CoordinateSystem
//      system) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK32QGraphicsItemEffectSourcePrivate12boundingRectEN2Qt16CoordinateSystemE(
    const QGraphicsItemEffectSourcePrivate *self,
    Qt::CoordinateSystem system) {
  return new QRectF(
      self->QGraphicsItemEffectSourcePrivate::boundingRect(
          system));
}
#endif  // QT_CONFIG(graphicseffect)

#endif  // QT_CONFIG(graphicseffect)
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicseffect)
#include <QtGui/qtransform.h>

//  reads the data member QGraphicsItem *
//      QGraphicsItemEffectSourcePrivate::item
extern "C" Q_DECL_EXPORT
QGraphicsItem *ritual_get_32QGraphicsItemEffectSourcePrivate4item(
    QGraphicsItemEffectSourcePrivate *self) {
  return self->item;
}

//  writes the data member QGraphicsItem *
//      QGraphicsItemEffectSourcePrivate::item
extern "C" Q_DECL_EXPORT
void ritual_set_32QGraphicsItemEffectSourcePrivate4item(
    QGraphicsItemEffectSourcePrivate *self,
    QGraphicsItem *value) {
  self->item = value;
}

//  reads the data member QGraphicsItemPaintInfo *
//      QGraphicsItemEffectSourcePrivate::info
extern "C" Q_DECL_EXPORT
QGraphicsItemPaintInfo *ritual_get_32QGraphicsItemEffectSourcePrivate4info(
    QGraphicsItemEffectSourcePrivate *self) {
  return self->info;
}

//  writes the data member QGraphicsItemPaintInfo *
//      QGraphicsItemEffectSourcePrivate::info
extern "C" Q_DECL_EXPORT
void ritual_set_32QGraphicsItemEffectSourcePrivate4info(
    QGraphicsItemEffectSourcePrivate *self,
    QGraphicsItemPaintInfo *value) {
  self->info = value;
}

//  reads the data member QTransform
//      QGraphicsItemEffectSourcePrivate::lastEffectTransform
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_32QGraphicsItemEffectSourcePrivate19lastEffectTransform(
    QGraphicsItemEffectSourcePrivate *self) {
  return &self->lastEffectTransform;
}

//  writes the data member QTransform
//      QGraphicsItemEffectSourcePrivate::lastEffectTransform
extern "C" Q_DECL_EXPORT
void ritual_set_32QGraphicsItemEffectSourcePrivate19lastEffectTransform(
    QGraphicsItemEffectSourcePrivate *self,
    const QTransform *value) {
  self->lastEffectTransform = *value;
}

#endif  // QT_CONFIG(graphicseffect)
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicseffect)

#if QT_CONFIG(graphicseffect)
//  QGraphicsItemEffectSourcePrivate::QGraphicsItemEffectSourcePrivate(QGraph
//      icsItem *i)
extern "C" Q_DECL_EXPORT
QGraphicsItemEffectSourcePrivate *ritual_ZN32QGraphicsItemEffectSourcePrivateC1EP13QGraphicsItem(
    QGraphicsItem *i) {
  return new CuteQGraphicsItemEffectSourcePrivate(i);
}
#endif  // QT_CONFIG(graphicseffect)

#if QT_CONFIG(graphicseffect)
//  void QGraphicsItemEffectSourcePrivate::draw(QPainter *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN32QGraphicsItemEffectSourcePrivate4drawEP8QPainter(
    QGraphicsItemEffectSourcePrivate *self,
    QPainter *a0) {
  self->QGraphicsItemEffectSourcePrivate::draw(a0);
}
#endif  // QT_CONFIG(graphicseffect)

#if QT_CONFIG(graphicseffect)
//  QPixmap QGraphicsItemEffectSourcePrivate::pixmap(Qt::CoordinateSystem
//      system, QPoint *offset, QGraphicsEffect::PixmapPadMode mode) const
extern "C" Q_DECL_EXPORT
QPixmap *ritual_own_ZNK32QGraphicsItemEffectSourcePrivate6pixmapEN2Qt16CoordinateSystemEP6QPointN15QGraphicsEffect13PixmapPadModeE(
    const QGraphicsItemEffectSourcePrivate *self,
    Qt::CoordinateSystem system,
    QPoint *offset,
    QGraphicsEffect::PixmapPadMode mode) {
  return new QPixmap(
      self->QGraphicsItemEffectSourcePrivate::pixmap(
          system,
          offset,
          mode));
}
#endif  // QT_CONFIG(graphicseffect)

#endif  // QT_CONFIG(graphicseffect)
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicseffect)

//  the QMetaType of QGraphicsItemEffectSourcePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGraphicsItemEffectSourcePrivate() {
  return new QMetaType(QMetaType::fromType<QGraphicsItemEffectSourcePrivate>());
}

#endif  // QT_CONFIG(graphicseffect)
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
