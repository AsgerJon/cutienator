//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcanvasimagepattern_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcanvasimagepattern_p.h>
#include <QtCanvasPainter/private/qcpaint_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/qcanvasimagepattern.h>
#include <QtCanvasPainter/qcanvasbrush.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/qcanvasimagepattern.h>
#include <QtCanvasPainter/private/qcanvasimagepattern_p.h>
#include <QtCanvasPainter/private/qcanvaspainter_p.h>
#include <QtCanvasPainter/private/qcpainterengine_p.h>
#include <QtCanvasPainter/private/qcpainterrhirenderer_p.h>
#include <QtCanvasPainter/qcanvascustombrush.h>
#include <QtCanvasPainter/private/qcanvascustombrush_p.h>
#ifndef QCPAINTER_DISABLE_TEXT_SUPPORT
#include <QtCanvasPainter/private/qctextlayout_p.h>
#include <QtGui/private/qdistancefield_p.h>
#endif
#include <QtCore/qdebug.h>
#include <float.h>
#include <QtGui/private/qvectorpath_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasimagepattern.cpp, line 414, as local:qcanvasimagepattern.cpp:DECONST
#define DECONST(d) const_cast<QCanvasImagePatternPrivate *>(d)

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasimagepattern.cpp, line 435, as _ZN26QCanvasImagePatternPrivate5cloneEv
inline QCanvasBrushPrivate *QCanvasImagePatternPrivate::clone()
{
    return new QCanvasImagePatternPrivate(*this);
}

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasimagepattern.cpp, line 178, as _ZNK26QCanvasImagePatternPrivate6equalsERK19QCanvasBrushPrivate
inline bool QCanvasImagePatternPrivate::equals(const QCanvasBrushPrivate &other) const noexcept
{
    Q_ASSERT(other.type == type);
    const auto &pd = static_cast<const QCanvasImagePatternPrivate &>(other);

    if (x != pd.x
        || y != pd.y
        || width != pd.width
        || height != pd.height
        || angle != pd.angle
        || tintColor != pd.tintColor)
        return false;

    // For images comparing the id is enough
    if (image.id() != pd.image.id())
        return false;

    return true;
}

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasimagepattern.cpp, line 416, as _ZNK26QCanvasImagePatternPrivate11createPaintEP14QCanvasPainter
inline QCPaint QCanvasImagePatternPrivate::createPaint(QCanvasPainter *painter) const
{
    auto *d = this;
    auto *painterPriv = QCanvasPainterPrivate::get(painter);
    if (d->changed) {
        auto *e = painterPriv->engine();
        if (d->image.isNull()) {
            qWarning() << "No image set for pattern, please use setImage()";
        } else {
            DECONST(d)->paint = e->createImagePattern(float(d->x), float(d->y),
                                             float(d->width), float(d->height),
                                             d->image.id(), float(d->angle), d->tintColor);
        }
        DECONST(d)->changed = false;
    }
    painterPriv->markTextureIdUsed(d->image.id());
    return d->paint;
}

//  from ../qtcanvaspainter/src/canvaspainter/engine/qcpainterengine.cpp, line 400, as _ZN15QCPainterEngine18createImagePatternEffffif6QColor
inline QCPaint QCPainterEngine::createImagePattern(float x, float y, float width, float height,
                                            int imageId, float angle, QColor tintColor)
{
    QCPaint p;
    p.brushType = BrushImage;
    p.transform = p.transform.translate(x, y);
    if (!qFuzzyIsNull(angle))
        p.transform = p.transform.rotateRadians(angle);

    p.extent[0] = width;
    p.extent[1] = height;

    p.imageId = imageId;

    p.innerColor = { tintColor.redF(), tintColor.greenF(), tintColor.blueF(), tintColor.alphaF() };
    // Not used currently
    //p.outerColor = WHITE_COLOR;

    return p;
}
//  -----------------------------------------------------------------------

