//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextengine_p.h>
#include <QtGui/private/qfixed_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qtransform.h>

//  glyph_metrics_t::glyph_metrics_t()
extern "C" Q_DECL_EXPORT
glyph_metrics_t *ritual_ZN15glyph_metrics_tC1Ev() {
  return new glyph_metrics_t();
}

//  glyph_metrics_t::glyph_metrics_t(QFixed _x, QFixed _y, QFixed _width,
//      QFixed _height, QFixed _xoff, QFixed _yoff)
extern "C" Q_DECL_EXPORT
glyph_metrics_t *ritual_ZN15glyph_metrics_tC1E6QFixedS0_S0_S0_S0_S0_(
    const QFixed *_x,
    const QFixed *_y,
    const QFixed *_width,
    const QFixed *_height,
    const QFixed *_xoff,
    const QFixed *_yoff) {
  return new glyph_metrics_t(*_x, *_y, *_width, *_height, *_xoff, *_yoff);
}

//  glyph_metrics_t glyph_metrics_t::transformed(const QTransform &xform)
//      const
extern "C" Q_DECL_EXPORT
glyph_metrics_t *ritual_ZNK15glyph_metrics_t11transformedERK10QTransform(
    const glyph_metrics_t *self,
    const QTransform *xform) {
  return new glyph_metrics_t(self->transformed(*xform));
}

//  bool glyph_metrics_t::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15glyph_metrics_t7isValidEv(const glyph_metrics_t *self) {
  return self->isValid();
}

//  QFixed glyph_metrics_t::leftBearing() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_ZNK15glyph_metrics_t11leftBearingEv(
    const glyph_metrics_t *self) {
  return new QFixed(self->leftBearing());
}

//  QFixed glyph_metrics_t::rightBearing() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_ZNK15glyph_metrics_t12rightBearingEv(
    const glyph_metrics_t *self) {
  return new QFixed(self->rightBearing());
}

//  glyph_metrics_t::~glyph_metrics_t()
extern "C" Q_DECL_EXPORT
void ritual_ZN15glyph_metrics_tD1Ev(glyph_metrics_t *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  glyph_metrics_t::glyph_metrics_t(const glyph_metrics_t &other)
extern "C" Q_DECL_EXPORT
glyph_metrics_t *ritual_ZN15glyph_metrics_tC1ERKS_(
    const glyph_metrics_t *other) {
  return new glyph_metrics_t(*other);
}

//  reads the data member QFixed glyph_metrics_t::x
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_15glyph_metrics_t1x(glyph_metrics_t *self) {
  return &self->x;
}

//  writes the data member QFixed glyph_metrics_t::x
extern "C" Q_DECL_EXPORT
void ritual_set_15glyph_metrics_t1x(
    glyph_metrics_t *self,
    const QFixed *value) {
  self->x = *value;
}

//  reads the data member QFixed glyph_metrics_t::y
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_15glyph_metrics_t1y(glyph_metrics_t *self) {
  return &self->y;
}

//  writes the data member QFixed glyph_metrics_t::y
extern "C" Q_DECL_EXPORT
void ritual_set_15glyph_metrics_t1y(
    glyph_metrics_t *self,
    const QFixed *value) {
  self->y = *value;
}

//  reads the data member QFixed glyph_metrics_t::width
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_15glyph_metrics_t5width(glyph_metrics_t *self) {
  return &self->width;
}

//  writes the data member QFixed glyph_metrics_t::width
extern "C" Q_DECL_EXPORT
void ritual_set_15glyph_metrics_t5width(
    glyph_metrics_t *self,
    const QFixed *value) {
  self->width = *value;
}

//  reads the data member QFixed glyph_metrics_t::height
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_15glyph_metrics_t6height(glyph_metrics_t *self) {
  return &self->height;
}

//  writes the data member QFixed glyph_metrics_t::height
extern "C" Q_DECL_EXPORT
void ritual_set_15glyph_metrics_t6height(
    glyph_metrics_t *self,
    const QFixed *value) {
  self->height = *value;
}

//  reads the data member QFixed glyph_metrics_t::xoff
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_15glyph_metrics_t4xoff(glyph_metrics_t *self) {
  return &self->xoff;
}

//  writes the data member QFixed glyph_metrics_t::xoff
extern "C" Q_DECL_EXPORT
void ritual_set_15glyph_metrics_t4xoff(
    glyph_metrics_t *self,
    const QFixed *value) {
  self->xoff = *value;
}

//  reads the data member QFixed glyph_metrics_t::yoff
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_15glyph_metrics_t4yoff(glyph_metrics_t *self) {
  return &self->yoff;
}

//  writes the data member QFixed glyph_metrics_t::yoff
extern "C" Q_DECL_EXPORT
void ritual_set_15glyph_metrics_t4yoff(
    glyph_metrics_t *self,
    const QFixed *value) {
  self->yoff = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of glyph_metrics_t, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_glyph_metrics_t() {
  return new QMetaType(QMetaType::fromType<glyph_metrics_t>());
}
