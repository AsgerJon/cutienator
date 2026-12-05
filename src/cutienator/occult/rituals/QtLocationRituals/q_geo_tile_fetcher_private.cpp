//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeotilefetcher_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/6.12.0/QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/6.12.0/QtLocation/private/qgeotilefetcher_p.h>
#include <QtLocation/6.12.0/QtLocation/private/qgeotilefetcher_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGeoTileFetcher *QGeoTileFetcherPrivate::q_func()
extern "C" Q_DECL_EXPORT
QGeoTileFetcher *ritual_ZN22QGeoTileFetcherPrivate6q_funcEv(
    QGeoTileFetcherPrivate *self) {
  return self->q_func();
}

//  const QGeoTileFetcher *QGeoTileFetcherPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QGeoTileFetcher *ritual_ZNK22QGeoTileFetcherPrivate6q_funcEv(
    const QGeoTileFetcherPrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtLocation/6.12.0/QtLocation/private/qgeotilespec_p.h>
#include <QtCore/qlist.h>

//  QGeoTileFetcherPrivate::QGeoTileFetcherPrivate()
extern "C" Q_DECL_EXPORT
QGeoTileFetcherPrivate *ritual_ZN22QGeoTileFetcherPrivateC1Ev() {
  return new QGeoTileFetcherPrivate();
}

//  reads the data member QList<QGeoTileSpec> QGeoTileFetcherPrivate::queue_
extern "C" Q_DECL_EXPORT
QList<QGeoTileSpec> *ritual_get_22QGeoTileFetcherPrivate6queue_(
    QGeoTileFetcherPrivate *self) {
  return &self->queue_;
}

//  writes the data member QList<QGeoTileSpec> QGeoTileFetcherPrivate::queue_
extern "C" Q_DECL_EXPORT
void ritual_set_22QGeoTileFetcherPrivate6queue_(
    QGeoTileFetcherPrivate *self,
    const QList<QGeoTileSpec> *value) {
  self->queue_ = *value;
}

//  reads the data member QGeoMappingManagerEngine *
//      QGeoTileFetcherPrivate::engine_
extern "C" Q_DECL_EXPORT
QGeoMappingManagerEngine *ritual_get_22QGeoTileFetcherPrivate7engine_(
    QGeoTileFetcherPrivate *self) {
  return self->engine_;
}

//  writes the data member QGeoMappingManagerEngine *
//      QGeoTileFetcherPrivate::engine_
extern "C" Q_DECL_EXPORT
void ritual_set_22QGeoTileFetcherPrivate7engine_(
    QGeoTileFetcherPrivate *self,
    QGeoMappingManagerEngine *value) {
  self->engine_ = value;
}

//  reads the data member bool QGeoTileFetcherPrivate::enabled_
extern "C" Q_DECL_EXPORT
bool ritual_get_22QGeoTileFetcherPrivate8enabled_(
    QGeoTileFetcherPrivate *self) {
  return self->enabled_;
}

//  writes the data member bool QGeoTileFetcherPrivate::enabled_
extern "C" Q_DECL_EXPORT
void ritual_set_22QGeoTileFetcherPrivate8enabled_(
    QGeoTileFetcherPrivate *self,
    bool value) {
  self->enabled_ = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtLocation/6.12.0/QtLocation/private/qgeotiledmapreply_p.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QHash<QGeoTileSpec, QGeoTiledMapReply *>
//      QGeoTileFetcherPrivate::invmap_
extern "C" Q_DECL_EXPORT
QHash<QGeoTileSpec, QGeoTiledMapReply *> *ritual_get_22QGeoTileFetcherPrivate7invmap_(
    QGeoTileFetcherPrivate *self) {
  return &self->invmap_;
}

//  writes the data member QHash<QGeoTileSpec, QGeoTiledMapReply *>
//      QGeoTileFetcherPrivate::invmap_
extern "C" Q_DECL_EXPORT
void ritual_set_22QGeoTileFetcherPrivate7invmap_(
    QGeoTileFetcherPrivate *self,
    const QHash<QGeoTileSpec, QGeoTiledMapReply *> *value) {
  self->invmap_ = *value;
}
