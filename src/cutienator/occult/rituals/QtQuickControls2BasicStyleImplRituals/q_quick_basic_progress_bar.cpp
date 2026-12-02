//  Written by dev_tooling.RitualGenerator from the records of QtQuickControl
//  s2BasicStyleImpl/6.12.0/QtQuickControls2BasicStyleImpl/private/qquickbasi
//  cprogressbar_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtQuickControls2BasicStyleImpl/QtQuickControls2BasicStyleImpl>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickControls2BasicStyleImpl/6.12.0/QtQuickControls2BasicStyleImpl/private/qquickbasicprogressbar_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qcolor.h>
#include <QtQuick/QtQuick>
#include <QtQuick/qquickitem.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickControls2BasicStyleImpl/private/qquickbasicprogressbar_p.h>
#include <QtCore/qeasingcurve.h>
#include <QtQuick/private/qquickitem_p.h>
#include <QtQuick/private/qsgadaptationlayer_p.h>
#include <QtQuickControls2Impl/private/qquickanimatednode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quickcontrols/basic/impl/qquickbasicprogressbar.cpp, line 14, as local:qquickbasicprogressbar.cpp:Blocks
static const int Blocks = 4;

//  from ../qtdeclarative/src/quickcontrols/basic/impl/qquickbasicprogressbar.cpp, line 15, as local:qquickbasicprogressbar.cpp:BlockWidth
static const int BlockWidth = 16;

//  from ../qtdeclarative/src/quickcontrols/basic/impl/qquickbasicprogressbar.cpp, line 16, as local:qquickbasicprogressbar.cpp:BlockRestingSpacing
static const int BlockRestingSpacing = 4;

//  from ../qtdeclarative/src/quickcontrols/basic/impl/qquickbasicprogressbar.cpp, line 18, as local:qquickbasicprogressbar.cpp:BlockSpan
static const int BlockSpan = Blocks * (BlockWidth + BlockRestingSpacing) - BlockRestingSpacing;

//  from ../qtdeclarative/src/quickcontrols/basic/impl/qquickbasicprogressbar.cpp, line 19, as local:qquickbasicprogressbar.cpp:QbpbTotalDuration
static const int QbpbTotalDuration = 4000;

//  from ../qtdeclarative/src/quickcontrols/basic/impl/qquickbasicprogressbar.cpp, line 20, as local:qquickbasicprogressbar.cpp:SecondPhaseStart
static const int SecondPhaseStart = QbpbTotalDuration * 0.4;

//  from ../qtdeclarative/src/quickcontrols/basic/impl/qquickbasicprogressbar.cpp, line 39, as local:qquickbasicprogressbar.cpp:QQuickBasicProgressBarNode
class QQuickBasicProgressBarNode : public QQuickAnimatedNode
{
public:
    QQuickBasicProgressBarNode(QQuickBasicProgressBar *item);

    void updateCurrentTime(int time) override;
    void sync(QQuickItem *item) override;

private:
    bool m_indeterminate = false;
    qreal m_pixelsPerSecond = 0;
};

//  from ../qtdeclarative/src/quickcontrols/basic/impl/qquickbasicprogressbar.cpp, line 52, as local:qquickbasicprogressbar.cpp:QQuickBasicProgressBarNode::QQuickBasicProgressBarNode
inline QQuickBasicProgressBarNode::QQuickBasicProgressBarNode(QQuickBasicProgressBar *item)
    : QQuickAnimatedNode(item),
      m_pixelsPerSecond(item->width())
{
    setLoopCount(Infinite);
    setDuration(QbpbTotalDuration);
}

//  from ../qtdeclarative/src/quickcontrols/basic/impl/qquickbasicprogressbar.cpp, line 231, as _ZN22QQuickBasicProgressBar10itemChangeEN10QQuickItem10ItemChangeERKNS0_14ItemChangeDataE
inline void QQuickBasicProgressBar::itemChange(QQuickItem::ItemChange change, const QQuickItem::ItemChangeData &data)
{
    QQuickItem::itemChange(change, data);
    if (change == ItemVisibleHasChanged)
        update();
}

//  from ../qtdeclarative/src/quickcontrols/basic/impl/qquickbasicprogressbar.cpp, line 202, as _ZNK22QQuickBasicProgressBar15isIndeterminateEv
inline bool QQuickBasicProgressBar::isIndeterminate() const
{
    return m_indeterminate;
}

//  from ../qtdeclarative/src/quickcontrols/basic/impl/qquickbasicprogressbar.cpp, line 207, as _ZN22QQuickBasicProgressBar16setIndeterminateEb
inline void QQuickBasicProgressBar::setIndeterminate(bool indeterminate)
{
    if (indeterminate == m_indeterminate)
        return;

    m_indeterminate = indeterminate;
    setClip(m_indeterminate);
    update();
}

