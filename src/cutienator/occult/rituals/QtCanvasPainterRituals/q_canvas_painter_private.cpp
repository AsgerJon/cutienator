//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcanvaspainter_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcanvaspainter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qimage.h>
#include <QtCanvasPainter/qcanvasimage.h>
#include <QtCanvasPainter/qcanvasoffscreencanvas.h>
#include <QtCore/qrect.h>
#include <QtGui/qtransform.h>
#include <QtGui/qfont.h>
#include <QtCore/qstring.h>
#include <QtCanvasPainter/qcanvasboxshadow.h>
#include <QtCore/qlist.h>

//  QCanvasPainterPrivate::QCanvasPainterPrivate()
extern "C" Q_DECL_EXPORT
QCanvasPainterPrivate *ritual_ZN21QCanvasPainterPrivateC1Ev() {
  return new QCanvasPainterPrivate();
}

//  QCanvasPainterPrivate::~QCanvasPainterPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanvasPainterPrivateD1Ev(QCanvasPainterPrivate *self) {
  delete self;
}

//  QCPainterEngine *QCanvasPainterPrivate::engine() const
extern "C" Q_DECL_EXPORT
QCPainterEngine *ritual_ZNK21QCanvasPainterPrivate6engineEv(
    const QCanvasPainterPrivate *self) {
  return self->engine();
}

//  QCanvasPainterPrivate *QCanvasPainterPrivate::get(QCanvasPainter
//      *painter)
extern "C" Q_DECL_EXPORT
QCanvasPainterPrivate *ritual_ZN21QCanvasPainterPrivate3getEP14QCanvasPainter(
    QCanvasPainter *painter) {
  return QCanvasPainterPrivate::get(painter);
}

//  const QCanvasPainterPrivate *QCanvasPainterPrivate::get(const
//      QCanvasPainter *painter)
extern "C" Q_DECL_EXPORT
const QCanvasPainterPrivate *ritual_ZN21QCanvasPainterPrivate3getEPK14QCanvasPainter(
    const QCanvasPainter *painter) {
  return QCanvasPainterPrivate::get(painter);
}

//  qint64 QCanvasPainterPrivate::generateImageKey(const QImage &image,
//      QCanvasPainter::ImageFlags flags) const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK21QCanvasPainterPrivate16generateImageKeyERK6QImage6QFlagsIN14QCanvasPainter9ImageFlagEE(
    const QCanvasPainterPrivate *self,
    const QImage *image,
    int flags) {
  return self->generateImageKey(
      *image,
      QFlags<QCanvasPainter::ImageFlag>::fromInt(flags));
}

//  QCanvasImage QCanvasPainterPrivate::getQCanvasImage(const QImage &image,
//      QCanvasPainter::ImageFlags flags, qint64 imageKey)
extern "C" Q_DECL_EXPORT
QCanvasImage *ritual_ZN21QCanvasPainterPrivate15getQCanvasImageERK6QImage6QFlagsIN14QCanvasPainter9ImageFlagEEx(
    QCanvasPainterPrivate *self,
    const QImage *image,
    int flags,
    qint64 imageKey) {
  return new QCanvasImage(
      self->getQCanvasImage(
          *image,
          QFlags<QCanvasPainter::ImageFlag>::fromInt(flags),
          imageKey));
}

//  QCanvasImage QCanvasPainterPrivate::getQCanvasImage(QRhiTexture *texture,
//      QCanvasPainter::ImageFlags flags)
extern "C" Q_DECL_EXPORT
QCanvasImage *ritual_ZN21QCanvasPainterPrivate15getQCanvasImageEP11QRhiTexture6QFlagsIN14QCanvasPainter9ImageFlagEE(
    QCanvasPainterPrivate *self,
    QRhiTexture *texture,
    int flags) {
  return new QCanvasImage(
      self->getQCanvasImage(
          texture,
          QFlags<QCanvasPainter::ImageFlag>::fromInt(flags)));
}

//  QCanvasImage QCanvasPainterPrivate::getQCanvasImage(const
//      QCanvasOffscreenCanvas &canvas, QCanvasPainter::ImageFlags flags)
extern "C" Q_DECL_EXPORT
QCanvasImage *ritual_ZN21QCanvasPainterPrivate15getQCanvasImageERK22QCanvasOffscreenCanvas6QFlagsIN14QCanvasPainter9ImageFlagEE(
    QCanvasPainterPrivate *self,
    const QCanvasOffscreenCanvas *canvas,
    int flags) {
  return new QCanvasImage(
      self->getQCanvasImage(
          *canvas,
          QFlags<QCanvasPainter::ImageFlag>::fromInt(flags)));
}

