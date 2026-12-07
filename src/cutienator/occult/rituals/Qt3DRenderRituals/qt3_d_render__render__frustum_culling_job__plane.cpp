//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/frustumcullingjob_p.h, Qt 6.12.0.
//  Edited by hand on 2026-12-01: Qt3D's 'Vector4D' is its SSE vector
//  where Qt3D is built with SSE, as the kit is, and QVector4D where not;
//  the constructor makes the one Qt3D uses of the QVector4D Python hands
//  over, as the getter below gives a QVector4D of either. Kept as it is
//  when the generator runs again.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/frustumcullingjob_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>
#include <type_traits>
#include <utility>

//  Qt3DRender::Render::FrustumCullingJob::Plane::Plane(const Vector4D
//      &planeEquation)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::FrustumCullingJob::Plane *ritual_ZN10Qt3DRender6Render17FrustumCullingJob5PlaneC1ERK9QVector4D(
    const QVector4D *planeEquation) {
  using Plane = Qt3DRender::Render::FrustumCullingJob::Plane;
  using Equation = std::decay_t<decltype(std::declval<Plane>().planeEquation)>;
  return new Plane(Equation(*planeEquation));
}

//  reads the data member const Vector4D
//      Qt3DRender::Render::FrustumCullingJob::Plane::planeEquation
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_10Qt3DRender6Render17FrustumCullingJob5Plane13planeEquation(
    Qt3DRender::Render::FrustumCullingJob::Plane *self) {
  return new QVector4D([](const auto &member) -> QVector4D {
    if constexpr (std::is_same_v<
        std::decay_t<decltype(member)>, QVector4D>) {
      return member;
    } else {
      return member.toQVector4D();
    }
  }(self->planeEquation));
}

//  reads the data member const Vector3D
//      Qt3DRender::Render::FrustumCullingJob::Plane::normal
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_10Qt3DRender6Render17FrustumCullingJob5Plane6normal(
    Qt3DRender::Render::FrustumCullingJob::Plane *self) {
  return new QVector3D([](const auto &member) -> QVector3D {
    if constexpr (std::is_same_v<
        std::decay_t<decltype(member)>, QVector3D>) {
      return member;
    } else {
      return member.toQVector3D();
    }
  }(self->normal));
}

//  reads the data member const float
//      Qt3DRender::Render::FrustumCullingJob::Plane::d
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender6Render17FrustumCullingJob5Plane1d(
    Qt3DRender::Render::FrustumCullingJob::Plane *self) {
  return self->d;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  Qt3DRender::Render::FrustumCullingJob::Plane::~Plane()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render17FrustumCullingJob5PlaneD1Ev(
    Qt3DRender::Render::FrustumCullingJob::Plane *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::FrustumCullingJob::Plane, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_FrustumCullingJob_Plane() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::FrustumCullingJob::Plane>());
}
