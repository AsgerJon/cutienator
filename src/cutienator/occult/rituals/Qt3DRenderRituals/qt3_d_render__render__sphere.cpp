//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/sphere_p.h, Qt 6.12.0. Edited by
//  hand on 2026-11-25: Vector3D is QVector3D or an SSE class by system, and
//  Matrix4x4 the same, so each value taken is made as Vector3D(*x) or
//  Matrix4x4(*x), and each value given is built from its coordinates.
//  Removed expandToContain, which takes a QList. Kept as it is when the
//  generator runs again. Edited by hand on 2026-12-05: initializeFromPoints,
//  expandToContain and fromPoints, which take a QList<Vector3D>, copy the
//  QList<QVector3D> they are given into a QList<Vector3D> first, through
//  cutienatorSphereVector3DList below.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/sphere_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#include <QtGui/qvectornd.h>
#include <QtGui/qmatrix4x4.h>

//  Qt3DRender::Render::Sphere::Sphere(Qt3DCore::QNodeId i)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Sphere *ritual_ZN10Qt3DRender6Render6SphereC1EN8Qt3DCore7QNodeIdE(
    const Qt3DCore::QNodeId *i) {
  return new Qt3DRender::Render::Sphere(*i);
}

//  Qt3DRender::Render::Sphere::Sphere(const Vector3D &c, float r,
//      Qt3DCore::QNodeId i)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Sphere *ritual_ZN10Qt3DRender6Render6SphereC1ERK9QVector3DfN8Qt3DCore7QNodeIdE(
    const QVector3D *c,
    float r,
    const Qt3DCore::QNodeId *i) {
  return new Qt3DRender::Render::Sphere(Vector3D(*c), r, *i);
}

//  void Qt3DRender::Render::Sphere::setCenter(const Vector3D &c)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render6Sphere9setCenterERK9QVector3D(
    Qt3DRender::Render::Sphere *self,
    const QVector3D *c) {
  self->setCenter(Vector3D(*c));
}

//  Vector3D Qt3DRender::Render::Sphere::center() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK10Qt3DRender6Render6Sphere6centerEv(
    const Qt3DRender::Render::Sphere *self) {
  Vector3D v = self->center();
  return new QVector3D(v.x(), v.y(), v.z());
}

//  bool Qt3DRender::Render::Sphere::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender6Render6Sphere6isNullEv(
    const Qt3DRender::Render::Sphere *self) {
  return self->isNull();
}

//  void Qt3DRender::Render::Sphere::setRadius(float r)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render6Sphere9setRadiusEf(
    Qt3DRender::Render::Sphere *self,
    float r) {
  self->setRadius(r);
}

//  float Qt3DRender::Render::Sphere::radius() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK10Qt3DRender6Render6Sphere6radiusEv(
    const Qt3DRender::Render::Sphere *self) {
  return self->radius();
}

//  void Qt3DRender::Render::Sphere::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render6Sphere5clearEv(
    Qt3DRender::Render::Sphere *self) {
  self->clear();
}

//  Sphere &Qt3DRender::Render::Sphere::transform(const Matrix4x4 &mat)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Sphere *ritual_ZN10Qt3DRender6Render6Sphere9transformERK10QMatrix4x4(
    Qt3DRender::Render::Sphere *self,
    const QMatrix4x4 *mat) {
  return &(self->transform(Matrix4x4(*mat)));
}

//  Qt3DRender::Render::Sphere::~Sphere()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render6SphereD1Ev(
    Qt3DRender::Render::Sphere *self) {
  delete self;
}

//  Vector3D Qt3DRender::Render::Sphere::center() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_own_ZNK10Qt3DRender6Render6Sphere6centerEv(
    const Qt3DRender::Render::Sphere *self) {
  Vector3D v = self->Qt3DRender::Render::Sphere::center();
  return new QVector3D(v.x(), v.y(), v.z());
}

