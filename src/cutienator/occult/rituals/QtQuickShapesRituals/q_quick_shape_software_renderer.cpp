//  Written by dev_tooling.RitualGenerator from the records of QtQuickShapes/
//  6.12.0/QtQuickShapes/private/qquickshapesoftwarerenderer_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuickShapes/private/qquickshapesglobal_p.h>
#include <QtQuickShapes/QtQuickShapes>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickShapes/private/qquickshapesoftwarerenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpainterpath.h>
#include <QtGui/qcolor.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgtransform_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickShapes/private/qquickshapesoftwarerenderer_p.h>
#include <private/qquickpath_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quickshapes/qquickshapesoftwarerenderer.cpp, line 109, as local:qquickshapesoftwarerenderer.cpp:setupPainterGradient
static inline void setupPainterGradient(QGradient *painterGradient, const QQuickShapeGradient &g)
{
    painterGradient->setStops(g.gradientStops()); // sorted
    switch (g.spread()) {
    case QQuickShapeGradient::PadSpread:
        painterGradient->setSpread(QGradient::PadSpread);
        break;
    case QQuickShapeGradient::RepeatSpread:
        painterGradient->setSpread(QGradient::RepeatSpread);
        break;
    case QQuickShapeGradient::ReflectSpread:
        painterGradient->setSpread(QGradient::ReflectSpread);
        break;
    default:
        break;
    }
}

