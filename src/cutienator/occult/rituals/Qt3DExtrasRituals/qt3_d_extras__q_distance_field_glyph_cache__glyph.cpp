//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/6.12.0/Qt3DExtras/private/qdistancefieldglyphcache_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <Qt3DExtras/Qt3DExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/private/qdistancefieldglyphcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DExtras::QDistanceFieldGlyphCache::Glyph::~Glyph()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras24QDistanceFieldGlyphCache5GlyphD1Ev(
    Qt3DExtras::QDistanceFieldGlyphCache::Glyph *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qrect.h>
#include <QtCore/qlist.h>

//  Qt3DExtras::QDistanceFieldGlyphCache::Glyph::Glyph()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QDistanceFieldGlyphCache::Glyph *ritual_ZN10Qt3DExtras24QDistanceFieldGlyphCache5GlyphC1Ev() {
  return new Qt3DExtras::QDistanceFieldGlyphCache::Glyph();
}

//  Qt3DExtras::QDistanceFieldGlyphCache::Glyph::Glyph(const
//      Qt3DExtras::QDistanceFieldGlyphCache::Glyph &other)
extern "C" Q_DECL_EXPORT
Qt3DExtras::QDistanceFieldGlyphCache::Glyph *ritual_ZN10Qt3DExtras24QDistanceFieldGlyphCache5GlyphC1ERKS1_(
    const Qt3DExtras::QDistanceFieldGlyphCache::Glyph *other) {
  return new Qt3DExtras::QDistanceFieldGlyphCache::Glyph(*other);
}

//  reads the data member Qt3DRender::QAbstractTexture *
//      Qt3DExtras::QDistanceFieldGlyphCache::Glyph::texture
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture *ritual_get_10Qt3DExtras24QDistanceFieldGlyphCache5Glyph7texture(
    Qt3DExtras::QDistanceFieldGlyphCache::Glyph *self) {
  return self->texture;
}

//  writes the data member Qt3DRender::QAbstractTexture *
//      Qt3DExtras::QDistanceFieldGlyphCache::Glyph::texture
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras24QDistanceFieldGlyphCache5Glyph7texture(
    Qt3DExtras::QDistanceFieldGlyphCache::Glyph *self,
    Qt3DRender::QAbstractTexture *value) {
  self->texture = value;
}

//  reads the data member QRectF
//      Qt3DExtras::QDistanceFieldGlyphCache::Glyph::glyphPathBoundingRect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_10Qt3DExtras24QDistanceFieldGlyphCache5Glyph21glyphPathBoundingRect(
    Qt3DExtras::QDistanceFieldGlyphCache::Glyph *self) {
  return &self->glyphPathBoundingRect;
}

//  writes the data member QRectF
//      Qt3DExtras::QDistanceFieldGlyphCache::Glyph::glyphPathBoundingRect
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras24QDistanceFieldGlyphCache5Glyph21glyphPathBoundingRect(
    Qt3DExtras::QDistanceFieldGlyphCache::Glyph *self,
    const QRectF *value) {
  self->glyphPathBoundingRect = *value;
}

//  reads the data member QRectF
//      Qt3DExtras::QDistanceFieldGlyphCache::Glyph::texCoords
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_10Qt3DExtras24QDistanceFieldGlyphCache5Glyph9texCoords(
    Qt3DExtras::QDistanceFieldGlyphCache::Glyph *self) {
  return &self->texCoords;
}

//  writes the data member QRectF
//      Qt3DExtras::QDistanceFieldGlyphCache::Glyph::texCoords
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras24QDistanceFieldGlyphCache5Glyph9texCoords(
    Qt3DExtras::QDistanceFieldGlyphCache::Glyph *self,
    const QRectF *value) {
  self->texCoords = *value;
}

//  QList<Qt3DExtras::QDistanceFieldGlyphCache::Glyph>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DExtras::QDistanceFieldGlyphCache::Glyph> *ritual_list_make_Qt3DExtras__QDistanceFieldGlyphCache__Glyph() {
  return new QList<Qt3DExtras::QDistanceFieldGlyphCache::Glyph>();
}

//  void QList<Qt3DExtras::QDistanceFieldGlyphCache::Glyph>::append(const
//      Qt3DExtras::QDistanceFieldGlyphCache::Glyph &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DExtras__QDistanceFieldGlyphCache__Glyph(
    QList<Qt3DExtras::QDistanceFieldGlyphCache::Glyph> *self,
    const Qt3DExtras::QDistanceFieldGlyphCache::Glyph *element) {
  self->append(*element);
}

//  qsizetype QList<Qt3DExtras::QDistanceFieldGlyphCache::Glyph>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DExtras__QDistanceFieldGlyphCache__Glyph(
    const QList<Qt3DExtras::QDistanceFieldGlyphCache::Glyph> *self) {
  return self->size();
}

//  const Qt3DExtras::QDistanceFieldGlyphCache::Glyph
//      &QList<Qt3DExtras::QDistanceFieldGlyphCache::Glyph>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
Qt3DExtras::QDistanceFieldGlyphCache::Glyph *ritual_list_at_Qt3DExtras__QDistanceFieldGlyphCache__Glyph(
    const QList<Qt3DExtras::QDistanceFieldGlyphCache::Glyph> *self,
    long long index) {
  return new Qt3DExtras::QDistanceFieldGlyphCache::Glyph(self->at(index));
}

//  QList<Qt3DExtras::QDistanceFieldGlyphCache::Glyph>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DExtras__QDistanceFieldGlyphCache__Glyph(
    QList<Qt3DExtras::QDistanceFieldGlyphCache::Glyph> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DExtras::QDistanceFieldGlyphCache::Glyph, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DExtras_QDistanceFieldGlyphCache_Glyph() {
  return new QMetaType(QMetaType::fromType<Qt3DExtras::QDistanceFieldGlyphCache::Glyph>());
}

//  the QMetaType of QList<Qt3DExtras::QDistanceFieldGlyphCache::Glyph>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DExtras__QDistanceFieldGlyphCache__Glyph() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DExtras::QDistanceFieldGlyphCache::Glyph>>());
}

//  the QMetaSequence of QList<Qt3DExtras::QDistanceFieldGlyphCache::Glyph>,
//      as QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DExtras__QDistanceFieldGlyphCache__Glyph() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DExtras::QDistanceFieldGlyphCache::Glyph>>());
}
