//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgadaptationlayer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgadaptationlayer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QSGDistanceFieldGlyphCache::Metrics::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QSGDistanceFieldGlyphCache7Metrics6isNullEv(
    const QSGDistanceFieldGlyphCache::Metrics *self) {
  return self->isNull();
}

//  QSGDistanceFieldGlyphCache::Metrics::~Metrics()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSGDistanceFieldGlyphCache7MetricsD1Ev(
    QSGDistanceFieldGlyphCache::Metrics *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGDistanceFieldGlyphCache::Metrics::Metrics()
extern "C" Q_DECL_EXPORT
QSGDistanceFieldGlyphCache::Metrics *ritual_ZN26QSGDistanceFieldGlyphCache7MetricsC1Ev() {
  return new QSGDistanceFieldGlyphCache::Metrics();
}

//  QSGDistanceFieldGlyphCache::Metrics::Metrics(const
//      QSGDistanceFieldGlyphCache::Metrics &other)
extern "C" Q_DECL_EXPORT
QSGDistanceFieldGlyphCache::Metrics *ritual_ZN26QSGDistanceFieldGlyphCache7MetricsC1ERKS0_(
    const QSGDistanceFieldGlyphCache::Metrics *other) {
  return new QSGDistanceFieldGlyphCache::Metrics(*other);
}

//  reads the data member qreal QSGDistanceFieldGlyphCache::Metrics::width
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QSGDistanceFieldGlyphCache7Metrics5width(
    QSGDistanceFieldGlyphCache::Metrics *self) {
  return self->width;
}

//  writes the data member qreal QSGDistanceFieldGlyphCache::Metrics::width
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGDistanceFieldGlyphCache7Metrics5width(
    QSGDistanceFieldGlyphCache::Metrics *self,
    qreal value) {
  self->width = value;
}

//  reads the data member qreal QSGDistanceFieldGlyphCache::Metrics::height
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QSGDistanceFieldGlyphCache7Metrics6height(
    QSGDistanceFieldGlyphCache::Metrics *self) {
  return self->height;
}

//  writes the data member qreal QSGDistanceFieldGlyphCache::Metrics::height
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGDistanceFieldGlyphCache7Metrics6height(
    QSGDistanceFieldGlyphCache::Metrics *self,
    qreal value) {
  self->height = value;
}

//  reads the data member qreal
//      QSGDistanceFieldGlyphCache::Metrics::baselineX
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QSGDistanceFieldGlyphCache7Metrics9baselineX(
    QSGDistanceFieldGlyphCache::Metrics *self) {
  return self->baselineX;
}

//  writes the data member qreal
//      QSGDistanceFieldGlyphCache::Metrics::baselineX
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGDistanceFieldGlyphCache7Metrics9baselineX(
    QSGDistanceFieldGlyphCache::Metrics *self,
    qreal value) {
  self->baselineX = value;
}

//  reads the data member qreal
//      QSGDistanceFieldGlyphCache::Metrics::baselineY
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QSGDistanceFieldGlyphCache7Metrics9baselineY(
    QSGDistanceFieldGlyphCache::Metrics *self) {
  return self->baselineY;
}

//  writes the data member qreal
//      QSGDistanceFieldGlyphCache::Metrics::baselineY
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGDistanceFieldGlyphCache7Metrics9baselineY(
    QSGDistanceFieldGlyphCache::Metrics *self,
    qreal value) {
  self->baselineY = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGDistanceFieldGlyphCache::Metrics, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGDistanceFieldGlyphCache_Metrics() {
  return new QMetaType(QMetaType::fromType<QSGDistanceFieldGlyphCache::Metrics>());
}
