//  Written by dev_tooling.RitualGenerator from the records of QtQuickShapes/
//  6.12.0/QtQuickShapes/private/qquickshapegenericrenderer_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuickShapes/private/qquickshapesglobal_p.h>
#include <QtQuickShapes/QtQuickShapes>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickShapes/private/qquickshapegenericrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpainterpath.h>
#include <QtGui/qcolor.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgtransform_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickShapes/private/qquickshapegenericrenderer_p.h>
#include <QtGui/private/qtriangulator_p.h>
#include <QtGui/private/qtriangulatingstroker_p.h>
#include <rhi/qrhi.h>
#include <QSGVertexColorMaterial>
#include <QSGTextureProvider>
#include <private/qsgplaintexture_p.h>
#include <QtQuick/private/qsggradientcache_p.h>
#if QT_CONFIG(thread)
#include <QtCore/QThreadPool>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 21, as local:qquickshapegenericrenderer.cpp:ColoredVertex
struct ColoredVertex // must match QSGGeometry::ColoredPoint2D
{
    float x, y;
    QQuickShapeGenericRenderer::Color4ub color;
    void set(float nx, float ny, QQuickShapeGenericRenderer::Color4ub ncolor)
    {
        x = nx; y = ny; color = ncolor;
    }
};

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 31, as local:qquickshapegenericrenderer.cpp:colorToColor4ub
static inline QQuickShapeGenericRenderer::Color4ub colorToColor4ub(const QColor &c)
{
    float r, g, b, a;
    c.getRgbF(&r, &g, &b, &a);
    QQuickShapeGenericRenderer::Color4ub color = {
        uchar(qRound(r * a * 255)),
        uchar(qRound(g * a * 255)),
        uchar(qRound(b * a * 255)),
        uchar(qRound(a * 255))
    };
    return color;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 214, as local:qquickshapegenericrenderer.cpp:copyGenericGradient
static QQuickAbstractPathRenderer::FillGradientType
    copyGenericGradient(const QQuickShapeGradient *gradient, QSGGradientCache::GradientDesc *dst)
{
    Q_ASSERT(dst != nullptr);
    if (gradient == nullptr)
        return QQuickAbstractPathRenderer::NoGradient;

    dst->stops = gradient->gradientStops(); // sorted
    dst->spread = QGradient::Spread(gradient->spread());
    if (const QQuickShapeLinearGradient *g  = qobject_cast<const QQuickShapeLinearGradient *>(gradient)) {
        dst->a = QPointF(g->x1(), g->y1());
        dst->b = QPointF(g->x2(), g->y2());

        return QQuickAbstractPathRenderer::LinearGradient;
    } else if (const QQuickShapeRadialGradient *g = qobject_cast<const QQuickShapeRadialGradient *>(gradient)) {
        dst->a = QPointF(g->centerX(), g->centerY());
        dst->b = QPointF(g->focalX(), g->focalY());
        dst->v0 = g->centerRadius();
        dst->v1 = g->focalRadius();

        return QQuickAbstractPathRenderer::RadialGradient;
    } else if (const QQuickShapeConicalGradient *g = qobject_cast<const QQuickShapeConicalGradient *>(gradient)) {
        dst->a = QPointF(g->centerX(), g->centerY());
        dst->v0 = g->angle();

        return QQuickAbstractPathRenderer::ConicalGradient;
    }

    Q_UNREACHABLE_RETURN(QQuickAbstractPathRenderer::NoGradient);
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 556, as _ZN26QQuickShapeGenericRenderer10updateNodeEv
inline void QQuickShapeGenericRenderer::updateNode()
{
    if (!m_rootNode || !m_accDirty)
        return;

    // Is it now safe to query the rhi backend
    if (!m_rhiBackendInitialized) {
        auto findRHIBackend = [](QQuickItem *item) -> QRhi * {
            if (auto *w = item->window()) {
                if (auto *rhi = QQuickWindowPrivate::get(w)->rhi)
                    return rhi;
            }
            return nullptr;
        };
        auto *rhi = findRHIBackend(m_item);
        if (rhi != nullptr) {
            m_rhiBackendInitialized = true;
            m_supportsElementIndexUint = rhi->isFeatureSupported(QRhi::ElementIndexUint);
        }
    }

//                     [   m_rootNode   ]
//                     /       /        /
// #0          [  fill  ] [  stroke  ] [   next   ]
//                                    /     /      |
// #1                       [  fill  ] [  stroke  ] [   next   ]
//                                                 /      /     |
// #2                                     [  fill  ] [ stroke ] [  next  ]
//                                                                 ...
// ...

    QQuickShapeGenericNode **nodePtr = &m_rootNode;
    QQuickShapeGenericNode *prevNode = nullptr;

    for (ShapePathData &d : m_sp) {
        if (!*nodePtr) {
            Q_ASSERT(prevNode);
            *nodePtr = new QQuickShapeGenericNode;
            prevNode->m_next = *nodePtr;
            prevNode->appendChildNode(*nodePtr);
        }

        QQuickShapeGenericNode *node = *nodePtr;

        if (m_accDirty & DirtyList) {
            d.effectiveDirty |= DirtyFillGeom | DirtyStrokeGeom | DirtyColor | DirtyFillGradient
                              | DirtyFillTransform | DirtyFillTexture | DirtyStrokeGradient;
        }

        if (!d.effectiveDirty) {
            prevNode = node;
            nodePtr = &node->m_next;
            continue;
        }

        if (d.fillColor.a == 0) {
            delete node->m_fillNode;
            node->m_fillNode = nullptr;
        } else if (!node->m_fillNode) {
            node->m_fillNode = new QQuickShapeGenericStrokeFillNode(m_item->window());
            if (node->m_strokeNode)
                node->removeChildNode(node->m_strokeNode);
            node->appendChildNode(node->m_fillNode);
            if (node->m_strokeNode)
                node->appendChildNode(node->m_strokeNode);
            d.effectiveDirty |= DirtyFillGeom;
        }

        if (d.strokeWidth <= 0.0f || d.strokeColor.a == 0) {
            delete node->m_strokeNode;
            node->m_strokeNode = nullptr;
        } else if (!node->m_strokeNode) {
            node->m_strokeNode = new QQuickShapeGenericStrokeFillNode(m_item->window());
            node->appendChildNode(node->m_strokeNode);
            d.effectiveDirty |= DirtyStrokeGeom;
        }

        updateFillNode(&d, node);
        updateStrokeNode(&d, node);

        d.effectiveDirty = 0;

        prevNode = node;
        nodePtr = &node->m_next;
    }

    if (*nodePtr && prevNode) {
        prevNode->removeChildNode(*nodePtr);
        delete *nodePtr;
        *nodePtr = nullptr;
    }

    if (m_sp.isEmpty()) {
        delete m_rootNode->m_fillNode;
        m_rootNode->m_fillNode = nullptr;
        delete m_rootNode->m_strokeNode;
        m_rootNode->m_strokeNode = nullptr;
        delete m_rootNode->m_next;
        m_rootNode->m_next = nullptr;
    }

    m_accDirty = 0;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 195, as _ZN26QQuickShapeGenericRenderer11setCapStyleEiN15QQuickShapePath8CapStyleE
inline void QQuickShapeGenericRenderer::setCapStyle(int index, QQuickShapePath::CapStyle capStyle)
{
    ShapePathData &d(m_sp[index]);
    d.pen.setCapStyle(Qt::PenCapStyle(capStyle));
    d.syncDirty |= DirtyStrokeGeom;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 180, as _ZN26QQuickShapeGenericRenderer11setFillRuleEiN15QQuickShapePath8FillRuleE
inline void QQuickShapeGenericRenderer::setFillRule(int index, QQuickShapePath::FillRule fillRule)
{
    ShapePathData &d(m_sp[index]);
    d.fillRule = Qt::FillRule(fillRule);
    d.syncDirty |= DirtyFillGeom;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 169, as _ZN26QQuickShapeGenericRenderer12setFillColorEiRK6QColor
inline void QQuickShapeGenericRenderer::setFillColor(int index, const QColor &color)
{
    ShapePathData &d(m_sp[index]);
    const bool wasTransparent = d.fillColor.a == 0;
    d.fillColor = colorToColor4ub(color);
    const bool isTransparent = d.fillColor.a == 0;
    d.syncDirty |= DirtyColor;
    if (wasTransparent && !isTransparent)
        d.syncDirty |= DirtyFillGeom;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 187, as _ZN26QQuickShapeGenericRenderer12setJoinStyleEiN15QQuickShapePath9JoinStyleEi
inline void QQuickShapeGenericRenderer::setJoinStyle(int index, QQuickShapePath::JoinStyle joinStyle, int miterLimit)
{
    ShapePathData &d(m_sp[index]);
    d.pen.setJoinStyle(Qt::PenJoinStyle(joinStyle));
    d.pen.setMiterLimit(miterLimit);
    d.syncDirty |= DirtyStrokeGeom;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 202, as _ZN26QQuickShapeGenericRenderer14setStrokeStyleEiN15QQuickShapePath11StrokeStyleEdRK5QListIdE
inline void QQuickShapeGenericRenderer::setStrokeStyle(int index, QQuickShapePath::StrokeStyle strokeStyle,
                                                   qreal dashOffset, const QList<qreal> &dashPattern)
{
    ShapePathData &d(m_sp[index]);
    d.pen.setStyle(Qt::PenStyle(strokeStyle));
    if (strokeStyle == QQuickShapePath::DashLine) {
        d.pen.setDashPattern(dashPattern);
        d.pen.setDashOffset(dashOffset);
    }
    d.syncDirty |= DirtyStrokeGeom;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 151, as _ZN26QQuickShapeGenericRenderer14setStrokeWidthEid
inline void QQuickShapeGenericRenderer::setStrokeWidth(int index, qreal w)
{
    ShapePathData &d(m_sp[index]);
    d.strokeWidth = w;
    if (w > 0.0f)
        d.pen.setWidthF(w);
    d.syncDirty |= DirtyStrokeGeom;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 245, as _ZN26QQuickShapeGenericRenderer15setFillGradientEiP19QQuickShapeGradient
inline void QQuickShapeGenericRenderer::setFillGradient(int index, QQuickShapeGradient *gradient)
{
    ShapePathData &d(m_sp[index]);
    d.fillGradientActive = copyGenericGradient(gradient, &d.fillGradient);
    d.syncDirty |= DirtyFillGradient;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 314, as _ZN26QQuickShapeGenericRenderer16setAsyncCallbackEPFvPvES0_
inline void QQuickShapeGenericRenderer::setAsyncCallback(void (*callback)(void *), void *data)
{
    m_asyncCallback = callback;
    m_asyncCallbackData = data;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 285, as _ZN26QQuickShapeGenericRenderer16setFillTransformEiRK12QSGTransform
inline void QQuickShapeGenericRenderer::setFillTransform(int index, const QSGTransform &transform)
{
    ShapePathData &d(m_sp[index]);
    d.fillTransform = transform;
    d.syncDirty |= DirtyFillTransform;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 272, as _ZN26QQuickShapeGenericRenderer17handleSceneChangeEP12QQuickWindow
inline void QQuickShapeGenericRenderer::handleSceneChange(QQuickWindow *window)
{
    for (auto &pathData : m_sp) {
        if (pathData.fillTextureProviderItem != nullptr) {
            if (window == nullptr)
                QQuickItemPrivate::get(pathData.fillTextureProviderItem)->derefWindow();
            else
                QQuickItemPrivate::get(pathData.fillTextureProviderItem)->refWindow(window);
        }
    }
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 160, as _ZN26QQuickShapeGenericRenderer17setCosmeticStrokeEib
inline void QQuickShapeGenericRenderer::setCosmeticStroke(int index, bool c)
{
    ShapePathData &d(m_sp[index]);
    d.pen.setCosmetic(c);
    d.syncDirty |= DirtyStrokeGeom;
    // as long as the stroke is cosmetic,
    // QQuickShape::itemChange triggers re-triangulation whenever scale changes
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 292, as _ZN26QQuickShapeGenericRenderer21setTriangulationScaleEid
inline void QQuickShapeGenericRenderer::setTriangulationScale(int index, qreal scale)
{
    ShapePathData &d(m_sp[index]);
    d.triangulationScale = scale;
    d.syncDirty |= DirtyStrokeGeom;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 259, as _ZN26QQuickShapeGenericRenderer22setFillTextureProviderEiP10QQuickItem
inline void QQuickShapeGenericRenderer::setFillTextureProvider(int index, QQuickItem *textureProviderItem)
{
    ShapePathData &d(m_sp[index]);
    if ((d.fillTextureProviderItem == nullptr) != (textureProviderItem == nullptr))
        d.syncDirty |= DirtyFillGeom;
    if (d.fillTextureProviderItem != nullptr)
        QQuickItemPrivate::get(d.fillTextureProviderItem)->derefWindow();
    d.fillTextureProviderItem = textureProviderItem;
    if (d.fillTextureProviderItem != nullptr)
        QQuickItemPrivate::get(d.fillTextureProviderItem)->refWindow(m_item->window());
    d.syncDirty |= DirtyFillTexture;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 133, as _ZN26QQuickShapeGenericRenderer7setPathEiRK12QPainterPath6QFlagsIN15QQuickShapePath8PathHintEE
inline void QQuickShapeGenericRenderer::setPath(int index, const QPainterPath &path, QQuickShapePath::PathHints)
{
    ShapePathData &d(m_sp[index]);
    d.path = path;
    d.syncDirty |= DirtyFillGeom | DirtyStrokeGeom;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 117, as _ZN26QQuickShapeGenericRenderer9beginSyncEiPb
inline void QQuickShapeGenericRenderer::beginSync(int totalCount, bool *countChanged)
{
    for (int i = totalCount; i < m_sp.size(); i++) // Handle removal of paths
        setFillTextureProvider(i, nullptr); // deref window

    if (m_sp.size() != totalCount) {
        m_sp.resize(totalCount);
        m_accDirty |= DirtyList;
        *countChanged = true;
    } else {
        *countChanged = false;
    }
    for (ShapePathData &d : m_sp)
        d.syncDirty = 0;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 699, as _ZN26QQuickShapeGenericRenderer14updateFillNodeEPNS_13ShapePathDataEP22QQuickShapeGenericNode
inline void QQuickShapeGenericRenderer::updateFillNode(ShapePathData *d, QQuickShapeGenericNode *node)
{
    if (!node->m_fillNode)
        return;
    if (!(d->effectiveDirty & (DirtyFillGeom | DirtyColor | DirtyFillGradient | DirtyFillTransform | DirtyFillTexture)))
        return;

    // Make a copy of the data that will be accessed by the material on
    // the render thread. This must be done even when we bail out below.
    QQuickShapeGenericStrokeFillNode *n = node->m_fillNode;
    updateShadowDataInNode(d, n);

    QSGGeometry *g = n->geometry();
    if (d->fillVertices.isEmpty()) {
        if (g->vertexCount() || g->indexCount()) {
            g->allocate(0, 0);
            n->markDirty(QSGNode::DirtyGeometry);
        }
        return;
    }

    if (d->fillGradientActive) {
        QQuickShapeGenericStrokeFillNode::Material gradMat;
        switch (d->fillGradientActive) {
        case LinearGradient:
            gradMat = QQuickShapeGenericStrokeFillNode::MatLinearGradient;
            break;
        case RadialGradient:
            gradMat = QQuickShapeGenericStrokeFillNode::MatRadialGradient;
            break;
        case ConicalGradient:
            gradMat = QQuickShapeGenericStrokeFillNode::MatConicalGradient;
            break;
        default:
            Q_UNREACHABLE_RETURN();
        }
        n->activateMaterial(m_item->window(), gradMat);
        if (d->effectiveDirty & (DirtyFillGradient | DirtyFillTransform)) {
            // Gradients are implemented via a texture-based material.
            n->markDirty(QSGNode::DirtyMaterial);
            // stop here if only the gradient or filltransform changed; no need to touch the geometry
            if (!(d->effectiveDirty & DirtyFillGeom))
                return;
        }
    } else if (d->fillTextureProviderItem != nullptr) {
        n->activateMaterial(m_item->window(), QQuickShapeGenericStrokeFillNode::MatTextureFill);
        if (d->effectiveDirty & DirtyFillTexture)
            n->markDirty(QSGNode::DirtyMaterial);
    } else {
        n->activateMaterial(m_item->window(), QQuickShapeGenericStrokeFillNode::MatSolidColor);
        // fast path for updating only color values when no change in vertex positions
        if ((d->effectiveDirty & DirtyColor) && !(d->effectiveDirty & DirtyFillGeom) && d->fillTextureProviderItem == nullptr) {
            ColoredVertex *vdst = reinterpret_cast<ColoredVertex *>(g->vertexData());
            for (int i = 0; i < g->vertexCount(); ++i)
                vdst[i].set(vdst[i].x, vdst[i].y, d->fillColor);
            n->markDirty(QSGNode::DirtyGeometry);
            return;
        }
    }

    const int indexCount = d->indexType == QSGGeometry::UnsignedShortType
            ? d->fillIndices.size() * 2 : d->fillIndices.size();
    if (g->indexType() != d->indexType) {
        g = new QSGGeometry(QSGGeometry::defaultAttributes_ColoredPoint2D(),
                            d->fillVertices.size(), indexCount, d->indexType);
        n->setGeometry(g);
    } else {
        g->allocate(d->fillVertices.size(), indexCount);
    }
    g->setDrawingMode(QSGGeometry::DrawTriangles);

    memcpy(g->vertexData(), d->fillVertices.constData(), g->vertexCount() * g->sizeOfVertex());
    memcpy(g->indexData(), d->fillIndices.constData(), g->indexCount() * g->sizeOfIndex());

    n->markDirty(QSGNode::DirtyGeometry);
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 776, as _ZN26QQuickShapeGenericRenderer16updateStrokeNodeEPNS_13ShapePathDataEP22QQuickShapeGenericNode
inline void QQuickShapeGenericRenderer::updateStrokeNode(ShapePathData *d, QQuickShapeGenericNode *node)
{
    if (!node->m_strokeNode)
        return;
    if (!(d->effectiveDirty & (DirtyStrokeGeom | DirtyColor | DirtyStrokeGradient)))
        return;

    QQuickShapeGenericStrokeFillNode *n = node->m_strokeNode;
    if (d->strokeGradientActive) {
        if (d->effectiveDirty & DirtyStrokeGradient)
            n->m_gradient = d->strokeGradient;
    }

    QSGGeometry *g = n->geometry();
    if (d->strokeVertices.isEmpty()) {
        if (g->vertexCount() || g->indexCount()) {
            g->allocate(0, 0);
            n->markDirty(QSGNode::DirtyGeometry);
        }
        return;
    }

    n->markDirty(QSGNode::DirtyGeometry);

    // Async loading runs update once, bails out above, then updates again once
    // ready. Set the material dirty then. This is in-line with fill where the
    // first activateMaterial() achieves the same.
    if (!g->vertexCount())
        n->markDirty(QSGNode::DirtyMaterial);

    if (d->strokeGradientActive) {
        QQuickShapeGenericStrokeFillNode::Material gradMat;
        switch (d->strokeGradientActive) {
        case LinearGradient:
            gradMat = QQuickShapeGenericStrokeFillNode::MatLinearGradient;
            break;
        case RadialGradient:
            gradMat = QQuickShapeGenericStrokeFillNode::MatRadialGradient;
            break;
        case ConicalGradient:
            gradMat = QQuickShapeGenericStrokeFillNode::MatConicalGradient;
            break;
        default:
            Q_UNREACHABLE_RETURN();
        }
        n->activateMaterial(m_item->window(), gradMat);
        if (d->effectiveDirty & DirtyStrokeGradient) {
            // Gradients are implemented via a texture-based material.
            n->markDirty(QSGNode::DirtyMaterial);
            // stop here if only the gradient changed; no need to touch the geometry
            if (!(d->effectiveDirty & DirtyStrokeGeom))
                return;
        }
    } else {
        n->activateMaterial(m_item->window(), QQuickShapeGenericStrokeFillNode::MatSolidColor);
        if ((d->effectiveDirty & DirtyColor) && !(d->effectiveDirty & DirtyStrokeGeom)) {
            ColoredVertex *vdst = reinterpret_cast<ColoredVertex *>(g->vertexData());
            for (int i = 0; i < g->vertexCount(); ++i)
                vdst[i].set(vdst[i].x, vdst[i].y, d->strokeColor);
            return;
        }
    }

    g->allocate(d->strokeVertices.size(), 0);
    g->setDrawingMode(QSGGeometry::DrawTriangleStrip);
    memcpy(g->vertexData(), d->strokeVertices.constData(), g->vertexCount() * g->sizeOfVertex());
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 44, as _ZN32QQuickShapeGenericStrokeFillNodeC1EP12QQuickWindow
inline QQuickShapeGenericStrokeFillNode::QQuickShapeGenericStrokeFillNode(QQuickWindow *window)
    : m_material(nullptr)
{
    setFlag(QSGNode::OwnsGeometry, true);
    setFlag(QSGNode::UsePreprocess, true);
    setGeometry(new QSGGeometry(QSGGeometry::defaultAttributes_ColoredPoint2D(), 0, 0));
    activateMaterial(window, MatSolidColor);
#ifdef QSG_RUNTIME_DESCRIPTION
    qsgnode_set_description(this, QLatin1String("stroke-fill"));
#endif
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 660, as _ZN26QQuickShapeGenericRenderer22updateShadowDataInNodeEPNS_13ShapePathDataEP32QQuickShapeGenericStrokeFillNode
inline void QQuickShapeGenericRenderer::updateShadowDataInNode(ShapePathData *d, QQuickShapeGenericStrokeFillNode *n)
{
    if (d->fillGradientActive) {
        if (d->effectiveDirty & DirtyFillGradient)
            n->m_gradient = d->fillGradient;
    }

    if (d->effectiveDirty & DirtyFillTexture) {
        bool needsUpdate = d->fillTextureProviderItem == nullptr && n->m_fillTextureProvider != nullptr;
        if (!needsUpdate
            && d->fillTextureProviderItem != nullptr
            && n->m_fillTextureProvider != d->fillTextureProviderItem->textureProvider()) {
            needsUpdate = true;
        }

        if (needsUpdate) {
            if (n->m_fillTextureProvider != nullptr) {
                QObject::disconnect(n->m_fillTextureProvider, &QSGTextureProvider::textureChanged,
                                    n, &QQuickShapeGenericStrokeFillNode::handleTextureChanged);
                QObject::disconnect(n->m_fillTextureProvider, &QSGTextureProvider::destroyed,
                                    n, &QQuickShapeGenericStrokeFillNode::handleTextureProviderDestroyed);
            }

            n->m_fillTextureProvider = d->fillTextureProviderItem == nullptr
                                           ? nullptr
                                           : d->fillTextureProviderItem->textureProvider();

            if (n->m_fillTextureProvider != nullptr) {
                QObject::connect(n->m_fillTextureProvider, &QSGTextureProvider::textureChanged,
                                 n, &QQuickShapeGenericStrokeFillNode::handleTextureChanged);
                QObject::connect(n->m_fillTextureProvider, &QSGTextureProvider::destroyed,
                                 n, &QQuickShapeGenericStrokeFillNode::handleTextureProviderDestroyed);
            }
        }
    }
    if (d->effectiveDirty & DirtyFillTransform)
        n->m_fillTransform = d->fillTransform;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 56, as _ZN32QQuickShapeGenericStrokeFillNode16activateMaterialEP12QQuickWindowNS_8MaterialE
inline void QQuickShapeGenericStrokeFillNode::activateMaterial(QQuickWindow *window, Material m)
{
    switch (m) {
    case MatSolidColor:
        // Use vertexcolor material. Items with different colors remain batchable
        // this way, at the expense of having to provide per-vertex color values.
        m_material.reset(QQuickShapeGenericMaterialFactory::createVertexColor(window));
        break;
    case MatLinearGradient:
        m_material.reset(QQuickShapeGenericMaterialFactory::createLinearGradient(window, this));
        break;
    case MatRadialGradient:
        m_material.reset(QQuickShapeGenericMaterialFactory::createRadialGradient(window, this));
        break;
    case MatConicalGradient:
        m_material.reset(QQuickShapeGenericMaterialFactory::createConicalGradient(window, this));
        break;
    case MatTextureFill:
        m_material.reset(QQuickShapeGenericMaterialFactory::createTextureFill(window, this));
        break;
    default:
        qWarning("Unknown material %d", m);
        return;
    }

    if (material() != m_material.data())
        setMaterial(m_material.data());
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 104, as _ZN26QQuickShapeGenericRendererD1Ev
inline QQuickShapeGenericRenderer::~QQuickShapeGenericRenderer()
{
    for (ShapePathData &d : m_sp) {
        if (d.pendingFill)
            d.pendingFill->orphaned = true;
        if (d.pendingStroke)
            d.pendingStroke->orphaned = true;
    }
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 547, as _ZN26QQuickShapeGenericRenderer11setRootNodeEP22QQuickShapeGenericNode
inline void QQuickShapeGenericRenderer::setRootNode(QQuickShapeGenericNode *node)
{
    if (m_rootNode != node) {
        m_rootNode = node;
        m_accDirty |= DirtyList;
    }
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 476, as _ZN26QQuickShapeGenericRenderer15triangulateFillERK12QPainterPathRKNS_8Color4ubEP5QListIN11QSGGeometry14ColoredPoint2DEEPS6_IjEPNS7_4TypeEbd
inline void QQuickShapeGenericRenderer::triangulateFill(const QPainterPath &path,
                                                 const Color4ub &fillColor,
                                                 VertexContainerType *fillVertices,
                                                 IndexContainerType *fillIndices,
                                                 QSGGeometry::Type *indexType,
                                                 bool supportsElementIndexUint,
                                                 qreal triangulationScale)
{
    const QVectorPath &vp = qtVectorPathForPath(path);

    QTriangleSet ts = qTriangulate(vp, QTransform::fromScale(triangulationScale, triangulationScale), 1, supportsElementIndexUint);
    const int vertexCount = ts.vertices.size() / 2; // just a qreal vector with x,y hence the / 2
    fillVertices->resize(vertexCount);
    ColoredVertex *vdst = reinterpret_cast<ColoredVertex *>(fillVertices->data());
    const qreal *vsrc = ts.vertices.constData();
    for (int i = 0; i < vertexCount; ++i)
        vdst[i].set(vsrc[i * 2] / triangulationScale, vsrc[i * 2 + 1] / triangulationScale, fillColor);

    size_t indexByteSize;
    if (ts.indices.type() == QVertexIndexVector::UnsignedShort) {
        *indexType = QSGGeometry::UnsignedShortType;
        // fillIndices is still QList<quint32>. Just resize to N/2 and pack
        // the N quint16s into it.
        fillIndices->resize(ts.indices.size() / 2);
        indexByteSize = ts.indices.size() * sizeof(quint16);
    } else {
        *indexType = QSGGeometry::UnsignedIntType;
        fillIndices->resize(ts.indices.size());
        indexByteSize = ts.indices.size() * sizeof(quint32);
    }
    memcpy(fillIndices->data(), ts.indices.data(), indexByteSize);
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 462, as _ZN26QQuickShapeGenericRenderer20maybeUpdateAsyncItemEv
inline void QQuickShapeGenericRenderer::maybeUpdateAsyncItem()
{
    for (const ShapePathData &d : std::as_const(m_sp)) {
        if (d.pendingFill || d.pendingStroke)
            return;
    }
    m_accDirty |= DirtyFillGeom | DirtyStrokeGeom;
    m_item->update();
    if (m_asyncCallback)
        m_asyncCallback(m_asyncCallbackData);
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 140, as _ZN26QQuickShapeGenericRenderer14setStrokeColorEiRK6QColor
inline void QQuickShapeGenericRenderer::setStrokeColor(int index, const QColor &color)
{
    ShapePathData &d(m_sp[index]);
    const bool wasTransparent = d.strokeColor.a == 0;
    d.strokeColor = colorToColor4ub(color);
    const bool isTransparent = d.strokeColor.a == 0;
    d.syncDirty |= DirtyColor;
    if (wasTransparent && !isTransparent)
        d.syncDirty |= DirtyStrokeGeom;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 252, as _ZN26QQuickShapeGenericRenderer17setStrokeGradientEiP19QQuickShapeGradient
inline void QQuickShapeGenericRenderer::setStrokeGradient(int index, QQuickShapeGradient *gradient)
{
    ShapePathData &d(m_sp[index]);
    d.strokeGradientActive = copyGenericGradient(gradient, &d.strokeGradient);
    d.syncDirty |= DirtyStrokeGradient;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 93, as _ZN32QQuickShapeGenericStrokeFillNode20handleTextureChangedEv
inline void QQuickShapeGenericStrokeFillNode::handleTextureChanged()
{
    markDirty(QSGNode::DirtyMaterial);
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 98, as _ZN32QQuickShapeGenericStrokeFillNode30handleTextureProviderDestroyedEv
inline void QQuickShapeGenericStrokeFillNode::handleTextureProviderDestroyed()
{
    m_fillTextureProvider = nullptr;
    markDirty(QSGNode::DirtyMaterial);
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 891, as _ZN33QQuickShapeGenericMaterialFactory17createTextureFillEP12QQuickWindowP32QQuickShapeGenericStrokeFillNode
inline QSGMaterial *QQuickShapeGenericMaterialFactory::createTextureFill(QQuickWindow *window,
                                                                  QQuickShapeGenericStrokeFillNode *node)
{
    QSGRendererInterface::GraphicsApi api = window->rendererInterface()->graphicsApi();

    if (api == QSGRendererInterface::OpenGL || QSGRendererInterface::isApiRhiBased(api))
        return new QQuickShapeTextureFillMaterial(node);

    qWarning("Texture fill material: Unsupported graphics API %d", api);
    return nullptr;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 844, as _ZN33QQuickShapeGenericMaterialFactory17createVertexColorEP12QQuickWindow
inline QSGMaterial *QQuickShapeGenericMaterialFactory::createVertexColor(QQuickWindow *window)
{
    QSGRendererInterface::GraphicsApi api = window->rendererInterface()->graphicsApi();

    if (api == QSGRendererInterface::OpenGL || QSGRendererInterface::isApiRhiBased(api))
        return new QSGVertexColorMaterial;

    qWarning("Vertex-color material: Unsupported graphics API %d", api);
    return nullptr;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 855, as _ZN33QQuickShapeGenericMaterialFactory20createLinearGradientEP12QQuickWindowP32QQuickShapeGenericStrokeFillNode
inline QSGMaterial *QQuickShapeGenericMaterialFactory::createLinearGradient(QQuickWindow *window,
                                                                     QQuickShapeGenericStrokeFillNode *node)
{
    QSGRendererInterface::GraphicsApi api = window->rendererInterface()->graphicsApi();

    if (api == QSGRendererInterface::OpenGL || QSGRendererInterface::isApiRhiBased(api))
        return new QQuickShapeLinearGradientMaterial(node);

    qWarning("Linear gradient material: Unsupported graphics API %d", api);
    return nullptr;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 867, as _ZN33QQuickShapeGenericMaterialFactory20createRadialGradientEP12QQuickWindowP32QQuickShapeGenericStrokeFillNode
inline QSGMaterial *QQuickShapeGenericMaterialFactory::createRadialGradient(QQuickWindow *window,
                                                                     QQuickShapeGenericStrokeFillNode *node)
{
    QSGRendererInterface::GraphicsApi api = window->rendererInterface()->graphicsApi();

    if (api == QSGRendererInterface::OpenGL || QSGRendererInterface::isApiRhiBased(api))
        return new QQuickShapeRadialGradientMaterial(node);

    qWarning("Radial gradient material: Unsupported graphics API %d", api);
    return nullptr;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 879, as _ZN33QQuickShapeGenericMaterialFactory21createConicalGradientEP12QQuickWindowP32QQuickShapeGenericStrokeFillNode
inline QSGMaterial *QQuickShapeGenericMaterialFactory::createConicalGradient(QQuickWindow *window,
                                                                      QQuickShapeGenericStrokeFillNode *node)
{
    QSGRendererInterface::GraphicsApi api = window->rendererInterface()->graphicsApi();

    if (api == QSGRendererInterface::OpenGL || QSGRendererInterface::isApiRhiBased(api))
        return new QQuickShapeConicalGradientMaterial(node);

    qWarning("Conical gradient material: Unsupported graphics API %d", api);
    return nullptr;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 1393, as _ZN30QQuickShapeTextureFillMaterialD1Ev
inline QQuickShapeTextureFillMaterial::~QQuickShapeTextureFillMaterial()
{
    delete m_dummyTexture;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 1398, as _ZNK30QQuickShapeTextureFillMaterial4typeEv
inline QSGMaterialType *QQuickShapeTextureFillMaterial::type() const
{
    static QSGMaterialType type;
    return &type;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 1404, as _ZNK30QQuickShapeTextureFillMaterial7compareEPK11QSGMaterial
inline int QQuickShapeTextureFillMaterial::compare(const QSGMaterial *other) const
{
    Q_ASSERT(other && type() == other->type());
    const QQuickShapeTextureFillMaterial *m = static_cast<const QQuickShapeTextureFillMaterial *>(other);

    QQuickShapeGenericStrokeFillNode *a = node();
    QQuickShapeGenericStrokeFillNode *b = m->node();
    Q_ASSERT(a && b);
    if (a == b)
        return 0;

    if (int d = a->m_fillTransform.compareTo(b->m_fillTransform))
        return d;

    const qintptr diff = qintptr(a->m_fillTextureProvider) - qintptr(b->m_fillTextureProvider);
    return diff < 0 ? -1 : (diff > 0 ? 1 : 0);
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 1422, as _ZNK30QQuickShapeTextureFillMaterial12createShaderEN20QSGRendererInterface10RenderModeE
inline QSGMaterialShader *QQuickShapeTextureFillMaterial::createShader(QSGRendererInterface::RenderMode renderMode) const
{
    Q_UNUSED(renderMode);
    return new QQuickShapeTextureFillRhiShader(viewCount());
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 972, as _ZNK33QQuickShapeLinearGradientMaterial4typeEv
inline QSGMaterialType *QQuickShapeLinearGradientMaterial::type() const
{
    static QSGMaterialType type;
    return &type;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 978, as _ZNK33QQuickShapeLinearGradientMaterial7compareEPK11QSGMaterial
inline int QQuickShapeLinearGradientMaterial::compare(const QSGMaterial *other) const
{
    Q_ASSERT(other && type() == other->type());
    const QQuickShapeLinearGradientMaterial *m = static_cast<const QQuickShapeLinearGradientMaterial *>(other);

    QQuickShapeGenericStrokeFillNode *a = node();
    QQuickShapeGenericStrokeFillNode *b = m->node();
    Q_ASSERT(a && b);
    if (a == b)
        return 0;

    const QSGGradientCache::GradientDesc *ga = &a->m_gradient;
    const QSGGradientCache::GradientDesc *gb = &b->m_gradient;

    if (int d = ga->spread - gb->spread)
        return d;

    if (int d = ga->a.x() - gb->a.x())
        return d;
    if (int d = ga->a.y() - gb->a.y())
        return d;
    if (int d = ga->b.x() - gb->b.x())
        return d;
    if (int d = ga->b.y() - gb->b.y())
        return d;

    if (int d = ga->stops.size() - gb->stops.size())
        return d;

    for (int i = 0; i < ga->stops.size(); ++i) {
        if (int d = ga->stops[i].first - gb->stops[i].first)
            return d;
        if (int d = ga->stops[i].second.rgba() - gb->stops[i].second.rgba())
            return d;
    }

    if (int d = a->m_fillTransform.compareTo(b->m_fillTransform))
        return d;

    return 0;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 1020, as _ZNK33QQuickShapeLinearGradientMaterial12createShaderEN20QSGRendererInterface10RenderModeE
inline QSGMaterialShader *QQuickShapeLinearGradientMaterial::createShader(QSGRendererInterface::RenderMode renderMode) const
{
    Q_UNUSED(renderMode);
    return new QQuickShapeLinearGradientRhiShader(viewCount());
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 1114, as _ZNK33QQuickShapeRadialGradientMaterial4typeEv
inline QSGMaterialType *QQuickShapeRadialGradientMaterial::type() const
{
    static QSGMaterialType type;
    return &type;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 1120, as _ZNK33QQuickShapeRadialGradientMaterial7compareEPK11QSGMaterial
inline int QQuickShapeRadialGradientMaterial::compare(const QSGMaterial *other) const
{
    Q_ASSERT(other && type() == other->type());
    const QQuickShapeRadialGradientMaterial *m = static_cast<const QQuickShapeRadialGradientMaterial *>(other);

    QQuickShapeGenericStrokeFillNode *a = node();
    QQuickShapeGenericStrokeFillNode *b = m->node();
    Q_ASSERT(a && b);
    if (a == b)
        return 0;

    const QSGGradientCache::GradientDesc *ga = &a->m_gradient;
    const QSGGradientCache::GradientDesc *gb = &b->m_gradient;

    if (int d = ga->spread - gb->spread)
        return d;

    if (int d = ga->a.x() - gb->a.x())
        return d;
    if (int d = ga->a.y() - gb->a.y())
        return d;
    if (int d = ga->b.x() - gb->b.x())
        return d;
    if (int d = ga->b.y() - gb->b.y())
        return d;

    if (int d = ga->v0 - gb->v0)
        return d;
    if (int d = ga->v1 - gb->v1)
        return d;

    if (int d = ga->stops.size() - gb->stops.size())
        return d;

    for (int i = 0; i < ga->stops.size(); ++i) {
        if (int d = ga->stops[i].first - gb->stops[i].first)
            return d;
        if (int d = ga->stops[i].second.rgba() - gb->stops[i].second.rgba())
            return d;
    }

    if (int d = a->m_fillTransform.compareTo(b->m_fillTransform))
        return d;

    return 0;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 1167, as _ZNK33QQuickShapeRadialGradientMaterial12createShaderEN20QSGRendererInterface10RenderModeE
inline QSGMaterialShader *QQuickShapeRadialGradientMaterial::createShader(QSGRendererInterface::RenderMode renderMode) const
{
    Q_UNUSED(renderMode);
    return new QQuickShapeRadialGradientRhiShader(viewCount());
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 1245, as _ZNK34QQuickShapeConicalGradientMaterial4typeEv
inline QSGMaterialType *QQuickShapeConicalGradientMaterial::type() const
{
    static QSGMaterialType type;
    return &type;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 1251, as _ZNK34QQuickShapeConicalGradientMaterial7compareEPK11QSGMaterial
inline int QQuickShapeConicalGradientMaterial::compare(const QSGMaterial *other) const
{
    Q_ASSERT(other && type() == other->type());
    const QQuickShapeConicalGradientMaterial *m = static_cast<const QQuickShapeConicalGradientMaterial *>(other);

    QQuickShapeGenericStrokeFillNode *a = node();
    QQuickShapeGenericStrokeFillNode *b = m->node();
    Q_ASSERT(a && b);
    if (a == b)
        return 0;

    const QSGGradientCache::GradientDesc *ga = &a->m_gradient;
    const QSGGradientCache::GradientDesc *gb = &b->m_gradient;

    if (int d = ga->a.x() - gb->a.x())
        return d;
    if (int d = ga->a.y() - gb->a.y())
        return d;

    if (int d = ga->v0 - gb->v0)
        return d;

    if (int d = ga->stops.size() - gb->stops.size())
        return d;

    for (int i = 0; i < ga->stops.size(); ++i) {
        if (int d = ga->stops[i].first - gb->stops[i].first)
            return d;
        if (int d = ga->stops[i].second.rgba() - gb->stops[i].second.rgba())
            return d;
    }

    if (int d = a->m_fillTransform.compareTo(b->m_fillTransform))
        return d;

    return 0;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 1289, as _ZNK34QQuickShapeConicalGradientMaterial12createShaderEN20QSGRendererInterface10RenderModeE
inline QSGMaterialShader *QQuickShapeConicalGradientMaterial::createShader(QSGRendererInterface::RenderMode renderMode) const
{
    Q_UNUSED(renderMode);
    return new QQuickShapeConicalGradientRhiShader(viewCount());
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 1295, as _ZN31QQuickShapeTextureFillRhiShaderC1Ei
inline QQuickShapeTextureFillRhiShader::QQuickShapeTextureFillRhiShader(int viewCount)
{
    setShaderFileName(VertexStage, QStringLiteral(":/qt-project.org/shapes/shaders_ng/texturefill.vert.qsb"), viewCount);
    setShaderFileName(FragmentStage, QStringLiteral(":/qt-project.org/shapes/shaders_ng/texturefill.frag.qsb"), viewCount);
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 903, as _ZN34QQuickShapeLinearGradientRhiShaderC1Ei
inline QQuickShapeLinearGradientRhiShader::QQuickShapeLinearGradientRhiShader(int viewCount)
{
    setShaderFileName(VertexStage, QStringLiteral(":/qt-project.org/shapes/shaders_ng/lineargradient.vert.qsb"), viewCount);
    setShaderFileName(FragmentStage, QStringLiteral(":/qt-project.org/shapes/shaders_ng/lineargradient.frag.qsb"), viewCount);
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 1026, as _ZN34QQuickShapeRadialGradientRhiShaderC1Ei
inline QQuickShapeRadialGradientRhiShader::QQuickShapeRadialGradientRhiShader(int viewCount)
{
    setShaderFileName(VertexStage, QStringLiteral(":/qt-project.org/shapes/shaders_ng/radialgradient.vert.qsb"), viewCount);
    setShaderFileName(FragmentStage, QStringLiteral(":/qt-project.org/shapes/shaders_ng/radialgradient.frag.qsb"), viewCount);
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 1173, as _ZN35QQuickShapeConicalGradientRhiShaderC1Ei
inline QQuickShapeConicalGradientRhiShader::QQuickShapeConicalGradientRhiShader(int viewCount)
{
    setShaderFileName(VertexStage, QStringLiteral(":/qt-project.org/shapes/shaders_ng/conicalgradient.vert.qsb"), viewCount);
    setShaderFileName(FragmentStage, QStringLiteral(":/qt-project.org/shapes/shaders_ng/conicalgradient.frag.qsb"), viewCount);
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 1301, as _ZN31QQuickShapeTextureFillRhiShader17updateUniformDataERN17QSGMaterialShader11RenderStateEP11QSGMaterialS4_
inline bool QQuickShapeTextureFillRhiShader::updateUniformData(RenderState &state,
                                                        QSGMaterial *newMaterial, QSGMaterial *oldMaterial)
{
    Q_ASSERT(oldMaterial == nullptr || newMaterial->type() == oldMaterial->type());
    QQuickShapeTextureFillMaterial *m = static_cast<QQuickShapeTextureFillMaterial *>(newMaterial);
    bool changed = false;
    QByteArray *buf = state.uniformData();
    const int shaderMatrixCount = newMaterial->viewCount();
    const int matrixCount = qMin(state.projectionMatrixCount(), shaderMatrixCount);
    Q_ASSERT(buf->size() >= 64 * shaderMatrixCount + 64 + 8 + 4);

    if (state.isMatrixDirty()) {
        for (int viewIndex = 0; viewIndex < matrixCount; ++viewIndex) {
            const QMatrix4x4 m = state.combinedMatrix();
            memcpy(buf->data() + 64 * viewIndex, m.constData(), 64);
            changed = true;
        }
    }

    QQuickShapeGenericStrokeFillNode *node = m->node();

    if (!oldMaterial || m_fillTransform != node->m_fillTransform) {
        memcpy(buf->data() + 64 * shaderMatrixCount, node->m_fillTransform.invertedData(), 64);
        m_fillTransform = node->m_fillTransform;
        changed = true;
    }

    const QSizeF boundsSize = node->m_fillTextureProvider != nullptr && node->m_fillTextureProvider->texture() != nullptr
        ? node->m_fillTextureProvider->texture()->textureSize()
        : QSizeF(0, 0);


    const QVector2D boundsVector(boundsSize.width() / state.devicePixelRatio(),
                                 boundsSize.height() / state.devicePixelRatio());
    if (!oldMaterial || m_boundsSize != boundsVector) {
        m_boundsSize = boundsVector;
        Q_ASSERT(sizeof(m_boundsSize) == 8);
        memcpy(buf->data() + 64 * shaderMatrixCount + 64, &m_boundsSize, 8);
        changed = true;
    }

    if (state.isOpacityDirty()) {
        const float opacity = state.opacity();
        memcpy(buf->data() + 64 * shaderMatrixCount + 64 + 8, &opacity, 4);
        changed = true;
    }

    return changed;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 1351, as _ZN31QQuickShapeTextureFillRhiShader18updateSampledImageERN17QSGMaterialShader11RenderStateEiPP10QSGTextureP11QSGMaterialS7_
inline void QQuickShapeTextureFillRhiShader::updateSampledImage(RenderState &state, int binding, QSGTexture **texture,
                                                         QSGMaterial *newMaterial, QSGMaterial *)
{
    if (binding != 1)
        return;

    QQuickShapeTextureFillMaterial *m = static_cast<QQuickShapeTextureFillMaterial *>(newMaterial);
    QQuickShapeGenericStrokeFillNode *node = m->node();
    if (node->m_fillTextureProvider != nullptr) {
        QSGTexture *providedTexture = node->m_fillTextureProvider->texture();
        if (providedTexture != nullptr) {
            if (providedTexture->isAtlasTexture()) {
                // Create a non-atlas copy to make texture coordinate wrapping work. This
                // texture copy is owned by the QSGTexture so memory is managed with the original
                // texture provider.
                QSGTexture *newTexture = providedTexture->removedFromAtlas(state.resourceUpdateBatch());
                if (newTexture != nullptr)
                    providedTexture = newTexture;
            }

            providedTexture->commitTextureOperations(state.rhi(), state.resourceUpdateBatch());
            *texture = providedTexture;
            return;
        }
    }

    if (m->dummyTexture() == nullptr) {
        QSGPlainTexture *dummyTexture = new QSGPlainTexture;
        dummyTexture->setFiltering(QSGTexture::Nearest);
        dummyTexture->setHorizontalWrapMode(QSGTexture::Repeat);
        dummyTexture->setVerticalWrapMode(QSGTexture::Repeat);
        QImage img(128, 128, QImage::Format_ARGB32_Premultiplied);
        img.fill(0);
        dummyTexture->setImage(img);
        dummyTexture->commitTextureOperations(state.rhi(), state.resourceUpdateBatch());

        m->setDummyTexture(dummyTexture);
    }

    *texture = m->dummyTexture();
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 909, as _ZN34QQuickShapeLinearGradientRhiShader17updateUniformDataERN17QSGMaterialShader11RenderStateEP11QSGMaterialS4_
inline bool QQuickShapeLinearGradientRhiShader::updateUniformData(RenderState &state,
                                                           QSGMaterial *newMaterial, QSGMaterial *oldMaterial)
{
    Q_ASSERT(oldMaterial == nullptr || newMaterial->type() == oldMaterial->type());
    QQuickShapeLinearGradientMaterial *m = static_cast<QQuickShapeLinearGradientMaterial *>(newMaterial);
    bool changed = false;
    QByteArray *buf = state.uniformData();
    Q_ASSERT(buf->size() >= 84 + 64);
    const int shaderMatrixCount = newMaterial->viewCount();
    const int matrixCount = qMin(state.projectionMatrixCount(), shaderMatrixCount);

    if (state.isMatrixDirty()) {
        for (int viewIndex = 0; viewIndex < matrixCount; ++viewIndex) {
            const QMatrix4x4 m = state.combinedMatrix();
            memcpy(buf->data() + 64 * viewIndex, m.constData(), 64);
            changed = true;
        }
    }

    QQuickShapeGenericStrokeFillNode *node = m->node();

    if (!oldMaterial || m_fillTransform != node->m_fillTransform) {
        memcpy(buf->data() + 64 * shaderMatrixCount, node->m_fillTransform.invertedData(), 64);
        m_fillTransform = node->m_fillTransform;
        changed = true;
    }

    if (!oldMaterial || m_gradA.x() != node->m_gradient.a.x() || m_gradA.y() != node->m_gradient.a.y()) {
        m_gradA = QVector2D(node->m_gradient.a.x(), node->m_gradient.a.y());
        Q_ASSERT(sizeof(m_gradA) == 8);
        memcpy(buf->data() + 64 * shaderMatrixCount + 64, &m_gradA, 8);
        changed = true;
    }

    if (!oldMaterial || m_gradB.x() != node->m_gradient.b.x() || m_gradB.y() != node->m_gradient.b.y()) {
        m_gradB = QVector2D(node->m_gradient.b.x(), node->m_gradient.b.y());
        memcpy(buf->data() + 64 * shaderMatrixCount + 64 + 8, &m_gradB, 8);
        changed = true;
    }

    if (state.isOpacityDirty()) {
        const float opacity = state.opacity();
        memcpy(buf->data() + 64 * shaderMatrixCount + 64 + 8 + 8, &opacity, 4);
        changed = true;
    }

    return changed;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 958, as _ZN34QQuickShapeLinearGradientRhiShader18updateSampledImageERN17QSGMaterialShader11RenderStateEiPP10QSGTextureP11QSGMaterialS7_
inline void QQuickShapeLinearGradientRhiShader::updateSampledImage(RenderState &state, int binding, QSGTexture **texture,
                                                            QSGMaterial *newMaterial, QSGMaterial *)
{
    if (binding != 1)
        return;

    QQuickShapeLinearGradientMaterial *m = static_cast<QQuickShapeLinearGradientMaterial *>(newMaterial);
    QQuickShapeGenericStrokeFillNode *node = m->node();
    const QSGGradientCacheKey cacheKey(node->m_gradient.stops, QGradient::Spread(node->m_gradient.spread));
    QSGTexture *t = QSGGradientCache::cacheForRhi(state.rhi())->get(cacheKey);
    t->commitTextureOperations(state.rhi(), state.resourceUpdateBatch());
    *texture = t;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 1032, as _ZN34QQuickShapeRadialGradientRhiShader17updateUniformDataERN17QSGMaterialShader11RenderStateEP11QSGMaterialS4_
inline bool QQuickShapeRadialGradientRhiShader::updateUniformData(RenderState &state,
                                                           QSGMaterial *newMaterial, QSGMaterial *oldMaterial)
{
    Q_ASSERT(oldMaterial == nullptr || newMaterial->type() == oldMaterial->type());
    QQuickShapeRadialGradientMaterial *m = static_cast<QQuickShapeRadialGradientMaterial *>(newMaterial);
    bool changed = false;
    QByteArray *buf = state.uniformData();
    Q_ASSERT(buf->size() >= 92 + 64);
    const int shaderMatrixCount = newMaterial->viewCount();
    const int matrixCount = qMin(state.projectionMatrixCount(), shaderMatrixCount);

    if (state.isMatrixDirty()) {
        for (int viewIndex = 0; viewIndex < matrixCount; ++viewIndex) {
            const QMatrix4x4 m = state.combinedMatrix();
            memcpy(buf->data() + 64 * viewIndex, m.constData(), 64);
            changed = true;
        }
    }

    QQuickShapeGenericStrokeFillNode *node = m->node();

    if (!oldMaterial || m_fillTransform != node->m_fillTransform) {
        memcpy(buf->data() + 64 * shaderMatrixCount, node->m_fillTransform.invertedData(), 64);
        m_fillTransform = node->m_fillTransform;
        changed = true;
    }

    const QPointF centerPoint = node->m_gradient.a;
    const QPointF focalPoint = node->m_gradient.b;
    const QPointF focalToCenter = centerPoint - focalPoint;
    const float centerRadius = node->m_gradient.v0;
    const float focalRadius = node->m_gradient.v1;

    if (!oldMaterial || m_focalPoint.x() != focalPoint.x() || m_focalPoint.y() != focalPoint.y()) {
        m_focalPoint = QVector2D(focalPoint.x(), focalPoint.y());
        Q_ASSERT(sizeof(m_focalPoint) == 8);
        memcpy(buf->data() + 64 * shaderMatrixCount + 64, &m_focalPoint, 8);
        changed = true;
    }

    if (!oldMaterial || m_focalToCenter.x() != focalToCenter.x() || m_focalToCenter.y() != focalToCenter.y()) {
        m_focalToCenter = QVector2D(focalToCenter.x(), focalToCenter.y());
        Q_ASSERT(sizeof(m_focalToCenter) == 8);
        memcpy(buf->data() + 64 * shaderMatrixCount + 64 + 8, &m_focalToCenter, 8);
        changed = true;
    }

    if (!oldMaterial || m_centerRadius != centerRadius) {
        m_centerRadius = centerRadius;
        memcpy(buf->data() + 64 * shaderMatrixCount + 64 + 8 + 8, &m_centerRadius, 4);
        changed = true;
    }

    if (!oldMaterial || m_focalRadius != focalRadius) {
        m_focalRadius = focalRadius;
        memcpy(buf->data() + 64 * shaderMatrixCount + 64 + 8 + 8 + 4, &m_focalRadius, 4);
        changed = true;
    }

    if (state.isOpacityDirty()) {
        const float opacity = state.opacity();
        memcpy(buf->data() + 64 * shaderMatrixCount + 64 + 8 + 8 + 4 + 4, &opacity, 4);
        changed = true;
    }

    return changed;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 1100, as _ZN34QQuickShapeRadialGradientRhiShader18updateSampledImageERN17QSGMaterialShader11RenderStateEiPP10QSGTextureP11QSGMaterialS7_
inline void QQuickShapeRadialGradientRhiShader::updateSampledImage(RenderState &state, int binding, QSGTexture **texture,
                                                            QSGMaterial *newMaterial, QSGMaterial *)
{
    if (binding != 1)
        return;

    QQuickShapeRadialGradientMaterial *m = static_cast<QQuickShapeRadialGradientMaterial *>(newMaterial);
    QQuickShapeGenericStrokeFillNode *node = m->node();
    const QSGGradientCacheKey cacheKey(node->m_gradient.stops, QGradient::Spread(node->m_gradient.spread));
    QSGTexture *t = QSGGradientCache::cacheForRhi(state.rhi())->get(cacheKey);
    t->commitTextureOperations(state.rhi(), state.resourceUpdateBatch());
    *texture = t;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 1179, as _ZN35QQuickShapeConicalGradientRhiShader17updateUniformDataERN17QSGMaterialShader11RenderStateEP11QSGMaterialS4_
inline bool QQuickShapeConicalGradientRhiShader::updateUniformData(RenderState &state,
                                                            QSGMaterial *newMaterial, QSGMaterial *oldMaterial)
{
    Q_ASSERT(oldMaterial == nullptr || newMaterial->type() == oldMaterial->type());
    QQuickShapeConicalGradientMaterial *m = static_cast<QQuickShapeConicalGradientMaterial *>(newMaterial);
    bool changed = false;
    QByteArray *buf = state.uniformData();
    Q_ASSERT(buf->size() >= 80 + 64);
    const int shaderMatrixCount = newMaterial->viewCount();
    const int matrixCount = qMin(state.projectionMatrixCount(), shaderMatrixCount);

    if (state.isMatrixDirty()) {
        for (int viewIndex = 0; viewIndex < matrixCount; ++viewIndex) {
            const QMatrix4x4 m = state.combinedMatrix();
            memcpy(buf->data() + 64 * viewIndex, m.constData(), 64);
            changed = true;
        }
    }

    QQuickShapeGenericStrokeFillNode *node = m->node();

    if (!oldMaterial || m_fillTransform != node->m_fillTransform) {
        memcpy(buf->data() + 64 * shaderMatrixCount, node->m_fillTransform.invertedData(), 64);
        m_fillTransform = node->m_fillTransform;
        changed = true;
    }

    const QPointF centerPoint = node->m_gradient.a;
    const float angle = -qDegreesToRadians(node->m_gradient.v0);

    if (!oldMaterial || m_centerPoint.x() != centerPoint.x() || m_centerPoint.y() != centerPoint.y()) {
        m_centerPoint = QVector2D(centerPoint.x(), centerPoint.y());
        Q_ASSERT(sizeof(m_centerPoint) == 8);
        memcpy(buf->data() + 64 * shaderMatrixCount + 64, &m_centerPoint, 8);
        changed = true;
    }

    if (!oldMaterial || m_angle != angle) {
        m_angle = angle;
        memcpy(buf->data() + 64 * shaderMatrixCount + 64 + 8, &m_angle, 4);
        changed = true;
    }

    if (state.isOpacityDirty()) {
        const float opacity = state.opacity();
        memcpy(buf->data() + 64 * shaderMatrixCount + 64 + 8 + 4, &opacity, 4);
        changed = true;
    }

    return changed;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 1231, as _ZN35QQuickShapeConicalGradientRhiShader18updateSampledImageERN17QSGMaterialShader11RenderStateEiPP10QSGTextureP11QSGMaterialS7_
inline void QQuickShapeConicalGradientRhiShader::updateSampledImage(RenderState &state, int binding, QSGTexture **texture,
                                                             QSGMaterial *newMaterial, QSGMaterial *)
{
    if (binding != 1)
        return;

    QQuickShapeConicalGradientMaterial *m = static_cast<QQuickShapeConicalGradientMaterial *>(newMaterial);
    QQuickShapeGenericStrokeFillNode *node = m->node();
    const QSGGradientCacheKey cacheKey(node->m_gradient.stops, QGradient::Spread(node->m_gradient.spread));
    QSGTexture *t = QSGGradientCache::cacheForRhi(state.rhi())->get(cacheKey);
    t->commitTextureOperations(state.rhi(), state.resourceUpdateBatch());
    *texture = t;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 509, as _ZN26QQuickShapeGenericRenderer17triangulateStrokeERK12QPainterPathRK4QPenRKNS_8Color4ubEP5QListIN11QSGGeometry14ColoredPoint2DEERK5QSized
inline void QQuickShapeGenericRenderer::triangulateStroke(const QPainterPath &path,
                                                   const QPen &pen,
                                                   const Color4ub &strokeColor,
                                                   VertexContainerType *strokeVertices,
                                                   const QSize &clipSize,
                                                   qreal triangulationScale)
{
    const QVectorPath &vp = qtVectorPathForPath(path);
    const QRectF clip(QPointF(0, 0), clipSize);
    const qreal inverseScale = 1.0 / triangulationScale;

    QTriangulatingStroker stroker;
    stroker.setInvScale(inverseScale);

    if (pen.style() == Qt::SolidLine) {
        stroker.process(vp, pen, clip, {});
    } else {
        QDashedStrokeProcessor dashStroker;
        dashStroker.setInvScale(inverseScale);
        dashStroker.process(vp, pen, clip, {});
        QVectorPath dashStroke(dashStroker.points(), dashStroker.elementCount(),
                               dashStroker.elementTypes(), 0);
        stroker.process(dashStroke, pen, clip, {});
    }

    if (!stroker.vertexCount()) {
        strokeVertices->clear();
        return;
    }

    const int vertexCount = stroker.vertexCount() / 2; // just a float vector with x,y hence the / 2
    strokeVertices->resize(vertexCount);
    ColoredVertex *vdst = reinterpret_cast<ColoredVertex *>(strokeVertices->data());
    const float *vsrc = stroker.vertices();
    for (int i = 0; i < vertexCount; ++i)
        vdst[i].set(vsrc[i * 2], vsrc[i * 2 + 1], strokeColor);
}
//  -----------------------------------------------------------------------

//  A QQuickShapeGenericRenderer that Python can take functions over in. Every QQuickShapeGenericRenderer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickShapeGenericRendererCall0)(const void *, int, bool *, int *);
typedef void (*CuteQQuickShapeGenericRendererCall1)(const void *, int, const QPainterPath *, int, int *);
typedef void (*CuteQQuickShapeGenericRendererCall2)(const void *, int, const QColor *, int *);
typedef void (*CuteQQuickShapeGenericRendererCall3)(const void *, int, qreal, int *);
typedef void (*CuteQQuickShapeGenericRendererCall4)(const void *, int, bool, int *);
typedef void (*CuteQQuickShapeGenericRendererCall5)(const void *, int, const QColor *, int *);
typedef void (*CuteQQuickShapeGenericRendererCall6)(const void *, int, int, int *);
typedef void (*CuteQQuickShapeGenericRendererCall7)(const void *, int, int, int, int *);
typedef void (*CuteQQuickShapeGenericRendererCall8)(const void *, int, int, int *);
typedef void (*CuteQQuickShapeGenericRendererCall9)(const void *, int, int, qreal, const QList<qreal> *, int *);
typedef void (*CuteQQuickShapeGenericRendererCall10)(const void *, int, QQuickShapeGradient *, int *);
typedef void (*CuteQQuickShapeGenericRendererCall11)(const void *, int, QQuickShapeGradient *, int *);
typedef void (*CuteQQuickShapeGenericRendererCall12)(const void *, int, QQuickItem *, int *);
typedef void (*CuteQQuickShapeGenericRendererCall13)(const void *, int, const QSGTransform *, int *);
typedef void (*CuteQQuickShapeGenericRendererCall14)(const void *, int, qreal, int *);
typedef void (*CuteQQuickShapeGenericRendererCall15)(const void *, bool, int *);
typedef void (*CuteQQuickShapeGenericRendererCall16)(const void *, void *, void *, int *);
typedef int (*CuteQQuickShapeGenericRendererCall17)(const void *, int *);
typedef void (*CuteQQuickShapeGenericRendererCall18)(const void *, QQuickWindow *, int *);
typedef void (*CuteQQuickShapeGenericRendererCall19)(const void *, int *);
typedef void (*CuteQQuickShapeGenericRendererCall20)(const void *, int, const QQuickPath *, int *);
class CuteQQuickShapeGenericRenderer : public QQuickShapeGenericRenderer {
public:
  using QQuickShapeGenericRenderer::QQuickShapeGenericRenderer;
  CuteQQuickShapeGenericRenderer(const QQuickShapeGenericRenderer & other) : QQuickShapeGenericRenderer(other) {}
  void *taken[21] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer9beginSyncEiPb")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer7setPathEiRK12QPainterPath6QFlagsIN15QQuickShapePath8PathHintEE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer14setStrokeColorEiRK6QColor")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer14setStrokeWidthEid")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer17setCosmeticStrokeEib")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer12setFillColorEiRK6QColor")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer11setFillRuleEiN15QQuickShapePath8FillRuleE")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer12setJoinStyleEiN15QQuickShapePath9JoinStyleEi")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer11setCapStyleEiN15QQuickShapePath8CapStyleE")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer14setStrokeStyleEiN15QQuickShapePath11StrokeStyleEdRK5QListIdE")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer15setFillGradientEiP19QQuickShapeGradient")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer17setStrokeGradientEiP19QQuickShapeGradient")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer22setFillTextureProviderEiP10QQuickItem")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer16setFillTransformEiRK12QSGTransform")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer21setTriangulationScaleEid")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer7endSyncEb")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer16setAsyncCallbackEPFvPvES0_")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK26QQuickAbstractPathRenderer5flagsEv")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer17handleSceneChangeEP12QQuickWindow")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer10updateNodeEv")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer7setPathEiPK10QQuickPath")) {
      taken[20] = call;
      return true;
    }
    return false;
  }

  //  void QQuickShapeGenericRenderer::beginSync(int totalCount, bool
  //      *countChanged)
  void beginSync(int totalCount, bool *countChanged) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuickShapeGenericRendererCall0 cuteCall = reinterpret_cast<CuteQQuickShapeGenericRendererCall0>(taken[0]);
      cuteCall(this, totalCount, countChanged, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickShapeGenericRenderer::beginSync(totalCount, countChanged);
  }

  //  void QQuickShapeGenericRenderer::setPath(int index, const
  //      QPainterPath &path, QQuickShapePath::PathHints pathHints)
  void setPath(
      int index,
      const QPainterPath &path,
      QQuickShapePath::PathHints pathHints) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQuickShapeGenericRendererCall1 cuteCall = reinterpret_cast<CuteQQuickShapeGenericRendererCall1>(taken[1]);
      cuteCall(this, index, &path, static_cast<int>(pathHints.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickShapeGenericRenderer::setPath(index, path, pathHints);
  }

  //  void QQuickShapeGenericRenderer::setStrokeColor(int index, const
  //      QColor &color)
  void setStrokeColor(int index, const QColor &color) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQuickShapeGenericRendererCall2 cuteCall = reinterpret_cast<CuteQQuickShapeGenericRendererCall2>(taken[2]);
      cuteCall(this, index, &color, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickShapeGenericRenderer::setStrokeColor(index, color);
  }

  //  void QQuickShapeGenericRenderer::setStrokeWidth(int index, qreal w)
  void setStrokeWidth(int index, qreal w) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQuickShapeGenericRendererCall3 cuteCall = reinterpret_cast<CuteQQuickShapeGenericRendererCall3>(taken[3]);
      cuteCall(this, index, w, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickShapeGenericRenderer::setStrokeWidth(index, w);
  }

  //  void QQuickShapeGenericRenderer::setCosmeticStroke(int index, bool c)
  void setCosmeticStroke(int index, bool c) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQuickShapeGenericRendererCall4 cuteCall = reinterpret_cast<CuteQQuickShapeGenericRendererCall4>(taken[4]);
      cuteCall(this, index, c, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickShapeGenericRenderer::setCosmeticStroke(index, c);
  }

  //  void QQuickShapeGenericRenderer::setFillColor(int index, const QColor
  //      &color)
  void setFillColor(int index, const QColor &color) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQuickShapeGenericRendererCall5 cuteCall = reinterpret_cast<CuteQQuickShapeGenericRendererCall5>(taken[5]);
      cuteCall(this, index, &color, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickShapeGenericRenderer::setFillColor(index, color);
  }

  //  void QQuickShapeGenericRenderer::setFillRule(int index,
  //      QQuickShapePath::FillRule fillRule)
  void setFillRule(int index, QQuickShapePath::FillRule fillRule) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQuickShapeGenericRendererCall6 cuteCall = reinterpret_cast<CuteQQuickShapeGenericRendererCall6>(taken[6]);
      cuteCall(this, index, static_cast<int>(fillRule), &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickShapeGenericRenderer::setFillRule(index, fillRule);
  }

  //  void QQuickShapeGenericRenderer::setJoinStyle(int index,
  //      QQuickShapePath::JoinStyle joinStyle, int miterLimit)
  void setJoinStyle(
      int index,
      QQuickShapePath::JoinStyle joinStyle,
      int miterLimit) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQuickShapeGenericRendererCall7 cuteCall = reinterpret_cast<CuteQQuickShapeGenericRendererCall7>(taken[7]);
      cuteCall(this, index, static_cast<int>(joinStyle), miterLimit, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickShapeGenericRenderer::setJoinStyle(index, joinStyle, miterLimit);
  }

  //  void QQuickShapeGenericRenderer::setCapStyle(int index,
  //      QQuickShapePath::CapStyle capStyle)
  void setCapStyle(int index, QQuickShapePath::CapStyle capStyle) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQQuickShapeGenericRendererCall8 cuteCall = reinterpret_cast<CuteQQuickShapeGenericRendererCall8>(taken[8]);
      cuteCall(this, index, static_cast<int>(capStyle), &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickShapeGenericRenderer::setCapStyle(index, capStyle);
  }

  //  void QQuickShapeGenericRenderer::setStrokeStyle(int index,
  //      QQuickShapePath::StrokeStyle strokeStyle, qreal dashOffset, const
  //      QList<qreal> &dashPattern)
  void setStrokeStyle(
      int index,
      QQuickShapePath::StrokeStyle strokeStyle,
      qreal dashOffset,
      const QList<qreal> &dashPattern) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQQuickShapeGenericRendererCall9 cuteCall = reinterpret_cast<CuteQQuickShapeGenericRendererCall9>(taken[9]);
      cuteCall(this, index, static_cast<int>(strokeStyle), dashOffset, &dashPattern, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickShapeGenericRenderer::setStrokeStyle(index, strokeStyle, dashOffset, dashPattern);
  }

  //  void QQuickShapeGenericRenderer::setFillGradient(int index,
  //      QQuickShapeGradient *gradient)
  void setFillGradient(int index, QQuickShapeGradient *gradient) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQQuickShapeGenericRendererCall10 cuteCall = reinterpret_cast<CuteQQuickShapeGenericRendererCall10>(taken[10]);
      cuteCall(this, index, gradient, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickShapeGenericRenderer::setFillGradient(index, gradient);
  }

  //  void QQuickShapeGenericRenderer::setStrokeGradient(int index,
  //      QQuickShapeGradient *gradient)
  void setStrokeGradient(int index, QQuickShapeGradient *gradient) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQQuickShapeGenericRendererCall11 cuteCall = reinterpret_cast<CuteQQuickShapeGenericRendererCall11>(taken[11]);
      cuteCall(this, index, gradient, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickShapeGenericRenderer::setStrokeGradient(index, gradient);
  }

  //  void QQuickShapeGenericRenderer::setFillTextureProvider(int index,
  //      QQuickItem *textureProviderItem)
  void setFillTextureProvider(
      int index,
      QQuickItem *textureProviderItem) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQQuickShapeGenericRendererCall12 cuteCall = reinterpret_cast<CuteQQuickShapeGenericRendererCall12>(taken[12]);
      cuteCall(this, index, textureProviderItem, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickShapeGenericRenderer::setFillTextureProvider(index, textureProviderItem);
  }

  //  void QQuickShapeGenericRenderer::setFillTransform(int index, const
  //      QSGTransform &transform)
  void setFillTransform(int index, const QSGTransform &transform) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQQuickShapeGenericRendererCall13 cuteCall = reinterpret_cast<CuteQQuickShapeGenericRendererCall13>(taken[13]);
      cuteCall(this, index, &transform, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickShapeGenericRenderer::setFillTransform(index, transform);
  }

  //  void QQuickShapeGenericRenderer::setTriangulationScale(int index,
  //      qreal scale)
  void setTriangulationScale(int index, qreal scale) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQQuickShapeGenericRendererCall14 cuteCall = reinterpret_cast<CuteQQuickShapeGenericRendererCall14>(taken[14]);
      cuteCall(this, index, scale, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickShapeGenericRenderer::setTriangulationScale(index, scale);
  }

  //  void QQuickShapeGenericRenderer::endSync(bool async)
  void endSync(bool async) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQQuickShapeGenericRendererCall15 cuteCall = reinterpret_cast<CuteQQuickShapeGenericRendererCall15>(taken[15]);
      cuteCall(this, async, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickShapeGenericRenderer::endSync(async);
  }

  //  void QQuickShapeGenericRenderer::setAsyncCallback(void (*)(void *)
  //      a0, void *a1)
  void setAsyncCallback(void (*a0)(void *), void *a1) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQQuickShapeGenericRendererCall16 cuteCall = reinterpret_cast<CuteQQuickShapeGenericRendererCall16>(taken[16]);
      cuteCall(this, reinterpret_cast<void *>(a0), a1, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickShapeGenericRenderer::setAsyncCallback(a0, a1);
  }

  //  Flags QQuickShapeGenericRenderer::flags() const
  QQuickAbstractPathRenderer::Flags flags() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQQuickShapeGenericRendererCall17 cuteCall = reinterpret_cast<CuteQQuickShapeGenericRendererCall17>(taken[17]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<QQuickAbstractPathRenderer::Flag>::fromInt(cuteGiven);
    }
    return QQuickShapeGenericRenderer::flags();
  }

  //  void QQuickShapeGenericRenderer::handleSceneChange(QQuickWindow
  //      *window)
  void handleSceneChange(QQuickWindow *window) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQQuickShapeGenericRendererCall18 cuteCall = reinterpret_cast<CuteQQuickShapeGenericRendererCall18>(taken[18]);
      cuteCall(this, window, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickShapeGenericRenderer::handleSceneChange(window);
  }

  //  void QQuickShapeGenericRenderer::updateNode()
  void updateNode() override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQQuickShapeGenericRendererCall19 cuteCall = reinterpret_cast<CuteQQuickShapeGenericRendererCall19>(taken[19]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickShapeGenericRenderer::updateNode();
  }

  //  void QQuickAbstractPathRenderer::setPath(int index, const QQuickPath
  //      *path)
  void setPath(int index, const QQuickPath *path) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQQuickShapeGenericRendererCall20 cuteCall = reinterpret_cast<CuteQQuickShapeGenericRendererCall20>(taken[20]);
      cuteCall(this, index, path, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickAbstractPathRenderer::setPath(index, path);
  }
};

//  QQuickShapeGenericRenderer::~QQuickShapeGenericRenderer()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRendererD1Ev(
    QQuickShapeGenericRenderer *self) {
  delete self;
}

//  void QQuickShapeGenericRenderer::beginSync(int totalCount, bool
//      *countChanged)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRenderer9beginSyncEiPb(
    QQuickShapeGenericRenderer *self,
    int totalCount,
    bool *countChanged) {
  self->beginSync(totalCount, countChanged);
}

//  void QQuickShapeGenericRenderer::setPath(int index, const QPainterPath
//      &path, QQuickShapePath::PathHints pathHints)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRenderer7setPathEiRK12QPainterPath6QFlagsIN15QQuickShapePath8PathHintEE(
    QQuickShapeGenericRenderer *self,
    int index,
    const QPainterPath *path,
    int pathHints) {
  self->setPath(
      index,
      *path,
      QFlags<QQuickShapePath::PathHint>::fromInt(pathHints));
}

//  void QQuickShapeGenericRenderer::setStrokeColor(int index, const QColor
//      &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRenderer14setStrokeColorEiRK6QColor(
    QQuickShapeGenericRenderer *self,
    int index,
    const QColor *color) {
  self->setStrokeColor(index, *color);
}

//  void QQuickShapeGenericRenderer::setStrokeWidth(int index, qreal w)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRenderer14setStrokeWidthEid(
    QQuickShapeGenericRenderer *self,
    int index,
    qreal w) {
  self->setStrokeWidth(index, w);
}

//  void QQuickShapeGenericRenderer::setCosmeticStroke(int index, bool c)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRenderer17setCosmeticStrokeEib(
    QQuickShapeGenericRenderer *self,
    int index,
    bool c) {
  self->setCosmeticStroke(index, c);
}

//  void QQuickShapeGenericRenderer::setFillColor(int index, const QColor
//      &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRenderer12setFillColorEiRK6QColor(
    QQuickShapeGenericRenderer *self,
    int index,
    const QColor *color) {
  self->setFillColor(index, *color);
}

//  void QQuickShapeGenericRenderer::setFillRule(int index,
//      QQuickShapePath::FillRule fillRule)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRenderer11setFillRuleEiN15QQuickShapePath8FillRuleE(
    QQuickShapeGenericRenderer *self,
    int index,
    QQuickShapePath::FillRule fillRule) {
  self->setFillRule(index, fillRule);
}

//  void QQuickShapeGenericRenderer::setJoinStyle(int index,
//      QQuickShapePath::JoinStyle joinStyle, int miterLimit)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRenderer12setJoinStyleEiN15QQuickShapePath9JoinStyleEi(
    QQuickShapeGenericRenderer *self,
    int index,
    QQuickShapePath::JoinStyle joinStyle,
    int miterLimit) {
  self->setJoinStyle(index, joinStyle, miterLimit);
}

//  void QQuickShapeGenericRenderer::setCapStyle(int index,
//      QQuickShapePath::CapStyle capStyle)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRenderer11setCapStyleEiN15QQuickShapePath8CapStyleE(
    QQuickShapeGenericRenderer *self,
    int index,
    QQuickShapePath::CapStyle capStyle) {
  self->setCapStyle(index, capStyle);
}

//  void QQuickShapeGenericRenderer::setStrokeStyle(int index,
//      QQuickShapePath::StrokeStyle strokeStyle, qreal dashOffset, const
//      QList<qreal> &dashPattern)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRenderer14setStrokeStyleEiN15QQuickShapePath11StrokeStyleEdRK5QListIdE(
    QQuickShapeGenericRenderer *self,
    int index,
    QQuickShapePath::StrokeStyle strokeStyle,
    qreal dashOffset,
    const QList<qreal> *dashPattern) {
  self->setStrokeStyle(index, strokeStyle, dashOffset, *dashPattern);
}

//  void QQuickShapeGenericRenderer::setFillGradient(int index,
//      QQuickShapeGradient *gradient)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRenderer15setFillGradientEiP19QQuickShapeGradient(
    QQuickShapeGenericRenderer *self,
    int index,
    QQuickShapeGradient *gradient) {
  self->setFillGradient(index, gradient);
}

//  void QQuickShapeGenericRenderer::setStrokeGradient(int index,
//      QQuickShapeGradient *gradient)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRenderer17setStrokeGradientEiP19QQuickShapeGradient(
    QQuickShapeGenericRenderer *self,
    int index,
    QQuickShapeGradient *gradient) {
  self->setStrokeGradient(index, gradient);
}

//  void QQuickShapeGenericRenderer::setFillTextureProvider(int index,
//      QQuickItem *textureProviderItem)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRenderer22setFillTextureProviderEiP10QQuickItem(
    QQuickShapeGenericRenderer *self,
    int index,
    QQuickItem *textureProviderItem) {
  self->setFillTextureProvider(index, textureProviderItem);
}

//  void QQuickShapeGenericRenderer::setFillTransform(int index, const
//      QSGTransform &transform)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRenderer16setFillTransformEiRK12QSGTransform(
    QQuickShapeGenericRenderer *self,
    int index,
    const QSGTransform *transform) {
  self->setFillTransform(index, *transform);
}

//  void QQuickShapeGenericRenderer::setTriangulationScale(int index, qreal
//      scale)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRenderer21setTriangulationScaleEid(
    QQuickShapeGenericRenderer *self,
    int index,
    qreal scale) {
  self->setTriangulationScale(index, scale);
}

//  void QQuickShapeGenericRenderer::endSync(bool async)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRenderer7endSyncEb(
    QQuickShapeGenericRenderer *self,
    bool async) {
  self->endSync(async);
}

//  void QQuickShapeGenericRenderer::setAsyncCallback(void (*)(void *) a0,
//      void *a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRenderer16setAsyncCallbackEPFvPvES0_(
    QQuickShapeGenericRenderer *self,
    void *a0,
    void *a1) {
  self->setAsyncCallback(reinterpret_cast<void (*)(void *)>(a0), a1);
}

//  Flags QQuickShapeGenericRenderer::flags() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK26QQuickShapeGenericRenderer5flagsEv(
    const QQuickShapeGenericRenderer *self) {
  return static_cast<int>(self->flags().toInt());
}

//  void QQuickShapeGenericRenderer::handleSceneChange(QQuickWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRenderer17handleSceneChangeEP12QQuickWindow(
    QQuickShapeGenericRenderer *self,
    QQuickWindow *window) {
  self->handleSceneChange(window);
}

//  void QQuickShapeGenericRenderer::updateNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRenderer10updateNodeEv(
    QQuickShapeGenericRenderer *self) {
  self->updateNode();
}

//  void QQuickShapeGenericRenderer::setRootNode(QQuickShapeGenericNode
//      *node)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRenderer11setRootNodeEP22QQuickShapeGenericNode(
    QQuickShapeGenericRenderer *self,
    QQuickShapeGenericNode *node) {
  self->setRootNode(node);
}

//  void QQuickShapeGenericRenderer::triangulateFill(const QPainterPath
//      &path, const Color4ub &fillColor, VertexContainerType *fillVertices,
//      IndexContainerType *fillIndices, QSGGeometry::Type *indexType, bool
//      supportsElementIndexUint, qreal triangulationScale)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRenderer15triangulateFillERK12QPainterPathRKNS_8Color4ubEP5QListIN11QSGGeometry14ColoredPoint2DEEPS6_IjEPNS7_4TypeEbd(
    const QPainterPath *path,
    const QQuickShapeGenericRenderer::Color4ub *fillColor,
    QQuickShapeGenericRenderer::VertexContainerType *fillVertices,
    QQuickShapeGenericRenderer::IndexContainerType *fillIndices,
    QSGGeometry::Type *indexType,
    bool supportsElementIndexUint,
    qreal triangulationScale) {
  QQuickShapeGenericRenderer::triangulateFill(
      *path,
      *fillColor,
      fillVertices,
      fillIndices,
      indexType,
      supportsElementIndexUint,
      triangulationScale);
}

//  void QQuickShapeGenericRenderer::maybeUpdateAsyncItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRenderer20maybeUpdateAsyncItemEv(
    QQuickShapeGenericRenderer *self) {
  self->maybeUpdateAsyncItem();
}

//  a Python function taken by a CuteQQuickShapeGenericRenderer, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickShapeGenericRenderer(
    QQuickShapeGenericRenderer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickShapeGenericRenderer *>(self)->take(key, call);
}

//  void QQuickShapeGenericRenderer::setPath(int index, const QPainterPath
//      &path, QQuickShapePath::PathHints pathHints)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QQuickShapeGenericRenderer7setPathEiRK12QPainterPath6QFlagsIN15QQuickShapePath8PathHintEE(
    QQuickShapeGenericRenderer *self,
    int index,
    const QPainterPath *path,
    int pathHints) {
  self->QQuickShapeGenericRenderer::setPath(
      index,
      *path,
      QFlags<QQuickShapePath::PathHint>::fromInt(pathHints));
}

//  void QQuickShapeGenericRenderer::setStrokeWidth(int index, qreal w)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QQuickShapeGenericRenderer14setStrokeWidthEid(
    QQuickShapeGenericRenderer *self,
    int index,
    qreal w) {
  self->QQuickShapeGenericRenderer::setStrokeWidth(index, w);
}

//  void QQuickShapeGenericRenderer::setCosmeticStroke(int index, bool c)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QQuickShapeGenericRenderer17setCosmeticStrokeEib(
    QQuickShapeGenericRenderer *self,
    int index,
    bool c) {
  self->QQuickShapeGenericRenderer::setCosmeticStroke(index, c);
}

//  void QQuickShapeGenericRenderer::setFillColor(int index, const QColor
//      &color)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QQuickShapeGenericRenderer12setFillColorEiRK6QColor(
    QQuickShapeGenericRenderer *self,
    int index,
    const QColor *color) {
  self->QQuickShapeGenericRenderer::setFillColor(index, *color);
}

//  void QQuickShapeGenericRenderer::setFillRule(int index,
//      QQuickShapePath::FillRule fillRule)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QQuickShapeGenericRenderer11setFillRuleEiN15QQuickShapePath8FillRuleE(
    QQuickShapeGenericRenderer *self,
    int index,
    QQuickShapePath::FillRule fillRule) {
  self->QQuickShapeGenericRenderer::setFillRule(index, fillRule);
}

//  void QQuickShapeGenericRenderer::setJoinStyle(int index,
//      QQuickShapePath::JoinStyle joinStyle, int miterLimit)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QQuickShapeGenericRenderer12setJoinStyleEiN15QQuickShapePath9JoinStyleEi(
    QQuickShapeGenericRenderer *self,
    int index,
    QQuickShapePath::JoinStyle joinStyle,
    int miterLimit) {
  self->QQuickShapeGenericRenderer::setJoinStyle(
      index,
      joinStyle,
      miterLimit);
}

//  void QQuickShapeGenericRenderer::setCapStyle(int index,
//      QQuickShapePath::CapStyle capStyle)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QQuickShapeGenericRenderer11setCapStyleEiN15QQuickShapePath8CapStyleE(
    QQuickShapeGenericRenderer *self,
    int index,
    QQuickShapePath::CapStyle capStyle) {
  self->QQuickShapeGenericRenderer::setCapStyle(index, capStyle);
}

//  void QQuickShapeGenericRenderer::setFillGradient(int index,
//      QQuickShapeGradient *gradient)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QQuickShapeGenericRenderer15setFillGradientEiP19QQuickShapeGradient(
    QQuickShapeGenericRenderer *self,
    int index,
    QQuickShapeGradient *gradient) {
  self->QQuickShapeGenericRenderer::setFillGradient(index, gradient);
}

//  void QQuickShapeGenericRenderer::setFillTextureProvider(int index,
//      QQuickItem *textureProviderItem)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QQuickShapeGenericRenderer22setFillTextureProviderEiP10QQuickItem(
    QQuickShapeGenericRenderer *self,
    int index,
    QQuickItem *textureProviderItem) {
  self->QQuickShapeGenericRenderer::setFillTextureProvider(
      index,
      textureProviderItem);
}

//  void QQuickShapeGenericRenderer::setFillTransform(int index, const
//      QSGTransform &transform)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QQuickShapeGenericRenderer16setFillTransformEiRK12QSGTransform(
    QQuickShapeGenericRenderer *self,
    int index,
    const QSGTransform *transform) {
  self->QQuickShapeGenericRenderer::setFillTransform(index, *transform);
}

//  void QQuickShapeGenericRenderer::setTriangulationScale(int index, qreal
//      scale)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QQuickShapeGenericRenderer21setTriangulationScaleEid(
    QQuickShapeGenericRenderer *self,
    int index,
    qreal scale) {
  self->QQuickShapeGenericRenderer::setTriangulationScale(index, scale);
}

//  Flags QQuickShapeGenericRenderer::flags() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK26QQuickShapeGenericRenderer5flagsEv(
    const QQuickShapeGenericRenderer *self) {
  return static_cast<int>(self->QQuickShapeGenericRenderer::flags().toInt());
}

//  void QQuickShapeGenericRenderer::handleSceneChange(QQuickWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QQuickShapeGenericRenderer17handleSceneChangeEP12QQuickWindow(
    QQuickShapeGenericRenderer *self,
    QQuickWindow *window) {
  self->QQuickShapeGenericRenderer::handleSceneChange(window);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQuickItem * QQuickShapeGenericRenderer::m_item
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_26QQuickShapeGenericRenderer6m_item(
    QQuickShapeGenericRenderer *self) {
  return self->m_item;
}

//  writes the data member QQuickItem * QQuickShapeGenericRenderer::m_item
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer6m_item(
    QQuickShapeGenericRenderer *self,
    QQuickItem *value) {
  self->m_item = value;
}

//  reads the data member QSGRendererInterface::GraphicsApi
//      QQuickShapeGenericRenderer::m_api
extern "C" Q_DECL_EXPORT
QSGRendererInterface::GraphicsApi ritual_get_26QQuickShapeGenericRenderer5m_api(
    QQuickShapeGenericRenderer *self) {
  return self->m_api;
}

//  writes the data member QSGRendererInterface::GraphicsApi
//      QQuickShapeGenericRenderer::m_api
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer5m_api(
    QQuickShapeGenericRenderer *self,
    QSGRendererInterface::GraphicsApi value) {
  self->m_api = value;
}

//  reads the data member QQuickShapeGenericNode *
//      QQuickShapeGenericRenderer::m_rootNode
extern "C" Q_DECL_EXPORT
QQuickShapeGenericNode *ritual_get_26QQuickShapeGenericRenderer10m_rootNode(
    QQuickShapeGenericRenderer *self) {
  return self->m_rootNode;
}

//  writes the data member QQuickShapeGenericNode *
//      QQuickShapeGenericRenderer::m_rootNode
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer10m_rootNode(
    QQuickShapeGenericRenderer *self,
    QQuickShapeGenericNode *value) {
  self->m_rootNode = value;
}

//  reads the data member int QQuickShapeGenericRenderer::m_accDirty
extern "C" Q_DECL_EXPORT
int ritual_get_26QQuickShapeGenericRenderer10m_accDirty(
    QQuickShapeGenericRenderer *self) {
  return self->m_accDirty;
}

//  writes the data member int QQuickShapeGenericRenderer::m_accDirty
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer10m_accDirty(
    QQuickShapeGenericRenderer *self,
    int value) {
  self->m_accDirty = value;
}

//  reads the data member void (*)(void *)
//      QQuickShapeGenericRenderer::m_asyncCallback
extern "C" Q_DECL_EXPORT
void *ritual_get_26QQuickShapeGenericRenderer15m_asyncCallback(
    QQuickShapeGenericRenderer *self) {
  return reinterpret_cast<void *>(self->m_asyncCallback);
}

//  writes the data member void (*)(void *)
//      QQuickShapeGenericRenderer::m_asyncCallback
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer15m_asyncCallback(
    QQuickShapeGenericRenderer *self,
    void *value) {
  self->m_asyncCallback = reinterpret_cast<void (*)(void *)>(value);
}

//  reads the data member void *
//      QQuickShapeGenericRenderer::m_asyncCallbackData
extern "C" Q_DECL_EXPORT
void *ritual_get_26QQuickShapeGenericRenderer19m_asyncCallbackData(
    QQuickShapeGenericRenderer *self) {
  return self->m_asyncCallbackData;
}

//  writes the data member void *
//      QQuickShapeGenericRenderer::m_asyncCallbackData
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer19m_asyncCallbackData(
    QQuickShapeGenericRenderer *self,
    void *value) {
  self->m_asyncCallbackData = value;
}

//  reads the data member bool
//      QQuickShapeGenericRenderer::m_rhiBackendInitialized
extern "C" Q_DECL_EXPORT
bool ritual_get_26QQuickShapeGenericRenderer23m_rhiBackendInitialized(
    QQuickShapeGenericRenderer *self) {
  return self->m_rhiBackendInitialized;
}

//  writes the data member bool
//      QQuickShapeGenericRenderer::m_rhiBackendInitialized
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer23m_rhiBackendInitialized(
    QQuickShapeGenericRenderer *self,
    bool value) {
  self->m_rhiBackendInitialized = value;
}

//  reads the data member bool
//      QQuickShapeGenericRenderer::m_supportsElementIndexUint
extern "C" Q_DECL_EXPORT
bool ritual_get_26QQuickShapeGenericRenderer26m_supportsElementIndexUint(
    QQuickShapeGenericRenderer *self) {
  return self->m_supportsElementIndexUint;
}

//  writes the data member bool
//      QQuickShapeGenericRenderer::m_supportsElementIndexUint
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer26m_supportsElementIndexUint(
    QQuickShapeGenericRenderer *self,
    bool value) {
  self->m_supportsElementIndexUint = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QQuickShapeGenericRenderer::setStrokeColor(int index, const QColor
//      &color)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QQuickShapeGenericRenderer14setStrokeColorEiRK6QColor(
    QQuickShapeGenericRenderer *self,
    int index,
    const QColor *color) {
  self->QQuickShapeGenericRenderer::setStrokeColor(index, *color);
}

//  void QQuickShapeGenericRenderer::setStrokeStyle(int index,
//      QQuickShapePath::StrokeStyle strokeStyle, qreal dashOffset, const
//      QList<qreal> &dashPattern)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QQuickShapeGenericRenderer14setStrokeStyleEiN15QQuickShapePath11StrokeStyleEdRK5QListIdE(
    QQuickShapeGenericRenderer *self,
    int index,
    QQuickShapePath::StrokeStyle strokeStyle,
    qreal dashOffset,
    const QList<qreal> *dashPattern) {
  self->QQuickShapeGenericRenderer::setStrokeStyle(
      index,
      strokeStyle,
      dashOffset,
      *dashPattern);
}

//  void QQuickShapeGenericRenderer::setStrokeGradient(int index,
//      QQuickShapeGradient *gradient)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QQuickShapeGenericRenderer17setStrokeGradientEiP19QQuickShapeGradient(
    QQuickShapeGenericRenderer *self,
    int index,
    QQuickShapeGradient *gradient) {
  self->QQuickShapeGenericRenderer::setStrokeGradient(index, gradient);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qpen.h>
#include <QtCore/qsize.h>
#include <QtCore/qlist.h>

//  void QQuickShapeGenericRenderer::triangulateStroke(const QPainterPath
//      &path, const QPen &pen, const Color4ub &strokeColor,
//      VertexContainerType *strokeVertices, const QSize &clipSize, qreal
//      triangulationScale)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRenderer17triangulateStrokeERK12QPainterPathRK4QPenRKNS_8Color4ubEP5QListIN11QSGGeometry14ColoredPoint2DEERK5QSized(
    const QPainterPath *path,
    const QPen *pen,
    const QQuickShapeGenericRenderer::Color4ub *strokeColor,
    QQuickShapeGenericRenderer::VertexContainerType *strokeVertices,
    const QSize *clipSize,
    qreal triangulationScale) {
  QQuickShapeGenericRenderer::triangulateStroke(
      *path,
      *pen,
      *strokeColor,
      strokeVertices,
      *clipSize,
      triangulationScale);
}

//  void QQuickShapeGenericRenderer::updateShadowDataInNode(ShapePathData *d,
//      QQuickShapeGenericStrokeFillNode *n)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRenderer22updateShadowDataInNodeEPNS_13ShapePathDataEP32QQuickShapeGenericStrokeFillNode(
    QQuickShapeGenericRenderer *self,
    QQuickShapeGenericRenderer::ShapePathData *d,
    QQuickShapeGenericStrokeFillNode *n) {
  self->updateShadowDataInNode(d, n);
}

//  void QQuickShapeGenericRenderer::updateFillNode(ShapePathData *d,
//      QQuickShapeGenericNode *node)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRenderer14updateFillNodeEPNS_13ShapePathDataEP22QQuickShapeGenericNode(
    QQuickShapeGenericRenderer *self,
    QQuickShapeGenericRenderer::ShapePathData *d,
    QQuickShapeGenericNode *node) {
  self->updateFillNode(d, node);
}

//  void QQuickShapeGenericRenderer::updateStrokeNode(ShapePathData *d,
//      QQuickShapeGenericNode *node)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRenderer16updateStrokeNodeEPNS_13ShapePathDataEP22QQuickShapeGenericNode(
    QQuickShapeGenericRenderer *self,
    QQuickShapeGenericRenderer::ShapePathData *d,
    QQuickShapeGenericNode *node) {
  self->updateStrokeNode(d, node);
}

//  reads the data member QList<ShapePathData>
//      QQuickShapeGenericRenderer::m_sp
extern "C" Q_DECL_EXPORT
QList<QQuickShapeGenericRenderer::ShapePathData> *ritual_get_26QQuickShapeGenericRenderer4m_sp(
    QQuickShapeGenericRenderer *self) {
  return &self->m_sp;
}

//  writes the data member QList<ShapePathData>
//      QQuickShapeGenericRenderer::m_sp
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer4m_sp(
    QQuickShapeGenericRenderer *self,
    const QList<QQuickShapeGenericRenderer::ShapePathData> *value) {
  self->m_sp = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QQuickShapeGenericRenderer::beginSync(int totalCount, bool
//      *countChanged)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QQuickShapeGenericRenderer9beginSyncEiPb(
    QQuickShapeGenericRenderer *self,
    int totalCount,
    bool *countChanged) {
  self->QQuickShapeGenericRenderer::beginSync(totalCount, countChanged);
}

//  void QQuickShapeGenericRenderer::setAsyncCallback(void (*)(void *) a0,
//      void *a1)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QQuickShapeGenericRenderer16setAsyncCallbackEPFvPvES0_(
    QQuickShapeGenericRenderer *self,
    void *a0,
    void *a1) {
  self->QQuickShapeGenericRenderer::setAsyncCallback(
      reinterpret_cast<void (*)(void *)>(a0),
      a1);
}