//  void QCanvasPainterPrivate::handleCleanupTextures()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanvasPainterPrivate21handleCleanupTexturesEv(
    QCanvasPainterPrivate *self) {
  self->handleCleanupTextures();
}

//  void QCanvasPainterPrivate::clearTextureCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanvasPainterPrivate17clearTextureCacheEv(
    QCanvasPainterPrivate *self) {
  self->clearTextureCache();
}

//  void QCanvasPainterPrivate::markTextureIdUsed(int imageId)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanvasPainterPrivate17markTextureIdUsedEi(
    QCanvasPainterPrivate *self,
    int imageId) {
  self->markTextureIdUsed(imageId);
}

//  void QCanvasPainterPrivate::setStencilClip(const QList<QRectF> &rects)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanvasPainterPrivate14setStencilClipERK5QListI6QRectFE(
    QCanvasPainterPrivate *self,
    const QList<QRectF> *rects) {
  self->setStencilClip(*rects);
}

//  void QCanvasPainterPrivate::setStencilClip(const QVectorPath &clipPath)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanvasPainterPrivate14setStencilClipERK11QVectorPath(
    QCanvasPainterPrivate *self,
    const QVectorPath *clipPath) {
  self->setStencilClip(*clipPath);
}

//  void QCanvasPainterPrivate::setBrushTransform(const QTransform
//      &transform)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanvasPainterPrivate17setBrushTransformERK10QTransform(
    QCanvasPainterPrivate *self,
    const QTransform *transform) {
  self->setBrushTransform(*transform);
}

//  void QCanvasPainterPrivate::setFont(const QFont &font)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanvasPainterPrivate7setFontERK5QFont(
    QCanvasPainterPrivate *self,
    const QFont *font) {
  self->setFont(*font);
}

//  void QCanvasPainterPrivate::fillText(const QString &text, qreal x, qreal
//      y, qreal maxWidth)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanvasPainterPrivate8fillTextERK7QStringddd(
    QCanvasPainterPrivate *self,
    const QString *text,
    qreal x,
    qreal y,
    qreal maxWidth) {
  self->fillText(*text, x, y, maxWidth);
}

//  void QCanvasPainterPrivate::fillText(const QString &text, const QRectF
//      &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanvasPainterPrivate8fillTextERK7QStringRK6QRectF(
    QCanvasPainterPrivate *self,
    const QString *text,
    const QRectF *rect) {
  self->fillText(*text, *rect);
}

//  void QCanvasPainterPrivate::fillShapedText(QFontEngine *fontEngine, const
//      quint32 *glyphIndexes, const QFixedPoint *glyphPositions, int
//      glyphCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanvasPainterPrivate14fillShapedTextEP11QFontEnginePKjPK11QFixedPointi(
    QCanvasPainterPrivate *self,
    QFontEngine *fontEngine,
    const quint32 *glyphIndexes,
    const QFixedPoint *glyphPositions,
    int glyphCount) {
  self->fillShapedText(fontEngine, glyphIndexes, glyphPositions, glyphCount);
}

//  QRectF QCanvasPainterPrivate::textBoundingBox(const QString &text, qreal
//      x, qreal y, qreal maxWidth) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK21QCanvasPainterPrivate15textBoundingBoxERK7QStringddd(
    const QCanvasPainterPrivate *self,
    const QString *text,
    qreal x,
    qreal y,
    qreal maxWidth) {
  return new QRectF(self->textBoundingBox(*text, x, y, maxWidth));
}

//  QRectF QCanvasPainterPrivate::textBoundingBox(const QString &text, const
//      QRectF &rect) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK21QCanvasPainterPrivate15textBoundingBoxERK7QStringRK6QRectF(
    const QCanvasPainterPrivate *self,
    const QString *text,
    const QRectF *rect) {
  return new QRectF(self->textBoundingBox(*text, *rect));
}

//  void QCanvasPainterPrivate::drawBoxShadow(QCanvasPainter *painter, const
//      QCanvasBoxShadow &shadow)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanvasPainterPrivate13drawBoxShadowEP14QCanvasPainterRK16QCanvasBoxShadow(
    QCanvasPainterPrivate *self,
    QCanvasPainter *painter,
    const QCanvasBoxShadow *shadow) {
  self->drawBoxShadow(painter, *shadow);
}

