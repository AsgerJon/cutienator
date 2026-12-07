//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qraycastingservice_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qraycastingservice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qraycastingservice_p.h>
#include <Qt3DRender/private/qray3d_p.h>
#include <Qt3DRender/private/sphere_p.h>
#include <Qt3DRender/private/qboundingvolumeprovider_p.h>
#include <QtConcurrent/QtConcurrent>
#include "math.h"
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/render/raycasting/qraycastingservice.cpp, line 23, as local:qraycastingservice.cpp:Hit
namespace Qt3DRender::RayCasting {
using namespace Qt3DCore;
namespace {
struct Hit
{
    Hit()
        : intersects(false)
        , distance(-1.0f)
    {}

    bool intersects;
    float distance;
    Qt3DCore::QNodeId id;
    Vector3D intersection;
    Vector3D uvw;
};
}  // namespace
}  // namespace Qt3DRender::RayCasting

//  from ../qt3d/src/render/raycasting/qraycastingservice.cpp, line 42, as local:qraycastingservice.cpp:volumeRayIntersection
namespace Qt3DRender::RayCasting {
using namespace Qt3DCore;
namespace {
inline Hit volumeRayIntersection(const QBoundingVolume *volume, const QRay3D &ray)
{
    Hit hit;
    if ((hit.intersects = volume->intersects(ray, &hit.intersection, &hit.uvw))) {
        hit.distance = ray.projectedDistance(hit.intersection);
        hit.id = volume->id();
    }
    return hit;
}
}  // namespace
}  // namespace Qt3DRender::RayCasting

//  from ../qt3d/src/render/raycasting/qraycastingservice.cpp, line 71, as local:qraycastingservice.cpp:CollisionGathererFunctor
namespace Qt3DRender::RayCasting {
using namespace Qt3DCore;
namespace {
struct CollisionGathererFunctor
{
    QRay3D ray;

    typedef Hit result_type;

    Hit operator ()(const QBoundingVolume *volume) const
    {
        return volumeRayIntersection(volume, ray);
    }
};
}  // namespace
}  // namespace Qt3DRender::RayCasting

//  from ../qt3d/src/render/raycasting/qraycastingservice.cpp, line 138, as _ZN10Qt3DRender10RayCasting25QRayCastingServicePrivateC1ERK7QString
namespace Qt3DRender::RayCasting {
using namespace Qt3DCore;
inline QRayCastingServicePrivate::QRayCastingServicePrivate(const QString &description)
    : QAbstractCollisionQueryServicePrivate(description)
    , m_handlesCount(0)
{
}
}  // namespace Qt3DRender::RayCasting

//  from ../qt3d/src/render/raycasting/qraycastingservice.cpp, line 37, as local:qraycastingservice.cpp:compareHitsDistance
namespace Qt3DRender::RayCasting {
using namespace Qt3DCore;
namespace {
inline bool compareHitsDistance(const Hit &a, const Hit &b)
{
    return a.distance < b.distance;
}
}  // namespace
}  // namespace Qt3DRender::RayCasting

//  from ../qt3d/src/render/raycasting/qraycastingservice.cpp, line 52, as local:qraycastingservice.cpp:reduceToFirstHit
namespace Qt3DRender::RayCasting {
using namespace Qt3DCore;
namespace {
inline Hit reduceToFirstHit(Hit &result, const Hit &intermediate)
{
    if (intermediate.intersects) {
        if (result.distance == -1.0f ||
                (intermediate.distance >= 0.0f &&
                 intermediate.distance < result.distance))
            result = intermediate;
    }
    return result;
}
}  // namespace
}  // namespace Qt3DRender::RayCasting

//  from ../qt3d/src/render/raycasting/qraycastingservice.cpp, line 64, as local:qraycastingservice.cpp:reduceToAllHits
namespace Qt3DRender::RayCasting {
using namespace Qt3DCore;
namespace {
inline QList<Hit> reduceToAllHits(QList<Hit> &results, const Hit &intermediate)
{
    if (intermediate.intersects)
        results.push_back(intermediate);
    return results;
}
}  // namespace
}  // namespace Qt3DRender::RayCasting

