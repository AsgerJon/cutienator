//  Written by dev_tooling.RitualGenerator from the records of QtCanvasPainte
//  r/6.12.0/QtCanvasPainter/private/qcdistancefieldglyphcache_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcdistancefieldglyphcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCDistanceFieldGlyphCache::GlyphCacheKey::~GlyphCacheKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QCDistanceFieldGlyphCache13GlyphCacheKeyD1Ev(
    QCDistanceFieldGlyphCache::GlyphCacheKey *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QCDistanceFieldGlyphCache::GlyphCacheKey::GlyphCacheKey(const
//      QCDistanceFieldGlyphCache::GlyphCacheKey &other)
extern "C" Q_DECL_EXPORT
QCDistanceFieldGlyphCache::GlyphCacheKey *ritual_ZN25QCDistanceFieldGlyphCache13GlyphCacheKeyC1ERKS0_(
    const QCDistanceFieldGlyphCache::GlyphCacheKey *other) {
  return new QCDistanceFieldGlyphCache::GlyphCacheKey(*other);
}

//  reads the data member FontKey
//      QCDistanceFieldGlyphCache::GlyphCacheKey::fontKey
extern "C" Q_DECL_EXPORT
QCDistanceFieldGlyphCache::FontKey *ritual_get_25QCDistanceFieldGlyphCache13GlyphCacheKey7fontKey(
    QCDistanceFieldGlyphCache::GlyphCacheKey *self) {
  return &self->fontKey;
}

//  writes the data member FontKey
//      QCDistanceFieldGlyphCache::GlyphCacheKey::fontKey
extern "C" Q_DECL_EXPORT
void ritual_set_25QCDistanceFieldGlyphCache13GlyphCacheKey7fontKey(
    QCDistanceFieldGlyphCache::GlyphCacheKey *self,
    const QCDistanceFieldGlyphCache::FontKey *value) {
  self->fontKey = *value;
}

//  reads the data member QString
//      QCDistanceFieldGlyphCache::GlyphCacheKey::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_25QCDistanceFieldGlyphCache13GlyphCacheKey4text(
    QCDistanceFieldGlyphCache::GlyphCacheKey *self) {
  return new QString(self->text);
}

//  writes the data member QString
//      QCDistanceFieldGlyphCache::GlyphCacheKey::text
extern "C" Q_DECL_EXPORT
void ritual_set_25QCDistanceFieldGlyphCache13GlyphCacheKey4text(
    QCDistanceFieldGlyphCache::GlyphCacheKey *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member QCanvasPainter::TextAlign
//      QCDistanceFieldGlyphCache::GlyphCacheKey::textAlign
extern "C" Q_DECL_EXPORT
QCanvasPainter::TextAlign ritual_get_25QCDistanceFieldGlyphCache13GlyphCacheKey9textAlign(
    QCDistanceFieldGlyphCache::GlyphCacheKey *self) {
  return self->textAlign;
}

//  writes the data member QCanvasPainter::TextAlign
//      QCDistanceFieldGlyphCache::GlyphCacheKey::textAlign
extern "C" Q_DECL_EXPORT
void ritual_set_25QCDistanceFieldGlyphCache13GlyphCacheKey9textAlign(
    QCDistanceFieldGlyphCache::GlyphCacheKey *self,
    QCanvasPainter::TextAlign value) {
  self->textAlign = value;
}

//  reads the data member QCanvasPainter::WrapMode
//      QCDistanceFieldGlyphCache::GlyphCacheKey::wrapMode
extern "C" Q_DECL_EXPORT
QCanvasPainter::WrapMode ritual_get_25QCDistanceFieldGlyphCache13GlyphCacheKey8wrapMode(
    QCDistanceFieldGlyphCache::GlyphCacheKey *self) {
  return self->wrapMode;
}

//  writes the data member QCanvasPainter::WrapMode
//      QCDistanceFieldGlyphCache::GlyphCacheKey::wrapMode
extern "C" Q_DECL_EXPORT
void ritual_set_25QCDistanceFieldGlyphCache13GlyphCacheKey8wrapMode(
    QCDistanceFieldGlyphCache::GlyphCacheKey *self,
    QCanvasPainter::WrapMode value) {
  self->wrapMode = value;
}

//  reads the data member QCanvasPainter::TextDirection
//      QCDistanceFieldGlyphCache::GlyphCacheKey::textDirection
extern "C" Q_DECL_EXPORT
QCanvasPainter::TextDirection ritual_get_25QCDistanceFieldGlyphCache13GlyphCacheKey13textDirection(
    QCDistanceFieldGlyphCache::GlyphCacheKey *self) {
  return self->textDirection;
}

//  writes the data member QCanvasPainter::TextDirection
//      QCDistanceFieldGlyphCache::GlyphCacheKey::textDirection
extern "C" Q_DECL_EXPORT
void ritual_set_25QCDistanceFieldGlyphCache13GlyphCacheKey13textDirection(
    QCDistanceFieldGlyphCache::GlyphCacheKey *self,
    QCanvasPainter::TextDirection value) {
  self->textDirection = value;
}

//  reads the data member float
//      QCDistanceFieldGlyphCache::GlyphCacheKey::pixelSize
extern "C" Q_DECL_EXPORT
float ritual_get_25QCDistanceFieldGlyphCache13GlyphCacheKey9pixelSize(
    QCDistanceFieldGlyphCache::GlyphCacheKey *self) {
  return self->pixelSize;
}

//  writes the data member float
//      QCDistanceFieldGlyphCache::GlyphCacheKey::pixelSize
extern "C" Q_DECL_EXPORT
void ritual_set_25QCDistanceFieldGlyphCache13GlyphCacheKey9pixelSize(
    QCDistanceFieldGlyphCache::GlyphCacheKey *self,
    float value) {
  self->pixelSize = value;
}

//  reads the data member float
//      QCDistanceFieldGlyphCache::GlyphCacheKey::lineWidth
extern "C" Q_DECL_EXPORT
float ritual_get_25QCDistanceFieldGlyphCache13GlyphCacheKey9lineWidth(
    QCDistanceFieldGlyphCache::GlyphCacheKey *self) {
  return self->lineWidth;
}

//  writes the data member float
//      QCDistanceFieldGlyphCache::GlyphCacheKey::lineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_25QCDistanceFieldGlyphCache13GlyphCacheKey9lineWidth(
    QCDistanceFieldGlyphCache::GlyphCacheKey *self,
    float value) {
  self->lineWidth = value;
}