//  from ../qtdeclarative/src/quickshapes/qquickshapesoftwarerenderer.cpp, line 21, as _ZN27QQuickShapeSoftwareRenderer7setPathEiRK12QPainterPath6QFlagsIN15QQuickShapePath8PathHintEE
inline void QQuickShapeSoftwareRenderer::setPath(int index, const QPainterPath &path, QQuickShapePath::PathHints)
{
    ShapePathGuiData &d(m_sp[index]);
    d.path = path;
    d.dirty |= DirtyPath;
    m_accDirty |= DirtyPath;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapesoftwarerenderer.cpp, line 29, as _ZN27QQuickShapeSoftwareRenderer14setStrokeColorEiRK6QColor
inline void QQuickShapeSoftwareRenderer::setStrokeColor(int index, const QColor &color)
{
    ShapePathGuiData &d(m_sp[index]);
    d.pen.setColor(color);
    d.dirty |= DirtyPen;
    m_accDirty |= DirtyPen;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapesoftwarerenderer.cpp, line 37, as _ZN27QQuickShapeSoftwareRenderer14setStrokeWidthEid
inline void QQuickShapeSoftwareRenderer::setStrokeWidth(int index, qreal w)
{
    ShapePathGuiData &d(m_sp[index]);
    d.strokeWidth = w;
    if (w > 0.0f)
        d.pen.setWidthF(w);
    d.dirty |= DirtyPen;
    m_accDirty |= DirtyPen;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapesoftwarerenderer.cpp, line 47, as _ZN27QQuickShapeSoftwareRenderer17setCosmeticStrokeEib
inline void QQuickShapeSoftwareRenderer::setCosmeticStroke(int index, bool c)
{
    ShapePathGuiData &d(m_sp[index]);
    d.pen.setCosmetic(c);
    d.dirty |= DirtyPen;
    m_accDirty |= DirtyPen;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapesoftwarerenderer.cpp, line 55, as _ZN27QQuickShapeSoftwareRenderer12setFillColorEiRK6QColor
inline void QQuickShapeSoftwareRenderer::setFillColor(int index, const QColor &color)
{
    ShapePathGuiData &d(m_sp[index]);
    d.fillColor = color;
    d.brush.setColor(color);
    d.dirty |= DirtyBrush;
    m_accDirty |= DirtyBrush;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapesoftwarerenderer.cpp, line 64, as _ZN27QQuickShapeSoftwareRenderer11setFillRuleEiN15QQuickShapePath8FillRuleE
inline void QQuickShapeSoftwareRenderer::setFillRule(int index, QQuickShapePath::FillRule fillRule)
{
    ShapePathGuiData &d(m_sp[index]);
    d.fillRule = Qt::FillRule(fillRule);
    d.dirty |= DirtyFillRule;
    m_accDirty |= DirtyFillRule;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapesoftwarerenderer.cpp, line 72, as _ZN27QQuickShapeSoftwareRenderer12setJoinStyleEiN15QQuickShapePath9JoinStyleEi
inline void QQuickShapeSoftwareRenderer::setJoinStyle(int index, QQuickShapePath::JoinStyle joinStyle, int miterLimit)
{
    ShapePathGuiData &d(m_sp[index]);
    d.pen.setJoinStyle(Qt::PenJoinStyle(joinStyle));
    d.pen.setMiterLimit(miterLimit);
    d.dirty |= DirtyPen;
    m_accDirty |= DirtyPen;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapesoftwarerenderer.cpp, line 81, as _ZN27QQuickShapeSoftwareRenderer11setCapStyleEiN15QQuickShapePath8CapStyleE
inline void QQuickShapeSoftwareRenderer::setCapStyle(int index, QQuickShapePath::CapStyle capStyle)
{
    ShapePathGuiData &d(m_sp[index]);
    d.pen.setCapStyle(Qt::PenCapStyle(capStyle));
    d.dirty |= DirtyPen;
    m_accDirty |= DirtyPen;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapesoftwarerenderer.cpp, line 163, as _ZN27QQuickShapeSoftwareRenderer22setFillTextureProviderEiP10QQuickItem
inline void QQuickShapeSoftwareRenderer::setFillTextureProvider(int index, QQuickItem *textureProviderItem)
{
    Q_UNUSED(index);
    Q_UNUSED(textureProviderItem);
}

//  from ../qtdeclarative/src/quickshapes/qquickshapesoftwarerenderer.cpp, line 175, as _ZN27QQuickShapeSoftwareRenderer16setFillTransformEiRK12QSGTransform
inline void QQuickShapeSoftwareRenderer::setFillTransform(int index, const QSGTransform &transform)
{
    ShapePathGuiData &d(m_sp[index]);
    if (!(transform.isIdentity() && d.brush.transform().isIdentity())) // No need to copy if both==I
        d.brush.setTransform(transform.matrix().toTransform());
    d.dirty |= DirtyBrush;
    m_accDirty |= DirtyBrush;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapesoftwarerenderer.cpp, line 184, as _ZN27QQuickShapeSoftwareRenderer21setTriangulationScaleEid
inline void QQuickShapeSoftwareRenderer::setTriangulationScale(int index, qreal scale)
{
    ShapePathGuiData &d(m_sp[index]);
    d.triangulationScale = scale;
    d.dirty |= DirtyPen;
    m_accDirty |= DirtyPen;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapesoftwarerenderer.cpp, line 192, as _ZN27QQuickShapeSoftwareRenderer7endSyncEb
inline void QQuickShapeSoftwareRenderer::endSync(bool)
{
}

//  from ../qtdeclarative/src/quickshapes/qquickshapesoftwarerenderer.cpp, line 169, as _ZN27QQuickShapeSoftwareRenderer17handleSceneChangeEP12QQuickWindow
inline void QQuickShapeSoftwareRenderer::handleSceneChange(QQuickWindow *window)
{
    Q_UNUSED(window);
    // No action needed
}

//  from ../qtdeclarative/src/quickshapes/qquickshapesoftwarerenderer.cpp, line 202, as _ZN27QQuickShapeSoftwareRenderer10updateNodeEv
inline void QQuickShapeSoftwareRenderer::updateNode()
{
    if (!m_accDirty)
        return;

    const int count = m_sp.size();
    const bool listChanged = m_accDirty & DirtyList;
    if (listChanged)
        m_node->m_sp.resize(count);

    m_node->m_boundingRect = QRectF();

    for (int i = 0; i < count; ++i) {
        ShapePathGuiData &src(m_sp[i]);
        QQuickShapeSoftwareRenderNode::ShapePathRenderData &dst(m_node->m_sp[i]);

        if (listChanged || (src.dirty & DirtyPath)) {
            dst.path = src.path;
            dst.path.setFillRule(src.fillRule);
        }

        if (listChanged || (src.dirty & DirtyFillRule))
            dst.path.setFillRule(src.fillRule);

        if (listChanged || (src.dirty & DirtyPen)) {
            dst.pen = src.pen;
            dst.strokeWidth = src.strokeWidth;
            dst.triangulationScale = src.triangulationScale;
        }

        if (listChanged || (src.dirty & DirtyBrush))
            dst.brush = src.brush;

        src.dirty = 0;

        QRectF br = dst.path.boundingRect();
        float sw = qMax(1.0f, dst.strokeWidth);
        if (dst.pen.isCosmetic())
            sw *= 2.0f / dst.triangulationScale;
        br.adjust(-sw, -sw, sw, sw);
        m_node->m_boundingRect |= br;
    }

    m_node->markDirty(QSGNode::DirtyMaterial);
    m_accDirty = 0;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapesoftwarerenderer.cpp, line 196, as _ZN27QQuickShapeSoftwareRenderer7setNodeEP29QQuickShapeSoftwareRenderNode
inline void QQuickShapeSoftwareRenderer::setNode(QQuickShapeSoftwareRenderNode *node)
{
    m_node = node;
    m_accDirty |= DirtyList;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapesoftwarerenderer.cpp, line 127, as local:qquickshapesoftwarerenderer.cpp:copyGradient
static QBrush copyGradient(const QQuickShapeGradient *gradient, const QColor &color)
{
    if (const QQuickShapeLinearGradient *g = qobject_cast<const QQuickShapeLinearGradient *>(gradient)) {
        QLinearGradient painterGradient(g->x1(), g->y1(), g->x2(), g->y2());
        setupPainterGradient(&painterGradient, *g);
        return QBrush(painterGradient);
    } else if (const QQuickShapeRadialGradient *g = qobject_cast<const QQuickShapeRadialGradient *>(gradient)) {
        QRadialGradient painterGradient(g->centerX(), g->centerY(), g->centerRadius(),
                                        g->focalX(), g->focalY(), g->focalRadius());
        setupPainterGradient(&painterGradient, *g);
        return QBrush(painterGradient);
    } else if (const QQuickShapeConicalGradient *g = qobject_cast<const QQuickShapeConicalGradient *>(gradient)) {
        QConicalGradient painterGradient(g->centerX(), g->centerY(), g->angle());
        setupPainterGradient(&painterGradient, *g);
        return QBrush(painterGradient);
    } else {
        return QBrush(color);
    }
}

//  from ../qtdeclarative/src/quickshapes/qquickshapesoftwarerenderer.cpp, line 10, as _ZN27QQuickShapeSoftwareRenderer9beginSyncEiPb
inline void QQuickShapeSoftwareRenderer::beginSync(int totalCount, bool *countChanged)
{
    if (m_sp.size() != totalCount) {
        m_sp.resize(totalCount);
        m_accDirty |= DirtyList;
        *countChanged = true;
    } else {
        *countChanged = false;
    }
}

//  from ../qtdeclarative/src/quickshapes/qquickshapesoftwarerenderer.cpp, line 89, as _ZN27QQuickShapeSoftwareRenderer14setStrokeStyleEiN15QQuickShapePath11StrokeStyleEdRK5QListIdE
inline void QQuickShapeSoftwareRenderer::setStrokeStyle(int index, QQuickShapePath::StrokeStyle strokeStyle,
                                                    qreal dashOffset, const QList<qreal> &dashPattern)
{
    ShapePathGuiData &d(m_sp[index]);
    switch (strokeStyle) {
    case QQuickShapePath::SolidLine:
        d.pen.setStyle(Qt::SolidLine);
        break;
    case QQuickShapePath::DashLine:
        d.pen.setStyle(Qt::CustomDashLine);
        d.pen.setDashPattern(dashPattern);
        d.pen.setDashOffset(dashOffset);
        break;
    default:
        break;
    }
    d.dirty |= DirtyPen;
    m_accDirty |= DirtyPen;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapesoftwarerenderer.cpp, line 147, as _ZN27QQuickShapeSoftwareRenderer15setFillGradientEiP19QQuickShapeGradient
inline void QQuickShapeSoftwareRenderer::setFillGradient(int index, QQuickShapeGradient *gradient)
{
    ShapePathGuiData &d(m_sp[index]);
    d.brush = copyGradient(gradient, d.fillColor);
    d.dirty |= DirtyBrush;
    m_accDirty |= DirtyBrush;
}

//  from ../qtdeclarative/src/quickshapes/qquickshapesoftwarerenderer.cpp, line 155, as _ZN27QQuickShapeSoftwareRenderer17setStrokeGradientEiP19QQuickShapeGradient
inline void QQuickShapeSoftwareRenderer::setStrokeGradient(int index, QQuickShapeGradient *gradient)
{
    ShapePathGuiData &d(m_sp[index]);
    d.pen.setBrush(copyGradient(gradient, d.pen.color()));
    d.dirty |= DirtyPen;
    m_accDirty |= DirtyPen;
}
//  -----------------------------------------------------------------------

//  void QQuickShapeSoftwareRenderer::beginSync(int totalCount, bool
//      *countChanged)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickShapeSoftwareRenderer9beginSyncEiPb(
    QQuickShapeSoftwareRenderer *self,
    int totalCount,
    bool *countChanged) {
  self->beginSync(totalCount, countChanged);
}

//  void QQuickShapeSoftwareRenderer::setPath(int index, const QPainterPath
//      &path, QQuickShapePath::PathHints pathHints)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickShapeSoftwareRenderer7setPathEiRK12QPainterPath6QFlagsIN15QQuickShapePath8PathHintEE(
    QQuickShapeSoftwareRenderer *self,
    int index,
    const QPainterPath *path,
    int pathHints) {
  self->setPath(
      index,
      *path,
      QFlags<QQuickShapePath::PathHint>::fromInt(pathHints));
}

//  void QQuickShapeSoftwareRenderer::setStrokeColor(int index, const QColor
//      &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickShapeSoftwareRenderer14setStrokeColorEiRK6QColor(
    QQuickShapeSoftwareRenderer *self,
    int index,
    const QColor *color) {
  self->setStrokeColor(index, *color);
}

//  void QQuickShapeSoftwareRenderer::setStrokeWidth(int index, qreal w)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickShapeSoftwareRenderer14setStrokeWidthEid(
    QQuickShapeSoftwareRenderer *self,
    int index,
    qreal w) {
  self->setStrokeWidth(index, w);
}

//  void QQuickShapeSoftwareRenderer::setCosmeticStroke(int index, bool c)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickShapeSoftwareRenderer17setCosmeticStrokeEib(
    QQuickShapeSoftwareRenderer *self,
    int index,
    bool c) {
  self->setCosmeticStroke(index, c);
}

//  void QQuickShapeSoftwareRenderer::setFillColor(int index, const QColor
//      &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickShapeSoftwareRenderer12setFillColorEiRK6QColor(
    QQuickShapeSoftwareRenderer *self,
    int index,
    const QColor *color) {
  self->setFillColor(index, *color);
}

//  void QQuickShapeSoftwareRenderer::setFillRule(int index,
//      QQuickShapePath::FillRule fillRule)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickShapeSoftwareRenderer11setFillRuleEiN15QQuickShapePath8FillRuleE(
    QQuickShapeSoftwareRenderer *self,
    int index,
    QQuickShapePath::FillRule fillRule) {
  self->setFillRule(index, fillRule);
}

//  void QQuickShapeSoftwareRenderer::setJoinStyle(int index,
//      QQuickShapePath::JoinStyle joinStyle, int miterLimit)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickShapeSoftwareRenderer12setJoinStyleEiN15QQuickShapePath9JoinStyleEi(
    QQuickShapeSoftwareRenderer *self,
    int index,
    QQuickShapePath::JoinStyle joinStyle,
    int miterLimit) {
  self->setJoinStyle(index, joinStyle, miterLimit);
}

//  void QQuickShapeSoftwareRenderer::setCapStyle(int index,
//      QQuickShapePath::CapStyle capStyle)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickShapeSoftwareRenderer11setCapStyleEiN15QQuickShapePath8CapStyleE(
    QQuickShapeSoftwareRenderer *self,
    int index,
    QQuickShapePath::CapStyle capStyle) {
  self->setCapStyle(index, capStyle);
}

//  void QQuickShapeSoftwareRenderer::setStrokeStyle(int index,
//      QQuickShapePath::StrokeStyle strokeStyle, qreal dashOffset, const
//      QList<qreal> &dashPattern)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickShapeSoftwareRenderer14setStrokeStyleEiN15QQuickShapePath11StrokeStyleEdRK5QListIdE(
    QQuickShapeSoftwareRenderer *self,
    int index,
    QQuickShapePath::StrokeStyle strokeStyle,
    qreal dashOffset,
    const QList<qreal> *dashPattern) {
  self->setStrokeStyle(index, strokeStyle, dashOffset, *dashPattern);
}

//  void QQuickShapeSoftwareRenderer::setFillGradient(int index,
//      QQuickShapeGradient *gradient)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickShapeSoftwareRenderer15setFillGradientEiP19QQuickShapeGradient(
    QQuickShapeSoftwareRenderer *self,
    int index,
    QQuickShapeGradient *gradient) {
  self->setFillGradient(index, gradient);
}

//  void QQuickShapeSoftwareRenderer::setStrokeGradient(int index,
//      QQuickShapeGradient *gradient)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickShapeSoftwareRenderer17setStrokeGradientEiP19QQuickShapeGradient(
    QQuickShapeSoftwareRenderer *self,
    int index,
    QQuickShapeGradient *gradient) {
  self->setStrokeGradient(index, gradient);
}

//  void QQuickShapeSoftwareRenderer::setFillTextureProvider(int index,
//      QQuickItem *textureProviderItem)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickShapeSoftwareRenderer22setFillTextureProviderEiP10QQuickItem(
    QQuickShapeSoftwareRenderer *self,
    int index,
    QQuickItem *textureProviderItem) {
  self->setFillTextureProvider(index, textureProviderItem);
}