//  from ../qt3d/src/render/raycasting/qraycastingservice.cpp, line 86, as _ZN10Qt3DRender10RayCasting25QRayCastingServicePrivate8collidesERKNS0_6QRay3DEPNS0_23QBoundingVolumeProviderENS0_30QAbstractCollisionQueryService9QueryModeERKi
namespace Qt3DRender::RayCasting {
using namespace Qt3DCore;
inline QCollisionQueryResult QRayCastingServicePrivate::collides(const QRay3D &ray, QBoundingVolumeProvider *provider,
                                                          QAbstractCollisionQueryService::QueryMode mode, const QQueryHandle &handle)
{
    Q_Q(QRayCastingService);

    const QList<QBoundingVolume *> volumes(provider->boundingVolumes());
    QCollisionQueryResult result;
    q->setResultHandle(result, handle);

    CollisionGathererFunctor gathererFunctor;
    gathererFunctor.ray = ray;

    if (mode == QAbstractCollisionQueryService::FirstHit) {
#if QT_CONFIG(concurrent)
        Hit firstHit = QtConcurrent::blockingMappedReduced<Hit>(volumes, gathererFunctor, reduceToFirstHit);
#else
        Hit firstHit;
        for (const QBoundingVolume *volume : volumes)
            firstHit = reduceToFirstHit(firstHit, gathererFunctor(volume));
#endif
        if (firstHit.intersects)
            q->addEntityHit(result, firstHit.id, firstHit.intersection, firstHit.distance, firstHit.uvw);
    } else {
#if QT_CONFIG(concurrent)
        QList<Hit> hits = QtConcurrent::blockingMappedReduced<QList<Hit>>(volumes, gathererFunctor, reduceToAllHits);
#else
        QList<Hit> hits;
        for (const QBoundingVolume *volume : volumes)
            hits = reduceToAllHits(hits, gathererFunctor(volume));
#endif
        std::sort(hits.begin(), hits.end(), compareHitsDistance);
        for (const Hit &hit : std::as_const(hits))
            q->addEntityHit(result, hit.id, hit.intersection, hit.distance, hit.uvw);
    }

    return result;
}
}  // namespace Qt3DRender::RayCasting

//  from ../qt3d/src/render/raycasting/qraycastingservice.cpp, line 124, as _ZN10Qt3DRender10RayCasting25QRayCastingServicePrivate8collidesERKNS0_6QRay3DEPKNS0_15QBoundingVolumeE
namespace Qt3DRender::RayCasting {
using namespace Qt3DCore;
inline QCollisionQueryResult::Hit QRayCastingServicePrivate::collides(const QRay3D &ray, const QBoundingVolume *volume)
{
    QCollisionQueryResult::Hit result;
    Hit hit = volumeRayIntersection(volume, ray);
    if (hit.intersects)
    {
        result.m_distance = hit.distance;
        result.m_entityId = hit.id;
        result.m_intersection = hit.intersection;
        result.m_uvw = hit.uvw;
    }
    return result;
}
}  // namespace Qt3DRender::RayCasting
//  -----------------------------------------------------------------------

//  A Qt3DRender::RayCasting::QRayCastingServicePrivate that Python can take functions over in. Every Qt3DRender::RayCasting::QRayCastingServicePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_RayCasting_QRayCastingServicePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_RayCasting_QRayCastingServicePrivate : public Qt3DRender::RayCasting::QRayCastingServicePrivate {
public:
  using Qt3DRender::RayCasting::QRayCastingServicePrivate::QRayCastingServicePrivate;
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
      CuteQt3DRender_RayCasting_QRayCastingServicePrivateCall0 cuteCall = reinterpret_cast<CuteQt3DRender_RayCasting_QRayCastingServicePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::RayCasting::QRayCastingServicePrivate::QRayCastingServicePriv
