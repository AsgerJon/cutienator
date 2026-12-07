//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickcontext2dcommandbuffer_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_canvas)
#if QT_CONFIG(quick_canvas)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickcontext2dcommandbuffer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qbrush.h>
#include <QtGui/qimage.h>
#include <QtCore/qrect.h>
#include <QtGui/qcolor.h>
#include <QtGui/qtransform.h>
#include <QtGui/qpainterpath.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickcontext2d_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpen.h>
#include <QtCore/QRectF>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgadaptationlayer_p.h>
#include <QtQuick/private/qquickcanvasitem_p.h>
#include <QtQuick/private/qquickitem_p.h>
#include <QtQuick/private/qquickcanvascontext_p.h>
#include <QtQuick/private/qquickcontext2d_p.h>
#include <QtQuick/private/qquickcontext2dtexture_p.h>
#include <QtQuick/private/qsgadaptationlayer_p.h>
#include <QtQuick/qsgtextureprovider.h>
#include <QtQuick/private/qquickpixmap_p.h>
#include <QtGui/QGuiApplication>
#include <QtQuick/qsgtextureprovider.h>
#include <QtQml/qqmlinfo.h>
#include <QtQml/private/qqmlengine_p.h>
#include <QtCore/QBuffer>
#include <QtCore/QDir>
#include <QtCore/qdatetime.h>
#include <QtQml/private/qv4value_p.h>
#include <QtQml/private/qv4functionobject_p.h>
#include <QtQml/private/qv4scopedvalue_p.h>
#include <QtQml/private/qv4jscall_p.h>
#include <QtQml/private/qv4qobjectwrapper_p.h>
#include <QtQml/private/qjsvalue_p.h>
#include <QtQuick/private/qquickcontext2dcommandbuffer_p.h>
#include <QtQuick/private/qquickcanvasitem_p.h>
#include <QtQml/qqml.h>
#include <QtCore/QMutex>
#include <QtQuick/qsgtexture.h>
#include <QtGui/QPaintEngine>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/items/context2d/qquickcontext2dcommandbuffer.cpp, line 12, as local:qquickcontext2dcommandbuffer.cpp:HAS_SHADOW
#define HAS_SHADOW(offsetX, offsetY, blur, color) (color.isValid() && color.alpha() && (blur || offsetX || offsetY))

//  from ../qtdeclarative/src/quick/items/context2d/qquickcanvasitem.cpp, line 53, as _ZN18QQuickCanvasPixmapD1Ev
inline QQuickCanvasPixmap::~QQuickCanvasPixmap()
{
    delete m_pixmap;
}

//  from ../qtdeclarative/src/quick/items/context2d/qquickcontext2dcommandbuffer.cpp, line 437, as _ZN28QQuickContext2DCommandBufferC1Ev
inline QQuickContext2DCommandBuffer::QQuickContext2DCommandBuffer()
    : cmdIdx(0)
    , intIdx(0)
    , boolIdx(0)
    , realIdx(0)
    , rectIdx(0)
    , colorIdx(0)
    , matrixIdx(0)
    , brushIdx(0)
    , pathIdx(0)
    , imageIdx(0)
    , pixmapIdx(0)
{
    static bool registered = false;
    if (!registered) {
        qRegisterMetaType<QQuickContext2DCommandBuffer*>("QQuickContext2DCommandBuffer*");
        registered = true;
    }
}

//  from ../qtdeclarative/src/quick/items/context2d/qquickcontext2dcommandbuffer.cpp, line 458, as _ZN28QQuickContext2DCommandBufferD1Ev
inline QQuickContext2DCommandBuffer::~QQuickContext2DCommandBuffer()
{
}

//  from ../qtdeclarative/src/quick/items/context2d/qquickcontext2dcommandbuffer.cpp, line 478, as _ZN28QQuickContext2DCommandBuffer5resetEv
inline void QQuickContext2DCommandBuffer::reset()
{
    cmdIdx = 0;
    intIdx = 0;
    boolIdx = 0;
    realIdx = 0;
    rectIdx = 0;
    colorIdx = 0;
    matrixIdx = 0;
    brushIdx = 0;
    pathIdx = 0;
    imageIdx = 0;
    pixmapIdx = 0;
}

