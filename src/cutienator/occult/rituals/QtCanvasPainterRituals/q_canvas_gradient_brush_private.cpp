//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcanvasgradient_p.h, Qt
//  6.12.0. Edited by hand on 2026-11-25: added by hand, instances of
//  templates of the class: 4. Kept as it is when the generator runs again.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcanvasgradient_p.h>
#include <QtCanvasPainter/private/qcpaint_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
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
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasgradient.cpp, line 66, as local:qcanvasgradient.cpp:QCPAINTER_GRADIENT_SIZE
#define QCPAINTER_GRADIENT_SIZE 256

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasgradient.cpp, line 559, as local:qcanvasgradient.cpp:toInt64
static constexpr qint64 toInt64(quint64 value) noexcept
{
    constexpr qint64 QINT64_MAX = std::numeric_limits<qint64>::max();
    if (value <= quint64(QINT64_MAX))
        return qint64(value);
    else
        return -qint64(~value) - 1;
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

//  A QCanvasGradientBrushPrivate that Python can take functions over in. Every QCanvasGradientBrushPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQCanvasGradientBrushPrivateCall0)(const void *, const QCanvasBrushPrivate *, int *);
typedef void * (*CuteQCanvasGradientBrushPrivateCall1)(const void *, int *);
typedef const QCPaint * (*CuteQCanvasGradientBrushPrivateCall2)(const void *, QCanvasPainter *, int *);
class CuteQCanvasGradientBrushPrivate : public QCanvasGradientBrushPrivate {
public:
  using QCanvasGradientBrushPrivate::QCanvasGradientBrushPrivate;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK19QCanvasBrushPrivate6equalsERKS_")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QCanvasBrushPrivate5cloneEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QCanvasBrushPrivate11createPaintEP14QCanvasPainter")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  bool QCanvasGradientBrushPrivate::equals(const QCanvasBrushPrivate
  //      &other) const
  bool equals(const QCanvasBrushPrivate &other) const noexcept override {
    if (taken[0]) {
      int handled = 0;
      CuteQCanvasGradientBrushPrivateCall0 call = reinterpret_cast<CuteQCanvasGradientBrushPrivateCall0>(taken[0]);
      bool given = call(this, &other, &handled);
      if (handled) return given;
    }
    return QCanvasGradientBrushPrivate::equals(other);
  }

  //  QCanvasBrushPrivate *QCanvasBrushPrivate::clone()
  QCanvasBrushPrivate *clone() override {
    if (taken[1]) {
      int handled = 0;
      CuteQCanvasGradientBrushPrivateCall1 call = reinterpret_cast<CuteQCanvasGradientBrushPrivateCall1>(taken[1]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QCanvasBrushPrivate *>(given);
    }
    return nullptr;
  }

  //  QCPaint QCanvasBrushPrivate::createPaint(QCanvasPainter *painter)
  //      const
  QCPaint createPaint(QCanvasPainter *painter) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQCanvasGradientBrushPrivateCall2 call = reinterpret_cast<CuteQCanvasGradientBrushPrivateCall2>(taken[2]);
      const QCPaint * given = call(this, painter, &handled);
      if (handled && given) return *given;
    }
    return QCPaint();
  }
};

//  bool QCanvasGradientBrushPrivate::equals(const QCanvasBrushPrivate
//      &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK27QCanvasGradientBrushPrivate6equalsERK19QCanvasBrushPrivate(
    const QCanvasGradientBrushPrivate *self,
    const QCanvasBrushPrivate *other) {
  return self->equals(*other);
}

//  qint64 QCanvasGradientBrushPrivate::generateGradientKey() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK27QCanvasGradientBrushPrivate19generateGradientKeyEv(
    const QCanvasGradientBrushPrivate *self) {
  return self->generateGradientKey();
}

//  const QCanvasGradientBrushPrivate *QCanvasGradientBrushPrivate::get(const
//      QCanvasGradient &gradient)
extern "C" Q_DECL_EXPORT
const QCanvasGradientBrushPrivate *ritual_ZN27QCanvasGradientBrushPrivate3getERK15QCanvasGradient(
    const QCanvasGradient *gradient) {
  return QCanvasGradientBrushPrivate::get(*gradient);
}