//  A QCanvasImagePatternPrivate that Python can take functions over in. Every QCanvasImagePatternPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQCanvasImagePatternPrivateCall0)(const void *, int *);
typedef bool (*CuteQCanvasImagePatternPrivateCall1)(const void *, const QCanvasBrushPrivate *, int *);
typedef const QCPaint * (*CuteQCanvasImagePatternPrivateCall2)(const void *, QCanvasPainter *, int *);
class CuteQCanvasImagePatternPrivate : public QCanvasImagePatternPrivate {
public:
  using QCanvasImagePatternPrivate::QCanvasImagePatternPrivate;
  CuteQCanvasImagePatternPrivate(const QCanvasImagePatternPrivate & other) : QCanvasImagePatternPrivate(other) {}
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN19QCanvasBrushPrivate5cloneEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QCanvasBrushPrivate6equalsERKS_")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QCanvasBrushPrivate11createPaintEP14QCanvasPainter")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  QCanvasBrushPrivate *QCanvasImagePatternPrivate::clone()
  QCanvasBrushPrivate *clone() override {
    if (taken[0]) {
      int handled = 0;
      CuteQCanvasImagePatternPrivateCall0 call = reinterpret_cast<CuteQCanvasImagePatternPrivateCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QCanvasBrushPrivate *>(given);
    }
    return QCanvasImagePatternPrivate::clone();
  }

  //  bool QCanvasImagePatternPrivate::equals(const QCanvasBrushPrivate
  //      &other) const
  bool equals(const QCanvasBrushPrivate &other) const noexcept override {
    if (taken[1]) {
      int handled = 0;
      CuteQCanvasImagePatternPrivateCall1 call = reinterpret_cast<CuteQCanvasImagePatternPrivateCall1>(taken[1]);
      bool given = call(this, &other, &handled);
      if (handled) return given;
    }
    return QCanvasImagePatternPrivate::equals(other);
  }

  //  QCPaint QCanvasImagePatternPrivate::createPaint(QCanvasPainter
  //      *painter) const
  QCPaint createPaint(QCanvasPainter *painter) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQCanvasImagePatternPrivateCall2 call = reinterpret_cast<CuteQCanvasImagePatternPrivateCall2>(taken[2]);
      const QCPaint * given = call(this, painter, &handled);
      if (handled && given) return *given;
    }
    return QCanvasImagePatternPrivate::createPaint(painter);
  }
};

//  uint QCanvasImagePatternPrivate::nextSerialNumber()
extern "C" Q_DECL_EXPORT
uint ritual_ZN26QCanvasImagePatternPrivate16nextSerialNumberEv() {
  return QCanvasImagePatternPrivate::nextSerialNumber();
}

//  QCanvasBrushPrivate *QCanvasImagePatternPrivate::clone()
extern "C" Q_DECL_EXPORT
QCanvasBrushPrivate *ritual_ZN26QCanvasImagePatternPrivate5cloneEv(
    QCanvasImagePatternPrivate *self) {
  return self->clone();
}

//  bool QCanvasImagePatternPrivate::equals(const QCanvasBrushPrivate &other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QCanvasImagePatternPrivate6equalsERK19QCanvasBrushPrivate(
    const QCanvasImagePatternPrivate *self,
    const QCanvasBrushPrivate *other) {
  return self->equals(*other);
}

//  QCPaint QCanvasImagePatternPrivate::createPaint(QCanvasPainter *painter)
//      const
extern "C" Q_DECL_EXPORT
QCPaint *ritual_ZNK26QCanvasImagePatternPrivate11createPaintEP14QCanvasPainter(
    const QCanvasImagePatternPrivate *self,
    QCanvasPainter *painter) {
  return new QCPaint(self->createPaint(painter));
}

//  QCanvasImagePatternPrivate
//      *QCanvasImagePatternPrivate::get(QCanvasImagePattern *brush)
extern "C" Q_DECL_EXPORT
QCanvasImagePatternPrivate *ritual_ZN26QCanvasImagePatternPrivate3getEP19QCanvasImagePattern(
    QCanvasImagePattern *brush) {
  return QCanvasImagePatternPrivate::get(brush);
}

//  const QCanvasImagePatternPrivate *QCanvasImagePatternPrivate::get(const
//      QCanvasImagePattern *brush)
extern "C" Q_DECL_EXPORT
const QCanvasImagePatternPrivate *ritual_ZN26QCanvasImagePatternPrivate3getEPK19QCanvasImagePattern(
    const QCanvasImagePattern *brush) {
  return QCanvasImagePatternPrivate::get(brush);
}

