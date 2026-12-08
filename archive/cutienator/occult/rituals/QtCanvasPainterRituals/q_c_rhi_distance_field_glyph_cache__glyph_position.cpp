//  Written by dev_tooling.RitualGenerator from the records of QtCanvasPainte
//  r/6.12.0/QtCanvasPainter/private/qcrhidistancefieldglyphcache_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcrhidistancefieldglyphcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCRhiDistanceFieldGlyphCache::GlyphPosition::~GlyphPosition()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QCRhiDistanceFieldGlyphCache13GlyphPositionD1Ev(
    QCRhiDistanceFieldGlyphCache::GlyphPosition *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qpoint.h>
#include <QtCore/qlist.h>

//  QCRhiDistanceFieldGlyphCache::GlyphPosition::GlyphPosition()
extern "C" Q_DECL_EXPORT
QCRhiDistanceFieldGlyphCache::GlyphPosition *ritual_ZN28QCRhiDistanceFieldGlyphCache13GlyphPositionC1Ev() {
  return new QCRhiDistanceFieldGlyphCache::GlyphPosition();
}

//  QCRhiDistanceFieldGlyphCache::GlyphPosition::GlyphPosition(const
//      QCRhiDistanceFieldGlyphCache::GlyphPosition &other)
extern "C" Q_DECL_EXPORT
QCRhiDistanceFieldGlyphCache::GlyphPosition *ritual_ZN28QCRhiDistanceFieldGlyphCache13GlyphPositionC1ERKS0_(
    const QCRhiDistanceFieldGlyphCache::GlyphPosition *other) {
  return new QCRhiDistanceFieldGlyphCache::GlyphPosition(*other);
}

//  reads the data member glyph_t
//      QCRhiDistanceFieldGlyphCache::GlyphPosition::glyph
extern "C" Q_DECL_EXPORT
glyph_t ritual_get_28QCRhiDistanceFieldGlyphCache13GlyphPosition5glyph(
    QCRhiDistanceFieldGlyphCache::GlyphPosition *self) {
  return self->glyph;
}

//  writes the data member glyph_t
//      QCRhiDistanceFieldGlyphCache::GlyphPosition::glyph
extern "C" Q_DECL_EXPORT
void ritual_set_28QCRhiDistanceFieldGlyphCache13GlyphPosition5glyph(
    QCRhiDistanceFieldGlyphCache::GlyphPosition *self,
    glyph_t value) {
  self->glyph = value;
}

//  reads the data member QPointF
//      QCRhiDistanceFieldGlyphCache::GlyphPosition::position
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_28QCRhiDistanceFieldGlyphCache13GlyphPosition8position(
    QCRhiDistanceFieldGlyphCache::GlyphPosition *self) {
  return &self->position;
}

//  writes the data member QPointF
//      QCRhiDistanceFieldGlyphCache::GlyphPosition::position
extern "C" Q_DECL_EXPORT
void ritual_set_28QCRhiDistanceFieldGlyphCache13GlyphPosition8position(
    QCRhiDistanceFieldGlyphCache::GlyphPosition *self,
    const QPointF *value) {
  self->position = *value;
}

//  QList<QCRhiDistanceFieldGlyphCache::GlyphPosition>::QList()
extern "C" Q_DECL_EXPORT
QList<QCRhiDistanceFieldGlyphCache::GlyphPosition> *ritual_list_make_QCRhiDistanceFieldGlyphCache__GlyphPosition() {
  return new QList<QCRhiDistanceFieldGlyphCache::GlyphPosition>();
}

//  void QList<QCRhiDistanceFieldGlyphCache::GlyphPosition>::append(const
//      QCRhiDistanceFieldGlyphCache::GlyphPosition &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QCRhiDistanceFieldGlyphCache__GlyphPosition(
    QList<QCRhiDistanceFieldGlyphCache::GlyphPosition> *self,
    const QCRhiDistanceFieldGlyphCache::GlyphPosition *element) {
  self->append(*element);
}

//  qsizetype QList<QCRhiDistanceFieldGlyphCache::GlyphPosition>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QCRhiDistanceFieldGlyphCache__GlyphPosition(
    const QList<QCRhiDistanceFieldGlyphCache::GlyphPosition> *self) {
  return self->size();
}

//  const QCRhiDistanceFieldGlyphCache::GlyphPosition
//      &QList<QCRhiDistanceFieldGlyphCache::GlyphPosition>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QCRhiDistanceFieldGlyphCache::GlyphPosition *ritual_list_at_QCRhiDistanceFieldGlyphCache__GlyphPosition(
    const QList<QCRhiDistanceFieldGlyphCache::GlyphPosition> *self,
    long long index) {
  return new QCRhiDistanceFieldGlyphCache::GlyphPosition(self->at(index));
}

//  QList<QCRhiDistanceFieldGlyphCache::GlyphPosition>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QCRhiDistanceFieldGlyphCache__GlyphPosition(
    QList<QCRhiDistanceFieldGlyphCache::GlyphPosition> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCRhiDistanceFieldGlyphCache::GlyphPosition, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCRhiDistanceFieldGlyphCache_GlyphPosition() {
  return new QMetaType(QMetaType::fromType<QCRhiDistanceFieldGlyphCache::GlyphPosition>());
}

//  the QMetaType of QList<QCRhiDistanceFieldGlyphCache::GlyphPosition>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QCRhiDistanceFieldGlyphCache__GlyphPosition() {
  return new QMetaType(QMetaType::fromType<QList<QCRhiDistanceFieldGlyphCache::GlyphPosition>>());
}

//  the QMetaSequence of QList<QCRhiDistanceFieldGlyphCache::GlyphPosition>,
//      as QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QCRhiDistanceFieldGlyphCache__GlyphPosition() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QCRhiDistanceFieldGlyphCache::GlyphPosition>>());
}