//  void QQuickShapeSoftwareRenderer::setFillTransform(int index, const
//      QSGTransform &transform)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickShapeSoftwareRenderer16setFillTransformEiRK12QSGTransform(
    QQuickShapeSoftwareRenderer *self,
    int index,
    const QSGTransform *transform) {
  self->setFillTransform(index, *transform);
}

//  void QQuickShapeSoftwareRenderer::setTriangulationScale(int index, qreal
//      scale)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickShapeSoftwareRenderer21setTriangulationScaleEid(
    QQuickShapeSoftwareRenderer *self,
    int index,
    qreal scale) {
  self->setTriangulationScale(index, scale);
}

//  void QQuickShapeSoftwareRenderer::endSync(bool async)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickShapeSoftwareRenderer7endSyncEb(
    QQuickShapeSoftwareRenderer *self,
    bool async) {
  self->endSync(async);
}

//  void QQuickShapeSoftwareRenderer::handleSceneChange(QQuickWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickShapeSoftwareRenderer17handleSceneChangeEP12QQuickWindow(
    QQuickShapeSoftwareRenderer *self,
    QQuickWindow *window) {
  self->handleSceneChange(window);
}

//  void QQuickShapeSoftwareRenderer::updateNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickShapeSoftwareRenderer10updateNodeEv(
    QQuickShapeSoftwareRenderer *self) {
  self->updateNode();
}