//  QCanvasImagePattern
//      QCanvasImagePatternPrivate::create(QCanvasImagePatternPrivate *p)
extern "C" Q_DECL_EXPORT
QCanvasImagePattern *ritual_ZN26QCanvasImagePatternPrivate6createEPS_(
    QCanvasImagePatternPrivate *p) {
  return new QCanvasImagePattern(QCanvasImagePatternPrivate::create(p));
}

//  QCanvasImagePattern QCanvasImagePatternPrivate::getFromCanvasBrush(const
//      QCanvasBrush &brush)
extern "C" Q_DECL_EXPORT
QCanvasImagePattern *ritual_ZN26QCanvasImagePatternPrivate18getFromCanvasBrushERK12QCanvasBrush(
    const QCanvasBrush *brush) {
  return new QCanvasImagePattern(
      QCanvasImagePatternPrivate::getFromCanvasBrush(
          *brush));
}

//  QCanvasImagePatternPrivate::~QCanvasImagePatternPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QCanvasImagePatternPrivateD1Ev(
    QCanvasImagePatternPrivate *self) {
  delete self;
}

//  a Python function taken by a CuteQCanvasImagePatternPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCanvasImagePatternPrivate(
    QCanvasImagePatternPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCanvasImagePatternPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCanvasPainter/qcanvasimage.h>
#include <QtGui/qcolor.h>

//  reads the data member QCanvasImage QCanvasImagePatternPrivate::image
extern "C" Q_DECL_EXPORT
QCanvasImage *ritual_get_26QCanvasImagePatternPrivate5image(
    QCanvasImagePatternPrivate *self) {
  return &self->image;
}

//  writes the data member QCanvasImage QCanvasImagePatternPrivate::image
extern "C" Q_DECL_EXPORT
void ritual_set_26QCanvasImagePatternPrivate5image(
    QCanvasImagePatternPrivate *self,
    const QCanvasImage *value) {
  self->image = *value;
}

//  reads the data member QCPaint QCanvasImagePatternPrivate::paint
extern "C" Q_DECL_EXPORT
QCPaint *ritual_get_26QCanvasImagePatternPrivate5paint(
    QCanvasImagePatternPrivate *self) {
  return &self->paint;
}

//  writes the data member QCPaint QCanvasImagePatternPrivate::paint
extern "C" Q_DECL_EXPORT
void ritual_set_26QCanvasImagePatternPrivate5paint(
    QCanvasImagePatternPrivate *self,
    const QCPaint *value) {
  self->paint = *value;
}

//  reads the data member QColor QCanvasImagePatternPrivate::tintColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_26QCanvasImagePatternPrivate9tintColor(
    QCanvasImagePatternPrivate *self) {
  return &self->tintColor;
}

//  writes the data member QColor QCanvasImagePatternPrivate::tintColor
extern "C" Q_DECL_EXPORT
void ritual_set_26QCanvasImagePatternPrivate9tintColor(
    QCanvasImagePatternPrivate *self,
    const QColor *value) {
  self->tintColor = *value;
}

//  reads the data member qreal QCanvasImagePatternPrivate::x
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QCanvasImagePatternPrivate1x(
    QCanvasImagePatternPrivate *self) {
  return self->x;
}

//  writes the data member qreal QCanvasImagePatternPrivate::x
extern "C" Q_DECL_EXPORT
void ritual_set_26QCanvasImagePatternPrivate1x(
    QCanvasImagePatternPrivate *self,
    qreal value) {
  self->x = value;
}

//  reads the data member qreal QCanvasImagePatternPrivate::y
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QCanvasImagePatternPrivate1y(
    QCanvasImagePatternPrivate *self) {
  return self->y;
}

//  writes the data member qreal QCanvasImagePatternPrivate::y
extern "C" Q_DECL_EXPORT
void ritual_set_26QCanvasImagePatternPrivate1y(
    QCanvasImagePatternPrivate *self,
    qreal value) {
  self->y = value;
}

//  reads the data member qreal QCanvasImagePatternPrivate::width
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QCanvasImagePatternPrivate5width(
    QCanvasImagePatternPrivate *self) {
  return self->width;
}

