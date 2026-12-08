//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qray3d_p.h, Qt 6.12.0. Edited by
//  hand on 2026-11-25: Vector3D is QVector3D or an SSE class by system, and
//  Matrix4x4 the same, so each value taken is made as Vector3D(*x) or
//  Matrix4x4(*x), and each value given is built from its coordinates. Kept
//  as it is when the generator runs again.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qray3d_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>
#include <QtGui/qmatrix4x4.h>

//  Qt3DRender::RayCasting::QRay3D::QRay3D()
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QRay3D *ritual_ZN10Qt3DRender10RayCasting6QRay3DC1Ev() {
  return new Qt3DRender::RayCasting::QRay3D();
}

//  Qt3DRender::RayCasting::QRay3D::QRay3D(const Vector3D &origin, const
//      Vector3D &direction, float distance)
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QRay3D *ritual_ZN10Qt3DRender10RayCasting6QRay3DC1ERK9QVector3DS4_f(
    const QVector3D *origin,
    const QVector3D *direction,
    float distance) {
  return new Qt3DRender::RayCasting::QRay3D(Vector3D(*origin), Vector3D(*direction), distance);
}

//  Vector3D Qt3DRender::RayCasting::QRay3D::origin() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK10Qt3DRender10RayCasting6QRay3D6originEv(
    const Qt3DRender::RayCasting::QRay3D *self) {
  Vector3D v = self->origin();
  return new QVector3D(v.x(), v.y(), v.z());
}

//  void Qt3DRender::RayCasting::QRay3D::setOrigin(const Vector3D &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender10RayCasting6QRay3D9setOriginERK9QVector3D(
    Qt3DRender::RayCasting::QRay3D *self,
    const QVector3D *value) {
  self->setOrigin(Vector3D(*value));
}

//  Vector3D Qt3DRender::RayCasting::QRay3D::direction() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK10Qt3DRender10RayCasting6QRay3D9directionEv(
    const Qt3DRender::RayCasting::QRay3D *self) {
  Vector3D v = self->direction();
  return new QVector3D(v.x(), v.y(), v.z());
}

//  void Qt3DRender::RayCasting::QRay3D::setDirection(const Vector3D &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender10RayCasting6QRay3D12setDirectionERK9QVector3D(
    Qt3DRender::RayCasting::QRay3D *self,
    const QVector3D *value) {
  self->setDirection(Vector3D(*value));
}

//  Vector3D Qt3DRender::RayCasting::QRay3D::point(float t) const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK10Qt3DRender10RayCasting6QRay3D5pointEf(
    const Qt3DRender::RayCasting::QRay3D *self,
    float t) {
  Vector3D v = self->point(t);
  return new QVector3D(v.x(), v.y(), v.z());
}

//  QRay3D &Qt3DRender::RayCasting::QRay3D::transform(const Matrix4x4
//      &matrix)
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QRay3D *ritual_ZN10Qt3DRender10RayCasting6QRay3D9transformERK10QMatrix4x4(
    Qt3DRender::RayCasting::QRay3D *self,
    const QMatrix4x4 *matrix) {
  return &(self->transform(Matrix4x4(*matrix)));
}

//  QRay3D Qt3DRender::RayCasting::QRay3D::transformed(const Matrix4x4
//      &matrix) const
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QRay3D *ritual_ZNK10Qt3DRender10RayCasting6QRay3D11transformedERK10QMatrix4x4(
    const Qt3DRender::RayCasting::QRay3D *self,
    const QMatrix4x4 *matrix) {
  return new Qt3DRender::RayCasting::QRay3D(self->transformed(Matrix4x4(*matrix)));
}

//  bool Qt3DRender::RayCasting::QRay3D::operator==(const QRay3D &other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender10RayCasting6QRay3DeqERKS1_(
    const Qt3DRender::RayCasting::QRay3D *self,
    const Qt3DRender::RayCasting::QRay3D *other) {
  return self->operator==(*other);
}

//  bool Qt3DRender::RayCasting::QRay3D::operator!=(const QRay3D &other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender10RayCasting6QRay3DneERKS1_(
    const Qt3DRender::RayCasting::QRay3D *self,
    const Qt3DRender::RayCasting::QRay3D *other) {
  return self->operator!=(*other);
}