//  from ../qtdeclarative/src/quick/items/context2d/qquickcontext2dcommandbuffer.cpp, line 462, as _ZN28QQuickContext2DCommandBuffer5clearEv
inline void QQuickContext2DCommandBuffer::clear()
{
    commands.clear();
    ints.clear();
    bools.clear();
    reals.clear();
    rects.clear();
    colors.clear();
    matrixes.clear();
    brushes.clear();
    pathes.clear();
    images.clear();
    pixmaps.clear();
    reset();
}

//  from ../qtdeclarative/src/quick/items/context2d/qquickcontext2dcommandbuffer.cpp, line 148, as _ZN28QQuickContext2DCommandBuffer7makePenERKN15QQuickContext2D5StateE
inline QPen QQuickContext2DCommandBuffer::makePen(const QQuickContext2D::State& state)
{
    QPen pen;
    pen.setWidthF(state.lineWidth);
    pen.setCapStyle(state.lineCap);
    pen.setJoinStyle(state.lineJoin);
    pen.setMiterLimit(state.miterLimit);
    pen.setBrush(state.strokeStyle);
    if (!state.lineDash.isEmpty()) {
        pen.setDashPattern(state.lineDash);
    }
    pen.setDashOffset(state.lineDashOffset);
    return pen;
}

//  from ../qtdeclarative/src/quick/items/context2d/qquickcontext2dcommandbuffer.cpp, line 163, as _ZN28QQuickContext2DCommandBuffer15setPainterStateEP8QPainterRKN15QQuickContext2D5StateERK4QPen
inline void QQuickContext2DCommandBuffer::setPainterState(QPainter* p, const QQuickContext2D::State& state, const QPen& pen)
{
   p->setTransform(state.matrix * p->transform());

   if (pen != p->pen())
       p->setPen(pen);

   if (state.fillStyle != p->brush())
       p->setBrush(state.fillStyle);

   if (state.font != p->font())
       p->setFont(state.font);

   if (state.globalAlpha != p->opacity()) {
       p->setOpacity(state.globalAlpha);
   }

   if (state.globalCompositeOperation != p->compositionMode())
       p->setCompositionMode(state.globalCompositeOperation);

   p->setClipping(state.clip);
   if (state.clip)
       p->setClipPath(state.clipPath);
}
//  -----------------------------------------------------------------------

//  QQuickContext2DCommandBuffer::QQuickContext2DCommandBuffer()
extern "C" Q_DECL_EXPORT
QQuickContext2DCommandBuffer *ritual_ZN28QQuickContext2DCommandBufferC1Ev() {
  return new QQuickContext2DCommandBuffer();
}

//  QQuickContext2DCommandBuffer::~QQuickContext2DCommandBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickContext2DCommandBufferD1Ev(
    QQuickContext2DCommandBuffer *self) {
  delete self;
}

//  void QQuickContext2DCommandBuffer::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickContext2DCommandBuffer5resetEv(
    QQuickContext2DCommandBuffer *self) {
  self->reset();
}

//  void QQuickContext2DCommandBuffer::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickContext2DCommandBuffer5clearEv(
    QQuickContext2DCommandBuffer *self) {
  self->clear();
}

//  int QQuickContext2DCommandBuffer::size() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK28QQuickContext2DCommandBuffer4sizeEv(
    const QQuickContext2DCommandBuffer *self) {
  return self->size();
}

//  bool QQuickContext2DCommandBuffer::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK28QQuickContext2DCommandBuffer7isEmptyEv(
    const QQuickContext2DCommandBuffer *self) {
  return self->isEmpty();
}

//  bool QQuickContext2DCommandBuffer::hasNext() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK28QQuickContext2DCommandBuffer7hasNextEv(
    const QQuickContext2DCommandBuffer *self) {
  return self->hasNext();
}

//  QQuickContext2D::PaintCommand
//      QQuickContext2DCommandBuffer::takeNextCommand()
extern "C" Q_DECL_EXPORT
QQuickContext2D::PaintCommand ritual_ZN28QQuickContext2DCommandBuffer15takeNextCommandEv(
    QQuickContext2DCommandBuffer *self) {
  return self->takeNextCommand();
}

//  qreal QQuickContext2DCommandBuffer::takeGlobalAlpha()
extern "C" Q_DECL_EXPORT
qreal ritual_ZN28QQuickContext2DCommandBuffer15takeGlobalAlphaEv(
    QQuickContext2DCommandBuffer *self) {
  return self->takeGlobalAlpha();
}