//  from ../qtdeclarative/src/quickcontrols/basic/impl/qquickbasicprogressbar.cpp, line 188, as _ZNK22QQuickBasicProgressBar8progressEv
inline qreal QQuickBasicProgressBar::progress() const
{
    return m_progress;
}

//  from ../qtdeclarative/src/quickcontrols/basic/impl/qquickbasicprogressbar.cpp, line 193, as _ZN22QQuickBasicProgressBar11setProgressEd
inline void QQuickBasicProgressBar::setProgress(qreal progress)
{
    if (progress == m_progress)
        return;

    m_progress = progress;
    update();
}

//  from ../qtdeclarative/src/quickcontrols/basic/impl/qquickbasicprogressbar.cpp, line 217, as _ZNK22QQuickBasicProgressBar5colorEv
inline QColor QQuickBasicProgressBar::color() const
{
    return m_color;
}

//  from ../qtdeclarative/src/quickcontrols/basic/impl/qquickbasicprogressbar.cpp, line 222, as _ZN22QQuickBasicProgressBar8setColorERK6QColor
inline void QQuickBasicProgressBar::setColor(const QColor &color)
{
    if (color == m_color)
        return;

    m_color = color;
    update();
}

//  from ../qtdeclarative/src/quickcontrols/basic/impl/qquickbasicprogressbar.cpp, line 17, as local:qquickbasicprogressbar.cpp:BlockMovingSpacing
static const int BlockMovingSpacing = 48;

//  from ../qtdeclarative/src/quickcontrols/basic/impl/qquickbasicprogressbar.cpp, line 21, as local:qquickbasicprogressbar.cpp:ThirdPhaseStart
static const int ThirdPhaseStart = QbpbTotalDuration * 0.6;

//  from ../qtdeclarative/src/quickcontrols/basic/impl/qquickbasicprogressbar.cpp, line 23, as local:qquickbasicprogressbar.cpp:blockStartX
static inline qreal blockStartX(int blockIndex)
{
    return ((blockIndex + 1) * -BlockWidth) - (blockIndex * BlockMovingSpacing);
}

//  from ../qtdeclarative/src/quickcontrols/basic/impl/qquickbasicprogressbar.cpp, line 28, as local:qquickbasicprogressbar.cpp:blockRestX
static inline qreal blockRestX(int blockIndex, qreal availableWidth)
{
    const qreal spanRightEdgePos = availableWidth / 2 + BlockSpan / 2.0;
    return spanRightEdgePos - (blockIndex + 1) * BlockWidth - (blockIndex * BlockRestingSpacing);
}

//  from ../qtdeclarative/src/quickcontrols/basic/impl/qquickbasicprogressbar.cpp, line 34, as local:qquickbasicprogressbar.cpp:blockEndX
static inline qreal blockEndX(int blockIndex, qreal availableWidth)
{
    return availableWidth - blockStartX(Blocks - 1 - blockIndex) - BlockWidth;
}

//  from ../qtdeclarative/src/quickcontrols/basic/impl/qquickbasicprogressbar.cpp, line 60, as local:qquickbasicprogressbar.cpp:QQuickBasicProgressBarNode::updateCurrentTime
inline void QQuickBasicProgressBarNode::updateCurrentTime(int time)
{
    QSGTransformNode *transformNode = static_cast<QSGTransformNode*>(firstChild());
    for (int i = 0; i < Blocks; ++i) {
        Q_ASSERT(transformNode->type() == QSGNode::TransformNodeType);

        QMatrix4x4 m;
        const qreal restX = blockRestX(i, m_pixelsPerSecond);
        const qreal timeInSeconds = time / 1000.0;

        if (time < SecondPhaseStart) {
            // Move into the resting position for the first phase.
            QEasingCurve easingCurve(QEasingCurve::InQuad);
            const qreal easedCompletion = easingCurve.valueForProgress(time / qreal(SecondPhaseStart));
            const qreal distance = m_pixelsPerSecond * (easedCompletion * (SecondPhaseStart / 1000.0));
            const qreal position = blockStartX(i) + distance;
            const qreal destination = restX;
            m.translate(qMin(position, destination), 0);
        } else if (time < ThirdPhaseStart) {
            // Stay in the same position for the second phase.
            m.translate(restX, 0);
        } else {
            // Move out of view for the third phase.
            const int thirdPhaseSubKickoff = (BlockMovingSpacing / m_pixelsPerSecond) * 1000;
            const int subphase = (time - ThirdPhaseStart) / thirdPhaseSubKickoff;
            // If we're not at this subphase yet, don't try to animate movement,
            // because it will be incorrect.
            if (subphase < i)
                return;

            const qreal timeSinceSecondPhase = timeInSeconds - (ThirdPhaseStart / 1000.0);
            // We only want to start keeping track of time once our subphase has started,
            // otherwise we move too much because we account for time that has already elapsed.
            // For example, if we were 60 milliseconds into the third subphase:
            //
            //      0 ..... 1 ..... 2 ...
            //         100     100     60
            //
            // i == 0, timeSinceOurKickoff == 260
            // i == 1, timeSinceOurKickoff == 160
            // i == 2, timeSinceOurKickoff ==  60
            const qreal timeSinceOurKickoff = timeSinceSecondPhase - (thirdPhaseSubKickoff / 1000.0 * i);
            const qreal position = restX + (m_pixelsPerSecond * (timeSinceOurKickoff));
            const qreal destination = blockEndX(i, m_pixelsPerSecond);
            m.translate(qMin(position, destination), 0);
        }

        transformNode->setMatrix(m);

        transformNode = static_cast<QSGTransformNode*>(transformNode->nextSibling());
    }
}