//      ate(const QString &description)
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QRayCastingServicePrivate *ritual_ZN10Qt3DRender10RayCasting25QRayCastingServicePrivateC1ERK7QString(
    const QString *description) {
  return new CuteQt3DRender_RayCasting_QRayCastingServicePrivate(
      *description);
}

//  QRayCastingService
//      *Qt3DRender::RayCasting::QRayCastingServicePrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QRayCastingService *ritual_ZN10Qt3DRender10RayCasting25QRayCastingServicePrivate6q_funcEv(
    Qt3DRender::RayCasting::QRayCastingServicePrivate *self) {
  return self->q_func();
}

//  const QRayCastingService
//      *Qt3DRender::RayCasting::QRayCastingServicePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::RayCasting::QRayCastingService *ritual_ZNK10Qt3DRender10RayCasting25QRayCastingServicePrivate6q_funcEv(
    const Qt3DRender::RayCasting::QRayCastingServicePrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qatomic.h>

//  reads the data member QAtomicInt
//      Qt3DRender::RayCasting::QRayCastingServicePrivate::m_handlesCount
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_10Qt3DRender10RayCasting25QRayCastingServicePrivate14m_handlesCount(
    Qt3DRender::RayCasting::QRayCastingServicePrivate *self) {
  return &self->m_handlesCount;
}

//  writes the data member QAtomicInt
//      Qt3DRender::RayCasting::QRayCastingServicePrivate::m_handlesCount
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender10RayCasting25QRayCastingServicePrivate14m_handlesCount(
    Qt3DRender::RayCasting::QRayCastingServicePrivate *self,
    const QAtomicInt *value) {
  self->m_handlesCount = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <Qt3DRender/private/qray3d_p.h>
#include <Qt3DRender/private/qcollisionqueryresult_p.h>

//  QCollisionQueryResult
//      Qt3DRender::RayCasting::QRayCastingServicePrivate::collides(const
//      QRay3D &ray, QBoundingVolumeProvider *provider,
//      QAbstractCollisionQueryService::QueryMode mode, const QQueryHandle
//      &handle)
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QCollisionQueryResult *ritual_ZN10Qt3DRender10RayCasting25QRayCastingServicePrivate8collidesERKNS0_6QRay3DEPNS0_23QBoundingVolumeProviderENS0_30QAbstractCollisionQueryService9QueryModeERKi(
    Qt3DRender::RayCasting::QRayCastingServicePrivate *self,
    const Qt3DRender::RayCasting::QRay3D *ray,
    Qt3DRender::RayCasting::QBoundingVolumeProvider *provider,
    Qt3DRender::RayCasting::QAbstractCollisionQueryService::QueryMode mode,
    Qt3DRender::RayCasting::QQueryHandle handle) {
  return new Qt3DRender::RayCasting::QCollisionQueryResult(
      self->collides(
          *ray,
          provider,
          mode,
          handle));
}

//  QCollisionQueryResult::Hit
//      Qt3DRender::RayCasting::QRayCastingServicePrivate::collides(const
//      QRay3D &ray, const QBoundingVolume *volume)
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QCollisionQueryResult::Hit *ritual_ZN10Qt3DRender10RayCasting25QRayCastingServicePrivate8collidesERKNS0_6QRay3DEPKNS0_15QBoundingVolumeE(
    Qt3DRender::RayCasting::QRayCastingServicePrivate *self,
    const Qt3DRender::RayCasting::QRay3D *ray,
    const Qt3DRender::RayCasting::QBoundingVolume *volume) {
  return new Qt3DRender::RayCasting::QCollisionQueryResult::Hit(
      self->collides(
          *ray,
          volume));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a
//      CuteQt3DRender_RayCasting_QRayCastingServicePrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_RayCasting_QRayCastingServicePrivate(
    Qt3DRender::RayCasting::QRayCastingServicePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_RayCasting_QRayCastingServicePrivate *>(self)->take(key, call);
}

//  the QMetaType of Qt3DRender::RayCasting::QRayCastingServicePrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_RayCasting_QRayCastingServicePrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::RayCasting::QRayCastingServicePrivate>());
}