//  bool Qt3DRender::RayCasting::QRay3D::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender10RayCasting6QRay3D7isValidEv(
    const Qt3DRender::RayCasting::QRay3D *self) {
  return self->isValid();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::RayCasting::QRay3D::QRay3D(const
//      Qt3DRender::RayCasting::QRay3D &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QRay3D *ritual_ZN10Qt3DRender10RayCasting6QRay3DC1ERKS1_(
    const Qt3DRender::RayCasting::QRay3D *other) {
  return new Qt3DRender::RayCasting::QRay3D(*other);
}

//  reads the data member Vector3D Qt3DRender::RayCasting::QRay3D::m_origin
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_10Qt3DRender10RayCasting6QRay3D8m_origin(
    Qt3DRender::RayCasting::QRay3D *self) {
  return new QVector3D([](const auto &member) -> QVector3D {
    if constexpr (std::is_same_v<
        std::decay_t<decltype(member)>, QVector3D>) {
      return member;
    } else {
      return member.toQVector3D();
    }
  }(self->m_origin));
}

//  writes the data member Vector3D Qt3DRender::RayCasting::QRay3D::m_origin
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender10RayCasting6QRay3D8m_origin(
    Qt3DRender::RayCasting::QRay3D *self,
    const QVector3D *value) {
  self->m_origin = decltype(self->m_origin)(*value);
}

//  reads the data member Vector3D
//      Qt3DRender::RayCasting::QRay3D::m_direction
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_10Qt3DRender10RayCasting6QRay3D11m_direction(
    Qt3DRender::RayCasting::QRay3D *self) {
  return new QVector3D([](const auto &member) -> QVector3D {
    if constexpr (std::is_same_v<
        std::decay_t<decltype(member)>, QVector3D>) {
      return member;
    } else {
      return member.toQVector3D();
    }
  }(self->m_direction));
}

//  writes the data member Vector3D
//      Qt3DRender::RayCasting::QRay3D::m_direction
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender10RayCasting6QRay3D11m_direction(
    Qt3DRender::RayCasting::QRay3D *self,
    const QVector3D *value) {
  self->m_direction = decltype(self->m_direction)(*value);
}

//  reads the data member float Qt3DRender::RayCasting::QRay3D::m_distance
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender10RayCasting6QRay3D10m_distance(
    Qt3DRender::RayCasting::QRay3D *self) {
  return self->m_distance;
}

//  writes the data member float Qt3DRender::RayCasting::QRay3D::m_distance
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender10RayCasting6QRay3D10m_distance(
    Qt3DRender::RayCasting::QRay3D *self,
    float value) {
  self->m_distance = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

//  Qt3DRender::RayCasting::QRay3D::~QRay3D()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender10RayCasting6QRay3DD1Ev(
    Qt3DRender::RayCasting::QRay3D *self) {
  delete self;
}

//  float Qt3DRender::RayCasting::QRay3D::distance() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK10Qt3DRender10RayCasting6QRay3D8distanceEv(
    const Qt3DRender::RayCasting::QRay3D *self) {
  return self->distance();
}

//  void Qt3DRender::RayCasting::QRay3D::setDistance(float distance)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender10RayCasting6QRay3D11setDistanceEf(
    Qt3DRender::RayCasting::QRay3D *self,
    float distance) {
  self->setDistance(distance);
}

//  bool Qt3DRender::RayCasting::QRay3D::contains(const Vector3D &point)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender10RayCasting6QRay3D8containsERK9QVector3D(
    const Qt3DRender::RayCasting::QRay3D *self,
    const QVector3D *point) {
  return self->contains(Vector3D(*point));
}

//  bool Qt3DRender::RayCasting::QRay3D::contains(const QRay3D &ray) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender10RayCasting6QRay3D8containsERKS1_(
    const Qt3DRender::RayCasting::QRay3D *self,
    const Qt3DRender::RayCasting::QRay3D *ray) {
  return self->contains(*ray);
}

//  float Qt3DRender::RayCasting::QRay3D::projectedDistance(const Vector3D
//      &point) const
extern "C" Q_DECL_EXPORT
float ritual_ZNK10Qt3DRender10RayCasting6QRay3D17projectedDistanceERK9QVector3D(
    const Qt3DRender::RayCasting::QRay3D *self,
    const QVector3D *point) {
  return self->projectedDistance(Vector3D(*point));
}

//  Vector3D Qt3DRender::RayCasting::QRay3D::project(const Vector3D &vector)
//      const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK10Qt3DRender10RayCasting6QRay3D7projectERK9QVector3D(
    const Qt3DRender::RayCasting::QRay3D *self,
    const QVector3D *vector) {
  return new QVector3D([](const auto &value) -> QVector3D {
    if constexpr (std::is_same_v<
        std::decay_t<decltype(value)>, QVector3D>) {
      return value;
    } else {
      return value.toQVector3D();
    }
  }(self->project(Vector3D(*vector))));
}

//  float Qt3DRender::RayCasting::QRay3D::distance(const Vector3D &point)
//      const
extern "C" Q_DECL_EXPORT
float ritual_ZNK10Qt3DRender10RayCasting6QRay3D8distanceERK9QVector3D(
    const Qt3DRender::RayCasting::QRay3D *self,
    const QVector3D *point) {
  return self->distance(Vector3D(*point));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::RayCasting::QRay3D, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_RayCasting_QRay3D() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::RayCasting::QRay3D>());
}
