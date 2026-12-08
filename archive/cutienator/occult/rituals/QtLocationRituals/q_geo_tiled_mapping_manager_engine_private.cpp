//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeotiledmappingmanagerengine_p_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeotiledmappingmanagerengine_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qsize.h>

//  QGeoTiledMappingManagerEnginePrivate::QGeoTiledMappingManagerEnginePrivat
//      e()
extern "C" Q_DECL_EXPORT
QGeoTiledMappingManagerEnginePrivate *ritual_ZN36QGeoTiledMappingManagerEnginePrivateC1Ev() {
  return new QGeoTiledMappingManagerEnginePrivate();
}

//  reads the data member QSize
//      QGeoTiledMappingManagerEnginePrivate::tileSize_
extern "C" Q_DECL_EXPORT
QSize *ritual_get_36QGeoTiledMappingManagerEnginePrivate9tileSize_(
    QGeoTiledMappingManagerEnginePrivate *self) {
  return &self->tileSize_;
}

//  writes the data member QSize
//      QGeoTiledMappingManagerEnginePrivate::tileSize_
extern "C" Q_DECL_EXPORT
void ritual_set_36QGeoTiledMappingManagerEnginePrivate9tileSize_(
    QGeoTiledMappingManagerEnginePrivate *self,
    const QSize *value) {
  self->tileSize_ = *value;
}

//  reads the data member int
//      QGeoTiledMappingManagerEnginePrivate::m_tileVersion
extern "C" Q_DECL_EXPORT
int ritual_get_36QGeoTiledMappingManagerEnginePrivate13m_tileVersion(
    QGeoTiledMappingManagerEnginePrivate *self) {
  return self->m_tileVersion;
}

//  writes the data member int
//      QGeoTiledMappingManagerEnginePrivate::m_tileVersion
extern "C" Q_DECL_EXPORT
void ritual_set_36QGeoTiledMappingManagerEnginePrivate13m_tileVersion(
    QGeoTiledMappingManagerEnginePrivate *self,
    int value) {
  self->m_tileVersion = value;
}

//  reads the data member QAbstractGeoTileCache::CacheAreas
//      QGeoTiledMappingManagerEnginePrivate::cacheHint_
extern "C" Q_DECL_EXPORT
int ritual_get_36QGeoTiledMappingManagerEnginePrivate10cacheHint_(
    QGeoTiledMappingManagerEnginePrivate *self) {
  return static_cast<int>(self->cacheHint_.toInt());
}

//  writes the data member QAbstractGeoTileCache::CacheAreas
//      QGeoTiledMappingManagerEnginePrivate::cacheHint_
extern "C" Q_DECL_EXPORT
void ritual_set_36QGeoTiledMappingManagerEnginePrivate10cacheHint_(
    QGeoTiledMappingManagerEnginePrivate *self,
    int value) {
  self->cacheHint_ = QFlags<QAbstractGeoTileCache::CacheArea>::fromInt(value);
}

//  reads the data member QGeoTileFetcher *
//      QGeoTiledMappingManagerEnginePrivate::fetcher_
extern "C" Q_DECL_EXPORT
QGeoTileFetcher *ritual_get_36QGeoTiledMappingManagerEnginePrivate8fetcher_(
    QGeoTiledMappingManagerEnginePrivate *self) {
  return self->fetcher_;
}

//  writes the data member QGeoTileFetcher *
//      QGeoTiledMappingManagerEnginePrivate::fetcher_
extern "C" Q_DECL_EXPORT
void ritual_set_36QGeoTiledMappingManagerEnginePrivate8fetcher_(
    QGeoTiledMappingManagerEnginePrivate *self,
    QGeoTileFetcher *value) {
  self->fetcher_ = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoTiledMappingManagerEnginePrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoTiledMappingManagerEnginePrivate() {
  return new QMetaType(QMetaType::fromType<QGeoTiledMappingManagerEnginePrivate>());
}