//  writes the data member qreal QCanvasImagePatternPrivate::width
extern "C" Q_DECL_EXPORT
void ritual_set_26QCanvasImagePatternPrivate5width(
    QCanvasImagePatternPrivate *self,
    qreal value) {
  self->width = value;
}

//  reads the data member qreal QCanvasImagePatternPrivate::height
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QCanvasImagePatternPrivate6height(
    QCanvasImagePatternPrivate *self) {
  return self->height;
}

//  writes the data member qreal QCanvasImagePatternPrivate::height
extern "C" Q_DECL_EXPORT
void ritual_set_26QCanvasImagePatternPrivate6height(
    QCanvasImagePatternPrivate *self,
    qreal value) {
  self->height = value;
}

//  reads the data member qreal QCanvasImagePatternPrivate::angle
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QCanvasImagePatternPrivate5angle(
    QCanvasImagePatternPrivate *self) {
  return self->angle;
}

//  writes the data member qreal QCanvasImagePatternPrivate::angle
extern "C" Q_DECL_EXPORT
void ritual_set_26QCanvasImagePatternPrivate5angle(
    QCanvasImagePatternPrivate *self,
    qreal value) {
  self->angle = value;
}

//  reads the data member bool QCanvasImagePatternPrivate::changed
extern "C" Q_DECL_EXPORT
bool ritual_get_26QCanvasImagePatternPrivate7changed(
    QCanvasImagePatternPrivate *self) {
  return self->changed;
}

//  writes the data member bool QCanvasImagePatternPrivate::changed
extern "C" Q_DECL_EXPORT
void ritual_set_26QCanvasImagePatternPrivate7changed(
    QCanvasImagePatternPrivate *self,
    bool value) {
  self->changed = value;
}

//  reads the data member uint QCanvasImagePatternPrivate::serialNumber
extern "C" Q_DECL_EXPORT
uint ritual_get_26QCanvasImagePatternPrivate12serialNumber(
    QCanvasImagePatternPrivate *self) {
  return self->serialNumber;
}

//  writes the data member uint QCanvasImagePatternPrivate::serialNumber
extern "C" Q_DECL_EXPORT
void ritual_set_26QCanvasImagePatternPrivate12serialNumber(
    QCanvasImagePatternPrivate *self,
    uint value) {
  self->serialNumber = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QCanvasImagePatternPrivate::QCanvasImagePatternPrivate(const
//      QCanvasImagePatternPrivate &a0)
extern "C" Q_DECL_EXPORT
QCanvasImagePatternPrivate *ritual_ZN26QCanvasImagePatternPrivateC1ERKS_(
    const QCanvasImagePatternPrivate *a0) {
  return new CuteQCanvasImagePatternPrivate(*a0);
}

//  QCanvasImagePatternPrivate::QCanvasImagePatternPrivate()
extern "C" Q_DECL_EXPORT
QCanvasImagePatternPrivate *ritual_ZN26QCanvasImagePatternPrivateC1Ev() {
  return new CuteQCanvasImagePatternPrivate();
}

//  QCanvasBrushPrivate *QCanvasImagePatternPrivate::clone()
extern "C" Q_DECL_EXPORT
QCanvasBrushPrivate *ritual_own_ZN26QCanvasImagePatternPrivate5cloneEv(
    QCanvasImagePatternPrivate *self) {
  return self->QCanvasImagePatternPrivate::clone();
}

//  bool QCanvasImagePatternPrivate::equals(const QCanvasBrushPrivate &other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK26QCanvasImagePatternPrivate6equalsERK19QCanvasBrushPrivate(
    const QCanvasImagePatternPrivate *self,
    const QCanvasBrushPrivate *other) {
  return self->QCanvasImagePatternPrivate::equals(*other);
}

//  QCPaint QCanvasImagePatternPrivate::createPaint(QCanvasPainter *painter)
//      const
extern "C" Q_DECL_EXPORT
QCPaint *ritual_own_ZNK26QCanvasImagePatternPrivate11createPaintEP14QCanvasPainter(
    const QCanvasImagePatternPrivate *self,
    QCanvasPainter *painter) {
  return new QCPaint(self->QCanvasImagePatternPrivate::createPaint(painter));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCanvasImagePatternPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanvasImagePatternPrivate() {
  return new QMetaType(QMetaType::fromType<QCanvasImagePatternPrivate>());
}
