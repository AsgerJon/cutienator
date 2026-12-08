//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeotilefetcher_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeotilefetcher_p.h>
#include <QtLocation/private/qgeotilefetcher_p_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QGeoTileFetcherPrivate that Python can take functions over in. Every QGeoTileFetcherPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQGeoTileFetcherPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQGeoTileFetcherPrivate : public QGeoTileFetcherPrivate {
public:
  using QGeoTileFetcherPrivate::QGeoTileFetcherPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGeoTileFetcherPrivateCall0 cuteCall = reinterpret_cast<CuteQGeoTileFetcherPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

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

#include <QtLocation/private/qgeotilespec_p.h>
#include <QtCore/qlist.h>

//  QGeoTileFetcherPrivate::QGeoTileFetcherPrivate()
extern "C" Q_DECL_EXPORT
QGeoTileFetcherPrivate *ritual_ZN22QGeoTileFetcherPrivateC1Ev() {
  return new CuteQGeoTileFetcherPrivate();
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

#include <QtLocation/private/qgeotiledmapreply_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQGeoTileFetcherPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGeoTileFetcherPrivate(
    QGeoTileFetcherPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGeoTileFetcherPrivate *>(self)->take(key, call);
}

//  the QMetaType of QGeoTileFetcherPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoTileFetcherPrivate() {
  return new QMetaType(QMetaType::fromType<QGeoTileFetcherPrivate>());
}