//  QCanvasGradientBrushPrivate
//      *QCanvasGradientBrushPrivate::get(QCanvasGradient &gradient)
extern "C" Q_DECL_EXPORT
QCanvasGradientBrushPrivate *ritual_ZN27QCanvasGradientBrushPrivate3getER15QCanvasGradient(
    QCanvasGradient *gradient) {
  return QCanvasGradientBrushPrivate::get(*gradient);
}

//  a Python function taken by a CuteQCanvasGradientBrushPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCanvasGradientBrushPrivate(
    QCanvasGradientBrushPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCanvasGradientBrushPrivate *>(self)->take(key, call);
}

//  QCanvasLinearGradient
//      QCanvasGradientBrushPrivate::create<QCanvasLinearGradient>(const
//      QCanvasBrush &brush)
extern "C" Q_DECL_EXPORT
QCanvasLinearGradient * ritual_ZN27QCanvasGradientBrushPrivate6createI21QCanvasLinearGradientEET_RK12QCanvasBrush(
    const QCanvasBrush *brush) {
  return new QCanvasLinearGradient(QCanvasGradientBrushPrivate::create<QCanvasLinearGradient>(*brush));
}

//  QCanvasRadialGradient
//      QCanvasGradientBrushPrivate::create<QCanvasRadialGradient>(const
//      QCanvasBrush &brush)
extern "C" Q_DECL_EXPORT
QCanvasRadialGradient * ritual_ZN27QCanvasGradientBrushPrivate6createI21QCanvasRadialGradientEET_RK12QCanvasBrush(
    const QCanvasBrush *brush) {
  return new QCanvasRadialGradient(QCanvasGradientBrushPrivate::create<QCanvasRadialGradient>(*brush));
}

//  QCanvasConicalGradient
//      QCanvasGradientBrushPrivate::create<QCanvasConicalGradient>(const
//      QCanvasBrush &brush)
extern "C" Q_DECL_EXPORT
QCanvasConicalGradient * ritual_ZN27QCanvasGradientBrushPrivate6createI22QCanvasConicalGradientEET_RK12QCanvasBrush(
    const QCanvasBrush *brush) {
  return new QCanvasConicalGradient(QCanvasGradientBrushPrivate::create<QCanvasConicalGradient>(*brush));
}

