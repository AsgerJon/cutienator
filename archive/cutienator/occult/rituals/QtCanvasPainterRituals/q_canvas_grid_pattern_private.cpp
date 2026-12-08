//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcanvasgridpattern_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcanvasgridpattern_p.h>
#include <QtCanvasPainter/private/qcpaint_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/qcanvasgridpattern.h>
#include <QtCanvasPainter/qcanvasbrush.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/qcanvasgridpattern.h>
#include <QtCanvasPainter/private/qcanvasgridpattern_p.h>
#include <QtCanvasPainter/private/qcanvaspainter_p.h>
#include <QtCore/QVariant>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasgridpattern.cpp, line 427, as local:qcanvasgridpattern.cpp:DECONST
#define DECONST(d) const_cast<QCanvasGridPatternPrivate *>(d)

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasgridpattern.cpp, line 465, as _ZN25QCanvasGridPatternPrivate5cloneEv
inline QCanvasBrushPrivate *QCanvasGridPatternPrivate::clone()
{
    return new QCanvasGridPatternPrivate(*this);
}

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasgridpattern.cpp, line 429, as _ZNK25QCanvasGridPatternPrivate11createPaintEP14QCanvasPainter
inline QCPaint QCanvasGridPatternPrivate::createPaint(QCanvasPainter *painter) const
{
    auto *d = this;
    Q_UNUSED(painter);
    if (d->changed) {
        createGridPattern();
        DECONST(d)->changed = false;
    }
    return d->paint;
}

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasgridpattern.cpp, line 157, as _ZNK25QCanvasGridPatternPrivate6equalsERK19QCanvasBrushPrivate
inline bool QCanvasGridPatternPrivate::equals(const QCanvasBrushPrivate &other) const noexcept
{
    Q_ASSERT(other.type == type);
    const auto &pd = static_cast<const QCanvasGridPatternPrivate &>(other);

    if (x != pd.x
        || y != pd.y
        || width != pd.width
        || height != pd.height
        || feather != pd.feather
        || angle != pd.angle
        || lineWidth != pd.lineWidth
        || lineColor != pd.lineColor
        || backgroundColor != pd.backgroundColor)
        return false;

    return true;
}

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasgridpattern.cpp, line 440, as _ZNK25QCanvasGridPatternPrivate17createGridPatternEv
inline void QCanvasGridPatternPrivate::createGridPattern() const
{
    auto *d = this;
    QCPaint &p = DECONST(d)->paint;
    p.brushType = BrushGrid;
    p.transform = QTransform::fromTranslate(d->x, d->y);
    if (!qFuzzyIsNull(d->angle))
        p.transform = p.transform.rotateRadians(d->angle);

    p.extent[0] = float(d->width);
    p.extent[1] = float(d->height);

    p.feather = float(d->feather);
    p.radius = float(d->lineWidth);

    p.innerColor = { d->lineColor.redF(),
                     d->lineColor.greenF(),
                     d->lineColor.blueF(),
                     d->lineColor.alphaF() };
    p.outerColor = { d->backgroundColor.redF(),
                     d->backgroundColor.greenF(),
                     d->backgroundColor.blueF(),
                     d->backgroundColor.alphaF() };
}
//  -----------------------------------------------------------------------

//  A QCanvasGridPatternPrivate that Python can take functions over in. Every QCanvasGridPatternPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQCanvasGridPatternPrivateCall0)(const void *, int *);
typedef bool (*CuteQCanvasGridPatternPrivateCall1)(const void *, const QCanvasBrushPrivate *, int *);
typedef const QCPaint * (*CuteQCanvasGridPatternPrivateCall2)(const void *, QCanvasPainter *, int *);
class CuteQCanvasGridPatternPrivate : public QCanvasGridPatternPrivate {
public:
  using QCanvasGridPatternPrivate::QCanvasGridPatternPrivate;
  CuteQCanvasGridPatternPrivate(const QCanvasGridPatternPrivate & other) : QCanvasGridPatternPrivate(other) {}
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

