//  Written by dev_tooling.RitualGenerator from the records of QtCanvasPainte
//  r/6.12.0/QtCanvasPainter/private/qcrhidistancefieldglyphcache_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcrhidistancefieldglyphcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QCRhiDistanceFieldGlyphCache::TexturedPoint2D::set(float nx, float
//      ny, float ntx, float nty)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QCRhiDistanceFieldGlyphCache15TexturedPoint2D3setEffff(
    QCRhiDistanceFieldGlyphCache::TexturedPoint2D *self,
    float nx,
    float ny,
    float ntx,
    float nty) {
  self->set(nx, ny, ntx, nty);
}

//  QCRhiDistanceFieldGlyphCache::TexturedPoint2D::~TexturedPoint2D()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QCRhiDistanceFieldGlyphCache15TexturedPoint2DD1Ev(
    QCRhiDistanceFieldGlyphCache::TexturedPoint2D *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCRhiDistanceFieldGlyphCache::TexturedPoint2D::TexturedPoint2D()
extern "C" Q_DECL_EXPORT
QCRhiDistanceFieldGlyphCache::TexturedPoint2D *ritual_ZN28QCRhiDistanceFieldGlyphCache15TexturedPoint2DC1Ev() {
  return new QCRhiDistanceFieldGlyphCache::TexturedPoint2D();
}

//  QCRhiDistanceFieldGlyphCache::TexturedPoint2D::TexturedPoint2D(const
//      QCRhiDistanceFieldGlyphCache::TexturedPoint2D &other)
extern "C" Q_DECL_EXPORT
QCRhiDistanceFieldGlyphCache::TexturedPoint2D *ritual_ZN28QCRhiDistanceFieldGlyphCache15TexturedPoint2DC1ERKS0_(
    const QCRhiDistanceFieldGlyphCache::TexturedPoint2D *other) {
  return new QCRhiDistanceFieldGlyphCache::TexturedPoint2D(*other);
}

//  reads the data member float
//      QCRhiDistanceFieldGlyphCache::TexturedPoint2D::x
extern "C" Q_DECL_EXPORT
float ritual_get_28QCRhiDistanceFieldGlyphCache15TexturedPoint2D1x(
    QCRhiDistanceFieldGlyphCache::TexturedPoint2D *self) {
  return self->x;
}

//  writes the data member float
//      QCRhiDistanceFieldGlyphCache::TexturedPoint2D::x
extern "C" Q_DECL_EXPORT
void ritual_set_28QCRhiDistanceFieldGlyphCache15TexturedPoint2D1x(
    QCRhiDistanceFieldGlyphCache::TexturedPoint2D *self,
    float value) {
  self->x = value;
}

//  reads the data member float
//      QCRhiDistanceFieldGlyphCache::TexturedPoint2D::y
extern "C" Q_DECL_EXPORT
float ritual_get_28QCRhiDistanceFieldGlyphCache15TexturedPoint2D1y(
    QCRhiDistanceFieldGlyphCache::TexturedPoint2D *self) {
  return self->y;
}

//  writes the data member float
//      QCRhiDistanceFieldGlyphCache::TexturedPoint2D::y
extern "C" Q_DECL_EXPORT
void ritual_set_28QCRhiDistanceFieldGlyphCache15TexturedPoint2D1y(
    QCRhiDistanceFieldGlyphCache::TexturedPoint2D *self,
    float value) {
  self->y = value;
}

//  reads the data member float
//      QCRhiDistanceFieldGlyphCache::TexturedPoint2D::tx
extern "C" Q_DECL_EXPORT
float ritual_get_28QCRhiDistanceFieldGlyphCache15TexturedPoint2D2tx(
    QCRhiDistanceFieldGlyphCache::TexturedPoint2D *self) {
  return self->tx;
}

//  writes the data member float
//      QCRhiDistanceFieldGlyphCache::TexturedPoint2D::tx
extern "C" Q_DECL_EXPORT
void ritual_set_28QCRhiDistanceFieldGlyphCache15TexturedPoint2D2tx(
    QCRhiDistanceFieldGlyphCache::TexturedPoint2D *self,
    float value) {
  self->tx = value;
}

//  reads the data member float
//      QCRhiDistanceFieldGlyphCache::TexturedPoint2D::ty
extern "C" Q_DECL_EXPORT
float ritual_get_28QCRhiDistanceFieldGlyphCache15TexturedPoint2D2ty(
    QCRhiDistanceFieldGlyphCache::TexturedPoint2D *self) {
  return self->ty;
}

//  writes the data member float
//      QCRhiDistanceFieldGlyphCache::TexturedPoint2D::ty
extern "C" Q_DECL_EXPORT
void ritual_set_28QCRhiDistanceFieldGlyphCache15TexturedPoint2D2ty(
    QCRhiDistanceFieldGlyphCache::TexturedPoint2D *self,
    float value) {
  self->ty = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCRhiDistanceFieldGlyphCache::TexturedPoint2D, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCRhiDistanceFieldGlyphCache_TexturedPoint2D() {
  return new QMetaType(QMetaType::fromType<QCRhiDistanceFieldGlyphCache::TexturedPoint2D>());
}
