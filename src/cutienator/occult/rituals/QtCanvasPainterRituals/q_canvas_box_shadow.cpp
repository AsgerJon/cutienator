//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/qcanvasboxshadow.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/qcanvasboxshadow.h>
#include <QtCore/qrect.h>
#include <QtCanvasPainter/qcanvasbrush.h>
#include <QtCore/qvariant.h>
#include <QtGui/qcolor.h>
#include <QtCore/qdebug.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/qcanvasboxshadow.h>
#include <QtCanvasPainter/private/qcanvasboxshadow_p.h>
#include <QtCanvasPainter/private/qcanvaspainter_p.h>
#include <QtCore/QVariant>
#include <QtGui/QVector4D>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasboxshadow.cpp, line 14, as local:qcanvasboxshadow.cpp:QCPAINTER_BOX_SHADOW_MULTIPLIER
static constexpr qreal QCPAINTER_BOX_SHADOW_MULTIPLIER = 1.0;

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasboxshadow.cpp, line 570, as _ZN23QCanvasBoxShadowPrivate5cloneEv
inline QCanvasBrushPrivate *QCanvasBoxShadowPrivate::clone()
{
    return new QCanvasBoxShadowPrivate(*this);
}

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasboxshadow.cpp, line 137, as _ZNK23QCanvasBoxShadowPrivate6equalsERK19QCanvasBrushPrivate
inline bool QCanvasBoxShadowPrivate::equals(const QCanvasBrushPrivate &other) const noexcept
{
    Q_ASSERT(other.type == type);
    const auto &pd = static_cast<const QCanvasBoxShadowPrivate &>(other);

    if (x != pd.x
        || y != pd.y
        || width != pd.width
        || height != pd.height
        || radius != pd.radius
        || blur != pd.blur
        || spread != pd.spread
        || color != pd.color
        || topLeftRadius != pd.topLeftRadius
        || topRightRadius != pd.topRightRadius
        || bottomLeftRadius != pd.bottomLeftRadius
        || bottomRightRadius != pd.bottomRightRadius)
        return false;

    return true;
}

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasboxshadow.cpp, line 489, as _ZNK23QCanvasBoxShadowPrivate11createPaintEP14QCanvasPainter
inline QCPaint QCanvasBoxShadowPrivate::createPaint(QCanvasPainter *painter) const
{
    Q_UNUSED(painter);
    auto *d = this;
    if (d->changed) {
        // TODO: Support non-antialiased shadows?
        const qreal aa = 1.0;

        // Adjust blur to grow equally towards in & out.
        const qreal blurIn = QCPAINTER_BOX_SHADOW_MULTIPLIER * d->blur + 0.5 * aa;
        const qreal blurOut = 2 * QCPAINTER_BOX_SHADOW_MULTIPLIER * d->blur + aa;

        qreal extendX = d->spread - blurIn;
        qreal extendY = d->spread - blurIn;

        // Limit max extends when width & height are < 0.
        // This reduces rendering issues of thin rects with big blur
        // values being to sharp at center (smoothstep is clipped),
        // but causes some extra blurriness to those.
        if (extendX <  -0.5 * d->width) {
            const qreal diff = extendX + 0.5 * d->width;
            extendX -= 0.25 * diff;
        }
        if (extendY <  -0.5 * d->height) {
            const qreal diff = extendY + 0.5 * d->height;
            extendY -= 0.25 * diff;
        }

        const qreal x = d->x - extendX;
        const qreal y = d->y - extendY;
        const qreal width = d->width + 2 * extendX;
        const qreal height = d->height + 2 * extendY;

        QColor color = d->clampedColor();

        // Use adjusted width & height extended with blur & spread.
        // QVector4D is float-based, so the corner radii are truncated here.
        const float commonRadius = float(d->clampedRadius(d->radius, width, height));
        QVector4D radius { commonRadius, commonRadius, commonRadius, commonRadius };

        if (d->topLeftRadius >= 0)
            radius.setX(float(d->clampedRadius(d->topLeftRadius, width, height)));
        if (d->topRightRadius >= 0)
            radius.setY(float(d->clampedRadius(d->topRightRadius, width, height)));
        if (d->bottomLeftRadius >= 0)
            radius.setZ(float(d->clampedRadius(d->bottomLeftRadius, width, height)));
        if (d->bottomRightRadius >= 0)
            radius.setW(float(d->clampedRadius(d->bottomRightRadius, width, height)));

        createBoxShadow(x, y, width, height, radius, blurOut, color);

        const_cast<QCanvasBoxShadowPrivate *>(d)->changed = false;
    }

    return d->paint;
}

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasboxshadow.cpp, line 593, as _ZNK23QCanvasBoxShadowPrivate12clampedColorEv
inline QColor QCanvasBoxShadowPrivate::clampedColor() const
{
    QColor c = color;
    const qreal minSize = qMin(width + 2 * spread, height + 2 * spread);
    const qreal blurTreshold = minSize * 0.5 * QCPAINTER_BOX_SHADOW_MULTIPLIER;
    if (blur > blurTreshold) {
        const qreal fade = blurTreshold / blur;
        c.setAlphaF(color.alphaF() * fade);
    }
    return c;
}

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasboxshadow.cpp, line 575, as _ZNK23QCanvasBoxShadowPrivate13clampedRadiusEddd
inline qreal QCanvasBoxShadowPrivate::clampedRadius(qreal rad, qreal width, qreal height) const
{
    const qreal maxRadius = qMin(width, height) * 0.5;
    qreal spreadRadius = rad + spread;
    if (radius < spread && !qFuzzyIsNull(spread)) {
        // CSS box-shadow has a specific math to calculate radius with spread
        // https://www.w3.org/TR/css-backgrounds-3/#shadow-shape
        // "the spread distance is first multiplied by the proportion 1 + (r-1)^3,
        // where r is the ratio of the border radius to the spread distance".
        const qreal r = (rad / spread) - 1;
        spreadRadius = rad + spread * (1 + r * r * r);
    }
    spreadRadius = qMax(0.0, spreadRadius);
    return qMin(spreadRadius, maxRadius);
}

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasboxshadow.cpp, line 546, as _ZNK23QCanvasBoxShadowPrivate15createBoxShadowEddddRK9QVector4Dd6QColor
inline void QCanvasBoxShadowPrivate::createBoxShadow(qreal x, qreal y, qreal width, qreal height,
                                  const QVector4D &radius,
                                  qreal blur, QColor color) const
{
    // QCPaint is the engine-side representation, so the values are
    // truncated to float here.
    QCPaint &p = const_cast<QCanvasBoxShadowPrivate *>(this)->paint;
    p.brushType = BrushBoxShadow;

    p.transform = QTransform::fromTranslate(x + (width * 0.5), y + (height * 0.5));

    p.extent[0] = float(width * 0.5);
    p.extent[1] = float(height * 0.5);

    // Unused, individual corner radius in outerColor
    //p.radius = radius;

    p.feather = float(blur);

    p.innerColor = { color.redF(), color.greenF(), color.blueF(), color.alphaF() };
    p.outerColor = { radius.x(), radius.y(), radius.z(), radius.w() };
    p.imageId = 0;
}

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasboxshadow.cpp, line 57, as _ZN16QCanvasBoxShadow6detachEv
inline void QCanvasBoxShadow::detach()
{
    if (d)
        d.detach();
}
//  -----------------------------------------------------------------------

