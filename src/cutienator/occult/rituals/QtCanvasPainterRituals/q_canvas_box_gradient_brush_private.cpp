//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcanvasgradient_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcanvasgradient_p.h>
#include <QtCanvasPainter/private/qcpaint_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qcolor.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/qcanvasgradient.h>
#include <QtCanvasPainter/private/qcanvasgradient_p.h>
#include <QtCanvasPainter/qcanvaslineargradient.h>
#include <QtCanvasPainter/qcanvasradialgradient.h>
#include <QtCanvasPainter/qcanvasconicalgradient.h>
#include <QtCanvasPainter/qcanvasboxgradient.h>
#include <QtCanvasPainter/qcanvasimage.h>
#include <QtCanvasPainter/qcanvaspainter.h>
#include <QtCanvasPainter/private/qcanvaspainter_p.h>
#include <QtCore/qdatastream.h>
#include <QtCore/qvariant.h>
#include <QtCore/qdebug.h>
#include <limits>
#include <QtGui/private/qtguiglobal_p.h> // for qpixellayout_p.h's QT_CONFIG(raster_fp) check
#include <QtGui/private/qpixellayout_p.h>
#include <QtCanvasPainter/qcanvasboxgradient.h>
#include <QtCanvasPainter/private/qcanvasgradient_p.h>
#include <QtCanvasPainter/private/qcanvaspainter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasboxgradient.cpp, line 54, as local:qcanvasboxgradient.cpp:DECONST
#define DECONST(d) const_cast<QCanvasBoxGradientBrushPrivate *>(d)

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasgradient.cpp, line 66, as local:qcanvasgradient.cpp:QCPAINTER_GRADIENT_SIZE
#define QCPAINTER_GRADIENT_SIZE 256

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasgradient.cpp, line 549, as _ZN27QCanvasGradientBrushPrivateC2EN12QCanvasBrush9BrushTypeE
inline QCanvasGradientBrushPrivate::QCanvasGradientBrushPrivate(QCanvasBrush::BrushType type)
    : QCanvasBrushPrivate(type)
    , imageId(0)
    , imageY(0.5)
    , dirty(DirtyFlag::All)
    , textureId(0)
{
}

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasgradient.cpp, line 376, as _ZNK27QCanvasGradientBrushPrivate6equalsERK19QCanvasBrushPrivate
inline bool QCanvasGradientBrushPrivate::equals(const QCanvasBrushPrivate &other) const noexcept
{
    Q_ASSERT(other.type == type);
    const auto &pd = static_cast<const QCanvasGradientBrushPrivate &>(other);

    if (!qCanvasGradientDataEquals(type, data, pd.data))
        return false;

    return gradientStops == pd.gradientStops
           && imageId == pd.imageId
           && imageY == pd.imageY;
}

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasboxgradient.cpp, line 185, as _ZNK30QCanvasBoxGradientBrushPrivate11createPaintEP14QCanvasPainter
inline QCPaint QCanvasBoxGradientBrushPrivate::createPaint(QCanvasPainter *painter) const
{
    auto *d = this;
    if (d->dirty) {
        if (d->gradientStops.size() == 0) {
            QColor icol = { 0, 0, 0, 0 };
            QColor ocol = { 0, 0, 0, 0 };
            // Note: Without stops, custom image might be used.
            createBoxGradient(icol, ocol, d->imageId);
        } else if (d->gradientStops.size() == 1) {
            QColor c = d->gradientStops.first().color;
            createBoxGradient(c, c, 0);
        } else if (d->gradientStops.size() == 2) {
            QColor ic = d->gradientStops.first().color;
            QColor oc = d->gradientStops.last().color;
            createBoxGradient(ic, oc, 0);
        } else {
            DECONST(d)->updateGradientTexture(painter);
            QColor col = { 255, 255, 255, 255 };
            createBoxGradient(col, col, d->textureId);
        }
        DECONST(d)->dirty = {};
    }
    if (d->paint.imageId > 0) {
        auto *painterPriv = QCanvasPainterPrivate::get(painter);
        painterPriv->markTextureIdUsed(d->paint.imageId);
    }
    return d->paint;
}

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasboxgradient.cpp, line 215, as _ZNK30QCanvasBoxGradientBrushPrivate17createBoxGradientE6QColorS0_i
inline void QCanvasBoxGradientBrushPrivate::createBoxGradient(QColor iColor, QColor oColor,
                                      int imageId) const
{
    auto *d = this;
    const auto dd = d->data.box;
    QCPaint &p = DECONST(d)->paint;
    p.brushType = BrushBoxGradient;
    p.transform = QTransform::fromTranslate(dd.x + (dd.width * 0.5), dd.y + (dd.height * 0.5));

    p.extent[0] = float(dd.width * 0.5);
    p.extent[1] = float(dd.height * 0.5);

    p.radius = float(qMin(dd.radius, qMin(dd.width, dd.height) * 0.5));
    constexpr qreal small = 0.0001;
    p.feather = float(qMax(small, dd.feather));
    if (imageId != 0) {
        // Multistop gradient
        p.imageId = imageId;
        p.innerColor.a = float(d->imageY);
    } else {
        // 2 stops gradient
        p.innerColor = { iColor.redF(), iColor.greenF(), iColor.blueF(), iColor.alphaF() };
        p.outerColor = { oColor.redF(), oColor.greenF(), oColor.blueF(), oColor.alphaF() };
        p.imageId = 0;
    }
}

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasgradient.cpp, line 559, as local:qcanvasgradient.cpp:toInt64
static constexpr qint64 toInt64(quint64 value) noexcept
{
    constexpr qint64 QINT64_MAX = std::numeric_limits<qint64>::max();
    if (value <= quint64(QINT64_MAX))
        return qint64(value);
    else
        return -qint64(~value) - 1;
}

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasgradient.cpp, line 585, as local:qcanvasgradient.cpp:gradientColorSpan
static void gradientColorSpan(quint32 *data, QRgb color1, QRgb color2, float offset1, float offset2) noexcept
{
    int s = offset1 * QCPAINTER_GRADIENT_SIZE;
    int e = offset2 * QCPAINTER_GRADIENT_SIZE;
    int d = e - s;
    if (d < 1)
        return;
    constexpr float m = 1.0f / 256;
    float a = qAlpha(color1) * m;
    float r = qRed(color1) * m;
    float g = qGreen(color1) * m;
    float b = qBlue(color1) * m;
    float da = (qAlpha(color2) * m - a) / d;
    float dr = (qRed(color2) * m - r) / d;
    float dg = (qGreen(color2) * m - g) / d;
    float db = (qBlue(color2) * m - b) / d;
    for (int i = 0; i < d; i++) {
        QRgb rgba = qRgba((r + i * dr) * 256,
                          (g + i * dg) * 256,
                          (b + i * db) * 256,
                          (a + i * da) * 256);
        data[s + i] = ARGB2RGBA(rgba);
    }
}

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasgradient.cpp, line 610, as _ZN27QCanvasGradientBrushPrivate21updateGradientTextureEP14QCanvasPainter
inline void QCanvasGradientBrushPrivate::updateGradientTexture(QCanvasPainter *painter)
{
    // If stops haven't changed, texture doesn't need changes
    if (!(dirty & QCanvasGradientBrushPrivate::DirtyFlag::Stops))
        return;

    const qint64 key = generateGradientKey();
    auto *painterPriv = QCanvasPainterPrivate::get(painter);
    if (painterPriv->m_imageTracker.contains(key)) {
        // Texture for the current stops is available in the cache
        textureId = painterPriv->m_imageTracker.image(key).id();
    } else {
        const int gradStops = gradientStops.size();
        Q_ASSERT(gradStops >= 3); // Only gets called for gradients with more stops
        quint32 data[QCPAINTER_GRADIENT_SIZE];
        for (int i = 0; i < (gradStops - 1); i++)
        {
            const auto &grad1 = gradientStops[i];
            const auto &grad2 = gradientStops[i + 1];
            // Premultipled alpha
            QRgb c1 = qPremultiply(grad1.color.rgba());
            QRgb c2 = qPremultiply(grad2.color.rgba());
            const float o1 = float(std::clamp(grad1.position, 0.0, 1.0));
            const float o2 = float(std::clamp(grad2.position, 0.0, 1.0));
            gradientColorSpan(data, c1, c2, o1, o2);
        }
        // Make the first & last pixels to contain the colors
        // of the first & last stops
        data[0] = ARGB2RGBA(qPremultiply(gradientStops.constFirst().color.rgba()));
        data[QCPAINTER_GRADIENT_SIZE - 1] = ARGB2RGBA(qPremultiply(gradientStops.constLast().color.rgba()));

        // Create image texture
        QImage gradientTexture = QImage((uchar*)data, QCPAINTER_GRADIENT_SIZE, 1, QImage::Format_RGBA8888_Premultiplied);
        QCanvasPainter::ImageFlags flags = {QCanvasPainter::ImageFlag::Premultiplied};
        textureId = painterPriv->getQCanvasImage(gradientTexture, flags, key).id();
    }
}

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasgradient.cpp, line 570, as _ZNK27QCanvasGradientBrushPrivate19generateGradientKeyEv
inline qint64 QCanvasGradientBrushPrivate::generateGradientKey() const
{
    quint64 id = 0;
    for (const auto &v : std::as_const(gradientStops)) {
        id += qHash(int(v.position * QCPAINTER_GRADIENT_SIZE))
              ^ qHash(v.color.rgba());
    }
    return toInt64(id);
}
//  -----------------------------------------------------------------------

