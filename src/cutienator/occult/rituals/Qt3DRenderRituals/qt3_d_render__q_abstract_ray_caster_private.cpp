//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qabstractraycaster_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qabstractraycaster_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DRender::QAbstractRayCasterPrivate that Python can take functions over in. Every Qt3DRender::QAbstractRayCasterPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_QAbstractRayCasterPrivateCall0)(const void *, const QList<Qt3DRender::QRayCasterHit> *, int *);
typedef void (*CuteQt3DRender_QAbstractRayCasterPrivateCall1)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DRender_QAbstractRayCasterPrivateCall2)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QAbstractRayCasterPrivateCall3)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QAbstractRayCasterPrivate : public Qt3DRender::QAbstractRayCasterPrivate {
public:
  using Qt3DRender::QAbstractRayCasterPrivate::QAbstractRayCasterPrivate;
  void *taken[4] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN10Qt3DRender25QAbstractRayCasterPrivate12dispatchHitsERK5QListINS_13QRayCasterHitEE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate8setSceneEPNS_6QSceneE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate6updateEv")) {
      taken[2] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void Qt3DRender::QAbstractRayCasterPrivate::dispatchHits(const
  //      QAbstractRayCaster::Hits &hits)
  void dispatchHits(
      const Qt3DRender::QAbstractRayCaster::Hits &hits) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQt3DRender_QAbstractRayCasterPrivateCall0 cuteCall = reinterpret_cast<CuteQt3DRender_QAbstractRayCasterPrivateCall0>(taken[0]);
      cuteCall(this, &hits, &cuteHandled);
      if (cuteHandled) return;
    }
    Qt3DRender::QAbstractRayCasterPrivate::dispatchHits(hits);
  }

  //  void Qt3DCore::QNodePrivate::setScene(QScene *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQt3DRender_QAbstractRayCasterPrivateCall1 cuteCall = reinterpret_cast<CuteQt3DRender_QAbstractRayCasterPrivateCall1>(taken[1]);
      cuteCall(this, scene, &cuteHandled);
      if (cuteHandled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQt3DRender_QAbstractRayCasterPrivateCall2 cuteCall = reinterpret_cast<CuteQt3DRender_QAbstractRayCasterPrivateCall2>(taken[2]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Qt3DCore::QNodePrivate::update();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQt3DRender_QAbstractRayCasterPrivateCall3 cuteCall = reinterpret_cast<CuteQt3DRender_QAbstractRayCasterPrivateCall3>(taken[3]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QAbstractRayCasterPrivate::QAbstractRayCasterPrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractRayCasterPrivate *ritual_ZN10Qt3DRender25QAbstractRayCasterPrivateC1Ev() {
  return new CuteQt3DRender_QAbstractRayCasterPrivate();
}

//  QAbstractRayCasterPrivate
//      *Qt3DRender::QAbstractRayCasterPrivate::get(QAbstractRayCaster *obj)
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractRayCasterPrivate *ritual_ZN10Qt3DRender25QAbstractRayCasterPrivate3getEPNS_18QAbstractRayCasterE(
    Qt3DRender::QAbstractRayCaster *obj) {
  return Qt3DRender::QAbstractRayCasterPrivate::get(obj);
}

//  const QAbstractRayCasterPrivate
//      *Qt3DRender::QAbstractRayCasterPrivate::get(const QAbstractRayCaster
//      *obj)
extern "C" Q_DECL_EXPORT
const Qt3DRender::QAbstractRayCasterPrivate *ritual_ZN10Qt3DRender25QAbstractRayCasterPrivate3getEPKNS_18QAbstractRayCasterE(
    const Qt3DRender::QAbstractRayCaster *obj) {
  return Qt3DRender::QAbstractRayCasterPrivate::get(obj);
}

//  void Qt3DRender::QAbstractRayCasterPrivate::updateHitEntites(QAbstractRay
//      Caster::Hits &hits, Qt3DCore::QScene *scene)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender25QAbstractRayCasterPrivate16updateHitEntitesER5QListINS_13QRayCasterHitEEPN8Qt3DCore6QSceneE(
    Qt3DRender::QAbstractRayCaster::Hits *hits,
    Qt3DCore::QScene *scene) {
  Qt3DRender::QAbstractRayCasterPrivate::updateHitEntites(*hits, scene);
}

//  QAbstractRayCaster::Hits Qt3DRender::QAbstractRayCasterPrivate::pick()
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractRayCaster::Hits *ritual_ZN10Qt3DRender25QAbstractRayCasterPrivate4pickEv(
    Qt3DRender::QAbstractRayCasterPrivate *self) {
  return new Qt3DRender::QAbstractRayCaster::Hits(self->pick());
}

//  void Qt3DRender::QAbstractRayCasterPrivate::dispatchHits(const
//      QAbstractRayCaster::Hits &hits)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender25QAbstractRayCasterPrivate12dispatchHitsERK5QListINS_13QRayCasterHitEE(
    Qt3DRender::QAbstractRayCasterPrivate *self,
    const Qt3DRender::QAbstractRayCaster::Hits *hits) {
  self->dispatchHits(*hits);
}

//  QAbstractRayCaster *Qt3DRender::QAbstractRayCasterPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractRayCaster *ritual_ZN10Qt3DRender25QAbstractRayCasterPrivate6q_funcEv(
    Qt3DRender::QAbstractRayCasterPrivate *self) {
  return self->q_func();
}

