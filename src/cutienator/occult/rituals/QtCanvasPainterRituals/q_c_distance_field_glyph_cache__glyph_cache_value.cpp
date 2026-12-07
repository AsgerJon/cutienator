//  Written by dev_tooling.RitualGenerator from the records of QtCanvasPainte
//  r/6.12.0/QtCanvasPainter/private/qcdistancefieldglyphcache_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcdistancefieldglyphcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCDistanceFieldGlyphCache::GlyphCacheValue::~GlyphCacheValue()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QCDistanceFieldGlyphCache15GlyphCacheValueD1Ev(
    QCDistanceFieldGlyphCache::GlyphCacheValue *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qglyphrun.h>
#include <QtCore/qrect.h>
#include <QtCore/qlist.h>

//  QCDistanceFieldGlyphCache::GlyphCacheValue::GlyphCacheValue()
extern "C" Q_DECL_EXPORT
QCDistanceFieldGlyphCache::GlyphCacheValue *ritual_ZN25QCDistanceFieldGlyphCache15GlyphCacheValueC1Ev() {
  return new QCDistanceFieldGlyphCache::GlyphCacheValue();
}

//  QCDistanceFieldGlyphCache::GlyphCacheValue::GlyphCacheValue(const
//      QCDistanceFieldGlyphCache::GlyphCacheValue &other)
extern "C" Q_DECL_EXPORT
QCDistanceFieldGlyphCache::GlyphCacheValue *ritual_ZN25QCDistanceFieldGlyphCache15GlyphCacheValueC1ERKS0_(
    const QCDistanceFieldGlyphCache::GlyphCacheValue *other) {
  return new QCDistanceFieldGlyphCache::GlyphCacheValue(*other);
}

//  reads the data member QList<QGlyphRun>
//      QCDistanceFieldGlyphCache::GlyphCacheValue::runs
extern "C" Q_DECL_EXPORT
QList<QGlyphRun> *ritual_get_25QCDistanceFieldGlyphCache15GlyphCacheValue4runs(
    QCDistanceFieldGlyphCache::GlyphCacheValue *self) {
  return &self->runs;
}

//  writes the data member QList<QGlyphRun>
//      QCDistanceFieldGlyphCache::GlyphCacheValue::runs
extern "C" Q_DECL_EXPORT
void ritual_set_25QCDistanceFieldGlyphCache15GlyphCacheValue4runs(
    QCDistanceFieldGlyphCache::GlyphCacheValue *self,
    const QList<QGlyphRun> *value) {
  self->runs = *value;
}

//  reads the data member QRectF
//      QCDistanceFieldGlyphCache::GlyphCacheValue::rect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_25QCDistanceFieldGlyphCache15GlyphCacheValue4rect(
    QCDistanceFieldGlyphCache::GlyphCacheValue *self) {
  return &self->rect;
}

//  writes the data member QRectF
//      QCDistanceFieldGlyphCache::GlyphCacheValue::rect
extern "C" Q_DECL_EXPORT
void ritual_set_25QCDistanceFieldGlyphCache15GlyphCacheValue4rect(
    QCDistanceFieldGlyphCache::GlyphCacheValue *self,
    const QRectF *value) {
  self->rect = *value;
}

//  reads the data member int
//      QCDistanceFieldGlyphCache::GlyphCacheValue::usageCounter
extern "C" Q_DECL_EXPORT
int ritual_get_25QCDistanceFieldGlyphCache15GlyphCacheValue12usageCounter(
    QCDistanceFieldGlyphCache::GlyphCacheValue *self) {
  return self->usageCounter;
}

//  writes the data member int
//      QCDistanceFieldGlyphCache::GlyphCacheValue::usageCounter
extern "C" Q_DECL_EXPORT
void ritual_set_25QCDistanceFieldGlyphCache15GlyphCacheValue12usageCounter(
    QCDistanceFieldGlyphCache::GlyphCacheValue *self,
    int value) {
  self->usageCounter = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCDistanceFieldGlyphCache::GlyphCacheValue, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCDistanceFieldGlyphCache_GlyphCacheValue() {
  return new QMetaType(QMetaType::fromType<QCDistanceFieldGlyphCache::GlyphCacheValue>());
}