//  QCanvasBoxShadow::QCanvasBoxShadow()
extern "C" Q_DECL_EXPORT
QCanvasBoxShadow *ritual_ZN16QCanvasBoxShadowC1Ev() {
  return new QCanvasBoxShadow();
}

//  QCanvasBoxShadow::QCanvasBoxShadow(qreal x, qreal y, qreal width, qreal
//      height)
extern "C" Q_DECL_EXPORT
QCanvasBoxShadow *ritual_ZN16QCanvasBoxShadowC1Edddd(
    qreal x,
    qreal y,
    qreal width,
    qreal height) {
  return new QCanvasBoxShadow(x, y, width, height);
}

//  QCanvasBoxShadow::QCanvasBoxShadow(const QRectF &rect)
extern "C" Q_DECL_EXPORT
QCanvasBoxShadow *ritual_ZN16QCanvasBoxShadowC1ERK6QRectF(
    const QRectF *rect) {
  return new QCanvasBoxShadow(*rect);
}

//  QCanvasBoxShadow::QCanvasBoxShadow(const QCanvasBoxShadow &a0)
extern "C" Q_DECL_EXPORT
QCanvasBoxShadow *ritual_ZN16QCanvasBoxShadowC1ERKS_(
    const QCanvasBoxShadow *a0) {
  return new QCanvasBoxShadow(*a0);
}