//  const QAbstractRayCaster *Qt3DRender::QAbstractRayCasterPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QAbstractRayCaster *ritual_ZNK10Qt3DRender25QAbstractRayCasterPrivate6q_funcEv(
    const Qt3DRender::QAbstractRayCasterPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DRender_QAbstractRayCasterPrivate,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QAbstractRayCasterPrivate(
    Qt3DRender::QAbstractRayCasterPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QAbstractRayCasterPrivate *>(self)->take(key, call);
}

//  a Qt3DRender::QAbstractRayCaster::Hits a ritual of
//      Qt3DRender::QAbstractRayCasterPrivate gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QAbstractRayCasterPrivate__Qt3DRender_QAbstractRayCaster_Hits(
    Qt3DRender::QAbstractRayCaster::Hits *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DRender/qraycasterhit.h>
#include <QtCore/qpoint.h>
#include <QtGui/qvectornd.h>
#include <Qt3DRender/qlayer.h>
#include <QtCore/qlist.h>

//  reads the data member RayCasterType
//      Qt3DRender::QAbstractRayCasterPrivate::m_rayCasterType
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractRayCasterPrivate::RayCasterType ritual_get_10Qt3DRender25QAbstractRayCasterPrivate15m_rayCasterType(
    Qt3DRender::QAbstractRayCasterPrivate *self) {
  return self->m_rayCasterType;
}

//  writes the data member RayCasterType
//      Qt3DRender::QAbstractRayCasterPrivate::m_rayCasterType
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QAbstractRayCasterPrivate15m_rayCasterType(
    Qt3DRender::QAbstractRayCasterPrivate *self,
    Qt3DRender::QAbstractRayCasterPrivate::RayCasterType value) {
  self->m_rayCasterType = value;
}

//  reads the data member QAbstractRayCaster::RunMode
//      Qt3DRender::QAbstractRayCasterPrivate::m_runMode
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractRayCaster::RunMode ritual_get_10Qt3DRender25QAbstractRayCasterPrivate9m_runMode(
    Qt3DRender::QAbstractRayCasterPrivate *self) {
  return self->m_runMode;
}

//  writes the data member QAbstractRayCaster::RunMode
//      Qt3DRender::QAbstractRayCasterPrivate::m_runMode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QAbstractRayCasterPrivate9m_runMode(
    Qt3DRender::QAbstractRayCasterPrivate *self,
    Qt3DRender::QAbstractRayCaster::RunMode value) {
  self->m_runMode = value;
}

//  reads the data member QAbstractRayCaster::Hits
//      Qt3DRender::QAbstractRayCasterPrivate::m_hits
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QRayCasterHit> *ritual_get_10Qt3DRender25QAbstractRayCasterPrivate6m_hits(
    Qt3DRender::QAbstractRayCasterPrivate *self) {
  return &self->m_hits;
}

//  writes the data member QAbstractRayCaster::Hits
//      Qt3DRender::QAbstractRayCasterPrivate::m_hits
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QAbstractRayCasterPrivate6m_hits(
    Qt3DRender::QAbstractRayCasterPrivate *self,
    const QList<Qt3DRender::QRayCasterHit> *value) {
  self->m_hits = *value;
}