//  float Qt3DRender::Render::Sphere::radius() const
extern "C" Q_DECL_EXPORT
float ritual_own_ZNK10Qt3DRender6Render6Sphere6radiusEv(
    const Qt3DRender::Render::Sphere *self) {
  return self->Qt3DRender::Render::Sphere::radius();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::Render::Sphere::Sphere(const Qt3DRender::Render::Sphere
//      &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Sphere *ritual_ZN10Qt3DRender6Render6SphereC1ERKS1_(
    const Qt3DRender::Render::Sphere *other) {
  return new Qt3DRender::Render::Sphere(*other);
}

//  reads the data member Vector3D Qt3DRender::Render::Sphere::m_center
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_10Qt3DRender6Render6Sphere8m_center(
    Qt3DRender::Render::Sphere *self) {
  return new QVector3D([](const auto &member) -> QVector3D {
    if constexpr (std::is_same_v<
        std::decay_t<decltype(member)>, QVector3D>) {
      return member;
    } else {
      return member.toQVector3D();
    }
  }(self->m_center));
}

//  writes the data member Vector3D Qt3DRender::Render::Sphere::m_center
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render6Sphere8m_center(
    Qt3DRender::Render::Sphere *self,
    const QVector3D *value) {
  self->m_center = decltype(self->m_center)(*value);
}

//  reads the data member float Qt3DRender::Render::Sphere::m_radius
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender6Render6Sphere8m_radius(
    Qt3DRender::Render::Sphere *self) {
  return self->m_radius;
}

//  writes the data member float Qt3DRender::Render::Sphere::m_radius
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render6Sphere8m_radius(
    Qt3DRender::Render::Sphere *self,
    float value) {
  self->m_radius = value;
}

//  reads the data member Qt3DCore::QNodeId Qt3DRender::Render::Sphere::m_id
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender6Render6Sphere4m_id(
    Qt3DRender::Render::Sphere *self) {
  return &self->m_id;
}

//  writes the data member Qt3DCore::QNodeId Qt3DRender::Render::Sphere::m_id
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render6Sphere4m_id(
    Qt3DRender::Render::Sphere *self,
    const Qt3DCore::QNodeId *value) {
  self->m_id = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

//  void Qt3DRender::Render::Sphere::expandToContain(const Vector3D &point)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render6Sphere15expandToContainERK9QVector3D(
    Qt3DRender::Render::Sphere *self,
    const QVector3D *point) {
  self->expandToContain(Vector3D(*point));
}

//  void Qt3DRender::Render::Sphere::expandToContain(const Sphere &sphere)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render6Sphere15expandToContainERKS1_(
    Qt3DRender::Render::Sphere *self,
    const Qt3DRender::Render::Sphere *sphere) {
  self->expandToContain(*sphere);
}

//  Sphere Qt3DRender::Render::Sphere::transformed(const Matrix4x4 &mat)
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Sphere *ritual_ZNK10Qt3DRender6Render6Sphere11transformedERK10QMatrix4x4(
    const Qt3DRender::Render::Sphere *self,
    const QMatrix4x4 *mat) {
  return new Qt3DRender::Render::Sphere(self->transformed(Matrix4x4(*mat)));
}

//  Qt3DCore::QNodeId Qt3DRender::Render::Sphere::id() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_ZNK10Qt3DRender6Render6Sphere2idEv(
    const Qt3DRender::Render::Sphere *self) {
  return new Qt3DCore::QNodeId(self->id());
}

//  Type Qt3DRender::Render::Sphere::type() const
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QBoundingVolume::Type ritual_ZNK10Qt3DRender6Render6Sphere4typeEv(
    const Qt3DRender::Render::Sphere *self) {
  return self->type();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <Qt3DRender/private/qray3d_p.h>
#include <QtCore/qlist.h>

//  Written by hand on 2026-12-05: Vector3D is an SSE class where the
//  machine has SSE2 (Linux, Intel Mac, Windows) and QVector3D elsewhere,
//  so a QList<QVector3D> from Python is copied into a QList<Vector3D>.
static QList<Vector3D> cutienatorSphereVector3DList(
    const QList<QVector3D> &points) {
  QList<Vector3D> out;
  out.reserve(points.size());
  for (const QVector3D &p : points)
    out.append(Vector3D(p));
  return out;
}

//  void Qt3DRender::Render::Sphere::initializeFromPoints(const
//      QList<Vector3D> &points)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render6Sphere20initializeFromPointsERK5QListI9QVector3DE(
    Qt3DRender::Render::Sphere *self,
    const QList<QVector3D> *points) {
  self->initializeFromPoints(cutienatorSphereVector3DList(*points));
}

//  void Qt3DRender::Render::Sphere::expandToContain(const QList<Vector3D>
//      &points)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render6Sphere15expandToContainERK5QListI9QVector3DE(
    Qt3DRender::Render::Sphere *self,
    const QList<QVector3D> *points) {
  self->expandToContain(cutienatorSphereVector3DList(*points));
}

//  bool Qt3DRender::Render::Sphere::intersects(const RayCasting::QRay3D
//      &ray, Vector3D *q, Vector3D *uvw) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender6Render6Sphere10intersectsERKNS_10RayCasting6QRay3DEP9QVector3DS7_(
    const Qt3DRender::Render::Sphere *self,
    const Qt3DRender::RayCasting::QRay3D *ray,
    Vector3D *q,
    Vector3D *uvw) {
  return self->intersects(*ray, q, uvw);
}

//  Sphere Qt3DRender::Render::Sphere::fromPoints(const QList<Vector3D>
//      &points)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Sphere *ritual_ZN10Qt3DRender6Render6Sphere10fromPointsERK5QListI9QVector3DE(
    const QList<QVector3D> *points) {
  return new Qt3DRender::Render::Sphere(
      Qt3DRender::Render::Sphere::fromPoints(
          cutienatorSphereVector3DList(*points)));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::Sphere, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_Sphere() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::Sphere>());
}