  //  QCanvasBrushPrivate *QCanvasGridPatternPrivate::clone()
  QCanvasBrushPrivate *clone() override {
    if (taken[0]) {
      int handled = 0;
      CuteQCanvasGridPatternPrivateCall0 call = reinterpret_cast<CuteQCanvasGridPatternPrivateCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QCanvasBrushPrivate *>(given);
    }
    return QCanvasGridPatternPrivate::clone();
  }

  //  bool QCanvasGridPatternPrivate::equals(const QCanvasBrushPrivate
  //      &other) const
  bool equals(const QCanvasBrushPrivate &other) const noexcept override {
    if (taken[1]) {
      int handled = 0;
      CuteQCanvasGridPatternPrivateCall1 call = reinterpret_cast<CuteQCanvasGridPatternPrivateCall1>(taken[1]);
      bool given = call(this, &other, &handled);
      if (handled) return given;
    }
    return QCanvasGridPatternPrivate::equals(other);
  }

  //  QCPaint QCanvasGridPatternPrivate::createPaint(QCanvasPainter
  //      *painter) const
  QCPaint createPaint(QCanvasPainter *painter) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQCanvasGridPatternPrivateCall2 call = reinterpret_cast<CuteQCanvasGridPatternPrivateCall2>(taken[2]);
      const QCPaint * given = call(this, painter, &handled);
      if (handled && given) return *given;
    }
    return QCanvasGridPatternPrivate::createPaint(painter);
  }
};

//  QCanvasGridPatternPrivate::QCanvasGridPatternPrivate(const
//      QCanvasGridPatternPrivate &a0)
extern "C" Q_DECL_EXPORT
QCanvasGridPatternPrivate *ritual_ZN25QCanvasGridPatternPrivateC1ERKS_(
    const QCanvasGridPatternPrivate *a0) {
  return new CuteQCanvasGridPatternPrivate(*a0);
}

//  QCanvasGridPatternPrivate::QCanvasGridPatternPrivate()
extern "C" Q_DECL_EXPORT
QCanvasGridPatternPrivate *ritual_ZN25QCanvasGridPatternPrivateC1Ev() {
  return new CuteQCanvasGridPatternPrivate();
}

//  QCanvasBrushPrivate *QCanvasGridPatternPrivate::clone()
extern "C" Q_DECL_EXPORT
QCanvasBrushPrivate *ritual_ZN25QCanvasGridPatternPrivate5cloneEv(
    QCanvasGridPatternPrivate *self) {
  return self->clone();
}

//  bool QCanvasGridPatternPrivate::equals(const QCanvasBrushPrivate &other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QCanvasGridPatternPrivate6equalsERK19QCanvasBrushPrivate(
    const QCanvasGridPatternPrivate *self,
    const QCanvasBrushPrivate *other) {
  return self->equals(*other);
}

//  QCPaint QCanvasGridPatternPrivate::createPaint(QCanvasPainter *painter)
//      const
extern "C" Q_DECL_EXPORT
QCPaint *ritual_ZNK25QCanvasGridPatternPrivate11createPaintEP14QCanvasPainter(
    const QCanvasGridPatternPrivate *self,
    QCanvasPainter *painter) {
  return new QCPaint(self->createPaint(painter));
}

//  QCanvasGridPatternPrivate
//      *QCanvasGridPatternPrivate::get(QCanvasGridPattern *brush)
extern "C" Q_DECL_EXPORT
QCanvasGridPatternPrivate *ritual_ZN25QCanvasGridPatternPrivate3getEP18QCanvasGridPattern(
    QCanvasGridPattern *brush) {
  return QCanvasGridPatternPrivate::get(brush);
}

//  const QCanvasGridPatternPrivate *QCanvasGridPatternPrivate::get(const
//      QCanvasGridPattern *brush)
extern "C" Q_DECL_EXPORT
const QCanvasGridPatternPrivate *ritual_ZN25QCanvasGridPatternPrivate3getEPK18QCanvasGridPattern(
    const QCanvasGridPattern *brush) {
  return QCanvasGridPatternPrivate::get(brush);
}

//  QCanvasGridPattern
//      QCanvasGridPatternPrivate::create(QCanvasGridPatternPrivate *p)
extern "C" Q_DECL_EXPORT
QCanvasGridPattern *ritual_ZN25QCanvasGridPatternPrivate6createEPS_(
    QCanvasGridPatternPrivate *p) {
  return new QCanvasGridPattern(QCanvasGridPatternPrivate::create(p));
}