//  A QCanvasBoxGradientBrushPrivate that Python can take functions over in. Every QCanvasBoxGradientBrushPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QCPaint * (*CuteQCanvasBoxGradientBrushPrivateCall0)(const void *, QCanvasPainter *, int *);
typedef void * (*CuteQCanvasBoxGradientBrushPrivateCall1)(const void *, int *);
typedef bool (*CuteQCanvasBoxGradientBrushPrivateCall2)(const void *, const QCanvasBrushPrivate *, int *);
class CuteQCanvasBoxGradientBrushPrivate : public QCanvasBoxGradientBrushPrivate {
public:
  using QCanvasBoxGradientBrushPrivate::QCanvasBoxGradientBrushPrivate;
  CuteQCanvasBoxGradientBrushPrivate(const QCanvasBoxGradientBrushPrivate & other) : QCanvasBoxGradientBrushPrivate(other) {}
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK19QCanvasBrushPrivate11createPaintEP14QCanvasPainter")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QCanvasBrushPrivate5cloneEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QCanvasBrushPrivate6equalsERKS_")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  QCPaint QCanvasBoxGradientBrushPrivate::createPaint(QCanvasPainter
  //      *painter) const
  QCPaint createPaint(QCanvasPainter *painter) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQCanvasBoxGradientBrushPrivateCall0 call = reinterpret_cast<CuteQCanvasBoxGradientBrushPrivateCall0>(taken[0]);
      const QCPaint * given = call(this, painter, &handled);
      if (handled && given) return *given;
    }
    return QCanvasBoxGradientBrushPrivate::createPaint(painter);
  }

  //  QCanvasBrushPrivate *QCanvasBoxGradientBrushPrivate::clone()
  QCanvasBrushPrivate *clone() override {
    if (taken[1]) {
      int handled = 0;
      CuteQCanvasBoxGradientBrushPrivateCall1 call = reinterpret_cast<CuteQCanvasBoxGradientBrushPrivateCall1>(taken[1]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QCanvasBrushPrivate *>(given);
    }
    return QCanvasBoxGradientBrushPrivate::clone();
  }

  //  bool QCanvasGradientBrushPrivate::equals(const QCanvasBrushPrivate
  //      &other) const
  bool equals(const QCanvasBrushPrivate &other) const noexcept override {
    if (taken[2]) {
      int handled = 0;
      CuteQCanvasBoxGradientBrushPrivateCall2 call = reinterpret_cast<CuteQCanvasBoxGradientBrushPrivateCall2>(taken[2]);
      bool given = call(this, &other, &handled);
      if (handled) return given;
    }
    return QCanvasGradientBrushPrivate::equals(other);
  }
};