//  QPainter::CompositionMode
//      QQuickContext2DCommandBuffer::takeGlobalCompositeOperation()
extern "C" Q_DECL_EXPORT
QPainter::CompositionMode ritual_ZN28QQuickContext2DCommandBuffer28takeGlobalCompositeOperationEv(
    QQuickContext2DCommandBuffer *self) {
  return self->takeGlobalCompositeOperation();
}

//  QBrush QQuickContext2DCommandBuffer::takeStrokeStyle()
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZN28QQuickContext2DCommandBuffer15takeStrokeStyleEv(
    QQuickContext2DCommandBuffer *self) {
  return new QBrush(self->takeStrokeStyle());
}

//  QBrush QQuickContext2DCommandBuffer::takeFillStyle()
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZN28QQuickContext2DCommandBuffer13takeFillStyleEv(
    QQuickContext2DCommandBuffer *self) {
  return new QBrush(self->takeFillStyle());
}

//  qreal QQuickContext2DCommandBuffer::takeLineWidth()
extern "C" Q_DECL_EXPORT
qreal ritual_ZN28QQuickContext2DCommandBuffer13takeLineWidthEv(
    QQuickContext2DCommandBuffer *self) {
  return self->takeLineWidth();
}

//  Qt::PenCapStyle QQuickContext2DCommandBuffer::takeLineCap()
extern "C" Q_DECL_EXPORT
Qt::PenCapStyle ritual_ZN28QQuickContext2DCommandBuffer11takeLineCapEv(
    QQuickContext2DCommandBuffer *self) {
  return self->takeLineCap();
}

//  Qt::PenJoinStyle QQuickContext2DCommandBuffer::takeLineJoin()
extern "C" Q_DECL_EXPORT
Qt::PenJoinStyle ritual_ZN28QQuickContext2DCommandBuffer12takeLineJoinEv(
    QQuickContext2DCommandBuffer *self) {
  return self->takeLineJoin();
}

//  qreal QQuickContext2DCommandBuffer::takeMiterLimit()
extern "C" Q_DECL_EXPORT
qreal ritual_ZN28QQuickContext2DCommandBuffer14takeMiterLimitEv(
    QQuickContext2DCommandBuffer *self) {
  return self->takeMiterLimit();
}

//  void QQuickContext2DCommandBuffer::setGlobalAlpha(qreal alpha)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickContext2DCommandBuffer14setGlobalAlphaEd(
    QQuickContext2DCommandBuffer *self,
    qreal alpha) {
  self->setGlobalAlpha(alpha);
}

//  void QQuickContext2DCommandBuffer::setGlobalCompositeOperation(QPainter::
//      CompositionMode cm)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickContext2DCommandBuffer27setGlobalCompositeOperationEN8QPainter15CompositionModeE(
    QQuickContext2DCommandBuffer *self,
    QPainter::CompositionMode cm) {
  self->setGlobalCompositeOperation(cm);
}

//  void QQuickContext2DCommandBuffer::setStrokeStyle(const QBrush &style,
//      bool repeatX, bool repeatY)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickContext2DCommandBuffer14setStrokeStyleERK6QBrushbb(
    QQuickContext2DCommandBuffer *self,
    const QBrush *style,
    bool repeatX,
    bool repeatY) {
  self->setStrokeStyle(*style, repeatX, repeatY);
}

//  void QQuickContext2DCommandBuffer::drawImage(const QImage &image, const
//      QRectF &sr, const QRectF &dr)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickContext2DCommandBuffer9drawImageERK6QImageRK6QRectFS5_(
    QQuickContext2DCommandBuffer *self,
    const QImage *image,
    const QRectF *sr,
    const QRectF *dr) {
  self->drawImage(*image, *sr, *dr);
}

//  void QQuickContext2DCommandBuffer::drawPixmap(QQmlRefPointer<QQuickCanvas
//      Pixmap> pixmap, const QRectF &sr, const QRectF &dr)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickContext2DCommandBuffer10drawPixmapE14QQmlRefPointerI18QQuickCanvasPixmapERK6QRectFS5_(
    QQuickContext2DCommandBuffer *self,
    const QQmlRefPointer<QQuickCanvasPixmap> *pixmap,
    const QRectF *sr,
    const QRectF *dr) {
  self->drawPixmap(*pixmap, *sr, *dr);
}

//  qreal QQuickContext2DCommandBuffer::takeShadowOffsetX()
extern "C" Q_DECL_EXPORT
qreal ritual_ZN28QQuickContext2DCommandBuffer17takeShadowOffsetXEv(
    QQuickContext2DCommandBuffer *self) {
  return self->takeShadowOffsetX();
}