//  QCanvasGridPattern QCanvasGridPatternPrivate::getFromCanvasBrush(const
//      QCanvasBrush &brush)
extern "C" Q_DECL_EXPORT
QCanvasGridPattern *ritual_ZN25QCanvasGridPatternPrivate18getFromCanvasBrushERK12QCanvasBrush(
    const QCanvasBrush *brush) {
  return new QCanvasGridPattern(
      QCanvasGridPatternPrivate::getFromCanvasBrush(
          *brush));
}

//  void QCanvasGridPatternPrivate::createGridPattern() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK25QCanvasGridPatternPrivate17createGridPatternEv(
    const QCanvasGridPatternPrivate *self) {
  self->createGridPattern();
}

//  QCanvasGridPatternPrivate::~QCanvasGridPatternPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QCanvasGridPatternPrivateD1Ev(
    QCanvasGridPatternPrivate *self) {
  delete self;
}

//  a Python function taken by a CuteQCanvasGridPatternPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCanvasGridPatternPrivate(
    QCanvasGridPatternPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCanvasGridPatternPrivate *>(self)->take(key, call);
}

//  QCanvasBrushPrivate *QCanvasGridPatternPrivate::clone()
extern "C" Q_DECL_EXPORT
QCanvasBrushPrivate *ritual_own_ZN25QCanvasGridPatternPrivate5cloneEv(
    QCanvasGridPatternPrivate *self) {
  return self->QCanvasGridPatternPrivate::clone();
}

//  QCPaint QCanvasGridPatternPrivate::createPaint(QCanvasPainter *painter)
//      const
extern "C" Q_DECL_EXPORT
QCPaint *ritual_own_ZNK25QCanvasGridPatternPrivate11createPaintEP14QCanvasPainter(
    const QCanvasGridPatternPrivate *self,
    QCanvasPainter *painter) {
  return new QCPaint(self->QCanvasGridPatternPrivate::createPaint(painter));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qcolor.h>

//  reads the data member QCPaint QCanvasGridPatternPrivate::paint
extern "C" Q_DECL_EXPORT
QCPaint *ritual_get_25QCanvasGridPatternPrivate5paint(
    QCanvasGridPatternPrivate *self) {
  return &self->paint;
}

//  writes the data member QCPaint QCanvasGridPatternPrivate::paint
extern "C" Q_DECL_EXPORT
void ritual_set_25QCanvasGridPatternPrivate5paint(
    QCanvasGridPatternPrivate *self,
    const QCPaint *value) {
  self->paint = *value;
}

//  reads the data member QColor QCanvasGridPatternPrivate::lineColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_25QCanvasGridPatternPrivate9lineColor(
    QCanvasGridPatternPrivate *self) {
  return &self->lineColor;
}

//  writes the data member QColor QCanvasGridPatternPrivate::lineColor
extern "C" Q_DECL_EXPORT
void ritual_set_25QCanvasGridPatternPrivate9lineColor(
    QCanvasGridPatternPrivate *self,
    const QColor *value) {
  self->lineColor = *value;
}

//  reads the data member QColor QCanvasGridPatternPrivate::backgroundColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_25QCanvasGridPatternPrivate15backgroundColor(
    QCanvasGridPatternPrivate *self) {
  return &self->backgroundColor;
}

//  writes the data member QColor QCanvasGridPatternPrivate::backgroundColor
extern "C" Q_DECL_EXPORT
void ritual_set_25QCanvasGridPatternPrivate15backgroundColor(
    QCanvasGridPatternPrivate *self,
    const QColor *value) {
  self->backgroundColor = *value;
}

//  reads the data member qreal QCanvasGridPatternPrivate::x
extern "C" Q_DECL_EXPORT
qreal ritual_get_25QCanvasGridPatternPrivate1x(
    QCanvasGridPatternPrivate *self) {
  return self->x;
}

//  writes the data member qreal QCanvasGridPatternPrivate::x
extern "C" Q_DECL_EXPORT
void ritual_set_25QCanvasGridPatternPrivate1x(
    QCanvasGridPatternPrivate *self,
    qreal value) {
  self->x = value;
}

