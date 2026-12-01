//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsggradientcache_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qsggradientcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGGradientCache::IndexHolder::~IndexHolder()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGGradientCache11IndexHolderD1Ev(
    QSGGradientCache::IndexHolder *self) {
  delete self;
}

//  QSGGradientCache::IndexHolder::IndexHolder()
extern "C" Q_DECL_EXPORT
QSGGradientCache::IndexHolder *ritual_ZN16QSGGradientCache11IndexHolderC1Ev() {
  return new QSGGradientCache::IndexHolder();
}

//  reads the data member qsizetype QSGGradientCache::IndexHolder::idx
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_16QSGGradientCache11IndexHolder3idx(
    QSGGradientCache::IndexHolder *self) {
  return self->idx;
}

//  writes the data member qsizetype QSGGradientCache::IndexHolder::idx
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGGradientCache11IndexHolder3idx(
    QSGGradientCache::IndexHolder *self,
    qsizetype value) {
  self->idx = value;
}