//  qreal QQuickContext2DCommandBuffer::takeShadowOffsetY()
extern "C" Q_DECL_EXPORT
qreal ritual_ZN28QQuickContext2DCommandBuffer17takeShadowOffsetYEv(
    QQuickContext2DCommandBuffer *self) {
  return self->takeShadowOffsetY();
}

//  qreal QQuickContext2DCommandBuffer::takeShadowBlur()
extern "C" Q_DECL_EXPORT
qreal ritual_ZN28QQuickContext2DCommandBuffer14takeShadowBlurEv(
    QQuickContext2DCommandBuffer *self) {
  return self->takeShadowBlur();
}

//  QColor QQuickContext2DCommandBuffer::takeShadowColor()
extern "C" Q_DECL_EXPORT
QColor *ritual_ZN28QQuickContext2DCommandBuffer15takeShadowColorEv(
    QQuickContext2DCommandBuffer *self) {
  return new QColor(self->takeShadowColor());
}

//  void QQuickContext2DCommandBuffer::updateMatrix(const QTransform &matrix)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickContext2DCommandBuffer12updateMatrixERK10QTransform(
    QQuickContext2DCommandBuffer *self,
    const QTransform *matrix) {
  self->updateMatrix(*matrix);
}

//  void QQuickContext2DCommandBuffer::clearRect(const QRectF &r)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickContext2DCommandBuffer9clearRectERK6QRectF(
    QQuickContext2DCommandBuffer *self,
    const QRectF *r) {
  self->clearRect(*r);
}

//  void QQuickContext2DCommandBuffer::fillRect(const QRectF &r)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickContext2DCommandBuffer8fillRectERK6QRectF(
    QQuickContext2DCommandBuffer *self,
    const QRectF *r) {
  self->fillRect(*r);
}

//  void QQuickContext2DCommandBuffer::strokeRect(const QRectF &r)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickContext2DCommandBuffer10strokeRectERK6QRectF(
    QQuickContext2DCommandBuffer *self,
    const QRectF *r) {
  self->strokeRect(*r);
}

//  void QQuickContext2DCommandBuffer::fill(const QPainterPath &path)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickContext2DCommandBuffer4fillERK12QPainterPath(
    QQuickContext2DCommandBuffer *self,
    const QPainterPath *path) {
  self->fill(*path);
}

//  void QQuickContext2DCommandBuffer::stroke(const QPainterPath &path)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickContext2DCommandBuffer6strokeERK12QPainterPath(
    QQuickContext2DCommandBuffer *self,
    const QPainterPath *path) {
  self->stroke(*path);
}

//  void QQuickContext2DCommandBuffer::clip(bool enabled, const QPainterPath
//      &path)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickContext2DCommandBuffer4clipEbRK12QPainterPath(
    QQuickContext2DCommandBuffer *self,
    bool enabled,
    const QPainterPath *path) {
  self->clip(enabled, *path);
}

//  void QQuickContext2DCommandBuffer::setFillStyle(const QBrush &style, bool
//      repeatX, bool repeatY)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickContext2DCommandBuffer12setFillStyleERK6QBrushbb(
    QQuickContext2DCommandBuffer *self,
    const QBrush *style,
    bool repeatX,
    bool repeatY) {
  self->setFillStyle(*style, repeatX, repeatY);
}

//  void QQuickContext2DCommandBuffer::setLineWidth(qreal w)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickContext2DCommandBuffer12setLineWidthEd(
    QQuickContext2DCommandBuffer *self,
    qreal w) {
  self->setLineWidth(w);
}

//  void QQuickContext2DCommandBuffer::setLineCap(Qt::PenCapStyle cap)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickContext2DCommandBuffer10setLineCapEN2Qt11PenCapStyleE(
    QQuickContext2DCommandBuffer *self,
    Qt::PenCapStyle cap) {
  self->setLineCap(cap);
}

//  void QQuickContext2DCommandBuffer::setLineJoin(Qt::PenJoinStyle join)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickContext2DCommandBuffer11setLineJoinEN2Qt12PenJoinStyleE(
    QQuickContext2DCommandBuffer *self,
    Qt::PenJoinStyle join) {
  self->setLineJoin(join);
}

//  void QQuickContext2DCommandBuffer::setLineDash(const QList<qreal>
//      &pattern)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickContext2DCommandBuffer11setLineDashERK5QListIdE(
    QQuickContext2DCommandBuffer *self,
    const QList<qreal> *pattern) {
  self->setLineDash(*pattern);
}

