//  Written by dev_tooling.RitualGenerator from the records of QtCanvasPainte
//  r/6.12.0/QtCanvasPainter/private/qcrhidistancefieldglyphcache_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcrhidistancefieldglyphcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCRhiDistanceFieldGlyphCache::GlyphData::~GlyphData()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QCRhiDistanceFieldGlyphCache9GlyphDataD1Ev(
    QCRhiDistanceFieldGlyphCache::GlyphData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qrect.h>
#include <QtGui/qpainterpath.h>

//  QCRhiDistanceFieldGlyphCache::GlyphData::GlyphData()
extern "C" Q_DECL_EXPORT
QCRhiDistanceFieldGlyphCache::GlyphData *ritual_ZN28QCRhiDistanceFieldGlyphCache9GlyphDataC1Ev() {
  return new QCRhiDistanceFieldGlyphCache::GlyphData();
}

//  QCRhiDistanceFieldGlyphCache::GlyphData::GlyphData(const
//      QCRhiDistanceFieldGlyphCache::GlyphData &other)
extern "C" Q_DECL_EXPORT
QCRhiDistanceFieldGlyphCache::GlyphData *ritual_ZN28QCRhiDistanceFieldGlyphCache9GlyphDataC1ERKS0_(
    const QCRhiDistanceFieldGlyphCache::GlyphData *other) {
  return new QCRhiDistanceFieldGlyphCache::GlyphData(*other);
}

//  reads the data member TextureInfo *
//      QCRhiDistanceFieldGlyphCache::GlyphData::texture
extern "C" Q_DECL_EXPORT
QCRhiDistanceFieldGlyphCache::TextureInfo *ritual_get_28QCRhiDistanceFieldGlyphCache9GlyphData7texture(
    QCRhiDistanceFieldGlyphCache::GlyphData *self) {
  return self->texture;
}

//  writes the data member TextureInfo *
//      QCRhiDistanceFieldGlyphCache::GlyphData::texture
extern "C" Q_DECL_EXPORT
void ritual_set_28QCRhiDistanceFieldGlyphCache9GlyphData7texture(
    QCRhiDistanceFieldGlyphCache::GlyphData *self,
    QCRhiDistanceFieldGlyphCache::TextureInfo *value) {
  self->texture = value;
}

//  reads the data member TexCoord
//      QCRhiDistanceFieldGlyphCache::GlyphData::texCoord
extern "C" Q_DECL_EXPORT
QCRhiDistanceFieldGlyphCache::TexCoord *ritual_get_28QCRhiDistanceFieldGlyphCache9GlyphData8texCoord(
    QCRhiDistanceFieldGlyphCache::GlyphData *self) {
  return &self->texCoord;
}

//  writes the data member TexCoord
//      QCRhiDistanceFieldGlyphCache::GlyphData::texCoord
extern "C" Q_DECL_EXPORT
void ritual_set_28QCRhiDistanceFieldGlyphCache9GlyphData8texCoord(
    QCRhiDistanceFieldGlyphCache::GlyphData *self,
    const QCRhiDistanceFieldGlyphCache::TexCoord *value) {
  self->texCoord = *value;
}

//  reads the data member QRectF
//      QCRhiDistanceFieldGlyphCache::GlyphData::boundingRect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_28QCRhiDistanceFieldGlyphCache9GlyphData12boundingRect(
    QCRhiDistanceFieldGlyphCache::GlyphData *self) {
  return &self->boundingRect;
}

//  writes the data member QRectF
//      QCRhiDistanceFieldGlyphCache::GlyphData::boundingRect
extern "C" Q_DECL_EXPORT
void ritual_set_28QCRhiDistanceFieldGlyphCache9GlyphData12boundingRect(
    QCRhiDistanceFieldGlyphCache::GlyphData *self,
    const QRectF *value) {
  self->boundingRect = *value;
}

//  reads the data member QPainterPath
//      QCRhiDistanceFieldGlyphCache::GlyphData::path
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_28QCRhiDistanceFieldGlyphCache9GlyphData4path(
    QCRhiDistanceFieldGlyphCache::GlyphData *self) {
  return &self->path;
}

//  writes the data member QPainterPath
//      QCRhiDistanceFieldGlyphCache::GlyphData::path
extern "C" Q_DECL_EXPORT
void ritual_set_28QCRhiDistanceFieldGlyphCache9GlyphData4path(
    QCRhiDistanceFieldGlyphCache::GlyphData *self,
    const QPainterPath *value) {
  self->path = *value;
}

//  reads the data member quint32
//      QCRhiDistanceFieldGlyphCache::GlyphData::ref
extern "C" Q_DECL_EXPORT
quint32 ritual_get_28QCRhiDistanceFieldGlyphCache9GlyphData3ref(
    QCRhiDistanceFieldGlyphCache::GlyphData *self) {
  return self->ref;
}

//  writes the data member quint32
//      QCRhiDistanceFieldGlyphCache::GlyphData::ref
extern "C" Q_DECL_EXPORT
void ritual_set_28QCRhiDistanceFieldGlyphCache9GlyphData3ref(
    QCRhiDistanceFieldGlyphCache::GlyphData *self,
    quint32 value) {
  self->ref = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCRhiDistanceFieldGlyphCache::GlyphData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCRhiDistanceFieldGlyphCache_GlyphData() {
  return new QMetaType(QMetaType::fromType<QCRhiDistanceFieldGlyphCache::GlyphData>());
}
