//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsggradientcache_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsggradientcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGGradientCache::QSGGradientCache()
extern "C" Q_DECL_EXPORT
QSGGradientCache *ritual_ZN16QSGGradientCacheC1Ev() {
  return new QSGGradientCache();
}

//  QSGGradientCache::~QSGGradientCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGGradientCacheD1Ev(QSGGradientCache *self) {
  delete self;
}

//  QSGGradientCache *QSGGradientCache::cacheForRhi(QRhi *rhi)
extern "C" Q_DECL_EXPORT
QSGGradientCache *ritual_ZN16QSGGradientCache11cacheForRhiEP4QRhi(
    QRhi *rhi) {
  return QSGGradientCache::cacheForRhi(rhi);
}

//  QSGTexture *QSGGradientCache::get(const QSGGradientCacheKey &grad)
extern "C" Q_DECL_EXPORT
QSGTexture *ritual_ZN16QSGGradientCache3getERK19QSGGradientCacheKey(
    QSGGradientCache *self,
    const QSGGradientCacheKey *grad) {
  return self->get(*grad);
}

//  void QSGGradientCache::setTextureData(QSGPlainTexture *tx, const
//      QSGGradientCacheKey &grad)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGGradientCache14setTextureDataEP15QSGPlainTextureRK19QSGGradientCacheKey(
    QSGGradientCache *self,
    QSGPlainTexture *tx,
    const QSGGradientCacheKey *grad) {
  self->setTextureData(tx, *grad);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick/private/qsgplaintexture_p.h>
#include <QtCore/qlist.h>

//  reads the data member QList<QSGPlainTexture *>
//      QSGGradientCache::m_textures
extern "C" Q_DECL_EXPORT
QList<QSGPlainTexture *> *ritual_get_16QSGGradientCache10m_textures(
    QSGGradientCache *self) {
  return &self->m_textures;
}

//  writes the data member QList<QSGPlainTexture *>
//      QSGGradientCache::m_textures
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGGradientCache10m_textures(
    QSGGradientCache *self,
    const QList<QSGPlainTexture *> *value) {
  self->m_textures = *value;
}

//  reads the data member qsizetype QSGGradientCache::m_freeIndex
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_16QSGGradientCache11m_freeIndex(
    QSGGradientCache *self) {
  return self->m_freeIndex;
}

//  writes the data member qsizetype QSGGradientCache::m_freeIndex
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGGradientCache11m_freeIndex(
    QSGGradientCache *self,
    qsizetype value) {
  self->m_freeIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGGradientCache, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGGradientCache() {
  return new QMetaType(QMetaType::fromType<QSGGradientCache>());
}