//  void QQuickShapeSoftwareRenderer::setNode(QQuickShapeSoftwareRenderNode
//      *node)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickShapeSoftwareRenderer7setNodeEP29QQuickShapeSoftwareRenderNode(
    QQuickShapeSoftwareRenderer *self,
    QQuickShapeSoftwareRenderNode *node) {
  self->setNode(node);
}

//  QQuickShapeSoftwareRenderer::~QQuickShapeSoftwareRenderer()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickShapeSoftwareRendererD1Ev(
    QQuickShapeSoftwareRenderer *self) {
  delete self;
}

//  void QQuickShapeSoftwareRenderer::setPath(int index, const QPainterPath
//      &path, QQuickShapePath::PathHints pathHints)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QQuickShapeSoftwareRenderer7setPathEiRK12QPainterPath6QFlagsIN15QQuickShapePath8PathHintEE(
    QQuickShapeSoftwareRenderer *self,
    int index,
    const QPainterPath *path,
    int pathHints) {
  self->QQuickShapeSoftwareRenderer::setPath(
      index,
      *path,
      QFlags<QQuickShapePath::PathHint>::fromInt(pathHints));
}

//  void QQuickShapeSoftwareRenderer::setStrokeColor(int index, const QColor
//      &color)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QQuickShapeSoftwareRenderer14setStrokeColorEiRK6QColor(
    QQuickShapeSoftwareRenderer *self,
    int index,
    const QColor *color) {
  self->QQuickShapeSoftwareRenderer::setStrokeColor(index, *color);
}