//  from ../qtdeclarative/src/quickcontrols/basic/impl/qquickbasicprogressbar.cpp, line 113, as local:qquickbasicprogressbar.cpp:QQuickBasicProgressBarNode::sync
inline void QQuickBasicProgressBarNode::sync(QQuickItem *item)
{
    QQuickBasicProgressBar *bar = static_cast<QQuickBasicProgressBar *>(item);
    if (m_indeterminate != bar->isIndeterminate()) {
        m_indeterminate = bar->isIndeterminate();
        if (m_indeterminate)
            start();
        else
            stop();
    }
    m_pixelsPerSecond = item->width();

    QQuickItemPrivate *d = QQuickItemPrivate::get(item);

    QMatrix4x4 m;
    m.translate(0, (item->height() - item->implicitHeight()) / 2);
    setMatrix(m);

    if (m_indeterminate) {
        if (childCount() != Blocks) {
            // This was previously a regular progress bar; remove the old nodes.
            removeAllChildNodes();
        }

        QSGTransformNode *transformNode = static_cast<QSGTransformNode*>(firstChild());
        for (int i = 0; i < Blocks; ++i) {
            if (!transformNode) {
                transformNode = new QSGTransformNode;
                appendChildNode(transformNode);
            }

            QSGInternalRectangleNode *rectNode = static_cast<QSGInternalRectangleNode*>(transformNode->firstChild());
            if (!rectNode) {
                rectNode = d->sceneGraphContext()->createInternalRectangleNode();
                transformNode->appendChildNode(rectNode);
            }

            QMatrix4x4 m;
            m.translate(blockStartX(i), 0);
            transformNode->setMatrix(m);

            // Set the color here too in case it was set after component completion,
            // as updateCurrentTime doesn't sync it.
            rectNode->setColor(bar->color());
            rectNode->setRect(QRectF(QPointF(0, 0), QSizeF(BlockWidth, item->implicitHeight())));
            rectNode->update();

            transformNode = static_cast<QSGTransformNode *>(transformNode->nextSibling());
        }
    } else {
        if (childCount() > 1) {
            // This was previously an indeterminate progress bar; remove the old nodes.
            removeAllChildNodes();
        }

        QSGInternalRectangleNode *rectNode = static_cast<QSGInternalRectangleNode *>(firstChild());
        if (!rectNode) {
            rectNode = d->sceneGraphContext()->createInternalRectangleNode();
            appendChildNode(rectNode);
        }

        // Always set the color, not just when creating the rectangle node, so that we respect
        // changes that are made after component completion.
        rectNode->setColor(bar->color());
        rectNode->setRect(QRectF(QPointF(0, 0), QSizeF(bar->progress() * item->width(), item->implicitHeight())));
        rectNode->update();
    }
}

//  from ../qtdeclarative/src/quickcontrols/basic/impl/qquickbasicprogressbar.cpp, line 238, as _ZN22QQuickBasicProgressBar15updatePaintNodeEP7QSGNodePN10QQuickItem19UpdatePaintNodeDataE
inline QSGNode *QQuickBasicProgressBar::updatePaintNode(QSGNode *oldNode, QQuickItem::UpdatePaintNodeData *)
{
    QQuickBasicProgressBarNode *node = static_cast<QQuickBasicProgressBarNode *>(oldNode);
    if (isVisible() && width() > 0 && height() > 0) {
        if (!node)
            node = new QQuickBasicProgressBarNode(this);
        node->sync(this);
    } else {
        delete node;
        node = nullptr;
    }
    return node;
}
//  -----------------------------------------------------------------------