//  QCPaint QCanvasBoxGradientBrushPrivate::createPaint(QCanvasPainter
//      *painter) const
extern "C" Q_DECL_EXPORT
QCPaint *ritual_ZNK30QCanvasBoxGradientBrushPrivate11createPaintEP14QCanvasPainter(
    const QCanvasBoxGradientBrushPrivate *self,
    QCanvasPainter *painter) {
  return new QCPaint(self->createPaint(painter));
}

//  void QCanvasBoxGradientBrushPrivate::createBoxGradient(QColor iColor,
//      QColor oColor, int imageId) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK30QCanvasBoxGradientBrushPrivate17createBoxGradientE6QColorS0_i(
    const QCanvasBoxGradientBrushPrivate *self,
    const QColor *iColor,
    const QColor *oColor,
    int imageId) {
  self->createBoxGradient(*iColor, *oColor, imageId);
}

//  QCanvasBrushPrivate *QCanvasBoxGradientBrushPrivate::clone()
extern "C" Q_DECL_EXPORT
QCanvasBrushPrivate *ritual_ZN30QCanvasBoxGradientBrushPrivate5cloneEv(
    QCanvasBoxGradientBrushPrivate *self) {
  return self->clone();
}

//  QCanvasBoxGradientBrushPrivate::~QCanvasBoxGradientBrushPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QCanvasBoxGradientBrushPrivateD1Ev(
    QCanvasBoxGradientBrushPrivate *self) {
  delete self;
}

