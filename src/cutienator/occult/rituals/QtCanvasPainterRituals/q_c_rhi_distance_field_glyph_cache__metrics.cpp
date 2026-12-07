//  Written by dev_tooling.RitualGenerator from the records of QtCanvasPainte
//  r/6.12.0/QtCanvasPainter/private/qcrhidistancefieldglyphcache_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcrhidistancefieldglyphcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QCRhiDistanceFieldGlyphCache::Metrics::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK28QCRhiDistanceFieldGlyphCache7Metrics6isNullEv(
    const QCRhiDistanceFieldGlyphCache::Metrics *self) {
  return self->isNull();
}

//  QCRhiDistanceFieldGlyphCache::Metrics::~Metrics()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QCRhiDistanceFieldGlyphCache7MetricsD1Ev(
    QCRhiDistanceFieldGlyphCache::Metrics *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCRhiDistanceFieldGlyphCache::Metrics::Metrics()
extern "C" Q_DECL_EXPORT
QCRhiDistanceFieldGlyphCache::Metrics *ritual_ZN28QCRhiDistanceFieldGlyphCache7MetricsC1Ev() {
  return new QCRhiDistanceFieldGlyphCache::Metrics();
}

//  QCRhiDistanceFieldGlyphCache::Metrics::Metrics(const
//      QCRhiDistanceFieldGlyphCache::Metrics &other)
extern "C" Q_DECL_EXPORT
QCRhiDistanceFieldGlyphCache::Metrics *ritual_ZN28QCRhiDistanceFieldGlyphCache7MetricsC1ERKS0_(
    const QCRhiDistanceFieldGlyphCache::Metrics *other) {
  return new QCRhiDistanceFieldGlyphCache::Metrics(*other);
}

//  reads the data member qreal QCRhiDistanceFieldGlyphCache::Metrics::width
extern "C" Q_DECL_EXPORT
qreal ritual_get_28QCRhiDistanceFieldGlyphCache7Metrics5width(
    QCRhiDistanceFieldGlyphCache::Metrics *self) {
  return self->width;
}

//  writes the data member qreal QCRhiDistanceFieldGlyphCache::Metrics::width
extern "C" Q_DECL_EXPORT
void ritual_set_28QCRhiDistanceFieldGlyphCache7Metrics5width(
    QCRhiDistanceFieldGlyphCache::Metrics *self,
    qreal value) {
  self->width = value;
}

//  reads the data member qreal QCRhiDistanceFieldGlyphCache::Metrics::height
extern "C" Q_DECL_EXPORT
qreal ritual_get_28QCRhiDistanceFieldGlyphCache7Metrics6height(
    QCRhiDistanceFieldGlyphCache::Metrics *self) {
  return self->height;
}

//  writes the data member qreal
//      QCRhiDistanceFieldGlyphCache::Metrics::height
extern "C" Q_DECL_EXPORT
void ritual_set_28QCRhiDistanceFieldGlyphCache7Metrics6height(
    QCRhiDistanceFieldGlyphCache::Metrics *self,
    qreal value) {
  self->height = value;
}

//  reads the data member qreal
//      QCRhiDistanceFieldGlyphCache::Metrics::baselineX
extern "C" Q_DECL_EXPORT
qreal ritual_get_28QCRhiDistanceFieldGlyphCache7Metrics9baselineX(
    QCRhiDistanceFieldGlyphCache::Metrics *self) {
  return self->baselineX;
}

//  writes the data member qreal
//      QCRhiDistanceFieldGlyphCache::Metrics::baselineX
extern "C" Q_DECL_EXPORT
void ritual_set_28QCRhiDistanceFieldGlyphCache7Metrics9baselineX(
    QCRhiDistanceFieldGlyphCache::Metrics *self,
    qreal value) {
  self->baselineX = value;
}

//  reads the data member qreal
//      QCRhiDistanceFieldGlyphCache::Metrics::baselineY
extern "C" Q_DECL_EXPORT
qreal ritual_get_28QCRhiDistanceFieldGlyphCache7Metrics9baselineY(
    QCRhiDistanceFieldGlyphCache::Metrics *self) {
  return self->baselineY;
}

//  writes the data member qreal
//      QCRhiDistanceFieldGlyphCache::Metrics::baselineY
extern "C" Q_DECL_EXPORT
void ritual_set_28QCRhiDistanceFieldGlyphCache7Metrics9baselineY(
    QCRhiDistanceFieldGlyphCache::Metrics *self,
    qreal value) {
  self->baselineY = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCRhiDistanceFieldGlyphCache::Metrics, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCRhiDistanceFieldGlyphCache_Metrics() {
  return new QMetaType(QMetaType::fromType<QCRhiDistanceFieldGlyphCache::Metrics>());
}