//  void QQuickContext2DCommandBuffer::setLineDashOffset(qreal offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickContext2DCommandBuffer17setLineDashOffsetEd(
    QQuickContext2DCommandBuffer *self,
    qreal offset) {
  self->setLineDashOffset(offset);
}

//  void QQuickContext2DCommandBuffer::setMiterLimit(qreal limit)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickContext2DCommandBuffer13setMiterLimitEd(
    QQuickContext2DCommandBuffer *self,
    qreal limit) {
  self->setMiterLimit(limit);
}

//  void QQuickContext2DCommandBuffer::setShadowOffsetX(qreal x)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickContext2DCommandBuffer16setShadowOffsetXEd(
    QQuickContext2DCommandBuffer *self,
    qreal x) {
  self->setShadowOffsetX(x);
}

//  void QQuickContext2DCommandBuffer::setShadowOffsetY(qreal y)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickContext2DCommandBuffer16setShadowOffsetYEd(
    QQuickContext2DCommandBuffer *self,
    qreal y) {
  self->setShadowOffsetY(y);
}

//  void QQuickContext2DCommandBuffer::setShadowBlur(qreal b)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickContext2DCommandBuffer13setShadowBlurEd(
    QQuickContext2DCommandBuffer *self,
    qreal b) {
  self->setShadowBlur(b);
}

//  void QQuickContext2DCommandBuffer::setShadowColor(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickContext2DCommandBuffer14setShadowColorERK6QColor(
    QQuickContext2DCommandBuffer *self,
    const QColor *color) {
  self->setShadowColor(*color);
}

//  QTransform QQuickContext2DCommandBuffer::takeMatrix()
extern "C" Q_DECL_EXPORT
QTransform *ritual_ZN28QQuickContext2DCommandBuffer10takeMatrixEv(
    QQuickContext2DCommandBuffer *self) {
  return new QTransform(self->takeMatrix());
}

//  QRectF QQuickContext2DCommandBuffer::takeRect()
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZN28QQuickContext2DCommandBuffer8takeRectEv(
    QQuickContext2DCommandBuffer *self) {
  return new QRectF(self->takeRect());
}

//  QPainterPath QQuickContext2DCommandBuffer::takePath()
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_ZN28QQuickContext2DCommandBuffer8takePathEv(
    QQuickContext2DCommandBuffer *self) {
  return new QPainterPath(self->takePath());
}

//  const QImage &QQuickContext2DCommandBuffer::takeImage()
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN28QQuickContext2DCommandBuffer9takeImageEv(
    QQuickContext2DCommandBuffer *self) {
  return new QImage(self->takeImage());
}

//  QQmlRefPointer<QQuickCanvasPixmap>
//      QQuickContext2DCommandBuffer::takePixmap()
extern "C" Q_DECL_EXPORT
QQmlRefPointer<QQuickCanvasPixmap> *ritual_ZN28QQuickContext2DCommandBuffer10takePixmapEv(
    QQuickContext2DCommandBuffer *self) {
  return new QQmlRefPointer<QQuickCanvasPixmap>(self->takePixmap());
}

//  int QQuickContext2DCommandBuffer::takeInt()
extern "C" Q_DECL_EXPORT
int ritual_ZN28QQuickContext2DCommandBuffer7takeIntEv(
    QQuickContext2DCommandBuffer *self) {
  return self->takeInt();
}

//  bool QQuickContext2DCommandBuffer::takeBool()
extern "C" Q_DECL_EXPORT
bool ritual_ZN28QQuickContext2DCommandBuffer8takeBoolEv(
    QQuickContext2DCommandBuffer *self) {
  return self->takeBool();
}

//  qreal QQuickContext2DCommandBuffer::takeReal()
extern "C" Q_DECL_EXPORT
qreal ritual_ZN28QQuickContext2DCommandBuffer8takeRealEv(
    QQuickContext2DCommandBuffer *self) {
  return self->takeReal();
}

//  QColor QQuickContext2DCommandBuffer::takeColor()
extern "C" Q_DECL_EXPORT
QColor *ritual_ZN28QQuickContext2DCommandBuffer9takeColorEv(
    QQuickContext2DCommandBuffer *self) {
  return new QColor(self->takeColor());
}