//  a Python function taken by a CuteQCanvasBoxGradientBrushPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCanvasBoxGradientBrushPrivate(
    QCanvasBoxGradientBrushPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCanvasBoxGradientBrushPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QCanvasBoxGradientBrushPrivate::QCanvasBoxGradientBrushPrivate()
extern "C" Q_DECL_EXPORT
QCanvasBoxGradientBrushPrivate *ritual_ZN30QCanvasBoxGradientBrushPrivateC1Ev() {
  return new CuteQCanvasBoxGradientBrushPrivate();
}

//  QCanvasBoxGradientBrushPrivate::QCanvasBoxGradientBrushPrivate(const
//      QCanvasBoxGradientBrushPrivate &a0)
extern "C" Q_DECL_EXPORT
QCanvasBoxGradientBrushPrivate *ritual_ZN30QCanvasBoxGradientBrushPrivateC1ERKS_(
    const QCanvasBoxGradientBrushPrivate *a0) {
  return new CuteQCanvasBoxGradientBrushPrivate(*a0);
}

//  QCPaint QCanvasBoxGradientBrushPrivate::createPaint(QCanvasPainter
//      *painter) const
extern "C" Q_DECL_EXPORT
QCPaint *ritual_own_ZNK30QCanvasBoxGradientBrushPrivate11createPaintEP14QCanvasPainter(
    const QCanvasBoxGradientBrushPrivate *self,
    QCanvasPainter *painter) {
  return new QCPaint(
      self->QCanvasBoxGradientBrushPrivate::createPaint(
          painter));
}

//  QCanvasBrushPrivate *QCanvasBoxGradientBrushPrivate::clone()
extern "C" Q_DECL_EXPORT
QCanvasBrushPrivate *ritual_own_ZN30QCanvasBoxGradientBrushPrivate5cloneEv(
    QCanvasBoxGradientBrushPrivate *self) {
  return self->QCanvasBoxGradientBrushPrivate::clone();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCanvasBoxGradientBrushPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanvasBoxGradientBrushPrivate() {
  return new QMetaType(QMetaType::fromType<QCanvasBoxGradientBrushPrivate>());
}
