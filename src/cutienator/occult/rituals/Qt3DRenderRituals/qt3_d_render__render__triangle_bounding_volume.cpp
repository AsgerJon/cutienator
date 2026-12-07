//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/triangleboundingvolume_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/triangleboundingvolume_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Render::TriangleBoundingVolume::~TriangleBoundingVolume()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render22TriangleBoundingVolumeD1Ev(
    Qt3DRender::Render::TriangleBoundingVolume *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>
#include <QtGui/qvectornd.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/triangleboundingvolume_p.h>
#include <Qt3DRender/private/qray3d_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/render/backend/triangleboundingvolume.cpp, line 15, as _ZN10Qt3DRender6Render25intersectsSegmentTriangleERKNS_10RayCasting6QRay3DERK9QVector3DS7_S7_RS5_Rf
namespace Qt3DRender::Render {
inline bool intersectsSegmentTriangle(const RayCasting::QRay3D &ray,
                               const Vector3D &a,
                               const Vector3D &b,
                               const Vector3D &c,
                               Vector3D &uvw,
                               float &t)
{
    const Vector3D ab = b - a;
    const Vector3D ac = c - a;
    const Vector3D qp = (ray.origin() - ray.point(ray.distance()));

    const Vector3D n = Vector3D::crossProduct(ab, ac);
    const float d = Vector3D::dotProduct(qp, n);

    if (d <= 0.0f)
        return false;

    const Vector3D ap = ray.origin() - a;
    t = Vector3D::dotProduct(ap, n);

    if (t < 0.0f || t > d)
        return false;

    const Vector3D e = Vector3D::crossProduct(qp, ap);
    uvw.setY(Vector3D::dotProduct(ac, e));

    if (uvw.y() < 0.0f || uvw.y() > d)
        return false;

    uvw.setZ(-Vector3D::dotProduct(ab, e));

    if (uvw.z() < 0.0f || uvw.y() + uvw.z() > d)
        return false;

    const float ood = 1.0f / d;
    t *= ood;
    uvw.setY(uvw.y() * ood);
    uvw.setZ(uvw.z() * ood);
    uvw.setX(1.0f - uvw.y() - uvw.z());

    return true;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/triangleboundingvolume.cpp, line 58, as _ZN10Qt3DRender6Render22TriangleBoundingVolumeC1Ev
namespace Qt3DRender::Render {
inline TriangleBoundingVolume::TriangleBoundingVolume()
    : QBoundingVolume()
{
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/triangleboundingvolume.cpp, line 66, as _ZN10Qt3DRender6Render22TriangleBoundingVolumeC1EN8Qt3DCore7QNodeIdERK9QVector3DS6_S6_
namespace Qt3DRender::Render {
inline TriangleBoundingVolume::TriangleBoundingVolume(Qt3DCore::QNodeId id, const Vector3D &a, const Vector3D &b, const Vector3D &c)
    : QBoundingVolume()
    , m_id(id)
    , m_a(a)
    , m_b(b)
    , m_c(c)
{}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/triangleboundingvolume.cpp, line 74, as _ZNK10Qt3DRender6Render22TriangleBoundingVolume2idEv
namespace Qt3DRender::Render {
inline Qt3DCore::QNodeId TriangleBoundingVolume::id() const
{
    return m_id;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/triangleboundingvolume.cpp, line 79, as _ZNK10Qt3DRender6Render22TriangleBoundingVolume10intersectsERKNS_10RayCasting6QRay3DEP9QVector3DS7_
namespace Qt3DRender::Render {
inline bool TriangleBoundingVolume::intersects(const RayCasting::QRay3D &ray, Vector3D *q, Vector3D *uvw) const
{
    float t = 0.0f;
    Vector3D uvwr;
    const bool intersected = intersectsSegmentTriangle(ray, m_c, m_b, m_a, uvwr, t);

    if (intersected) {
        if (q != nullptr)
            *q = ray.point(t);
        if (uvw != nullptr)
            *uvw = uvwr;
    }
    return intersected;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/triangleboundingvolume.cpp, line 94, as _ZNK10Qt3DRender6Render22TriangleBoundingVolume4typeEv
namespace Qt3DRender::Render {
inline TriangleBoundingVolume::Type TriangleBoundingVolume::type() const
{
    return RayCasting::QBoundingVolume::Triangle;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/triangleboundingvolume.cpp, line 99, as _ZNK10Qt3DRender6Render22TriangleBoundingVolume1aEv
namespace Qt3DRender::Render {
inline Vector3D TriangleBoundingVolume::a() const
{
    return m_a;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/triangleboundingvolume.cpp, line 104, as _ZNK10Qt3DRender6Render22TriangleBoundingVolume1bEv
namespace Qt3DRender::Render {
inline Vector3D TriangleBoundingVolume::b() const
{
    return m_b;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/triangleboundingvolume.cpp, line 109, as _ZNK10Qt3DRender6Render22TriangleBoundingVolume1cEv
namespace Qt3DRender::Render {
inline Vector3D TriangleBoundingVolume::c() const
{
    return m_c;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/triangleboundingvolume.cpp, line 114, as _ZN10Qt3DRender6Render22TriangleBoundingVolume4setAERK9QVector3D
namespace Qt3DRender::Render {
inline void TriangleBoundingVolume::setA(const Vector3D &a)
{
    m_a = a;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/triangleboundingvolume.cpp, line 119, as _ZN10Qt3DRender6Render22TriangleBoundingVolume4setBERK9QVector3D
namespace Qt3DRender::Render {
inline void TriangleBoundingVolume::setB(const Vector3D &b)
{
    m_b = b;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/triangleboundingvolume.cpp, line 124, as _ZN10Qt3DRender6Render22TriangleBoundingVolume4setCERK9QVector3D
namespace Qt3DRender::Render {
inline void TriangleBoundingVolume::setC(const Vector3D &c)
{
    m_c = c;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/triangleboundingvolume.cpp, line 129, as _ZNK10Qt3DRender6Render22TriangleBoundingVolume11transformedERK10QMatrix4x4
namespace Qt3DRender::Render {
inline TriangleBoundingVolume TriangleBoundingVolume::transformed(const Matrix4x4 &mat) const
{
    const Vector3D tA = mat.map(m_a);
    const Vector3D tB = mat.map(m_b);
    const Vector3D tC = mat.map(m_c);
    return TriangleBoundingVolume(id(), tA, tB, tC);
}
}  // namespace Qt3DRender::Render

//  -----------------------------------------------------------------------

//  Qt3DRender::Render::TriangleBoundingVolume::TriangleBoundingVolume(const
//      Qt3DRender::Render::TriangleBoundingVolume &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::TriangleBoundingVolume *ritual_ZN10Qt3DRender6Render22TriangleBoundingVolumeC1ERKS1_(
    const Qt3DRender::Render::TriangleBoundingVolume *other) {
  return new Qt3DRender::Render::TriangleBoundingVolume(*other);
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::TriangleBoundingVolume::m_id
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender6Render22TriangleBoundingVolume4m_id(
    Qt3DRender::Render::TriangleBoundingVolume *self) {
  return &self->m_id;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::TriangleBoundingVolume::m_id
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render22TriangleBoundingVolume4m_id(
    Qt3DRender::Render::TriangleBoundingVolume *self,
    const Qt3DCore::QNodeId *value) {
  self->m_id = *value;
}

//  reads the data member Vector3D
//      Qt3DRender::Render::TriangleBoundingVolume::m_a
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_10Qt3DRender6Render22TriangleBoundingVolume3m_a(
    Qt3DRender::Render::TriangleBoundingVolume *self) {
  return new QVector3D([](const auto &member) -> QVector3D {
    if constexpr (std::is_same_v<
        std::decay_t<decltype(member)>, QVector3D>) {
      return member;
    } else {
      return member.toQVector3D();
    }
  }(self->m_a));
}

//  writes the data member Vector3D
//      Qt3DRender::Render::TriangleBoundingVolume::m_a
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render22TriangleBoundingVolume3m_a(
    Qt3DRender::Render::TriangleBoundingVolume *self,
    const QVector3D *value) {
  self->m_a = decltype(self->m_a)(*value);
}

//  reads the data member Vector3D
//      Qt3DRender::Render::TriangleBoundingVolume::m_b
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_10Qt3DRender6Render22TriangleBoundingVolume3m_b(
    Qt3DRender::Render::TriangleBoundingVolume *self) {
  return new QVector3D([](const auto &member) -> QVector3D {
    if constexpr (std::is_same_v<
        std::decay_t<decltype(member)>, QVector3D>) {
      return member;
    } else {
      return member.toQVector3D();
    }
  }(self->m_b));
}

//  writes the data member Vector3D
//      Qt3DRender::Render::TriangleBoundingVolume::m_b
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render22TriangleBoundingVolume3m_b(
    Qt3DRender::Render::TriangleBoundingVolume *self,
    const QVector3D *value) {
  self->m_b = decltype(self->m_b)(*value);
}

//  reads the data member Vector3D
//      Qt3DRender::Render::TriangleBoundingVolume::m_c
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_10Qt3DRender6Render22TriangleBoundingVolume3m_c(
    Qt3DRender::Render::TriangleBoundingVolume *self) {
  return new QVector3D([](const auto &member) -> QVector3D {
    if constexpr (std::is_same_v<
        std::decay_t<decltype(member)>, QVector3D>) {
      return member;
    } else {
      return member.toQVector3D();
    }
  }(self->m_c));
}

//  writes the data member Vector3D
//      Qt3DRender::Render::TriangleBoundingVolume::m_c
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render22TriangleBoundingVolume3m_c(
    Qt3DRender::Render::TriangleBoundingVolume *self,
    const QVector3D *value) {
  self->m_c = decltype(self->m_c)(*value);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#include <QtGui/qmatrix4x4.h>

//  Qt3DRender::Render::TriangleBoundingVolume::TriangleBoundingVolume()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::TriangleBoundingVolume *ritual_ZN10Qt3DRender6Render22TriangleBoundingVolumeC1Ev() {
  return new Qt3DRender::Render::TriangleBoundingVolume();
}

//  Qt3DRender::Render::TriangleBoundingVolume::TriangleBoundingVolume(Qt3DCo
//      re::QNodeId id, const Vector3D &a, const Vector3D &b, const Vector3D
//      &c)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::TriangleBoundingVolume *ritual_ZN10Qt3DRender6Render22TriangleBoundingVolumeC1EN8Qt3DCore7QNodeIdERK9QVector3DS6_S6_(
    const Qt3DCore::QNodeId *id,
    const QVector3D *a,
    const QVector3D *b,
    const QVector3D *c) {
  return new Qt3DRender::Render::TriangleBoundingVolume(*id, Vector3D(*a), Vector3D(*b), Vector3D(*c));
}

//  Qt3DCore::QNodeId Qt3DRender::Render::TriangleBoundingVolume::id() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_ZNK10Qt3DRender6Render22TriangleBoundingVolume2idEv(
    const Qt3DRender::Render::TriangleBoundingVolume *self) {
  return new Qt3DCore::QNodeId(self->id());
}

//  Type Qt3DRender::Render::TriangleBoundingVolume::type() const
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QBoundingVolume::Type ritual_ZNK10Qt3DRender6Render22TriangleBoundingVolume4typeEv(
    const Qt3DRender::Render::TriangleBoundingVolume *self) {
  return self->type();
}

//  Vector3D Qt3DRender::Render::TriangleBoundingVolume::a() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK10Qt3DRender6Render22TriangleBoundingVolume1aEv(
    const Qt3DRender::Render::TriangleBoundingVolume *self) {
  return new QVector3D([](const auto &value) -> QVector3D {
    if constexpr (std::is_same_v<
        std::decay_t<decltype(value)>, QVector3D>) {
      return value;
    } else {
      return value.toQVector3D();
    }
  }(self->a()));
}

//  Vector3D Qt3DRender::Render::TriangleBoundingVolume::b() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK10Qt3DRender6Render22TriangleBoundingVolume1bEv(
    const Qt3DRender::Render::TriangleBoundingVolume *self) {
  return new QVector3D([](const auto &value) -> QVector3D {
    if constexpr (std::is_same_v<
        std::decay_t<decltype(value)>, QVector3D>) {
      return value;
    } else {
      return value.toQVector3D();
    }
  }(self->b()));
}

//  Vector3D Qt3DRender::Render::TriangleBoundingVolume::c() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK10Qt3DRender6Render22TriangleBoundingVolume1cEv(
    const Qt3DRender::Render::TriangleBoundingVolume *self) {
  return new QVector3D([](const auto &value) -> QVector3D {
    if constexpr (std::is_same_v<
        std::decay_t<decltype(value)>, QVector3D>) {
      return value;
    } else {
      return value.toQVector3D();
    }
  }(self->c()));
}

//  void Qt3DRender::Render::TriangleBoundingVolume::setA(const Vector3D &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render22TriangleBoundingVolume4setAERK9QVector3D(
    Qt3DRender::Render::TriangleBoundingVolume *self,
    const QVector3D *a) {
  self->setA(Vector3D(*a));
}

//  void Qt3DRender::Render::TriangleBoundingVolume::setB(const Vector3D &b)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render22TriangleBoundingVolume4setBERK9QVector3D(
    Qt3DRender::Render::TriangleBoundingVolume *self,
    const QVector3D *b) {
  self->setB(Vector3D(*b));
}

//  void Qt3DRender::Render::TriangleBoundingVolume::setC(const Vector3D &c)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render22TriangleBoundingVolume4setCERK9QVector3D(
    Qt3DRender::Render::TriangleBoundingVolume *self,
    const QVector3D *c) {
  self->setC(Vector3D(*c));
}

//  TriangleBoundingVolume
//      Qt3DRender::Render::TriangleBoundingVolume::transformed(const
//      Matrix4x4 &mat) const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::TriangleBoundingVolume *ritual_ZNK10Qt3DRender6Render22TriangleBoundingVolume11transformedERK10QMatrix4x4(
    const Qt3DRender::Render::TriangleBoundingVolume *self,
    const QMatrix4x4 *mat) {
  return new Qt3DRender::Render::TriangleBoundingVolume(
      self->transformed(
          Matrix4x4(*mat)));
}

//  TriangleBoundingVolume
//      &Qt3DRender::Render::TriangleBoundingVolume::transform(const
//      Matrix4x4 &mat)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::TriangleBoundingVolume *ritual_ZN10Qt3DRender6Render22TriangleBoundingVolume9transformERK10QMatrix4x4(
    Qt3DRender::Render::TriangleBoundingVolume *self,
    const QMatrix4x4 *mat) {
  return &(self->transform(Matrix4x4(*mat)));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <Qt3DRender/private/qray3d_p.h>

//  bool Qt3DRender::Render::TriangleBoundingVolume::intersects(const
//      RayCasting::QRay3D &ray, Vector3D *q, Vector3D *uvw) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender6Render22TriangleBoundingVolume10intersectsERKNS_10RayCasting6QRay3DEP9QVector3DS7_(
    const Qt3DRender::Render::TriangleBoundingVolume *self,
    const Qt3DRender::RayCasting::QRay3D *ray,
    Vector3D *q,
    Vector3D *uvw) {
  return self->intersects(*ray, q, uvw);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::TriangleBoundingVolume, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_TriangleBoundingVolume() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::TriangleBoundingVolume>());
}