//  QCanvasBoxShadow &QCanvasBoxShadow::operator=(const QCanvasBoxShadow &a0)
extern "C" Q_DECL_EXPORT
QCanvasBoxShadow *ritual_ZN16QCanvasBoxShadowaSERKS_(
    QCanvasBoxShadow *self,
    const QCanvasBoxShadow *a0) {
  return &(self->operator=(*a0));
}

//  QCanvasBoxShadow::QCanvasBoxShadow(QCanvasBoxShadow &&a0)
extern "C" Q_DECL_EXPORT
QCanvasBoxShadow *ritual_ZN16QCanvasBoxShadowC1EOS_(QCanvasBoxShadow *a0) {
  return new QCanvasBoxShadow(std::move(*a0));
}

//  QCanvasBoxShadow &QCanvasBoxShadow::operator=(QCanvasBoxShadow &&other)
extern "C" Q_DECL_EXPORT
QCanvasBoxShadow *ritual_ZN16QCanvasBoxShadowaSEOS_(
    QCanvasBoxShadow *self,
    QCanvasBoxShadow *other) {
  return &(self->operator=(std::move(*other)));
}

//  QCanvasBoxShadow::~QCanvasBoxShadow()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCanvasBoxShadowD1Ev(QCanvasBoxShadow *self) {
  delete self;
}

//  QCanvasBrush QCanvasBoxShadow::operator QCanvasBrush() const
extern "C" Q_DECL_EXPORT
QCanvasBrush *ritual_ZNK16QCanvasBoxShadowcv12QCanvasBrushEv(
    const QCanvasBoxShadow *self) {
  return new QCanvasBrush(self->operator QCanvasBrush());
}

//  QVariant QCanvasBoxShadow::operator QVariant() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK16QCanvasBoxShadowcv8QVariantEv(
    const QCanvasBoxShadow *self) {
  return new QVariant(self->operator QVariant());
}

//  QRectF QCanvasBoxShadow::rect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK16QCanvasBoxShadow4rectEv(const QCanvasBoxShadow *self) {
  return new QRectF(self->rect());
}

//  void QCanvasBoxShadow::setRect(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCanvasBoxShadow7setRectERK6QRectF(
    QCanvasBoxShadow *self,
    const QRectF *rect) {
  self->setRect(*rect);
}

//  void QCanvasBoxShadow::setRect(qreal x, qreal y, qreal width, qreal
//      height)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCanvasBoxShadow7setRectEdddd(
    QCanvasBoxShadow *self,
    qreal x,
    qreal y,
    qreal width,
    qreal height) {
  self->setRect(x, y, width, height);
}

//  QRectF QCanvasBoxShadow::boundingRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK16QCanvasBoxShadow12boundingRectEv(
    const QCanvasBoxShadow *self) {
  return new QRectF(self->boundingRect());
}

//  qreal QCanvasBoxShadow::radius() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QCanvasBoxShadow6radiusEv(const QCanvasBoxShadow *self) {
  return self->radius();
}

//  void QCanvasBoxShadow::setRadius(qreal radius)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCanvasBoxShadow9setRadiusEd(
    QCanvasBoxShadow *self,
    qreal radius) {
  self->setRadius(radius);
}

//  qreal QCanvasBoxShadow::blur() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QCanvasBoxShadow4blurEv(const QCanvasBoxShadow *self) {
  return self->blur();
}

//  void QCanvasBoxShadow::setBlur(qreal blur)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCanvasBoxShadow7setBlurEd(
    QCanvasBoxShadow *self,
    qreal blur) {
  self->setBlur(blur);
}

//  qreal QCanvasBoxShadow::spread() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QCanvasBoxShadow6spreadEv(const QCanvasBoxShadow *self) {
  return self->spread();
}

//  void QCanvasBoxShadow::setSpread(qreal spread)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCanvasBoxShadow9setSpreadEd(
    QCanvasBoxShadow *self,
    qreal spread) {
  self->setSpread(spread);
}

//  QColor QCanvasBoxShadow::color() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK16QCanvasBoxShadow5colorEv(const QCanvasBoxShadow *self) {
  return new QColor(self->color());
}