//  void QQuickShapeSoftwareRenderer::setStrokeWidth(int index, qreal w)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QQuickShapeSoftwareRenderer14setStrokeWidthEid(
    QQuickShapeSoftwareRenderer *self,
    int index,
    qreal w) {
  self->QQuickShapeSoftwareRenderer::setStrokeWidth(index, w);
}

//  void QQuickShapeSoftwareRenderer::setCosmeticStroke(int index, bool c)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QQuickShapeSoftwareRenderer17setCosmeticStrokeEib(
    QQuickShapeSoftwareRenderer *self,
    int index,
    bool c) {
  self->QQuickShapeSoftwareRenderer::setCosmeticStroke(index, c);
}

//  void QQuickShapeSoftwareRenderer::setFillColor(int index, const QColor
//      &color)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QQuickShapeSoftwareRenderer12setFillColorEiRK6QColor(
    QQuickShapeSoftwareRenderer *self,
    int index,
    const QColor *color) {
  self->QQuickShapeSoftwareRenderer::setFillColor(index, *color);
}

//  void QQuickShapeSoftwareRenderer::setFillRule(int index,
//      QQuickShapePath::FillRule fillRule)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QQuickShapeSoftwareRenderer11setFillRuleEiN15QQuickShapePath8FillRuleE(
    QQuickShapeSoftwareRenderer *self,
    int index,
    QQuickShapePath::FillRule fillRule) {
  self->QQuickShapeSoftwareRenderer::setFillRule(index, fillRule);
}

