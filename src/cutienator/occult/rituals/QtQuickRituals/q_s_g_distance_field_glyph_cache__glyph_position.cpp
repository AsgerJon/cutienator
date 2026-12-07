//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgadaptationlayer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgadaptationlayer_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QSGDistanceFieldGlyphCache::GlyphPosition>::QList()
extern "C" Q_DECL_EXPORT
QList<QSGDistanceFieldGlyphCache::GlyphPosition> *ritual_list_make_QSGDistanceFieldGlyphCache__GlyphPosition() {
  return new QList<QSGDistanceFieldGlyphCache::GlyphPosition>();
}

//  void QList<QSGDistanceFieldGlyphCache::GlyphPosition>::append(const
//      QSGDistanceFieldGlyphCache::GlyphPosition &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSGDistanceFieldGlyphCache__GlyphPosition(
    QList<QSGDistanceFieldGlyphCache::GlyphPosition> *self,
    const QSGDistanceFieldGlyphCache::GlyphPosition *element) {
  self->append(*element);
}

//  qsizetype QList<QSGDistanceFieldGlyphCache::GlyphPosition>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSGDistanceFieldGlyphCache__GlyphPosition(
    const QList<QSGDistanceFieldGlyphCache::GlyphPosition> *self) {
  return self->size();
}

//  const QSGDistanceFieldGlyphCache::GlyphPosition
//      &QList<QSGDistanceFieldGlyphCache::GlyphPosition>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QSGDistanceFieldGlyphCache::GlyphPosition *ritual_list_at_QSGDistanceFieldGlyphCache__GlyphPosition(
    const QList<QSGDistanceFieldGlyphCache::GlyphPosition> *self,
    long long index) {
  return new QSGDistanceFieldGlyphCache::GlyphPosition(self->at(index));
}

//  QList<QSGDistanceFieldGlyphCache::GlyphPosition>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSGDistanceFieldGlyphCache__GlyphPosition(
    QList<QSGDistanceFieldGlyphCache::GlyphPosition> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSGDistanceFieldGlyphCache::GlyphPosition::~GlyphPosition()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSGDistanceFieldGlyphCache13GlyphPositionD1Ev(
    QSGDistanceFieldGlyphCache::GlyphPosition *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGDistanceFieldGlyphCache::GlyphPosition, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGDistanceFieldGlyphCache_GlyphPosition() {
  return new QMetaType(QMetaType::fromType<QSGDistanceFieldGlyphCache::GlyphPosition>());
}

//  the QMetaType of QList<QSGDistanceFieldGlyphCache::GlyphPosition>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSGDistanceFieldGlyphCache__GlyphPosition() {
  return new QMetaType(QMetaType::fromType<QList<QSGDistanceFieldGlyphCache::GlyphPosition>>());
}

//  the QMetaSequence of QList<QSGDistanceFieldGlyphCache::GlyphPosition>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSGDistanceFieldGlyphCache__GlyphPosition() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSGDistanceFieldGlyphCache::GlyphPosition>>());
}