//  reads the data member QPoint
//      Qt3DRender::QAbstractRayCasterPrivate::m_position
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_10Qt3DRender25QAbstractRayCasterPrivate10m_position(
    Qt3DRender::QAbstractRayCasterPrivate *self) {
  return &self->m_position;
}

//  writes the data member QPoint
//      Qt3DRender::QAbstractRayCasterPrivate::m_position
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QAbstractRayCasterPrivate10m_position(
    Qt3DRender::QAbstractRayCasterPrivate *self,
    const QPoint *value) {
  self->m_position = *value;
}

//  reads the data member QVector3D
//      Qt3DRender::QAbstractRayCasterPrivate::m_origin
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_10Qt3DRender25QAbstractRayCasterPrivate8m_origin(
    Qt3DRender::QAbstractRayCasterPrivate *self) {
  return &self->m_origin;
}

//  writes the data member QVector3D
//      Qt3DRender::QAbstractRayCasterPrivate::m_origin
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QAbstractRayCasterPrivate8m_origin(
    Qt3DRender::QAbstractRayCasterPrivate *self,
    const QVector3D *value) {
  self->m_origin = *value;
}

//  reads the data member QVector3D
//      Qt3DRender::QAbstractRayCasterPrivate::m_direction
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_10Qt3DRender25QAbstractRayCasterPrivate11m_direction(
    Qt3DRender::QAbstractRayCasterPrivate *self) {
  return &self->m_direction;
}

//  writes the data member QVector3D
//      Qt3DRender::QAbstractRayCasterPrivate::m_direction
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QAbstractRayCasterPrivate11m_direction(
    Qt3DRender::QAbstractRayCasterPrivate *self,
    const QVector3D *value) {
  self->m_direction = *value;
}

//  reads the data member float
//      Qt3DRender::QAbstractRayCasterPrivate::m_length
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender25QAbstractRayCasterPrivate8m_length(
    Qt3DRender::QAbstractRayCasterPrivate *self) {
  return self->m_length;
}

//  writes the data member float
//      Qt3DRender::QAbstractRayCasterPrivate::m_length
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QAbstractRayCasterPrivate8m_length(
    Qt3DRender::QAbstractRayCasterPrivate *self,
    float value) {
  self->m_length = value;
}

//  reads the data member QAbstractRayCaster::FilterMode
//      Qt3DRender::QAbstractRayCasterPrivate::m_filterMode
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractRayCaster::FilterMode ritual_get_10Qt3DRender25QAbstractRayCasterPrivate12m_filterMode(
    Qt3DRender::QAbstractRayCasterPrivate *self) {
  return self->m_filterMode;
}

//  writes the data member QAbstractRayCaster::FilterMode
//      Qt3DRender::QAbstractRayCasterPrivate::m_filterMode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QAbstractRayCasterPrivate12m_filterMode(
    Qt3DRender::QAbstractRayCasterPrivate *self,
    Qt3DRender::QAbstractRayCaster::FilterMode value) {
  self->m_filterMode = value;
}

//  reads the data member QList<QLayer *>
//      Qt3DRender::QAbstractRayCasterPrivate::m_layers
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QLayer *> *ritual_get_10Qt3DRender25QAbstractRayCasterPrivate8m_layers(
    Qt3DRender::QAbstractRayCasterPrivate *self) {
  return &self->m_layers;
}

//  writes the data member QList<QLayer *>
//      Qt3DRender::QAbstractRayCasterPrivate::m_layers
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QAbstractRayCasterPrivate8m_layers(
    Qt3DRender::QAbstractRayCasterPrivate *self,
    const QList<Qt3DRender::QLayer *> *value) {
  self->m_layers = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void Qt3DRender::QAbstractRayCasterPrivate::dispatchHits(const
//      QAbstractRayCaster::Hits &hits)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender25QAbstractRayCasterPrivate12dispatchHitsERK5QListINS_13QRayCasterHitEE(
    Qt3DRender::QAbstractRayCasterPrivate *self,
    const QList<Qt3DRender::QRayCasterHit> *hits) {
  self->Qt3DRender::QAbstractRayCasterPrivate::dispatchHits(*hits);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QAbstractRayCasterPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QAbstractRayCasterPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QAbstractRayCasterPrivate>());
}