//  void QQuickShapeSoftwareRenderer::setJoinStyle(int index,
//      QQuickShapePath::JoinStyle joinStyle, int miterLimit)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QQuickShapeSoftwareRenderer12setJoinStyleEiN15QQuickShapePath9JoinStyleEi(
    QQuickShapeSoftwareRenderer *self,
    int index,
    QQuickShapePath::JoinStyle joinStyle,
    int miterLimit) {
  self->QQuickShapeSoftwareRenderer::setJoinStyle(
      index,
      joinStyle,
      miterLimit);
}

//  void QQuickShapeSoftwareRenderer::setCapStyle(int index,
//      QQuickShapePath::CapStyle capStyle)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QQuickShapeSoftwareRenderer11setCapStyleEiN15QQuickShapePath8CapStyleE(
    QQuickShapeSoftwareRenderer *self,
    int index,
    QQuickShapePath::CapStyle capStyle) {
  self->QQuickShapeSoftwareRenderer::setCapStyle(index, capStyle);
}

//  void QQuickShapeSoftwareRenderer::setFillTextureProvider(int index,
//      QQuickItem *textureProviderItem)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QQuickShapeSoftwareRenderer22setFillTextureProviderEiP10QQuickItem(
    QQuickShapeSoftwareRenderer *self,
    int index,
    QQuickItem *textureProviderItem) {
  self->QQuickShapeSoftwareRenderer::setFillTextureProvider(
      index,
      textureProviderItem);
}