//  Only a class built on QQuickBasicProgressBar may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickBasicProgressBar : QQuickBasicProgressBar {
  using QQuickBasicProgressBar::itemChange;
};

//  const QMetaObject *QQuickBasicProgressBar::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK22QQuickBasicProgressBar10metaObjectEv(
    const QQuickBasicProgressBar *self) {
  return self->metaObject();
}

//  void *QQuickBasicProgressBar::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN22QQuickBasicProgressBar11qt_metacastEPKc(
    QQuickBasicProgressBar *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickBasicProgressBar::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN22QQuickBasicProgressBar11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickBasicProgressBar *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  bool QQuickBasicProgressBar::isIndeterminate() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QQuickBasicProgressBar15isIndeterminateEv(
    const QQuickBasicProgressBar *self) {
  return self->isIndeterminate();
}

//  void QQuickBasicProgressBar::setIndeterminate(bool indeterminate)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickBasicProgressBar16setIndeterminateEb(
    QQuickBasicProgressBar *self,
    bool indeterminate) {
  self->setIndeterminate(indeterminate);
}

//  qreal QQuickBasicProgressBar::progress() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK22QQuickBasicProgressBar8progressEv(
    const QQuickBasicProgressBar *self) {
  return self->progress();
}

//  void QQuickBasicProgressBar::setProgress(qreal progress)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickBasicProgressBar11setProgressEd(
    QQuickBasicProgressBar *self,
    qreal progress) {
  self->setProgress(progress);
}

//  QColor QQuickBasicProgressBar::color() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK22QQuickBasicProgressBar5colorEv(
    const QQuickBasicProgressBar *self) {
  return new QColor(self->color());
}

//  void QQuickBasicProgressBar::setColor(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickBasicProgressBar8setColorERK6QColor(
    QQuickBasicProgressBar *self,
    const QColor *color) {
  self->setColor(*color);
}

//  void QQuickBasicProgressBar::itemChange(ItemChange change, const
//      ItemChangeData &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickBasicProgressBar10itemChangeEN10QQuickItem10ItemChangeERKNS0_14ItemChangeDataE(
    QQuickBasicProgressBar *self,
    QQuickItem::ItemChange change,
    const QQuickItem::ItemChangeData *data) {
  self->itemChange(change, *data);
}

//  QSGNode *QQuickBasicProgressBar::updatePaintNode(QSGNode *oldNode,
//      UpdatePaintNodeData *a1)
extern "C" Q_DECL_EXPORT
QSGNode *ritual_ZN22QQuickBasicProgressBar15updatePaintNodeEP7QSGNodePN10QQuickItem19UpdatePaintNodeDataE(
    QQuickBasicProgressBar *self,
    QSGNode *oldNode,
    QQuickItem::UpdatePaintNodeData *a1) {
  return self->updatePaintNode(oldNode, a1);
}

//  void QQuickBasicProgressBar::itemChange(ItemChange change, const
//      ItemChangeData &data)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQuickBasicProgressBar10itemChangeEN10QQuickItem10ItemChangeERKNS0_14ItemChangeDataE(
    QQuickBasicProgressBar *self,
    QQuickItem::ItemChange change,
    const QQuickItem::ItemChangeData *data) {
  static_cast<OwnQQuickBasicProgressBar *>(self)->OwnQQuickBasicProgressBar::itemChange(
      change,
      *data);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member qreal QQuickBasicProgressBar::m_progress
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickBasicProgressBar10m_progress(
    QQuickBasicProgressBar *self) {
  return self->m_progress;
}

//  writes the data member qreal QQuickBasicProgressBar::m_progress
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickBasicProgressBar10m_progress(
    QQuickBasicProgressBar *self,
    qreal value) {
  self->m_progress = value;
}

//  reads the data member bool QQuickBasicProgressBar::m_indeterminate
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickBasicProgressBar15m_indeterminate(
    QQuickBasicProgressBar *self) {
  return self->m_indeterminate;
}

//  writes the data member bool QQuickBasicProgressBar::m_indeterminate
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickBasicProgressBar15m_indeterminate(
    QQuickBasicProgressBar *self,
    bool value) {
  self->m_indeterminate = value;
}

//  reads the data member QColor QQuickBasicProgressBar::m_color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_22QQuickBasicProgressBar7m_color(
    QQuickBasicProgressBar *self) {
  return &self->m_color;
}

//  writes the data member QColor QQuickBasicProgressBar::m_color
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickBasicProgressBar7m_color(
    QQuickBasicProgressBar *self,
    const QColor *value) {
  self->m_color = *value;
}
