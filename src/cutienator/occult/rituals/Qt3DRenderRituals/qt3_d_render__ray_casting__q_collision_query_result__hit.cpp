//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qcollisionqueryresult_p.h, Qt
//  6.12.0. Edited by hand on 2026-11-25: Vector3D is QVector3D or an SSE
//  class by system, and Matrix4x4 the same, so each value taken is made as
//  Vector3D(*x) or Matrix4x4(*x), and each value given is built from its
//  coordinates. Kept as it is when the generator runs again.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qcollisionqueryresult_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#include <QtGui/qvectornd.h>

//  Qt3DRender::RayCasting::QCollisionQueryResult::Hit::Hit()
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QCollisionQueryResult::Hit *ritual_ZN10Qt3DRender10RayCasting21QCollisionQueryResult3HitC1Ev() {
  return new Qt3DRender::RayCasting::QCollisionQueryResult::Hit();
}

//  Qt3DRender::RayCasting::QCollisionQueryResult::Hit::Hit(Qt3DCore::QNodeId
//      entity, const Vector3D &intersection, float distance, const Vector3D
//      &uvw)
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QCollisionQueryResult::Hit *ritual_ZN10Qt3DRender10RayCasting21QCollisionQueryResult3HitC1EN8Qt3DCore7QNodeIdERK9QVector3DfS7_(
    const Qt3DCore::QNodeId *entity,
    const QVector3D *intersection,
    float distance,
    const QVector3D *uvw) {
  return new Qt3DRender::RayCasting::QCollisionQueryResult::Hit(
      *entity,
      Vector3D(*intersection),
      distance,
      Vector3D(*uvw));
}

//  Qt3DRender::RayCasting::QCollisionQueryResult::Hit::~Hit()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender10RayCasting21QCollisionQueryResult3HitD1Ev(
    Qt3DRender::RayCasting::QCollisionQueryResult::Hit *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::RayCasting::QCollisionQueryResult::Hit::Hit(const
//      Qt3DRender::RayCasting::QCollisionQueryResult::Hit &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QCollisionQueryResult::Hit *ritual_ZN10Qt3DRender10RayCasting21QCollisionQueryResult3HitC1ERKS2_(
    const Qt3DRender::RayCasting::QCollisionQueryResult::Hit *other) {
  return new Qt3DRender::RayCasting::QCollisionQueryResult::Hit(*other);
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_entityId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender10RayCasting21QCollisionQueryResult3Hit10m_entityId(
    Qt3DRender::RayCasting::QCollisionQueryResult::Hit *self) {
  return &self->m_entityId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_entityId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender10RayCasting21QCollisionQueryResult3Hit10m_entityId(
    Qt3DRender::RayCasting::QCollisionQueryResult::Hit *self,
    const Qt3DCore::QNodeId *value) {
  self->m_entityId = *value;
}

//  reads the data member HitType
//      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_type
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QCollisionQueryResult::Hit::HitType ritual_get_10Qt3DRender10RayCasting21QCollisionQueryResult3Hit6m_type(
    Qt3DRender::RayCasting::QCollisionQueryResult::Hit *self) {
  return self->m_type;
}

//  writes the data member HitType
//      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender10RayCasting21QCollisionQueryResult3Hit6m_type(
    Qt3DRender::RayCasting::QCollisionQueryResult::Hit *self,
    Qt3DRender::RayCasting::QCollisionQueryResult::Hit::HitType value) {
  self->m_type = value;
}

//  reads the data member Vector3D
//      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_intersection
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_10Qt3DRender10RayCasting21QCollisionQueryResult3Hit14m_intersection(
    Qt3DRender::RayCasting::QCollisionQueryResult::Hit *self) {
  return new QVector3D([](const auto &member) -> QVector3D {
    if constexpr (std::is_same_v<
        std::decay_t<decltype(member)>, QVector3D>) {
      return member;
    } else {
      return member.toQVector3D();
    }
  }(self->m_intersection));
}

//  writes the data member Vector3D
//      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_intersection
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender10RayCasting21QCollisionQueryResult3Hit14m_intersection(
    Qt3DRender::RayCasting::QCollisionQueryResult::Hit *self,
    const QVector3D *value) {
  self->m_intersection = decltype(self->m_intersection)(*value);
}

//  reads the data member float
//      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_distance
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender10RayCasting21QCollisionQueryResult3Hit10m_distance(
    Qt3DRender::RayCasting::QCollisionQueryResult::Hit *self) {
  return self->m_distance;
}

//  writes the data member float
//      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_distance
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender10RayCasting21QCollisionQueryResult3Hit10m_distance(
    Qt3DRender::RayCasting::QCollisionQueryResult::Hit *self,
    float value) {
  self->m_distance = value;
}

//  reads the data member uint
//      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_primitiveIndex
extern "C" Q_DECL_EXPORT
uint ritual_get_10Qt3DRender10RayCasting21QCollisionQueryResult3Hit16m_primitiveIndex(
    Qt3DRender::RayCasting::QCollisionQueryResult::Hit *self) {
  return self->m_primitiveIndex;
}

//  writes the data member uint
//      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_primitiveIndex
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender10RayCasting21QCollisionQueryResult3Hit16m_primitiveIndex(
    Qt3DRender::RayCasting::QCollisionQueryResult::Hit *self,
    uint value) {
  self->m_primitiveIndex = value;
}

//  reads the data member Vector3D
//      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_uvw
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_10Qt3DRender10RayCasting21QCollisionQueryResult3Hit5m_uvw(
    Qt3DRender::RayCasting::QCollisionQueryResult::Hit *self) {
  return new QVector3D([](const auto &member) -> QVector3D {
    if constexpr (std::is_same_v<
        std::decay_t<decltype(member)>, QVector3D>) {
      return member;
    } else {
      return member.toQVector3D();
    }
  }(self->m_uvw));
}

//  writes the data member Vector3D
//      Qt3DRender::RayCasting::QCollisionQueryResult::Hit::m_uvw
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender10RayCasting21QCollisionQueryResult3Hit5m_uvw(
    Qt3DRender::RayCasting::QCollisionQueryResult::Hit *self,
    const QVector3D *value) {
  self->m_uvw = decltype(self->m_uvw)(*value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::RayCasting::QCollisionQueryResult::Hit, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_RayCasting_QCollisionQueryResult_Hit() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::RayCasting::QCollisionQueryResult::Hit>());
}