//  void QQuickShapeSoftwareRenderer::setFillTransform(int index, const
//      QSGTransform &transform)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QQuickShapeSoftwareRenderer16setFillTransformEiRK12QSGTransform(
    QQuickShapeSoftwareRenderer *self,
    int index,
    const QSGTransform *transform) {
  self->QQuickShapeSoftwareRenderer::setFillTransform(index, *transform);
}

//  void QQuickShapeSoftwareRenderer::setTriangulationScale(int index, qreal
//      scale)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QQuickShapeSoftwareRenderer21setTriangulationScaleEid(
    QQuickShapeSoftwareRenderer *self,
    int index,
    qreal scale) {
  self->QQuickShapeSoftwareRenderer::setTriangulationScale(index, scale);
}

//  void QQuickShapeSoftwareRenderer::endSync(bool async)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QQuickShapeSoftwareRenderer7endSyncEb(
    QQuickShapeSoftwareRenderer *self,
    bool async) {
  self->QQuickShapeSoftwareRenderer::endSync(async);
}

//  void QQuickShapeSoftwareRenderer::handleSceneChange(QQuickWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QQuickShapeSoftwareRenderer17handleSceneChangeEP12QQuickWindow(
    QQuickShapeSoftwareRenderer *self,
    QQuickWindow *window) {
  self->QQuickShapeSoftwareRenderer::handleSceneChange(window);
}

//  void QQuickShapeSoftwareRenderer::updateNode()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QQuickShapeSoftwareRenderer10updateNodeEv(
    QQuickShapeSoftwareRenderer *self) {
  self->QQuickShapeSoftwareRenderer::updateNode();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQuickShapeSoftwareRenderNode *
//      QQuickShapeSoftwareRenderer::m_node
extern "C" Q_DECL_EXPORT
QQuickShapeSoftwareRenderNode *ritual_get_27QQuickShapeSoftwareRenderer6m_node(
    QQuickShapeSoftwareRenderer *self) {
  return self->m_node;
}

//  writes the data member QQuickShapeSoftwareRenderNode *
//      QQuickShapeSoftwareRenderer::m_node
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickShapeSoftwareRenderer6m_node(
    QQuickShapeSoftwareRenderer *self,
    QQuickShapeSoftwareRenderNode *value) {
  self->m_node = value;
}

//  reads the data member int QQuickShapeSoftwareRenderer::m_accDirty
extern "C" Q_DECL_EXPORT
int ritual_get_27QQuickShapeSoftwareRenderer10m_accDirty(
    QQuickShapeSoftwareRenderer *self) {
  return self->m_accDirty;
}

//  writes the data member int QQuickShapeSoftwareRenderer::m_accDirty
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickShapeSoftwareRenderer10m_accDirty(
    QQuickShapeSoftwareRenderer *self,
    int value) {
  self->m_accDirty = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  reads the data member QList<ShapePathGuiData>
//      QQuickShapeSoftwareRenderer::m_sp
extern "C" Q_DECL_EXPORT
QList<QQuickShapeSoftwareRenderer::ShapePathGuiData> *ritual_get_27QQuickShapeSoftwareRenderer4m_sp(
    QQuickShapeSoftwareRenderer *self) {
  return &self->m_sp;
}

//  writes the data member QList<ShapePathGuiData>
//      QQuickShapeSoftwareRenderer::m_sp
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickShapeSoftwareRenderer4m_sp(
    QQuickShapeSoftwareRenderer *self,
    const QList<QQuickShapeSoftwareRenderer::ShapePathGuiData> *value) {
  self->m_sp = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickShapeSoftwareRenderer, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickShapeSoftwareRenderer() {
  return new QMetaType(QMetaType::fromType<QQuickShapeSoftwareRenderer>());
}
