//  Written by dev_tooling.RitualGenerator from the records of QtCanvasPainte
//  r/6.12.0/QtCanvasPainter/private/qcrhidistancefieldglyphcache_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcrhidistancefieldglyphcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qrawfont.h>

//  QCRhiDistanceFieldGlyphCache::ReferenceFont::ReferenceFont()
extern "C" Q_DECL_EXPORT
QCRhiDistanceFieldGlyphCache::ReferenceFont *ritual_ZN28QCRhiDistanceFieldGlyphCache13ReferenceFontC1Ev() {
  return new QCRhiDistanceFieldGlyphCache::ReferenceFont();
}

//  reads the data member QRawFont
//      QCRhiDistanceFieldGlyphCache::ReferenceFont::mutatedFont
extern "C" Q_DECL_EXPORT
QRawFont *ritual_get_28QCRhiDistanceFieldGlyphCache13ReferenceFont11mutatedFont(
    QCRhiDistanceFieldGlyphCache::ReferenceFont *self) {
  return &self->mutatedFont;
}

//  writes the data member QRawFont
//      QCRhiDistanceFieldGlyphCache::ReferenceFont::mutatedFont
extern "C" Q_DECL_EXPORT
void ritual_set_28QCRhiDistanceFieldGlyphCache13ReferenceFont11mutatedFont(
    QCRhiDistanceFieldGlyphCache::ReferenceFont *self,
    const QRawFont *value) {
  self->mutatedFont = *value;
}

//  reads the data member qreal
//      QCRhiDistanceFieldGlyphCache::ReferenceFont::pixelSize
extern "C" Q_DECL_EXPORT
qreal ritual_get_28QCRhiDistanceFieldGlyphCache13ReferenceFont9pixelSize(
    QCRhiDistanceFieldGlyphCache::ReferenceFont *self) {
  return self->pixelSize;
}

//  writes the data member qreal
//      QCRhiDistanceFieldGlyphCache::ReferenceFont::pixelSize
extern "C" Q_DECL_EXPORT
void ritual_set_28QCRhiDistanceFieldGlyphCache13ReferenceFont9pixelSize(
    QCRhiDistanceFieldGlyphCache::ReferenceFont *self,
    qreal value) {
  self->pixelSize = value;
}

//  reads the data member bool
//      QCRhiDistanceFieldGlyphCache::ReferenceFont::doubleGlyphResolution
extern "C" Q_DECL_EXPORT
bool ritual_get_28QCRhiDistanceFieldGlyphCache13ReferenceFont21doubleGlyphResolution(
    QCRhiDistanceFieldGlyphCache::ReferenceFont *self) {
  return self->doubleGlyphResolution;
}

//  writes the data member bool
//      QCRhiDistanceFieldGlyphCache::ReferenceFont::doubleGlyphResolution
extern "C" Q_DECL_EXPORT
void ritual_set_28QCRhiDistanceFieldGlyphCache13ReferenceFont21doubleGlyphResolution(
    QCRhiDistanceFieldGlyphCache::ReferenceFont *self,
    bool value) {
  self->doubleGlyphResolution = value;
}

//  reads the data member int
//      QCRhiDistanceFieldGlyphCache::ReferenceFont::glyphCount
extern "C" Q_DECL_EXPORT
int ritual_get_28QCRhiDistanceFieldGlyphCache13ReferenceFont10glyphCount(
    QCRhiDistanceFieldGlyphCache::ReferenceFont *self) {
  return self->glyphCount;
}

//  writes the data member int
//      QCRhiDistanceFieldGlyphCache::ReferenceFont::glyphCount
extern "C" Q_DECL_EXPORT
void ritual_set_28QCRhiDistanceFieldGlyphCache13ReferenceFont10glyphCount(
    QCRhiDistanceFieldGlyphCache::ReferenceFont *self,
    int value) {
  self->glyphCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QCRhiDistanceFieldGlyphCache::ReferenceFont::~ReferenceFont()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QCRhiDistanceFieldGlyphCache13ReferenceFontD1Ev(
    QCRhiDistanceFieldGlyphCache::ReferenceFont *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCRhiDistanceFieldGlyphCache::ReferenceFont, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCRhiDistanceFieldGlyphCache_ReferenceFont() {
  return new QMetaType(QMetaType::fromType<QCRhiDistanceFieldGlyphCache::ReferenceFont>());
}