//  QCanvasBoxGradient
//      QCanvasGradientBrushPrivate::create<QCanvasBoxGradient>(const
//      QCanvasBrush &brush)
extern "C" Q_DECL_EXPORT
QCanvasBoxGradient * ritual_ZN27QCanvasGradientBrushPrivate6createI18QCanvasBoxGradientEET_RK12QCanvasBrush(
    const QCanvasBrush *brush) {
  return new QCanvasBoxGradient(QCanvasGradientBrushPrivate::create<QCanvasBoxGradient>(*brush));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member QCanvasGradientStops
//      QCanvasGradientBrushPrivate::gradientStops
extern "C" Q_DECL_EXPORT
QList<QCanvasGradientStop> *ritual_get_27QCanvasGradientBrushPrivate13gradientStops(
    QCanvasGradientBrushPrivate *self) {
  return &self->gradientStops;
}

//  writes the data member QCanvasGradientStops
//      QCanvasGradientBrushPrivate::gradientStops
extern "C" Q_DECL_EXPORT
void ritual_set_27QCanvasGradientBrushPrivate13gradientStops(
    QCanvasGradientBrushPrivate *self,
    const QList<QCanvasGradientStop> *value) {
  self->gradientStops = *value;
}

//  reads the data member QCanvasGradientData
//      QCanvasGradientBrushPrivate::data
extern "C" Q_DECL_EXPORT
QCanvasGradientBrushPrivate::QCanvasGradientData *ritual_get_27QCanvasGradientBrushPrivate4data(
    QCanvasGradientBrushPrivate *self) {
  return &self->data;
}

//  writes the data member QCanvasGradientData
//      QCanvasGradientBrushPrivate::data
extern "C" Q_DECL_EXPORT
void ritual_set_27QCanvasGradientBrushPrivate4data(
    QCanvasGradientBrushPrivate *self,
    const QCanvasGradientBrushPrivate::QCanvasGradientData *value) {
  self->data = *value;
}

//  reads the data member int QCanvasGradientBrushPrivate::imageId
extern "C" Q_DECL_EXPORT
int ritual_get_27QCanvasGradientBrushPrivate7imageId(
    QCanvasGradientBrushPrivate *self) {
  return self->imageId;
}

//  writes the data member int QCanvasGradientBrushPrivate::imageId
extern "C" Q_DECL_EXPORT
void ritual_set_27QCanvasGradientBrushPrivate7imageId(
    QCanvasGradientBrushPrivate *self,
    int value) {
  self->imageId = value;
}

//  reads the data member qreal QCanvasGradientBrushPrivate::imageY
extern "C" Q_DECL_EXPORT
qreal ritual_get_27QCanvasGradientBrushPrivate6imageY(
    QCanvasGradientBrushPrivate *self) {
  return self->imageY;
}

//  writes the data member qreal QCanvasGradientBrushPrivate::imageY
extern "C" Q_DECL_EXPORT
void ritual_set_27QCanvasGradientBrushPrivate6imageY(
    QCanvasGradientBrushPrivate *self,
    qreal value) {
  self->imageY = value;
}

//  reads the data member QCPaint QCanvasGradientBrushPrivate::paint
extern "C" Q_DECL_EXPORT
QCPaint *ritual_get_27QCanvasGradientBrushPrivate5paint(
    QCanvasGradientBrushPrivate *self) {
  return &self->paint;
}

//  writes the data member QCPaint QCanvasGradientBrushPrivate::paint
extern "C" Q_DECL_EXPORT
void ritual_set_27QCanvasGradientBrushPrivate5paint(
    QCanvasGradientBrushPrivate *self,
    const QCPaint *value) {
  self->paint = *value;
}

//  reads the data member DirtyFlags QCanvasGradientBrushPrivate::dirty
extern "C" Q_DECL_EXPORT
int ritual_get_27QCanvasGradientBrushPrivate5dirty(
    QCanvasGradientBrushPrivate *self) {
  return static_cast<int>(self->dirty.toInt());
}

//  writes the data member DirtyFlags QCanvasGradientBrushPrivate::dirty
extern "C" Q_DECL_EXPORT
void ritual_set_27QCanvasGradientBrushPrivate5dirty(
    QCanvasGradientBrushPrivate *self,
    int value) {
  self->dirty = QFlags<QCanvasGradientBrushPrivate::DirtyFlag>::fromInt(value);
}

//  reads the data member int QCanvasGradientBrushPrivate::textureId
extern "C" Q_DECL_EXPORT
int ritual_get_27QCanvasGradientBrushPrivate9textureId(
    QCanvasGradientBrushPrivate *self) {
  return self->textureId;
}

//  writes the data member int QCanvasGradientBrushPrivate::textureId
extern "C" Q_DECL_EXPORT
void ritual_set_27QCanvasGradientBrushPrivate9textureId(
    QCanvasGradientBrushPrivate *self,
    int value) {
  self->textureId = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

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

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasgradient.cpp, line 549, as _ZN27QCanvasGradientBrushPrivateC1EN12QCanvasBrush9BrushTypeE
inline QCanvasGradientBrushPrivate::QCanvasGradientBrushPrivate(QCanvasBrush::BrushType type)
    : QCanvasBrushPrivate(type)
    , imageId(0)
    , imageY(0.5)
    , dirty(DirtyFlag::All)
    , textureId(0)
{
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

//  -----------------------------------------------------------------------

//  QCanvasGradientBrushPrivate::QCanvasGradientBrushPrivate(QCanvasBrush::Br
//      ushType type)
extern "C" Q_DECL_EXPORT
QCanvasGradientBrushPrivate *ritual_ZN27QCanvasGradientBrushPrivateC1EN12QCanvasBrush9BrushTypeE(
    QCanvasBrush::BrushType type) {
  return new CuteQCanvasGradientBrushPrivate(type);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  bool QCanvasGradientBrushPrivate::equals(const QCanvasBrushPrivate
//      &other) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK27QCanvasGradientBrushPrivate6equalsERK19QCanvasBrushPrivate(
    const QCanvasGradientBrushPrivate *self,
    const QCanvasBrushPrivate *other) {
  return self->QCanvasGradientBrushPrivate::equals(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QCanvasGradientBrushPrivate::updateGradientTexture(QCanvasPainter
//      *painter)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QCanvasGradientBrushPrivate21updateGradientTextureEP14QCanvasPainter(
    QCanvasGradientBrushPrivate *self,
    QCanvasPainter *painter) {
  self->updateGradientTexture(painter);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCanvasGradientBrushPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanvasGradientBrushPrivate() {
  return new QMetaType(QMetaType::fromType<QCanvasGradientBrushPrivate>());
}