//  void QCanvasPainterPrivate::setAntialiasingEnabled(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanvasPainterPrivate22setAntialiasingEnabledEb(
    QCanvasPainterPrivate *self,
    bool enabled) {
  self->setAntialiasingEnabled(enabled);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/QtGui>
#include <QtGui/private/qfixed_p.h>

//  void QCanvasPainterPrivate::fillShapedText(QFontEngine *fontEngine, const
//      quint32 *glyphIndexes, const QList<QFixedPoint> &glyphPositions)
extern "C" Q_DECL_EXPORT
void ritual_listed_ZN21QCanvasPainterPrivate14fillShapedTextEP11QFontEnginePKjPK11QFixedPointi(
    QCanvasPainterPrivate *self,
    QFontEngine *fontEngine,
    const quint32 *glyphIndexes,
    const QList<QFixedPoint> *glyphPositions) {
  self->fillShapedText(
      fontEngine,
      glyphIndexes,
      glyphPositions->constData(), int(glyphPositions->size()));
}

//  reads the data member QCanvasImageTracker
//      QCanvasPainterPrivate::m_imageTracker
extern "C" Q_DECL_EXPORT
QCanvasImageTracker *ritual_get_21QCanvasPainterPrivate14m_imageTracker(
    QCanvasPainterPrivate *self) {
  return &self->m_imageTracker;
}

//  writes the data member QCanvasImageTracker
//      QCanvasPainterPrivate::m_imageTracker
extern "C" Q_DECL_EXPORT
void ritual_set_21QCanvasPainterPrivate14m_imageTracker(
    QCanvasPainterPrivate *self,
    const QCanvasImageTracker *value) {
  self->m_imageTracker = *value;
}

//  reads the data member QCPainterRhiRenderer *
//      QCanvasPainterPrivate::m_renderer
extern "C" Q_DECL_EXPORT
QCPainterRhiRenderer *ritual_get_21QCanvasPainterPrivate10m_renderer(
    QCanvasPainterPrivate *self) {
  return self->m_renderer;
}

//  writes the data member QCPainterRhiRenderer *
//      QCanvasPainterPrivate::m_renderer
extern "C" Q_DECL_EXPORT
void ritual_set_21QCanvasPainterPrivate10m_renderer(
    QCanvasPainterPrivate *self,
    QCPainterRhiRenderer *value) {
  self->m_renderer = value;
}

//  reads the data member int QCanvasPainterPrivate::m_maxTextures
extern "C" Q_DECL_EXPORT
int ritual_get_21QCanvasPainterPrivate13m_maxTextures(
    QCanvasPainterPrivate *self) {
  return self->m_maxTextures;
}

//  writes the data member int QCanvasPainterPrivate::m_maxTextures
extern "C" Q_DECL_EXPORT
void ritual_set_21QCanvasPainterPrivate13m_maxTextures(
    QCanvasPainterPrivate *self,
    int value) {
  self->m_maxTextures = value;
}

//  reads the data member bool QCanvasPainterPrivate::m_trackingDisabled
extern "C" Q_DECL_EXPORT
bool ritual_get_21QCanvasPainterPrivate18m_trackingDisabled(
    QCanvasPainterPrivate *self) {
  return self->m_trackingDisabled;
}

//  writes the data member bool QCanvasPainterPrivate::m_trackingDisabled
extern "C" Q_DECL_EXPORT
void ritual_set_21QCanvasPainterPrivate18m_trackingDisabled(
    QCanvasPainterPrivate *self,
    bool value) {
  self->m_trackingDisabled = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QHash<quint64, QCanvasImage>
//      QCanvasPainterPrivate::m_nativeTextureCache
extern "C" Q_DECL_EXPORT
QHash<unsigned long long, QCanvasImage> *ritual_get_21QCanvasPainterPrivate20m_nativeTextureCache(
    QCanvasPainterPrivate *self) {
  return &self->m_nativeTextureCache;
}

//  writes the data member QHash<quint64, QCanvasImage>
//      QCanvasPainterPrivate::m_nativeTextureCache
extern "C" Q_DECL_EXPORT
void ritual_set_21QCanvasPainterPrivate20m_nativeTextureCache(
    QCanvasPainterPrivate *self,
    const QHash<unsigned long long, QCanvasImage> *value) {
  self->m_nativeTextureCache = *value;
}

//  reads the data member QSet<int>
//      QCanvasPainterPrivate::m_pendingNativeTextureDelete
extern "C" Q_DECL_EXPORT
QSet<int> *ritual_get_21QCanvasPainterPrivate28m_pendingNativeTextureDelete(
    QCanvasPainterPrivate *self) {
  return &self->m_pendingNativeTextureDelete;
}

//  writes the data member QSet<int>
//      QCanvasPainterPrivate::m_pendingNativeTextureDelete
extern "C" Q_DECL_EXPORT
void ritual_set_21QCanvasPainterPrivate28m_pendingNativeTextureDelete(
    QCanvasPainterPrivate *self,
    const QSet<int> *value) {
  self->m_pendingNativeTextureDelete = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCanvasPainterPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanvasPainterPrivate() {
  return new QMetaType(QMetaType::fromType<QCanvasPainterPrivate>());
}
