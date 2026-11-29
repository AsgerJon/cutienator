//  Written by dev_tooling.RitualGenerator from the records of QtCanvasPainte
//  r/6.12.0/QtCanvasPainter/private/qcdistancefieldglyphcache_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcdistancefieldglyphcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QRhiTexture *
//      QCDistanceFieldGlyphCache::FontKeyData::prevTextureState
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_25QCDistanceFieldGlyphCache11FontKeyData16prevTextureState(
    QCDistanceFieldGlyphCache::FontKeyData *self) {
  return self->prevTextureState;
}

//  writes the data member QRhiTexture *
//      QCDistanceFieldGlyphCache::FontKeyData::prevTextureState
extern "C" Q_DECL_EXPORT
void ritual_set_25QCDistanceFieldGlyphCache11FontKeyData16prevTextureState(
    QCDistanceFieldGlyphCache::FontKeyData *self,
    QRhiTexture *value) {
  self->prevTextureState = value;
}
