//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgadaptationlayer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qsgadaptationlayer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>

//  QSGDistanceFieldGlyphCache::GlyphPosition::GlyphPosition()
extern "C" Q_DECL_EXPORT
QSGDistanceFieldGlyphCache::GlyphPosition *ritual_ZN26QSGDistanceFieldGlyphCache13GlyphPositionC1Ev() {
  return new QSGDistanceFieldGlyphCache::GlyphPosition();
}

//  reads the data member glyph_t
//      QSGDistanceFieldGlyphCache::GlyphPosition::glyph
extern "C" Q_DECL_EXPORT
glyph_t ritual_get_26QSGDistanceFieldGlyphCache13GlyphPosition5glyph(
    QSGDistanceFieldGlyphCache::GlyphPosition *self) {
  return self->glyph;
}

//  writes the data member glyph_t
//      QSGDistanceFieldGlyphCache::GlyphPosition::glyph
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGDistanceFieldGlyphCache13GlyphPosition5glyph(
    QSGDistanceFieldGlyphCache::GlyphPosition *self,
    glyph_t value) {
  self->glyph = value;
}

//  reads the data member QPointF
//      QSGDistanceFieldGlyphCache::GlyphPosition::position
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_26QSGDistanceFieldGlyphCache13GlyphPosition8position(
    QSGDistanceFieldGlyphCache::GlyphPosition *self) {
  return &self->position;
}

//  writes the data member QPointF
//      QSGDistanceFieldGlyphCache::GlyphPosition::position
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGDistanceFieldGlyphCache13GlyphPosition8position(
    QSGDistanceFieldGlyphCache::GlyphPosition *self,
    const QPointF *value) {
  self->position = *value;
}
