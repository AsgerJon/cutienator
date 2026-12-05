//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qabstractcollisionqueryservice_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <Qt3DRender/6.12.0/Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/6.12.0/Qt3DRender/private/qabstractcollisionqueryservice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/6.12.0/Qt3DRender/private/qray3d_p.h>
#include <Qt3DRender/6.12.0/Qt3DRender/private/qcollisionqueryresult_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  const QMetaObject
//      *Qt3DRender::RayCasting::QAbstractCollisionQueryService::metaObject()
//      const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10Qt3DRender10RayCasting30QAbstractCollisionQueryService10metaObjectEv(
    const Qt3DRender::RayCasting::QAbstractCollisionQueryService *self) {
  return self->metaObject();
}

//  void *Qt3DRender::RayCasting::QAbstractCollisionQueryService::qt_metacast
//      (const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10Qt3DRender10RayCasting30QAbstractCollisionQueryService11qt_metacastEPKc(
    Qt3DRender::RayCasting::QAbstractCollisionQueryService *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  QString Qt3DRender::RayCasting::QAbstractCollisionQueryService::tr(const
//      char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DRender10RayCasting30QAbstractCollisionQueryService2trEPKcS3_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(
      Qt3DRender::RayCasting::QAbstractCollisionQueryService::tr(
          s,
          c,
          n));
}

//  QQueryHandle
//      Qt3DRender::RayCasting::QAbstractCollisionQueryService::query(const
//      QRay3D &ray, QueryMode mode, QBoundingVolumeProvider *provider)
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QQueryHandle ritual_ZN10Qt3DRender10RayCasting30QAbstractCollisionQueryService5queryERKNS0_6QRay3DENS1_9QueryModeEPNS0_23QBoundingVolumeProviderE(
    Qt3DRender::RayCasting::QAbstractCollisionQueryService *self,
    const Qt3DRender::RayCasting::QRay3D *ray,
    Qt3DRender::RayCasting::QAbstractCollisionQueryService::QueryMode mode,
    Qt3DRender::RayCasting::QBoundingVolumeProvider *provider) {
  return self->query(*ray, mode, provider);
}

//  QCollisionQueryResult::Hit
//      Qt3DRender::RayCasting::QAbstractCollisionQueryService::query(const
//      QRay3D &ray, const QBoundingVolume *volume)
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QCollisionQueryResult::Hit *ritual_ZN10Qt3DRender10RayCasting30QAbstractCollisionQueryService5queryERKNS0_6QRay3DEPKNS0_15QBoundingVolumeE(
    Qt3DRender::RayCasting::QAbstractCollisionQueryService *self,
    const Qt3DRender::RayCasting::QRay3D *ray,
    const Qt3DRender::RayCasting::QBoundingVolume *volume) {
  return new Qt3DRender::RayCasting::QCollisionQueryResult::Hit(
      self->query(
          *ray,
          volume));
}

//  QCollisionQueryResult
//      Qt3DRender::RayCasting::QAbstractCollisionQueryService::fetchResult(c
//      onst QQueryHandle &handle)
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QCollisionQueryResult *ritual_ZN10Qt3DRender10RayCasting30QAbstractCollisionQueryService11fetchResultERKi(
    Qt3DRender::RayCasting::QAbstractCollisionQueryService *self,
    Qt3DRender::RayCasting::QQueryHandle handle) {
  return new Qt3DRender::RayCasting::QCollisionQueryResult(
      self->fetchResult(
          handle));
}

//  QAbstractCollisionQueryServicePrivate
//      *Qt3DRender::RayCasting::QAbstractCollisionQueryService::d_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate *ritual_ZN10Qt3DRender10RayCasting30QAbstractCollisionQueryService6d_funcEv(
    Qt3DRender::RayCasting::QAbstractCollisionQueryService *self) {
  return self->d_func();
}

//  const QAbstractCollisionQueryServicePrivate
//      *Qt3DRender::RayCasting::QAbstractCollisionQueryService::d_func()
//      const
extern "C" Q_DECL_EXPORT
const Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate *ritual_ZNK10Qt3DRender10RayCasting30QAbstractCollisionQueryService6d_funcEv(
    const Qt3DRender::RayCasting::QAbstractCollisionQueryService *self) {
  return self->d_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#include <Qt3DCore/qnodeid.h>
#include <QtGui/qvectornd.h>
#include <QtCore/qlist.h>

//  QList<QCollisionQueryResult>
//      Qt3DRender::RayCasting::QAbstractCollisionQueryService::fetchAllResul
//      ts() const
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::RayCasting::QCollisionQueryResult> *ritual_ZNK10Qt3DRender10RayCasting30QAbstractCollisionQueryService15fetchAllResultsEv(
    const Qt3DRender::RayCasting::QAbstractCollisionQueryService *self) {
  return new QList<Qt3DRender::RayCasting::QCollisionQueryResult>(
      self->fetchAllResults());
}

//  void Qt3DRender::RayCasting::QAbstractCollisionQueryService::setResultHan
//      dle(QCollisionQueryResult &result, const QQueryHandle &handle)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender10RayCasting30QAbstractCollisionQueryService15setResultHandleERNS0_21QCollisionQueryResultERKi(
    Qt3DRender::RayCasting::QAbstractCollisionQueryService *self,
    Qt3DRender::RayCasting::QCollisionQueryResult *result,
    Qt3DRender::RayCasting::QQueryHandle handle) {
  self->setResultHandle(*result, handle);
}

//  void Qt3DRender::RayCasting::QAbstractCollisionQueryService::addEntityHit
//      (QCollisionQueryResult &result, Qt3DCore::QNodeId entity, const
//      Vector3D &intersection, float distance, const Vector3D &uvw)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender10RayCasting30QAbstractCollisionQueryService12addEntityHitERNS0_21QCollisionQueryResultEN8Qt3DCore7QNodeIdERK9QVector3DfS8_(
    Qt3DRender::RayCasting::QAbstractCollisionQueryService *self,
    Qt3DRender::RayCasting::QCollisionQueryResult *result,
    const Qt3DCore::QNodeId *entity,
    const QVector3D *intersection,
    float distance,
    const QVector3D *uvw) {
  self->addEntityHit(*result, *entity, Vector3D(*intersection), distance, Vector3D(*uvw));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  int Qt3DRender::RayCasting::QAbstractCollisionQueryService::qt_metacall(Q
//      MetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DRender10RayCasting30QAbstractCollisionQueryService11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DRender::RayCasting::QAbstractCollisionQueryService *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}