//  QBrush QQuickContext2DCommandBuffer::takeBrush()
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZN28QQuickContext2DCommandBuffer9takeBrushEv(
    QQuickContext2DCommandBuffer *self) {
  return new QBrush(self->takeBrush());
}

//  QPen QQuickContext2DCommandBuffer::makePen(const QQuickContext2D::State
//      &state)
extern "C" Q_DECL_EXPORT
QPen *ritual_ZN28QQuickContext2DCommandBuffer7makePenERKN15QQuickContext2D5StateE(
    const QQuickContext2D::State *state) {
  return new QPen(QQuickContext2DCommandBuffer::makePen(*state));
}

//  void QQuickContext2DCommandBuffer::setPainterState(QPainter *painter,
//      const QQuickContext2D::State &state, const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickContext2DCommandBuffer15setPainterStateEP8QPainterRKN15QQuickContext2D5StateERK4QPen(
    QQuickContext2DCommandBuffer *self,
    QPainter *painter,
    const QQuickContext2D::State *state,
    const QPen *pen) {
  self->setPainterState(painter, *state, *pen);
}

//  a QQmlRefPointer<QQuickCanvasPixmap> a ritual of
//      QQuickContext2DCommandBuffer gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuickContext2DCommandBuffer__QQmlRefPointer_QQuickCanvasPixmap(
    QQmlRefPointer<QQuickCanvasPixmap> *self) {
  delete self;
}

#endif  // QT_CONFIG(quick_canvas)
#endif  // QT_CONFIG(quick_canvas)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_canvas)
#if QT_CONFIG(quick_canvas)
#include <QtCore/qlist.h>

//  reads the data member int QQuickContext2DCommandBuffer::cmdIdx
extern "C" Q_DECL_EXPORT
int ritual_get_28QQuickContext2DCommandBuffer6cmdIdx(
    QQuickContext2DCommandBuffer *self) {
  return self->cmdIdx;
}

//  writes the data member int QQuickContext2DCommandBuffer::cmdIdx
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickContext2DCommandBuffer6cmdIdx(
    QQuickContext2DCommandBuffer *self,
    int value) {
  self->cmdIdx = value;
}

//  reads the data member int QQuickContext2DCommandBuffer::intIdx
extern "C" Q_DECL_EXPORT
int ritual_get_28QQuickContext2DCommandBuffer6intIdx(
    QQuickContext2DCommandBuffer *self) {
  return self->intIdx;
}

//  writes the data member int QQuickContext2DCommandBuffer::intIdx
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickContext2DCommandBuffer6intIdx(
    QQuickContext2DCommandBuffer *self,
    int value) {
  self->intIdx = value;
}

//  reads the data member int QQuickContext2DCommandBuffer::boolIdx
extern "C" Q_DECL_EXPORT
int ritual_get_28QQuickContext2DCommandBuffer7boolIdx(
    QQuickContext2DCommandBuffer *self) {
  return self->boolIdx;
}

//  writes the data member int QQuickContext2DCommandBuffer::boolIdx
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickContext2DCommandBuffer7boolIdx(
    QQuickContext2DCommandBuffer *self,
    int value) {
  self->boolIdx = value;
}

//  reads the data member int QQuickContext2DCommandBuffer::realIdx
extern "C" Q_DECL_EXPORT
int ritual_get_28QQuickContext2DCommandBuffer7realIdx(
    QQuickContext2DCommandBuffer *self) {
  return self->realIdx;
}

//  writes the data member int QQuickContext2DCommandBuffer::realIdx
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickContext2DCommandBuffer7realIdx(
    QQuickContext2DCommandBuffer *self,
    int value) {
  self->realIdx = value;
}

//  reads the data member int QQuickContext2DCommandBuffer::rectIdx
extern "C" Q_DECL_EXPORT
int ritual_get_28QQuickContext2DCommandBuffer7rectIdx(
    QQuickContext2DCommandBuffer *self) {
  return self->rectIdx;
}

//  writes the data member int QQuickContext2DCommandBuffer::rectIdx
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickContext2DCommandBuffer7rectIdx(
    QQuickContext2DCommandBuffer *self,
    int value) {
  self->rectIdx = value;
}

//  reads the data member int QQuickContext2DCommandBuffer::colorIdx
extern "C" Q_DECL_EXPORT
int ritual_get_28QQuickContext2DCommandBuffer8colorIdx(
    QQuickContext2DCommandBuffer *self) {
  return self->colorIdx;
}