//  reads the data member qreal QCanvasGridPatternPrivate::y
extern "C" Q_DECL_EXPORT
qreal ritual_get_25QCanvasGridPatternPrivate1y(
    QCanvasGridPatternPrivate *self) {
  return self->y;
}

//  writes the data member qreal QCanvasGridPatternPrivate::y
extern "C" Q_DECL_EXPORT
void ritual_set_25QCanvasGridPatternPrivate1y(
    QCanvasGridPatternPrivate *self,
    qreal value) {
  self->y = value;
}

//  reads the data member qreal QCanvasGridPatternPrivate::width
extern "C" Q_DECL_EXPORT
qreal ritual_get_25QCanvasGridPatternPrivate5width(
    QCanvasGridPatternPrivate *self) {
  return self->width;
}

//  writes the data member qreal QCanvasGridPatternPrivate::width
extern "C" Q_DECL_EXPORT
void ritual_set_25QCanvasGridPatternPrivate5width(
    QCanvasGridPatternPrivate *self,
    qreal value) {
  self->width = value;
}

//  reads the data member qreal QCanvasGridPatternPrivate::height
extern "C" Q_DECL_EXPORT
qreal ritual_get_25QCanvasGridPatternPrivate6height(
    QCanvasGridPatternPrivate *self) {
  return self->height;
}

//  writes the data member qreal QCanvasGridPatternPrivate::height
extern "C" Q_DECL_EXPORT
void ritual_set_25QCanvasGridPatternPrivate6height(
    QCanvasGridPatternPrivate *self,
    qreal value) {
  self->height = value;
}

//  reads the data member qreal QCanvasGridPatternPrivate::feather
extern "C" Q_DECL_EXPORT
qreal ritual_get_25QCanvasGridPatternPrivate7feather(
    QCanvasGridPatternPrivate *self) {
  return self->feather;
}

//  writes the data member qreal QCanvasGridPatternPrivate::feather
extern "C" Q_DECL_EXPORT
void ritual_set_25QCanvasGridPatternPrivate7feather(
    QCanvasGridPatternPrivate *self,
    qreal value) {
  self->feather = value;
}

//  reads the data member qreal QCanvasGridPatternPrivate::angle
extern "C" Q_DECL_EXPORT
qreal ritual_get_25QCanvasGridPatternPrivate5angle(
    QCanvasGridPatternPrivate *self) {
  return self->angle;
}

//  writes the data member qreal QCanvasGridPatternPrivate::angle
extern "C" Q_DECL_EXPORT
void ritual_set_25QCanvasGridPatternPrivate5angle(
    QCanvasGridPatternPrivate *self,
    qreal value) {
  self->angle = value;
}

//  reads the data member qreal QCanvasGridPatternPrivate::lineWidth
extern "C" Q_DECL_EXPORT
qreal ritual_get_25QCanvasGridPatternPrivate9lineWidth(
    QCanvasGridPatternPrivate *self) {
  return self->lineWidth;
}

//  writes the data member qreal QCanvasGridPatternPrivate::lineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_25QCanvasGridPatternPrivate9lineWidth(
    QCanvasGridPatternPrivate *self,
    qreal value) {
  self->lineWidth = value;
}

//  reads the data member bool QCanvasGridPatternPrivate::changed
extern "C" Q_DECL_EXPORT
bool ritual_get_25QCanvasGridPatternPrivate7changed(
    QCanvasGridPatternPrivate *self) {
  return self->changed;
}

//  writes the data member bool QCanvasGridPatternPrivate::changed
extern "C" Q_DECL_EXPORT
void ritual_set_25QCanvasGridPatternPrivate7changed(
    QCanvasGridPatternPrivate *self,
    bool value) {
  self->changed = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  bool QCanvasGridPatternPrivate::equals(const QCanvasBrushPrivate &other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK25QCanvasGridPatternPrivate6equalsERK19QCanvasBrushPrivate(
    const QCanvasGridPatternPrivate *self,
    const QCanvasBrushPrivate *other) {
  return self->QCanvasGridPatternPrivate::equals(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCanvasGridPatternPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanvasGridPatternPrivate() {
  return new QMetaType(QMetaType::fromType<QCanvasGridPatternPrivate>());
}
