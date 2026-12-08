//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsggradientcache_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsggradientcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGGradientCacheKey::QSGGradientCacheKey(const QGradientStops &stops,
//      QGradient::Spread spread)
extern "C" Q_DECL_EXPORT
QSGGradientCacheKey *ritual_ZN19QSGGradientCacheKeyC1ERK5QListISt4pairId6QColorEEN9QGradient6SpreadE(
    const QGradientStops *stops,
    QGradient::Spread spread) {
  return new QSGGradientCacheKey(*stops, spread);
}

//  bool QSGGradientCacheKey::operator==(const QSGGradientCacheKey &other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QSGGradientCacheKeyeqERKS_(
    const QSGGradientCacheKey *self,
    const QSGGradientCacheKey *other) {
  return self->operator==(*other);
}

//  QSGGradientCacheKey::~QSGGradientCacheKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSGGradientCacheKeyD1Ev(QSGGradientCacheKey *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGGradientCacheKey::QSGGradientCacheKey(const QSGGradientCacheKey
//      &other)
extern "C" Q_DECL_EXPORT
QSGGradientCacheKey *ritual_ZN19QSGGradientCacheKeyC1ERKS_(
    const QSGGradientCacheKey *other) {
  return new QSGGradientCacheKey(*other);
}

//  reads the data member QGradient::Spread QSGGradientCacheKey::spread
extern "C" Q_DECL_EXPORT
QGradient::Spread ritual_get_19QSGGradientCacheKey6spread(
    QSGGradientCacheKey *self) {
  return self->spread;
}

//  writes the data member QGradient::Spread QSGGradientCacheKey::spread
extern "C" Q_DECL_EXPORT
void ritual_set_19QSGGradientCacheKey6spread(
    QSGGradientCacheKey *self,
    QGradient::Spread value) {
  self->spread = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGGradientCacheKey, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGGradientCacheKey() {
  return new QMetaType(QMetaType::fromType<QSGGradientCacheKey>());
}