//  writes the data member int QQuickContext2DCommandBuffer::colorIdx
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickContext2DCommandBuffer8colorIdx(
    QQuickContext2DCommandBuffer *self,
    int value) {
  self->colorIdx = value;
}

//  reads the data member int QQuickContext2DCommandBuffer::matrixIdx
extern "C" Q_DECL_EXPORT
int ritual_get_28QQuickContext2DCommandBuffer9matrixIdx(
    QQuickContext2DCommandBuffer *self) {
  return self->matrixIdx;
}

//  writes the data member int QQuickContext2DCommandBuffer::matrixIdx
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickContext2DCommandBuffer9matrixIdx(
    QQuickContext2DCommandBuffer *self,
    int value) {
  self->matrixIdx = value;
}

//  reads the data member int QQuickContext2DCommandBuffer::brushIdx
extern "C" Q_DECL_EXPORT
int ritual_get_28QQuickContext2DCommandBuffer8brushIdx(
    QQuickContext2DCommandBuffer *self) {
  return self->brushIdx;
}

//  writes the data member int QQuickContext2DCommandBuffer::brushIdx
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickContext2DCommandBuffer8brushIdx(
    QQuickContext2DCommandBuffer *self,
    int value) {
  self->brushIdx = value;
}

//  reads the data member int QQuickContext2DCommandBuffer::pathIdx
extern "C" Q_DECL_EXPORT
int ritual_get_28QQuickContext2DCommandBuffer7pathIdx(
    QQuickContext2DCommandBuffer *self) {
  return self->pathIdx;
}

//  writes the data member int QQuickContext2DCommandBuffer::pathIdx
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickContext2DCommandBuffer7pathIdx(
    QQuickContext2DCommandBuffer *self,
    int value) {
  self->pathIdx = value;
}

//  reads the data member int QQuickContext2DCommandBuffer::imageIdx
extern "C" Q_DECL_EXPORT
int ritual_get_28QQuickContext2DCommandBuffer8imageIdx(
    QQuickContext2DCommandBuffer *self) {
  return self->imageIdx;
}

//  writes the data member int QQuickContext2DCommandBuffer::imageIdx
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickContext2DCommandBuffer8imageIdx(
    QQuickContext2DCommandBuffer *self,
    int value) {
  self->imageIdx = value;
}

//  reads the data member int QQuickContext2DCommandBuffer::pixmapIdx
extern "C" Q_DECL_EXPORT
int ritual_get_28QQuickContext2DCommandBuffer9pixmapIdx(
    QQuickContext2DCommandBuffer *self) {
  return self->pixmapIdx;
}

//  writes the data member int QQuickContext2DCommandBuffer::pixmapIdx
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickContext2DCommandBuffer9pixmapIdx(
    QQuickContext2DCommandBuffer *self,
    int value) {
  self->pixmapIdx = value;
}

//  reads the data member QList<QQuickContext2D::PaintCommand>
//      QQuickContext2DCommandBuffer::commands
extern "C" Q_DECL_EXPORT
QList<QQuickContext2D::PaintCommand> *ritual_get_28QQuickContext2DCommandBuffer8commands(
    QQuickContext2DCommandBuffer *self) {
  return &self->commands;
}

//  writes the data member QList<QQuickContext2D::PaintCommand>
//      QQuickContext2DCommandBuffer::commands
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickContext2DCommandBuffer8commands(
    QQuickContext2DCommandBuffer *self,
    const QList<QQuickContext2D::PaintCommand> *value) {
  self->commands = *value;
}

//  reads the data member QList<int> QQuickContext2DCommandBuffer::ints
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_28QQuickContext2DCommandBuffer4ints(
    QQuickContext2DCommandBuffer *self) {
  return &self->ints;
}

//  writes the data member QList<int> QQuickContext2DCommandBuffer::ints
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickContext2DCommandBuffer4ints(
    QQuickContext2DCommandBuffer *self,
    const QList<int> *value) {
  self->ints = *value;
}

//  reads the data member QList<bool> QQuickContext2DCommandBuffer::bools
extern "C" Q_DECL_EXPORT
QList<bool> *ritual_get_28QQuickContext2DCommandBuffer5bools(
    QQuickContext2DCommandBuffer *self) {
  return &self->bools;
}

//  writes the data member QList<bool> QQuickContext2DCommandBuffer::bools
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickContext2DCommandBuffer5bools(
    QQuickContext2DCommandBuffer *self,
    const QList<bool> *value) {
  self->bools = *value;
}