//  void QCanvasBoxShadow::setColor(QColor color)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCanvasBoxShadow8setColorE6QColor(
    QCanvasBoxShadow *self,
    const QColor *color) {
  self->setColor(*color);
}

//  qreal QCanvasBoxShadow::topLeftRadius() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QCanvasBoxShadow13topLeftRadiusEv(
    const QCanvasBoxShadow *self) {
  return self->topLeftRadius();
}

//  void QCanvasBoxShadow::setTopLeftRadius(qreal radius)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCanvasBoxShadow16setTopLeftRadiusEd(
    QCanvasBoxShadow *self,
    qreal radius) {
  self->setTopLeftRadius(radius);
}

//  qreal QCanvasBoxShadow::topRightRadius() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QCanvasBoxShadow14topRightRadiusEv(
    const QCanvasBoxShadow *self) {
  return self->topRightRadius();
}

//  void QCanvasBoxShadow::setTopRightRadius(qreal radius)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCanvasBoxShadow17setTopRightRadiusEd(
    QCanvasBoxShadow *self,
    qreal radius) {
  self->setTopRightRadius(radius);
}

//  qreal QCanvasBoxShadow::bottomLeftRadius() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QCanvasBoxShadow16bottomLeftRadiusEv(
    const QCanvasBoxShadow *self) {
  return self->bottomLeftRadius();
}

//  void QCanvasBoxShadow::setBottomLeftRadius(qreal radius)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCanvasBoxShadow19setBottomLeftRadiusEd(
    QCanvasBoxShadow *self,
    qreal radius) {
  self->setBottomLeftRadius(radius);
}

//  qreal QCanvasBoxShadow::bottomRightRadius() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QCanvasBoxShadow17bottomRightRadiusEv(
    const QCanvasBoxShadow *self) {
  return self->bottomRightRadius();
}

//  void QCanvasBoxShadow::setBottomRightRadius(qreal radius)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCanvasBoxShadow20setBottomRightRadiusEd(
    QCanvasBoxShadow *self,
    qreal radius) {
  self->setBottomRightRadius(radius);
}

//  void QCanvasBoxShadow::swap(QCanvasBoxShadow &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCanvasBoxShadow4swapERS_(
    QCanvasBoxShadow *self,
    QCanvasBoxShadow *other) {
  self->swap(*other);
}

//  bool operator==(const QCanvasBoxShadow &lhs, const QCanvasBoxShadow &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK16QCanvasBoxShadowS1_(
    const QCanvasBoxShadow *lhs,
    const QCanvasBoxShadow *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QCanvasBoxShadow &lhs, const QCanvasBoxShadow &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK16QCanvasBoxShadowS1_(
    const QCanvasBoxShadow *lhs,
    const QCanvasBoxShadow *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QCanvasBoxShadow::QCanvasBoxShadow(QCanvasBoxShadowPrivate *p)
extern "C" Q_DECL_EXPORT
QCanvasBoxShadow *ritual_ZN16QCanvasBoxShadowC1EP23QCanvasBoxShadowPrivate(
    QCanvasBoxShadowPrivate *p) {
  return new QCanvasBoxShadow(p);
}

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &operator<<(QDataStream &a0, const QCanvasBoxShadow &a1)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZlsR11QDataStreamRK16QCanvasBoxShadow(
    QDataStream *a0,
    const QCanvasBoxShadow *a1) {
  return &(operator<<(*a0, *a1));
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &operator>>(QDataStream &a0, QCanvasBoxShadow &a1)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZrsR11QDataStreamR16QCanvasBoxShadow(
    QDataStream *a0,
    QCanvasBoxShadow *a1) {
  return &(operator>>(*a0, *a1));
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug operator<<(QDebug a0, const QCanvasBoxShadow &a1)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRK16QCanvasBoxShadow(
    const QDebug *a0,
    const QCanvasBoxShadow *a1) {
  return new QDebug(operator<<(*a0, *a1));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QCanvasBoxShadow::detach()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCanvasBoxShadow6detachEv(QCanvasBoxShadow *self) {
  self->detach();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCanvasBoxShadow, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanvasBoxShadow() {
  return new QMetaType(QMetaType::fromType<QCanvasBoxShadow>());
}
