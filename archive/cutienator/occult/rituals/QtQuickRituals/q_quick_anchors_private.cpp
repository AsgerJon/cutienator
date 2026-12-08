//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickanchors_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickanchors_p.h>
#include <QtQuick/private/qquickanchors_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>
#include <QtCore/qsize.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickitemchangelistener_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickanchors_p_p.h>
#include <QtQuick/private/qquickitem_p.h>
#include <QtQml/qqmlinfo.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 13, as local:qquickanchors.cpp:readParentItem
static Q_ALWAYS_INLINE QQuickItem *readParentItem(const QQuickItem *item)
{
    return QQuickItemPrivate::get(item)->parentItem;
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 18, as local:qquickanchors.cpp:readX
static Q_ALWAYS_INLINE qreal readX(const QQuickItem *item)
{
    return QQuickItemPrivate::get(item)->x;
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 23, as local:qquickanchors.cpp:readY
static Q_ALWAYS_INLINE qreal readY(const QQuickItem *item)
{
    return QQuickItemPrivate::get(item)->y;
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 28, as local:qquickanchors.cpp:readWidth
static Q_ALWAYS_INLINE qreal readWidth(const QQuickItem *item)
{
    return QQuickItemPrivate::get(item)->width;
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 33, as local:qquickanchors.cpp:readHeight
static Q_ALWAYS_INLINE qreal readHeight(const QQuickItem *item)
{
    return QQuickItemPrivate::get(item)->height;
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 38, as local:qquickanchors.cpp:readBaselineOffset
static Q_ALWAYS_INLINE qreal readBaselineOffset(const QQuickItem *item)
{
    return QQuickItemPrivate::get(item)->baselineOffset;
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 46, as local:qquickanchors.cpp:hcenter
static inline qreal hcenter(const QQuickItem *item)
{
    qreal width = readWidth(item);
    if (QQuickAnchors *anchors = QQuickItemPrivate::get(item)->_anchors) {
        if (!QQuickAnchorsPrivate::get(anchors)->centerAligned)
            return width / 2;
    }
    return qRound(width / 2);
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 56, as local:qquickanchors.cpp:vcenter
static inline qreal vcenter(const QQuickItem *item)
{
    qreal height = readHeight(item);
    if (QQuickAnchors *anchors = QQuickItemPrivate::get(item)->_anchors) {
        if (!QQuickAnchorsPrivate::get(anchors)->centerAligned)
            return height / 2;
    }
    return qRound(height / 2);
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 100, as local:qquickanchors.cpp:adjustedPosition
static inline qreal adjustedPosition(QQuickItem *item, QQuickAnchors::Anchor anchorLine)
{
    qreal ret = 0.0;
    switch (anchorLine) {
    case QQuickAnchors::LeftAnchor:
        ret = 0.0;
        break;
    case QQuickAnchors::RightAnchor:
        ret = readWidth(item);
        break;
    case QQuickAnchors::TopAnchor:
        ret = 0.0;
        break;
    case QQuickAnchors::BottomAnchor:
        ret = readHeight(item);
        break;
    case QQuickAnchors::HCenterAnchor:
        ret = hcenter(item);
        break;
    case QQuickAnchors::VCenterAnchor:
        ret = vcenter(item);
        break;
    case QQuickAnchors::BaselineAnchor:
        ret = readBaselineOffset(item);
        break;
    default:
        break;
    }

    return ret;
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 648, as local:qquickanchors.cpp:reverseAnchorLine
static inline QQuickAnchors::Anchor reverseAnchorLine(QQuickAnchors::Anchor anchorLine)
{
    if (anchorLine == QQuickAnchors::LeftAnchor) {
        return QQuickAnchors::RightAnchor;
    } else if (anchorLine == QQuickAnchors::RightAnchor) {
        return QQuickAnchors::LeftAnchor;
    } else {
        return anchorLine;
    }
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 452, as _ZN20QQuickAnchorsPrivate19itemGeometryChangedEP10QQuickItem20QQuickGeometryChangeRK6QRectF
inline void QQuickAnchorsPrivate::itemGeometryChanged(QQuickItem *, QQuickGeometryChange change, const QRectF &)
{
    if (!isItemComplete())
        return;

    if (fill) {
        fillChanged();
    } else if (centerIn) {
        centerInChanged();
    } else {
        if ((usedAnchors & QQuickAnchors::Horizontal_Mask) && change.horizontalChange())
            updateHorizontalAnchors();
        if ((usedAnchors & QQuickAnchors::Vertical_Mask) && change.verticalChange())
            updateVerticalAnchors();
    }
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 245, as _ZNK20QQuickAnchorsPrivate19calculateDependencyEP10QQuickItem
inline QQuickGeometryChange QQuickAnchorsPrivate::calculateDependency(QQuickItem *controlItem) const
{
    QQuickGeometryChange dependency;

    if (!controlItem || inDestructor)
        return dependency;

    if (fill == controlItem) {
        if (controlItem == readParentItem(item))
            dependency.setSizeChange(true);
        else    //sibling
            dependency.setAllChanged(true);
        return dependency;  //exit early
    }

    if (centerIn == controlItem) {
        if (controlItem == readParentItem(item))
            dependency.setSizeChange(true);
        else    //sibling
            dependency.setAllChanged(true);
        return dependency;  //exit early
    }

    if ((usedAnchors & QQuickAnchors::LeftAnchor && leftAnchorItem == controlItem) ||
        (usedAnchors & QQuickAnchors::RightAnchor && rightAnchorItem == controlItem) ||
        (usedAnchors & QQuickAnchors::HCenterAnchor && hCenterAnchorItem == controlItem)) {
        if (controlItem == readParentItem(item))
            dependency.setWidthChange(true);
        else    //sibling
            dependency.setHorizontalChange(true);
    }

    if ((usedAnchors & QQuickAnchors::TopAnchor && topAnchorItem == controlItem) ||
        (usedAnchors & QQuickAnchors::BottomAnchor && bottomAnchorItem == controlItem) ||
        (usedAnchors & QQuickAnchors::VCenterAnchor && vCenterAnchorItem == controlItem) ||
        (usedAnchors & QQuickAnchors::BaselineAnchor && baselineAnchorItem == controlItem)) {
        if (controlItem == readParentItem(item))
            dependency.setHeightChange(true);
        else    //sibling
            dependency.setVerticalChange(true);
    }

    return dependency;
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 207, as _ZN20QQuickAnchorsPrivate9clearItemEP10QQuickItem
inline void QQuickAnchorsPrivate::clearItem(QQuickItem *item)
{
    if (!item)
        return;
    if (fill == item)
        fill = nullptr;
    if (centerIn == item)
        centerIn = nullptr;
    if (leftAnchorItem == item) {
        leftAnchorItem = nullptr;
        usedAnchors &= ~QQuickAnchors::LeftAnchor;
    }
    if (rightAnchorItem == item) {
        rightAnchorItem = nullptr;
        usedAnchors &= ~QQuickAnchors::RightAnchor;
    }
    if (topAnchorItem == item) {
        topAnchorItem = nullptr;
        usedAnchors &= ~QQuickAnchors::TopAnchor;
    }
    if (bottomAnchorItem == item) {
        bottomAnchorItem = nullptr;
        usedAnchors &= ~QQuickAnchors::BottomAnchor;
    }
    if (vCenterAnchorItem == item) {
        vCenterAnchorItem = nullptr;
        usedAnchors &= ~QQuickAnchors::VCenterAnchor;
    }
    if (hCenterAnchorItem == item) {
        hCenterAnchorItem = nullptr;
        usedAnchors &= ~QQuickAnchors::HCenterAnchor;
    }
    if (baselineAnchorItem == item) {
        baselineAnchorItem = nullptr;
        usedAnchors &= ~QQuickAnchors::BaselineAnchor;
    }
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 290, as _ZN20QQuickAnchorsPrivate9addDependEP10QQuickItem
inline void QQuickAnchorsPrivate::addDepend(QQuickItem *item)
{
    if (!item || !componentComplete)
        return;

    QQuickItemPrivate *p = QQuickItemPrivate::get(item);
    p->updateOrAddGeometryChangeListener(this, calculateDependency(item));
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 299, as _ZN20QQuickAnchorsPrivate9remDependEP10QQuickItem
inline void QQuickAnchorsPrivate::remDepend(QQuickItem *item)
{
    if (!item || !componentComplete)
        return;

    QQuickItemPrivate *p = QQuickItemPrivate::get(item);
    p->updateOrRemoveGeometryChangeListener(this, calculateDependency(item));
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 337, as _ZNK20QQuickAnchorsPrivate14isItemCompleteEv
inline bool QQuickAnchorsPrivate::isItemComplete() const
{
    return componentComplete;
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 354, as _ZN20QQuickAnchorsPrivate13setItemHeightEd
inline void QQuickAnchorsPrivate::setItemHeight(qreal v)
{
    updatingMe = true;
    item->setHeight(v);
    updatingMe = false;
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 361, as _ZN20QQuickAnchorsPrivate12setItemWidthEd
inline void QQuickAnchorsPrivate::setItemWidth(qreal v)
{
    updatingMe = true;
    item->setWidth(v);
    updatingMe = false;
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 368, as _ZN20QQuickAnchorsPrivate8setItemXEd
inline void QQuickAnchorsPrivate::setItemX(qreal v)
{
    updatingMe = true;
    item->setX(v);
    updatingMe = false;
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 375, as _ZN20QQuickAnchorsPrivate8setItemYEd
inline void QQuickAnchorsPrivate::setItemY(qreal v)
{
    updatingMe = true;
    item->setY(v);
    updatingMe = false;
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 382, as _ZN20QQuickAnchorsPrivate10setItemPosERK7QPointF
inline void QQuickAnchorsPrivate::setItemPos(const QPointF &v)
{
    updatingMe = true;
    item->setPosition(v);
    updatingMe = false;
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 389, as _ZN20QQuickAnchorsPrivate11setItemSizeERK6QSizeF
inline void QQuickAnchorsPrivate::setItemSize(const QSizeF &v)
{
    updatingMe = true;
    item->setSize(v);
    updatingMe = false;
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 1297, as _ZNK20QQuickAnchorsPrivate11checkHValidEv
inline bool QQuickAnchorsPrivate::checkHValid() const
{
    if (usedAnchors & QQuickAnchors::LeftAnchor &&
        usedAnchors & QQuickAnchors::RightAnchor &&
        usedAnchors & QQuickAnchors::HCenterAnchor) {
        qmlWarning(item) << QQuickAnchors::tr("Cannot specify left, right, and horizontalCenter anchors at the same time.");
        return false;
    }

    return true;
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 1329, as _ZNK20QQuickAnchorsPrivate11checkVValidEv
inline bool QQuickAnchorsPrivate::checkVValid() const
{
    if (usedAnchors & QQuickAnchors::TopAnchor &&
        usedAnchors & QQuickAnchors::BottomAnchor &&
        usedAnchors & QQuickAnchors::VCenterAnchor) {
        qmlWarning(item) << QQuickAnchors::tr("Cannot specify top, bottom, and verticalCenter anchors at the same time.");
        return false;
    } else if (usedAnchors & QQuickAnchors::BaselineAnchor &&
               (usedAnchors & QQuickAnchors::TopAnchor ||
                usedAnchors & QQuickAnchors::BottomAnchor ||
                usedAnchors & QQuickAnchors::VCenterAnchor)) {
        qmlWarning(item) << QQuickAnchors::tr("Baseline anchor cannot be used in conjunction with top, bottom, or verticalCenter anchors.");
        return false;
    }

    return true;
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 67, as local:qquickanchors.cpp:position
static inline qreal position(const QQuickItem *item, QQuickAnchors::Anchor anchorLine)
{
    qreal ret = 0.0;
    switch (anchorLine) {
    case QQuickAnchors::LeftAnchor:
        ret = readX(item);
        break;
    case QQuickAnchors::RightAnchor:
        ret = readX(item) + readWidth(item);
        break;
    case QQuickAnchors::TopAnchor:
        ret = readY(item);
        break;
    case QQuickAnchors::BottomAnchor:
        ret = readY(item) + readHeight(item);
        break;
    case QQuickAnchors::HCenterAnchor:
        ret = readX(item) + hcenter(item);
        break;
    case QQuickAnchors::VCenterAnchor:
        ret = readY(item) + vcenter(item);
        break;
    case QQuickAnchors::BaselineAnchor:
        ret = readY(item) + readBaselineOffset(item);
        break;
    default:
        break;
    }

    return ret;
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 435, as _ZN20QQuickAnchorsPrivate6updateEv
inline void QQuickAnchorsPrivate::update()
{
    if (!isItemComplete())
        return;

    if (fill) {
        fillChanged();
    } else if (centerIn) {
        centerInChanged();
    } else {
        if (usedAnchors & QQuickAnchors::Horizontal_Mask)
            updateHorizontalAnchors();
        if (usedAnchors & QQuickAnchors::Vertical_Mask)
            updateVerticalAnchors();
    }
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 406, as _ZN20QQuickAnchorsPrivate16updateOnCompleteEv
inline void QQuickAnchorsPrivate::updateOnComplete()
{
    //optimization to only set initial dependencies once, at completion time
    QQuickItem *dependencies[9];
    dependencies[0] = fill;
    dependencies[1] = centerIn;
    dependencies[2] = leftAnchorItem;
    dependencies[3] = rightAnchorItem;
    dependencies[4] = hCenterAnchorItem;
    dependencies[5] = topAnchorItem;
    dependencies[6] = bottomAnchorItem;
    dependencies[7] = vCenterAnchorItem;
    dependencies[8] = baselineAnchorItem;

    std::sort(dependencies, dependencies + 9);

    QQuickItem *lastDependency = nullptr;
    for (int i = 0; i < 9; ++i) {
        QQuickItem *dependency = dependencies[i];
        if (lastDependency != dependency) {
            addDepend(dependency);
            lastDependency = dependency;
        }
    }

    update();
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 396, as _ZN20QQuickAnchorsPrivate8updateMeEv
inline void QQuickAnchorsPrivate::updateMe()
{
    if (updatingMe) {
        updatingMe = false;
        return;
    }

    update();
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 1309, as _ZNK20QQuickAnchorsPrivate17checkHAnchorValidE16QQuickAnchorLine
inline bool QQuickAnchorsPrivate::checkHAnchorValid(QQuickAnchorLine anchor) const
{
    if (!anchor.item) {
        qmlWarning(item) << QQuickAnchors::tr("Cannot anchor to a null item.");
        return false;
    } else if (anchor.anchorLine & QQuickAnchors::Vertical_Mask) {
        qmlWarning(item) << QQuickAnchors::tr("Cannot anchor a horizontal edge to a vertical edge.");
        return false;
    } else if (anchor.item != readParentItem(item)
               && readParentItem(anchor.item) != readParentItem(item)) {
        qmlWarning(item) << QQuickAnchors::tr("Cannot anchor to an item that isn't a parent or sibling.");
        return false;
    } else if (anchor.item == item) {
        qmlWarning(item) << QQuickAnchors::tr("Cannot anchor item to self.");
        return false;
    }

    return true;
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 1347, as _ZNK20QQuickAnchorsPrivate17checkVAnchorValidE16QQuickAnchorLine
inline bool QQuickAnchorsPrivate::checkVAnchorValid(QQuickAnchorLine anchor) const
{
    if (!anchor.item) {
        qmlWarning(item) << QQuickAnchors::tr("Cannot anchor to a null item.");
        return false;
    } else if (anchor.anchorLine & QQuickAnchors::Horizontal_Mask) {
        qmlWarning(item) << QQuickAnchors::tr("Cannot anchor a vertical edge to a horizontal edge.");
        return false;
    } else if (anchor.item != readParentItem(item)
               && readParentItem(anchor.item) != readParentItem(item)) {
        qmlWarning(item) << QQuickAnchors::tr("Cannot anchor to an item that isn't a parent or sibling.");
        return false;
    } else if (anchor.item == item){
        qmlWarning(item) << QQuickAnchors::tr("Cannot anchor item to self.");
        return false;
    }

    return true;
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 541, as _ZNK20QQuickAnchorsPrivate11calcStretchEP10QQuickItemN13QQuickAnchors6AnchorES1_S3_ddS3_Rd
inline bool QQuickAnchorsPrivate::calcStretch(QQuickItem *edge1Item,
                                       QQuickAnchors::Anchor edge1Line,
                                       QQuickItem *edge2Item,
                                       QQuickAnchors::Anchor edge2Line,
                                       qreal offset1,
                                       qreal offset2,
                                       QQuickAnchors::Anchor line,
                                       qreal &stretch) const
{
    bool edge1IsParent = (edge1Item == readParentItem(item));
    bool edge2IsParent = (edge2Item == readParentItem(item));
    bool edge1IsSibling = (readParentItem(edge1Item) == readParentItem(item));
    bool edge2IsSibling = (readParentItem(edge2Item) == readParentItem(item));

    bool invalid = false;
    if ((edge2IsParent && edge1IsParent) || (edge2IsSibling && edge1IsSibling)) {
        stretch = (position(edge2Item, edge2Line) + offset2)
                    - (position(edge1Item, edge1Line) + offset1);
    } else if (edge2IsParent && edge1IsSibling) {
        stretch = (position(edge2Item, edge2Line) + offset2)
                    - (position(readParentItem(item), line)
                    + position(edge1Item, edge1Line) + offset1);
    } else if (edge2IsSibling && edge1IsParent) {
        stretch = (position(readParentItem(item), line) + position(edge2Item, edge2Line) + offset2)
                    - (position(edge1Item, edge1Line) + offset1);
    } else
        invalid = true;

    return invalid;
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 659, as _ZN20QQuickAnchorsPrivate23updateHorizontalAnchorsEv
inline void QQuickAnchorsPrivate::updateHorizontalAnchors()
{
    Q_Q(QQuickAnchors);
    if (fill || centerIn || !isItemComplete())
        return;

    if (updatingHorizontalAnchor < 3) {
        ++updatingHorizontalAnchor;
        qreal effectiveRightMargin, effectiveLeftMargin, effectiveHorizontalCenterOffset;
        QQuickItem *effectiveLeftItem, *effectiveRightItem, *effectiveHorizontalCenterItem;
        QQuickAnchors::Anchor effectiveLeftLine, effectiveRightLine, effectiveHorizontalCenterLine;
        QQuickAnchors::Anchor effectiveLeftAnchor, effectiveRightAnchor;
        if (q->mirrored()) {
            effectiveLeftAnchor = QQuickAnchors::RightAnchor;
            effectiveRightAnchor = QQuickAnchors::LeftAnchor;
            effectiveLeftItem = rightAnchorItem;
            effectiveLeftLine = reverseAnchorLine(rightAnchorLine);
            effectiveRightItem = leftAnchorItem;
            effectiveRightLine = reverseAnchorLine(leftAnchorLine);
            effectiveHorizontalCenterItem = hCenterAnchorItem;
            effectiveHorizontalCenterLine = reverseAnchorLine(hCenterAnchorLine);
            effectiveLeftMargin = rightMargin;
            effectiveRightMargin = leftMargin;
            effectiveHorizontalCenterOffset = -hCenterOffset;
        } else {
            effectiveLeftAnchor = QQuickAnchors::LeftAnchor;
            effectiveRightAnchor = QQuickAnchors::RightAnchor;
            effectiveLeftItem = leftAnchorItem;
            effectiveLeftLine = leftAnchorLine;
            effectiveRightItem = rightAnchorItem;
            effectiveRightLine = rightAnchorLine;
            effectiveHorizontalCenterItem = hCenterAnchorItem;
            effectiveHorizontalCenterLine = hCenterAnchorLine;
            effectiveLeftMargin = leftMargin;
            effectiveRightMargin = rightMargin;
            effectiveHorizontalCenterOffset = hCenterOffset;
        }

        if (usedAnchors & effectiveLeftAnchor) {
            //Handle stretching
            bool invalid = true;
            qreal width = 0.0;
            if (usedAnchors & effectiveRightAnchor) {
                invalid = calcStretch(effectiveLeftItem, effectiveLeftLine,
                                      effectiveRightItem, effectiveRightLine,
                                      effectiveLeftMargin, -effectiveRightMargin,
                                      QQuickAnchors::LeftAnchor, width);
            } else if (usedAnchors & QQuickAnchors::HCenterAnchor) {
                invalid = calcStretch(effectiveLeftItem, effectiveLeftLine,
                                      effectiveHorizontalCenterItem, effectiveHorizontalCenterLine,
                                      effectiveLeftMargin, effectiveHorizontalCenterOffset,
                                      QQuickAnchors::LeftAnchor, width);
                width *= 2;
            }
            if (!invalid)
                setItemWidth(width);

            //Handle left
            if (effectiveLeftItem == readParentItem(item)) {
                setItemX(adjustedPosition(effectiveLeftItem, effectiveLeftLine) + effectiveLeftMargin);
            } else if (readParentItem(effectiveLeftItem) == readParentItem(item)) {
                setItemX(position(effectiveLeftItem, effectiveLeftLine) + effectiveLeftMargin);
            }
        } else if (usedAnchors & effectiveRightAnchor) {
            //Handle stretching (left + right case is handled in updateLeftAnchor)
            if (usedAnchors & QQuickAnchors::HCenterAnchor) {
                qreal width = 0.0;
                bool invalid = calcStretch(effectiveHorizontalCenterItem,
                                           effectiveHorizontalCenterLine,
                                           effectiveRightItem,  effectiveRightLine,
                                           effectiveHorizontalCenterOffset, -effectiveRightMargin,
                                           QQuickAnchors::LeftAnchor, width);
                if (!invalid)
                    setItemWidth(width*2);
            }

            //Handle right
            if (effectiveRightItem == readParentItem(item)) {
                setItemX(adjustedPosition(effectiveRightItem, effectiveRightLine)
                         - readWidth(item) - effectiveRightMargin);
            } else if (readParentItem(effectiveRightItem) == readParentItem(item)) {
                setItemX(position(effectiveRightItem, effectiveRightLine)
                         - readWidth(item) - effectiveRightMargin);
            }
        } else if (usedAnchors & QQuickAnchors::HCenterAnchor) {
            //Handle hCenter
            if (effectiveHorizontalCenterItem == readParentItem(item)) {
                setItemX(adjustedPosition(effectiveHorizontalCenterItem, effectiveHorizontalCenterLine) - hcenter(item) + effectiveHorizontalCenterOffset);
            } else if (readParentItem(effectiveHorizontalCenterItem) == readParentItem(item)) {
                setItemX(position(effectiveHorizontalCenterItem, effectiveHorizontalCenterLine) - hcenter(item) + effectiveHorizontalCenterOffset);
            }
        }
        --updatingHorizontalAnchor;
    } else {
        // ### Make this certain :)
        qmlWarning(item) << QQuickAnchors::tr("Possible anchor loop detected on horizontal anchor.");
    }
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 572, as _ZN20QQuickAnchorsPrivate21updateVerticalAnchorsEv
inline void QQuickAnchorsPrivate::updateVerticalAnchors()
{
    if (fill || centerIn || !isItemComplete())
        return;

    if (Q_UNLIKELY(updatingVerticalAnchor > 1)) {
        // ### Make this certain :)
        qmlWarning(item) << QQuickAnchors::tr("Possible anchor loop detected on vertical anchor.");
        return;
    }

    ++updatingVerticalAnchor;
    if (usedAnchors & QQuickAnchors::TopAnchor) {
        //Handle stretching
        bool invalid = true;
        qreal height = 0.0;
        if (usedAnchors & QQuickAnchors::BottomAnchor) {
            invalid = calcStretch(topAnchorItem, topAnchorLine,
                                  bottomAnchorItem, bottomAnchorLine,
                                  topMargin, -bottomMargin, QQuickAnchors::TopAnchor, height);
        } else if (usedAnchors & QQuickAnchors::VCenterAnchor) {
            invalid = calcStretch(topAnchorItem, topAnchorLine,
                                  vCenterAnchorItem, vCenterAnchorLine,
                                  topMargin, vCenterOffset, QQuickAnchors::TopAnchor, height);
            height *= 2;
        }
        if (!invalid)
            setItemHeight(height);

        //Handle top
        if (topAnchorItem == readParentItem(item)) {
            setItemY(adjustedPosition(topAnchorItem, topAnchorLine) + topMargin);
        } else if (readParentItem(topAnchorItem) == readParentItem(item)) {
            setItemY(position(topAnchorItem, topAnchorLine) + topMargin);
        }
    } else if (usedAnchors & QQuickAnchors::BottomAnchor) {
        //Handle stretching (top + bottom case is handled above)
        if (usedAnchors & QQuickAnchors::VCenterAnchor) {
            qreal height = 0.0;
            bool invalid = calcStretch(vCenterAnchorItem, vCenterAnchorLine,
                                       bottomAnchorItem, bottomAnchorLine,
                                       vCenterOffset, -bottomMargin, QQuickAnchors::TopAnchor,
                                       height);
            if (!invalid)
                setItemHeight(height*2);
        }

        //Handle bottom
        if (bottomAnchorItem == readParentItem(item)) {
            setItemY(adjustedPosition(bottomAnchorItem, bottomAnchorLine) - readHeight(item) - bottomMargin);
        } else if (readParentItem(bottomAnchorItem) == readParentItem(item)) {
            setItemY(position(bottomAnchorItem, bottomAnchorLine) - readHeight(item) - bottomMargin);
        }
    } else if (usedAnchors & QQuickAnchors::VCenterAnchor) {
        //(stetching handled above)

        //Handle vCenter
        if (vCenterAnchorItem == readParentItem(item)) {
            setItemY(adjustedPosition(vCenterAnchorItem, vCenterAnchorLine)
                     - vcenter(item) + vCenterOffset);
        } else if (readParentItem(vCenterAnchorItem) == readParentItem(item)) {
            setItemY(position(vCenterAnchorItem, vCenterAnchorLine) - vcenter(item) + vCenterOffset);
        }
    } else if (usedAnchors & QQuickAnchors::BaselineAnchor) {
        //Handle baseline
        if (baselineAnchorItem == readParentItem(item)) {
            setItemY(adjustedPosition(baselineAnchorItem, baselineAnchorLine)
                     - readBaselineOffset(item) + baselineOffset);
        } else if (readParentItem(baselineAnchorItem) == readParentItem(item)) {
            setItemY(position(baselineAnchorItem, baselineAnchorLine)
                     - readBaselineOffset(item) + baselineOffset);
        }
    }
    --updatingVerticalAnchor;
}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 152, as _ZN20QQuickAnchorsPrivate11fillChangedEv
inline void QQuickAnchorsPrivate::fillChanged()
{
    Q_Q(QQuickAnchors);
    if (!fill || !isItemComplete())
        return;

    if (updatingFill < 2) {
        ++updatingFill;

        qreal horizontalMargin = q->mirrored() ? rightMargin : leftMargin;

        if (fill == readParentItem(item)) {                         //child-parent
            setItemPos(QPointF(horizontalMargin, topMargin));
        } else if (readParentItem(fill) == readParentItem(item)) {   //siblings
            setItemPos(QPointF(readX(fill)+horizontalMargin, readY(fill) + topMargin));
        }
        setItemSize(QSizeF(readWidth(fill) - leftMargin - rightMargin,
                           readHeight(fill) - topMargin - bottomMargin));

        --updatingFill;
    } else {
        // ### Make this certain :)
        qmlWarning(item) << QQuickAnchors::tr("Possible anchor loop detected on fill.");
    }

}

//  from ../qtdeclarative/src/quick/items/qquickanchors.cpp, line 179, as _ZN20QQuickAnchorsPrivate15centerInChangedEv
inline void QQuickAnchorsPrivate::centerInChanged()
{
    Q_Q(QQuickAnchors);
    if (!centerIn || fill || !isItemComplete())
        return;

    if (updatingCenterIn < 2) {
        ++updatingCenterIn;

        qreal effectiveHCenterOffset = q->mirrored() ? -hCenterOffset : hCenterOffset;
        if (centerIn == readParentItem(item)) {
            QPointF p(hcenter(readParentItem(item)) - hcenter(item) + effectiveHCenterOffset,
                      vcenter(readParentItem(item)) - vcenter(item) + vCenterOffset);
            setItemPos(p);

        } else if (readParentItem(centerIn) == readParentItem(item)) {
            QPointF p(centerIn->x() + hcenter(centerIn) - hcenter(item) + effectiveHCenterOffset,
                      centerIn->y() + vcenter(centerIn) - vcenter(item) + vCenterOffset);
            setItemPos(p);
        }

        --updatingCenterIn;
    } else {
        // ### Make this certain :)
        qmlWarning(item) << QQuickAnchors::tr("Possible anchor loop detected on centerIn.");
    }
}
//  -----------------------------------------------------------------------

//  A QQuickAnchorsPrivate that Python can take functions over in. Every QQuickAnchorsPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickAnchorsPrivateCall0)(const void *, QQuickItem *, const QQuickGeometryChange *, const QRectF *, int *);
typedef void * (*CuteQQuickAnchorsPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickAnchorsPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickAnchorsPrivate : public QQuickAnchorsPrivate {
public:
  using QQuickAnchorsPrivate::QQuickAnchorsPrivate;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN20QQuickAnchorsPrivate19itemGeometryChangedEP10QQuickItem20QQuickGeometryChangeRK6QRectF")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickAnchorsPrivate13anchorPrivateEv")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void QQuickAnchorsPrivate::itemGeometryChanged(QQuickItem *a0,
  //      QQuickGeometryChange a1, const QRectF &a2)
  void itemGeometryChanged(
      QQuickItem *a0,
      QQuickGeometryChange a1,
      const QRectF &a2) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickAnchorsPrivateCall0 call = reinterpret_cast<CuteQQuickAnchorsPrivateCall0>(taken[0]);
      call(this, a0, &a1, &a2, &handled);
      if (handled) return;
    }
    QQuickAnchorsPrivate::itemGeometryChanged(a0, a1, a2);
  }

  //  QQuickAnchorsPrivate *QQuickAnchorsPrivate::anchorPrivate()
  QQuickAnchorsPrivate *anchorPrivate() override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickAnchorsPrivateCall1 call = reinterpret_cast<CuteQQuickAnchorsPrivateCall1>(taken[1]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQuickAnchorsPrivate *>(given);
    }
    return QQuickAnchorsPrivate::anchorPrivate();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickAnchorsPrivateCall2 call = reinterpret_cast<CuteQQuickAnchorsPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickAnchors *QQuickAnchorsPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickAnchors *ritual_ZN20QQuickAnchorsPrivate6q_funcEv(
    QQuickAnchorsPrivate *self) {
  return self->q_func();
}

//  const QQuickAnchors *QQuickAnchorsPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickAnchors *ritual_ZNK20QQuickAnchorsPrivate6q_funcEv(
    const QQuickAnchorsPrivate *self) {
  return self->q_func();
}

//  void QQuickAnchorsPrivate::clearItem(QQuickItem *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickAnchorsPrivate9clearItemEP10QQuickItem(
    QQuickAnchorsPrivate *self,
    QQuickItem *a0) {
  self->clearItem(a0);
}

//  void QQuickAnchorsPrivate::addDepend(QQuickItem *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickAnchorsPrivate9addDependEP10QQuickItem(
    QQuickAnchorsPrivate *self,
    QQuickItem *a0) {
  self->addDepend(a0);
}

//  void QQuickAnchorsPrivate::remDepend(QQuickItem *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickAnchorsPrivate9remDependEP10QQuickItem(
    QQuickAnchorsPrivate *self,
    QQuickItem *a0) {
  self->remDepend(a0);
}

//  bool QQuickAnchorsPrivate::isItemComplete() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QQuickAnchorsPrivate14isItemCompleteEv(
    const QQuickAnchorsPrivate *self) {
  return self->isItemComplete();
}

//  void QQuickAnchorsPrivate::setItemHeight(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickAnchorsPrivate13setItemHeightEd(
    QQuickAnchorsPrivate *self,
    qreal a0) {
  self->setItemHeight(a0);
}

//  void QQuickAnchorsPrivate::setItemWidth(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickAnchorsPrivate12setItemWidthEd(
    QQuickAnchorsPrivate *self,
    qreal a0) {
  self->setItemWidth(a0);
}

//  void QQuickAnchorsPrivate::setItemX(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickAnchorsPrivate8setItemXEd(
    QQuickAnchorsPrivate *self,
    qreal a0) {
  self->setItemX(a0);
}

//  void QQuickAnchorsPrivate::setItemY(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickAnchorsPrivate8setItemYEd(
    QQuickAnchorsPrivate *self,
    qreal a0) {
  self->setItemY(a0);
}

//  void QQuickAnchorsPrivate::setItemPos(const QPointF &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickAnchorsPrivate10setItemPosERK7QPointF(
    QQuickAnchorsPrivate *self,
    const QPointF *a0) {
  self->setItemPos(*a0);
}

//  void QQuickAnchorsPrivate::setItemSize(const QSizeF &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickAnchorsPrivate11setItemSizeERK6QSizeF(
    QQuickAnchorsPrivate *self,
    const QSizeF *a0) {
  self->setItemSize(*a0);
}

//  void QQuickAnchorsPrivate::itemGeometryChanged(QQuickItem *a0,
//      QQuickGeometryChange a1, const QRectF &a2)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickAnchorsPrivate19itemGeometryChangedEP10QQuickItem20QQuickGeometryChangeRK6QRectF(
    QQuickAnchorsPrivate *self,
    QQuickItem *a0,
    const QQuickGeometryChange *a1,
    const QRectF *a2) {
  self->itemGeometryChanged(a0, *a1, *a2);
}

//  QQuickAnchorsPrivate *QQuickAnchorsPrivate::anchorPrivate()
extern "C" Q_DECL_EXPORT
QQuickAnchorsPrivate *ritual_ZN20QQuickAnchorsPrivate13anchorPrivateEv(
    QQuickAnchorsPrivate *self) {
  return self->anchorPrivate();
}

//  bool QQuickAnchorsPrivate::checkHValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QQuickAnchorsPrivate11checkHValidEv(
    const QQuickAnchorsPrivate *self) {
  return self->checkHValid();
}

//  bool QQuickAnchorsPrivate::checkVValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QQuickAnchorsPrivate11checkVValidEv(
    const QQuickAnchorsPrivate *self) {
  return self->checkVValid();
}

//  QQuickAnchorsPrivate *QQuickAnchorsPrivate::get(QQuickAnchors *o)
extern "C" Q_DECL_EXPORT
QQuickAnchorsPrivate *ritual_ZN20QQuickAnchorsPrivate3getEP13QQuickAnchors(
    QQuickAnchors *o) {
  return QQuickAnchorsPrivate::get(o);
}

//  a Python function taken by a CuteQQuickAnchorsPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickAnchorsPrivate(
    QQuickAnchorsPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickAnchorsPrivate *>(self)->take(key, call);
}

//  QQuickAnchorsPrivate *QQuickAnchorsPrivate::anchorPrivate()
extern "C" Q_DECL_EXPORT
QQuickAnchorsPrivate *ritual_own_ZN20QQuickAnchorsPrivate13anchorPrivateEv(
    QQuickAnchorsPrivate *self) {
  return self->QQuickAnchorsPrivate::anchorPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member qreal QQuickAnchorsPrivate::leftMargin
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QQuickAnchorsPrivate10leftMargin(
    QQuickAnchorsPrivate *self) {
  return self->leftMargin;
}

//  writes the data member qreal QQuickAnchorsPrivate::leftMargin
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate10leftMargin(
    QQuickAnchorsPrivate *self,
    qreal value) {
  self->leftMargin = value;
}

//  reads the data member qreal QQuickAnchorsPrivate::rightMargin
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QQuickAnchorsPrivate11rightMargin(
    QQuickAnchorsPrivate *self) {
  return self->rightMargin;
}

//  writes the data member qreal QQuickAnchorsPrivate::rightMargin
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate11rightMargin(
    QQuickAnchorsPrivate *self,
    qreal value) {
  self->rightMargin = value;
}

//  reads the data member qreal QQuickAnchorsPrivate::topMargin
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QQuickAnchorsPrivate9topMargin(
    QQuickAnchorsPrivate *self) {
  return self->topMargin;
}

//  writes the data member qreal QQuickAnchorsPrivate::topMargin
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate9topMargin(
    QQuickAnchorsPrivate *self,
    qreal value) {
  self->topMargin = value;
}

//  reads the data member qreal QQuickAnchorsPrivate::bottomMargin
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QQuickAnchorsPrivate12bottomMargin(
    QQuickAnchorsPrivate *self) {
  return self->bottomMargin;
}

//  writes the data member qreal QQuickAnchorsPrivate::bottomMargin
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate12bottomMargin(
    QQuickAnchorsPrivate *self,
    qreal value) {
  self->bottomMargin = value;
}

//  reads the data member qreal QQuickAnchorsPrivate::margins
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QQuickAnchorsPrivate7margins(QQuickAnchorsPrivate *self) {
  return self->margins;
}

//  writes the data member qreal QQuickAnchorsPrivate::margins
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate7margins(
    QQuickAnchorsPrivate *self,
    qreal value) {
  self->margins = value;
}

//  reads the data member qreal QQuickAnchorsPrivate::vCenterOffset
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QQuickAnchorsPrivate13vCenterOffset(
    QQuickAnchorsPrivate *self) {
  return self->vCenterOffset;
}

//  writes the data member qreal QQuickAnchorsPrivate::vCenterOffset
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate13vCenterOffset(
    QQuickAnchorsPrivate *self,
    qreal value) {
  self->vCenterOffset = value;
}

//  reads the data member qreal QQuickAnchorsPrivate::hCenterOffset
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QQuickAnchorsPrivate13hCenterOffset(
    QQuickAnchorsPrivate *self) {
  return self->hCenterOffset;
}

//  writes the data member qreal QQuickAnchorsPrivate::hCenterOffset
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate13hCenterOffset(
    QQuickAnchorsPrivate *self,
    qreal value) {
  self->hCenterOffset = value;
}

//  reads the data member qreal QQuickAnchorsPrivate::baselineOffset
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QQuickAnchorsPrivate14baselineOffset(
    QQuickAnchorsPrivate *self) {
  return self->baselineOffset;
}

//  writes the data member qreal QQuickAnchorsPrivate::baselineOffset
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate14baselineOffset(
    QQuickAnchorsPrivate *self,
    qreal value) {
  self->baselineOffset = value;
}

//  reads the data member QQuickItem * QQuickAnchorsPrivate::item
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_20QQuickAnchorsPrivate4item(
    QQuickAnchorsPrivate *self) {
  return self->item;
}

//  writes the data member QQuickItem * QQuickAnchorsPrivate::item
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate4item(
    QQuickAnchorsPrivate *self,
    QQuickItem *value) {
  self->item = value;
}

//  reads the data member QQuickItem * QQuickAnchorsPrivate::fill
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_20QQuickAnchorsPrivate4fill(
    QQuickAnchorsPrivate *self) {
  return self->fill;
}

//  writes the data member QQuickItem * QQuickAnchorsPrivate::fill
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate4fill(
    QQuickAnchorsPrivate *self,
    QQuickItem *value) {
  self->fill = value;
}

//  reads the data member QQuickItem * QQuickAnchorsPrivate::centerIn
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_20QQuickAnchorsPrivate8centerIn(
    QQuickAnchorsPrivate *self) {
  return self->centerIn;
}

//  writes the data member QQuickItem * QQuickAnchorsPrivate::centerIn
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate8centerIn(
    QQuickAnchorsPrivate *self,
    QQuickItem *value) {
  self->centerIn = value;
}

//  reads the data member QQuickItem * QQuickAnchorsPrivate::leftAnchorItem
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_20QQuickAnchorsPrivate14leftAnchorItem(
    QQuickAnchorsPrivate *self) {
  return self->leftAnchorItem;
}

//  writes the data member QQuickItem * QQuickAnchorsPrivate::leftAnchorItem
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate14leftAnchorItem(
    QQuickAnchorsPrivate *self,
    QQuickItem *value) {
  self->leftAnchorItem = value;
}

//  reads the data member QQuickItem * QQuickAnchorsPrivate::rightAnchorItem
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_20QQuickAnchorsPrivate15rightAnchorItem(
    QQuickAnchorsPrivate *self) {
  return self->rightAnchorItem;
}

//  writes the data member QQuickItem * QQuickAnchorsPrivate::rightAnchorItem
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate15rightAnchorItem(
    QQuickAnchorsPrivate *self,
    QQuickItem *value) {
  self->rightAnchorItem = value;
}

//  reads the data member QQuickItem * QQuickAnchorsPrivate::topAnchorItem
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_20QQuickAnchorsPrivate13topAnchorItem(
    QQuickAnchorsPrivate *self) {
  return self->topAnchorItem;
}

//  writes the data member QQuickItem * QQuickAnchorsPrivate::topAnchorItem
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate13topAnchorItem(
    QQuickAnchorsPrivate *self,
    QQuickItem *value) {
  self->topAnchorItem = value;
}

//  reads the data member QQuickItem * QQuickAnchorsPrivate::bottomAnchorItem
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_20QQuickAnchorsPrivate16bottomAnchorItem(
    QQuickAnchorsPrivate *self) {
  return self->bottomAnchorItem;
}

//  writes the data member QQuickItem *
//      QQuickAnchorsPrivate::bottomAnchorItem
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate16bottomAnchorItem(
    QQuickAnchorsPrivate *self,
    QQuickItem *value) {
  self->bottomAnchorItem = value;
}

//  reads the data member QQuickItem *
//      QQuickAnchorsPrivate::vCenterAnchorItem
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_20QQuickAnchorsPrivate17vCenterAnchorItem(
    QQuickAnchorsPrivate *self) {
  return self->vCenterAnchorItem;
}

//  writes the data member QQuickItem *
//      QQuickAnchorsPrivate::vCenterAnchorItem
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate17vCenterAnchorItem(
    QQuickAnchorsPrivate *self,
    QQuickItem *value) {
  self->vCenterAnchorItem = value;
}

//  reads the data member QQuickItem *
//      QQuickAnchorsPrivate::hCenterAnchorItem
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_20QQuickAnchorsPrivate17hCenterAnchorItem(
    QQuickAnchorsPrivate *self) {
  return self->hCenterAnchorItem;
}

//  writes the data member QQuickItem *
//      QQuickAnchorsPrivate::hCenterAnchorItem
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate17hCenterAnchorItem(
    QQuickAnchorsPrivate *self,
    QQuickItem *value) {
  self->hCenterAnchorItem = value;
}

//  reads the data member QQuickItem *
//      QQuickAnchorsPrivate::baselineAnchorItem
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_20QQuickAnchorsPrivate18baselineAnchorItem(
    QQuickAnchorsPrivate *self) {
  return self->baselineAnchorItem;
}

//  writes the data member QQuickItem *
//      QQuickAnchorsPrivate::baselineAnchorItem
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate18baselineAnchorItem(
    QQuickAnchorsPrivate *self,
    QQuickItem *value) {
  self->baselineAnchorItem = value;
}

//  reads the data member QQuickAnchors::Anchor
//      QQuickAnchorsPrivate::leftAnchorLine
extern "C" Q_DECL_EXPORT
QQuickAnchors::Anchor ritual_get_20QQuickAnchorsPrivate14leftAnchorLine(
    QQuickAnchorsPrivate *self) {
  return self->leftAnchorLine;
}

//  writes the data member QQuickAnchors::Anchor
//      QQuickAnchorsPrivate::leftAnchorLine
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate14leftAnchorLine(
    QQuickAnchorsPrivate *self,
    QQuickAnchors::Anchor value) {
  self->leftAnchorLine = value;
}

//  reads the data member uint QQuickAnchorsPrivate::leftMarginExplicit
extern "C" Q_DECL_EXPORT
uint ritual_get_20QQuickAnchorsPrivate18leftMarginExplicit(
    QQuickAnchorsPrivate *self) {
  return self->leftMarginExplicit;
}

//  writes the data member uint QQuickAnchorsPrivate::leftMarginExplicit
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate18leftMarginExplicit(
    QQuickAnchorsPrivate *self,
    uint value) {
  self->leftMarginExplicit = value;
}

//  reads the data member QQuickAnchors::Anchor
//      QQuickAnchorsPrivate::rightAnchorLine
extern "C" Q_DECL_EXPORT
QQuickAnchors::Anchor ritual_get_20QQuickAnchorsPrivate15rightAnchorLine(
    QQuickAnchorsPrivate *self) {
  return self->rightAnchorLine;
}

//  writes the data member QQuickAnchors::Anchor
//      QQuickAnchorsPrivate::rightAnchorLine
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate15rightAnchorLine(
    QQuickAnchorsPrivate *self,
    QQuickAnchors::Anchor value) {
  self->rightAnchorLine = value;
}

//  reads the data member uint QQuickAnchorsPrivate::rightMarginExplicit
extern "C" Q_DECL_EXPORT
uint ritual_get_20QQuickAnchorsPrivate19rightMarginExplicit(
    QQuickAnchorsPrivate *self) {
  return self->rightMarginExplicit;
}

//  writes the data member uint QQuickAnchorsPrivate::rightMarginExplicit
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate19rightMarginExplicit(
    QQuickAnchorsPrivate *self,
    uint value) {
  self->rightMarginExplicit = value;
}

//  reads the data member QQuickAnchors::Anchor
//      QQuickAnchorsPrivate::topAnchorLine
extern "C" Q_DECL_EXPORT
QQuickAnchors::Anchor ritual_get_20QQuickAnchorsPrivate13topAnchorLine(
    QQuickAnchorsPrivate *self) {
  return self->topAnchorLine;
}

//  writes the data member QQuickAnchors::Anchor
//      QQuickAnchorsPrivate::topAnchorLine
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate13topAnchorLine(
    QQuickAnchorsPrivate *self,
    QQuickAnchors::Anchor value) {
  self->topAnchorLine = value;
}

//  reads the data member uint QQuickAnchorsPrivate::topMarginExplicit
extern "C" Q_DECL_EXPORT
uint ritual_get_20QQuickAnchorsPrivate17topMarginExplicit(
    QQuickAnchorsPrivate *self) {
  return self->topMarginExplicit;
}

//  writes the data member uint QQuickAnchorsPrivate::topMarginExplicit
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate17topMarginExplicit(
    QQuickAnchorsPrivate *self,
    uint value) {
  self->topMarginExplicit = value;
}

//  reads the data member QQuickAnchors::Anchor
//      QQuickAnchorsPrivate::bottomAnchorLine
extern "C" Q_DECL_EXPORT
QQuickAnchors::Anchor ritual_get_20QQuickAnchorsPrivate16bottomAnchorLine(
    QQuickAnchorsPrivate *self) {
  return self->bottomAnchorLine;
}

//  writes the data member QQuickAnchors::Anchor
//      QQuickAnchorsPrivate::bottomAnchorLine
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate16bottomAnchorLine(
    QQuickAnchorsPrivate *self,
    QQuickAnchors::Anchor value) {
  self->bottomAnchorLine = value;
}

//  reads the data member uint QQuickAnchorsPrivate::bottomMarginExplicit
extern "C" Q_DECL_EXPORT
uint ritual_get_20QQuickAnchorsPrivate20bottomMarginExplicit(
    QQuickAnchorsPrivate *self) {
  return self->bottomMarginExplicit;
}

//  writes the data member uint QQuickAnchorsPrivate::bottomMarginExplicit
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate20bottomMarginExplicit(
    QQuickAnchorsPrivate *self,
    uint value) {
  self->bottomMarginExplicit = value;
}

//  reads the data member QQuickAnchors::Anchor
//      QQuickAnchorsPrivate::vCenterAnchorLine
extern "C" Q_DECL_EXPORT
QQuickAnchors::Anchor ritual_get_20QQuickAnchorsPrivate17vCenterAnchorLine(
    QQuickAnchorsPrivate *self) {
  return self->vCenterAnchorLine;
}

//  writes the data member QQuickAnchors::Anchor
//      QQuickAnchorsPrivate::vCenterAnchorLine
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate17vCenterAnchorLine(
    QQuickAnchorsPrivate *self,
    QQuickAnchors::Anchor value) {
  self->vCenterAnchorLine = value;
}

//  reads the data member uint QQuickAnchorsPrivate::updatingMe
extern "C" Q_DECL_EXPORT
uint ritual_get_20QQuickAnchorsPrivate10updatingMe(
    QQuickAnchorsPrivate *self) {
  return self->updatingMe;
}

//  writes the data member uint QQuickAnchorsPrivate::updatingMe
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate10updatingMe(
    QQuickAnchorsPrivate *self,
    uint value) {
  self->updatingMe = value;
}

//  reads the data member QQuickAnchors::Anchor
//      QQuickAnchorsPrivate::hCenterAnchorLine
extern "C" Q_DECL_EXPORT
QQuickAnchors::Anchor ritual_get_20QQuickAnchorsPrivate17hCenterAnchorLine(
    QQuickAnchorsPrivate *self) {
  return self->hCenterAnchorLine;
}

//  writes the data member QQuickAnchors::Anchor
//      QQuickAnchorsPrivate::hCenterAnchorLine
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate17hCenterAnchorLine(
    QQuickAnchorsPrivate *self,
    QQuickAnchors::Anchor value) {
  self->hCenterAnchorLine = value;
}

//  reads the data member uint QQuickAnchorsPrivate::inDestructor
extern "C" Q_DECL_EXPORT
uint ritual_get_20QQuickAnchorsPrivate12inDestructor(
    QQuickAnchorsPrivate *self) {
  return self->inDestructor;
}

//  writes the data member uint QQuickAnchorsPrivate::inDestructor
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate12inDestructor(
    QQuickAnchorsPrivate *self,
    uint value) {
  self->inDestructor = value;
}

//  reads the data member QQuickAnchors::Anchor
//      QQuickAnchorsPrivate::baselineAnchorLine
extern "C" Q_DECL_EXPORT
QQuickAnchors::Anchor ritual_get_20QQuickAnchorsPrivate18baselineAnchorLine(
    QQuickAnchorsPrivate *self) {
  return self->baselineAnchorLine;
}

//  writes the data member QQuickAnchors::Anchor
//      QQuickAnchorsPrivate::baselineAnchorLine
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate18baselineAnchorLine(
    QQuickAnchorsPrivate *self,
    QQuickAnchors::Anchor value) {
  self->baselineAnchorLine = value;
}

//  reads the data member uint QQuickAnchorsPrivate::centerAligned
extern "C" Q_DECL_EXPORT
uint ritual_get_20QQuickAnchorsPrivate13centerAligned(
    QQuickAnchorsPrivate *self) {
  return self->centerAligned;
}

//  writes the data member uint QQuickAnchorsPrivate::centerAligned
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate13centerAligned(
    QQuickAnchorsPrivate *self,
    uint value) {
  self->centerAligned = value;
}

//  reads the data member uint QQuickAnchorsPrivate::usedAnchors
extern "C" Q_DECL_EXPORT
uint ritual_get_20QQuickAnchorsPrivate11usedAnchors(
    QQuickAnchorsPrivate *self) {
  return self->usedAnchors;
}

//  writes the data member uint QQuickAnchorsPrivate::usedAnchors
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate11usedAnchors(
    QQuickAnchorsPrivate *self,
    uint value) {
  self->usedAnchors = value;
}

//  reads the data member uint QQuickAnchorsPrivate::componentComplete
extern "C" Q_DECL_EXPORT
uint ritual_get_20QQuickAnchorsPrivate17componentComplete(
    QQuickAnchorsPrivate *self) {
  return self->componentComplete;
}

//  writes the data member uint QQuickAnchorsPrivate::componentComplete
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate17componentComplete(
    QQuickAnchorsPrivate *self,
    uint value) {
  self->componentComplete = value;
}

//  reads the data member qint8 QQuickAnchorsPrivate::updatingFill
extern "C" Q_DECL_EXPORT
qint8 ritual_get_20QQuickAnchorsPrivate12updatingFill(
    QQuickAnchorsPrivate *self) {
  return self->updatingFill;
}

//  writes the data member qint8 QQuickAnchorsPrivate::updatingFill
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate12updatingFill(
    QQuickAnchorsPrivate *self,
    qint8 value) {
  self->updatingFill = value;
}

//  reads the data member qint8 QQuickAnchorsPrivate::updatingCenterIn
extern "C" Q_DECL_EXPORT
qint8 ritual_get_20QQuickAnchorsPrivate16updatingCenterIn(
    QQuickAnchorsPrivate *self) {
  return self->updatingCenterIn;
}

//  writes the data member qint8 QQuickAnchorsPrivate::updatingCenterIn
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate16updatingCenterIn(
    QQuickAnchorsPrivate *self,
    qint8 value) {
  self->updatingCenterIn = value;
}

//  reads the data member qint8
//      QQuickAnchorsPrivate::updatingHorizontalAnchor
extern "C" Q_DECL_EXPORT
qint8 ritual_get_20QQuickAnchorsPrivate24updatingHorizontalAnchor(
    QQuickAnchorsPrivate *self) {
  return self->updatingHorizontalAnchor;
}

//  writes the data member qint8
//      QQuickAnchorsPrivate::updatingHorizontalAnchor
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate24updatingHorizontalAnchor(
    QQuickAnchorsPrivate *self,
    qint8 value) {
  self->updatingHorizontalAnchor = value;
}

//  reads the data member qint8 QQuickAnchorsPrivate::updatingVerticalAnchor
extern "C" Q_DECL_EXPORT
qint8 ritual_get_20QQuickAnchorsPrivate22updatingVerticalAnchor(
    QQuickAnchorsPrivate *self) {
  return self->updatingVerticalAnchor;
}

//  writes the data member qint8 QQuickAnchorsPrivate::updatingVerticalAnchor
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickAnchorsPrivate22updatingVerticalAnchor(
    QQuickAnchorsPrivate *self,
    qint8 value) {
  self->updatingVerticalAnchor = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQuickAnchorsPrivate::QQuickAnchorsPrivate(QQuickItem *i)
extern "C" Q_DECL_EXPORT
QQuickAnchorsPrivate *ritual_ZN20QQuickAnchorsPrivateC1EP10QQuickItem(
    QQuickItem *i) {
  return new CuteQQuickAnchorsPrivate(i);
}

//  void QQuickAnchorsPrivate::itemGeometryChanged(QQuickItem *a0,
//      QQuickGeometryChange a1, const QRectF &a2)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QQuickAnchorsPrivate19itemGeometryChangedEP10QQuickItem20QQuickGeometryChangeRK6QRectF(
    QQuickAnchorsPrivate *self,
    QQuickItem *a0,
    const QQuickGeometryChange *a1,
    const QRectF *a2) {
  self->QQuickAnchorsPrivate::itemGeometryChanged(a0, *a1, *a2);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQuickGeometryChange QQuickAnchorsPrivate::calculateDependency(QQuickItem
//      *a0) const
extern "C" Q_DECL_EXPORT
QQuickGeometryChange *ritual_ZNK20QQuickAnchorsPrivate19calculateDependencyEP10QQuickItem(
    const QQuickAnchorsPrivate *self,
    QQuickItem *a0) {
  return new QQuickGeometryChange(self->calculateDependency(a0));
}

//  void QQuickAnchorsPrivate::update()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickAnchorsPrivate6updateEv(QQuickAnchorsPrivate *self) {
  self->update();
}

//  void QQuickAnchorsPrivate::updateOnComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickAnchorsPrivate16updateOnCompleteEv(
    QQuickAnchorsPrivate *self) {
  self->updateOnComplete();
}

//  void QQuickAnchorsPrivate::updateMe()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickAnchorsPrivate8updateMeEv(QQuickAnchorsPrivate *self) {
  self->updateMe();
}

//  bool QQuickAnchorsPrivate::checkHAnchorValid(QQuickAnchorLine anchor)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QQuickAnchorsPrivate17checkHAnchorValidE16QQuickAnchorLine(
    const QQuickAnchorsPrivate *self,
    const QQuickAnchorLine *anchor) {
  return self->checkHAnchorValid(*anchor);
}

//  bool QQuickAnchorsPrivate::checkVAnchorValid(QQuickAnchorLine anchor)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QQuickAnchorsPrivate17checkVAnchorValidE16QQuickAnchorLine(
    const QQuickAnchorsPrivate *self,
    const QQuickAnchorLine *anchor) {
  return self->checkVAnchorValid(*anchor);
}

//  bool QQuickAnchorsPrivate::calcStretch(QQuickItem *edge1Item,
//      QQuickAnchors::Anchor edge1Line, QQuickItem *edge2Item,
//      QQuickAnchors::Anchor edge2Line, qreal offset1, qreal offset2,
//      QQuickAnchors::Anchor line, qreal &stretch) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QQuickAnchorsPrivate11calcStretchEP10QQuickItemN13QQuickAnchors6AnchorES1_S3_ddS3_Rd(
    const QQuickAnchorsPrivate *self,
    QQuickItem *edge1Item,
    QQuickAnchors::Anchor edge1Line,
    QQuickItem *edge2Item,
    QQuickAnchors::Anchor edge2Line,
    qreal offset1,
    qreal offset2,
    QQuickAnchors::Anchor line,
    qreal *stretch) {
  return self->calcStretch(
      edge1Item,
      edge1Line,
      edge2Item,
      edge2Line,
      offset1,
      offset2,
      line,
      *stretch);
}

//  void QQuickAnchorsPrivate::updateHorizontalAnchors()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickAnchorsPrivate23updateHorizontalAnchorsEv(
    QQuickAnchorsPrivate *self) {
  self->updateHorizontalAnchors();
}

//  void QQuickAnchorsPrivate::updateVerticalAnchors()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickAnchorsPrivate21updateVerticalAnchorsEv(
    QQuickAnchorsPrivate *self) {
  self->updateVerticalAnchors();
}

//  void QQuickAnchorsPrivate::fillChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickAnchorsPrivate11fillChangedEv(
    QQuickAnchorsPrivate *self) {
  self->fillChanged();
}

//  void QQuickAnchorsPrivate::centerInChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickAnchorsPrivate15centerInChangedEv(
    QQuickAnchorsPrivate *self) {
  self->centerInChanged();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickAnchorsPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickAnchorsPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickAnchorsPrivate>());
}