//  reads the data member float
//      QCDistanceFieldGlyphCache::GlyphCacheKey::lineHeight
extern "C" Q_DECL_EXPORT
float ritual_get_25QCDistanceFieldGlyphCache13GlyphCacheKey10lineHeight(
    QCDistanceFieldGlyphCache::GlyphCacheKey *self) {
  return self->lineHeight;
}

//  writes the data member float
//      QCDistanceFieldGlyphCache::GlyphCacheKey::lineHeight
extern "C" Q_DECL_EXPORT
void ritual_set_25QCDistanceFieldGlyphCache13GlyphCacheKey10lineHeight(
    QCDistanceFieldGlyphCache::GlyphCacheKey *self,
    float value) {
  self->lineHeight = value;
}

//  reads the data member float
//      QCDistanceFieldGlyphCache::GlyphCacheKey::letterSpacing
extern "C" Q_DECL_EXPORT
float ritual_get_25QCDistanceFieldGlyphCache13GlyphCacheKey13letterSpacing(
    QCDistanceFieldGlyphCache::GlyphCacheKey *self) {
  return self->letterSpacing;
}

//  writes the data member float
//      QCDistanceFieldGlyphCache::GlyphCacheKey::letterSpacing
extern "C" Q_DECL_EXPORT
void ritual_set_25QCDistanceFieldGlyphCache13GlyphCacheKey13letterSpacing(
    QCDistanceFieldGlyphCache::GlyphCacheKey *self,
    float value) {
  self->letterSpacing = value;
}

//  reads the data member float
//      QCDistanceFieldGlyphCache::GlyphCacheKey::wordSpacing
extern "C" Q_DECL_EXPORT
float ritual_get_25QCDistanceFieldGlyphCache13GlyphCacheKey11wordSpacing(
    QCDistanceFieldGlyphCache::GlyphCacheKey *self) {
  return self->wordSpacing;
}

//  writes the data member float
//      QCDistanceFieldGlyphCache::GlyphCacheKey::wordSpacing
extern "C" Q_DECL_EXPORT
void ritual_set_25QCDistanceFieldGlyphCache13GlyphCacheKey11wordSpacing(
    QCDistanceFieldGlyphCache::GlyphCacheKey *self,
    float value) {
  self->wordSpacing = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCDistanceFieldGlyphCache::GlyphCacheKey, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCDistanceFieldGlyphCache_GlyphCacheKey() {
  return new QMetaType(QMetaType::fromType<QCDistanceFieldGlyphCache::GlyphCacheKey>());
}