//  reads the data member QList<qreal> QQuickContext2DCommandBuffer::reals
extern "C" Q_DECL_EXPORT
QList<double> *ritual_get_28QQuickContext2DCommandBuffer5reals(
    QQuickContext2DCommandBuffer *self) {
  return &self->reals;
}

//  writes the data member QList<qreal> QQuickContext2DCommandBuffer::reals
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickContext2DCommandBuffer5reals(
    QQuickContext2DCommandBuffer *self,
    const QList<double> *value) {
  self->reals = *value;
}

//  reads the data member QList<QRectF> QQuickContext2DCommandBuffer::rects
extern "C" Q_DECL_EXPORT
QList<QRectF> *ritual_get_28QQuickContext2DCommandBuffer5rects(
    QQuickContext2DCommandBuffer *self) {
  return &self->rects;
}

//  writes the data member QList<QRectF> QQuickContext2DCommandBuffer::rects
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickContext2DCommandBuffer5rects(
    QQuickContext2DCommandBuffer *self,
    const QList<QRectF> *value) {
  self->rects = *value;
}

//  reads the data member QList<QColor> QQuickContext2DCommandBuffer::colors
extern "C" Q_DECL_EXPORT
QList<QColor> *ritual_get_28QQuickContext2DCommandBuffer6colors(
    QQuickContext2DCommandBuffer *self) {
  return &self->colors;
}

//  writes the data member QList<QColor> QQuickContext2DCommandBuffer::colors
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickContext2DCommandBuffer6colors(
    QQuickContext2DCommandBuffer *self,
    const QList<QColor> *value) {
  self->colors = *value;
}

//  reads the data member QList<QTransform>
//      QQuickContext2DCommandBuffer::matrixes
extern "C" Q_DECL_EXPORT
QList<QTransform> *ritual_get_28QQuickContext2DCommandBuffer8matrixes(
    QQuickContext2DCommandBuffer *self) {
  return &self->matrixes;
}

//  writes the data member QList<QTransform>
//      QQuickContext2DCommandBuffer::matrixes
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickContext2DCommandBuffer8matrixes(
    QQuickContext2DCommandBuffer *self,
    const QList<QTransform> *value) {
  self->matrixes = *value;
}

//  reads the data member QList<QBrush> QQuickContext2DCommandBuffer::brushes
extern "C" Q_DECL_EXPORT
QList<QBrush> *ritual_get_28QQuickContext2DCommandBuffer7brushes(
    QQuickContext2DCommandBuffer *self) {
  return &self->brushes;
}

//  writes the data member QList<QBrush>
//      QQuickContext2DCommandBuffer::brushes
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickContext2DCommandBuffer7brushes(
    QQuickContext2DCommandBuffer *self,
    const QList<QBrush> *value) {
  self->brushes = *value;
}

//  reads the data member QList<QPainterPath>
//      QQuickContext2DCommandBuffer::pathes
extern "C" Q_DECL_EXPORT
QList<QPainterPath> *ritual_get_28QQuickContext2DCommandBuffer6pathes(
    QQuickContext2DCommandBuffer *self) {
  return &self->pathes;
}

//  writes the data member QList<QPainterPath>
//      QQuickContext2DCommandBuffer::pathes
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickContext2DCommandBuffer6pathes(
    QQuickContext2DCommandBuffer *self,
    const QList<QPainterPath> *value) {
  self->pathes = *value;
}

//  reads the data member QList<QImage> QQuickContext2DCommandBuffer::images
extern "C" Q_DECL_EXPORT
QList<QImage> *ritual_get_28QQuickContext2DCommandBuffer6images(
    QQuickContext2DCommandBuffer *self) {
  return &self->images;
}

//  writes the data member QList<QImage> QQuickContext2DCommandBuffer::images
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickContext2DCommandBuffer6images(
    QQuickContext2DCommandBuffer *self,
    const QList<QImage> *value) {
  self->images = *value;
}

#endif  // QT_CONFIG(quick_canvas)
#endif  // QT_CONFIG(quick_canvas)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_canvas)
#if QT_CONFIG(quick_canvas)

//  the QMetaType of QQuickContext2DCommandBuffer, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickContext2DCommandBuffer() {
  return new QMetaType(QMetaType::fromType<QQuickContext2DCommandBuffer>());
}

#endif  // QT_CONFIG(quick_canvas)
#endif  // QT_CONFIG(quick_canvas)
