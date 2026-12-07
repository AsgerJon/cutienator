//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextureglyphcache_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextureglyphcache_p.h>
#include <QtGui/private/qfixed_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QTextureGlyphCache::GlyphAndSubPixelPosition::GlyphAndSubPixelPosition(gl
//      yph_t g, const QFixedPoint &spp)
extern "C" Q_DECL_EXPORT
QTextureGlyphCache::GlyphAndSubPixelPosition *ritual_ZN18QTextureGlyphCache24GlyphAndSubPixelPositionC1EjRK11QFixedPoint(
    glyph_t g,
    const QFixedPoint *spp) {
  return new QTextureGlyphCache::GlyphAndSubPixelPosition(g, *spp);
}

//  bool QTextureGlyphCache::GlyphAndSubPixelPosition::operator==(const
//      GlyphAndSubPixelPosition &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QTextureGlyphCache24GlyphAndSubPixelPositioneqERKS0_(
    const QTextureGlyphCache::GlyphAndSubPixelPosition *self,
    const QTextureGlyphCache::GlyphAndSubPixelPosition *other) {
  return self->operator==(*other);
}

//  QTextureGlyphCache::GlyphAndSubPixelPosition::~GlyphAndSubPixelPosition()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QTextureGlyphCache24GlyphAndSubPixelPositionD1Ev(
    QTextureGlyphCache::GlyphAndSubPixelPosition *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTextureGlyphCache::GlyphAndSubPixelPosition::GlyphAndSubPixelPosition(co
//      nst QTextureGlyphCache::GlyphAndSubPixelPosition &other)
extern "C" Q_DECL_EXPORT
QTextureGlyphCache::GlyphAndSubPixelPosition *ritual_ZN18QTextureGlyphCache24GlyphAndSubPixelPositionC1ERKS0_(
    const QTextureGlyphCache::GlyphAndSubPixelPosition *other) {
  return new QTextureGlyphCache::GlyphAndSubPixelPosition(*other);
}

//  reads the data member glyph_t
//      QTextureGlyphCache::GlyphAndSubPixelPosition::glyph
extern "C" Q_DECL_EXPORT
glyph_t ritual_get_18QTextureGlyphCache24GlyphAndSubPixelPosition5glyph(
    QTextureGlyphCache::GlyphAndSubPixelPosition *self) {
  return self->glyph;
}

//  writes the data member glyph_t
//      QTextureGlyphCache::GlyphAndSubPixelPosition::glyph
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextureGlyphCache24GlyphAndSubPixelPosition5glyph(
    QTextureGlyphCache::GlyphAndSubPixelPosition *self,
    glyph_t value) {
  self->glyph = value;
}

//  reads the data member QFixedPoint
//      QTextureGlyphCache::GlyphAndSubPixelPosition::subPixelPosition
extern "C" Q_DECL_EXPORT
QFixedPoint *ritual_get_18QTextureGlyphCache24GlyphAndSubPixelPosition16subPixelPosition(
    QTextureGlyphCache::GlyphAndSubPixelPosition *self) {
  return &self->subPixelPosition;
}

//  writes the data member QFixedPoint
//      QTextureGlyphCache::GlyphAndSubPixelPosition::subPixelPosition
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextureGlyphCache24GlyphAndSubPixelPosition16subPixelPosition(
    QTextureGlyphCache::GlyphAndSubPixelPosition *self,
    const QFixedPoint *value) {
  self->subPixelPosition = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextureGlyphCache::GlyphAndSubPixelPosition, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextureGlyphCache_GlyphAndSubPixelPosition() {
  return new QMetaType(QMetaType::fromType<QTextureGlyphCache::GlyphAndSubPixelPosition>());
}
