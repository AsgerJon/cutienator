//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/transform_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: Qt's 'Matrix4x4' is the SSE class
//  Qt3DCore::Matrix4x4_SSE where __SSE2__ is defined and QMatrix4x4
//  elsewhere (the compiler refused a QMatrix4x4 made from the SSE
//  class); the ritual hands the alias 'Matrix4x4', as Qt writes it, so
//  that it is right for both. Kept as it is when the generator runs
//  again.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/transform_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qmatrix4x4.h>

//  bool Qt3DRender::Render::Transform::hasViewMatrix() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender6Render9Transform13hasViewMatrixEv(
    const Qt3DRender::Render::Transform *self) {
  return self->hasViewMatrix();
}

//  const Matrix4x4 &Qt3DRender::Render::Transform::viewMatrix() const
extern "C" Q_DECL_EXPORT
Matrix4x4 *ritual_ZNK10Qt3DRender6Render9Transform10viewMatrixEv(
    const Qt3DRender::Render::Transform *self) {
  return new Matrix4x4(self->viewMatrix());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qquaternion.h>
#include <QtGui/qvectornd.h>

//  reads the data member bool Qt3DRender::Render::Transform::m_hasViewMatrix
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render9Transform15m_hasViewMatrix(
    Qt3DRender::Render::Transform *self) {
  return self->m_hasViewMatrix;
}

//  writes the data member bool
//      Qt3DRender::Render::Transform::m_hasViewMatrix
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render9Transform15m_hasViewMatrix(
    Qt3DRender::Render::Transform *self,
    bool value) {
  self->m_hasViewMatrix = value;
}

//  reads the data member Matrix4x4
//      Qt3DRender::Render::Transform::m_viewMatrix
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_10Qt3DRender6Render9Transform12m_viewMatrix(
    Qt3DRender::Render::Transform *self) {
  return new QMatrix4x4([](const auto &member) -> QMatrix4x4 {
    if constexpr (std::is_same_v<
        std::decay_t<decltype(member)>, QMatrix4x4>) {
      return member;
    } else {
      return member.toQMatrix4x4();
    }
  }(self->m_viewMatrix));
}

//  writes the data member Matrix4x4
//      Qt3DRender::Render::Transform::m_viewMatrix
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render9Transform12m_viewMatrix(
    Qt3DRender::Render::Transform *self,
    const QMatrix4x4 *value) {
  self->m_viewMatrix = decltype(self->m_viewMatrix)(*value);
}

//  reads the data member Matrix4x4
//      Qt3DRender::Render::Transform::m_transformMatrix
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_10Qt3DRender6Render9Transform17m_transformMatrix(
    Qt3DRender::Render::Transform *self) {
  return new QMatrix4x4([](const auto &member) -> QMatrix4x4 {
    if constexpr (std::is_same_v<
        std::decay_t<decltype(member)>, QMatrix4x4>) {
      return member;
    } else {
      return member.toQMatrix4x4();
    }
  }(self->m_transformMatrix));
}

//  writes the data member Matrix4x4
//      Qt3DRender::Render::Transform::m_transformMatrix
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render9Transform17m_transformMatrix(
    Qt3DRender::Render::Transform *self,
    const QMatrix4x4 *value) {
  self->m_transformMatrix = decltype(self->m_transformMatrix)(*value);
}

//  reads the data member QQuaternion
//      Qt3DRender::Render::Transform::m_rotation
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_get_10Qt3DRender6Render9Transform10m_rotation(
    Qt3DRender::Render::Transform *self) {
  return &self->m_rotation;
}

//  writes the data member QQuaternion
//      Qt3DRender::Render::Transform::m_rotation
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render9Transform10m_rotation(
    Qt3DRender::Render::Transform *self,
    const QQuaternion *value) {
  self->m_rotation = *value;
}

//  reads the data member QVector3D Qt3DRender::Render::Transform::m_scale
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_10Qt3DRender6Render9Transform7m_scale(
    Qt3DRender::Render::Transform *self) {
  return &self->m_scale;
}

//  writes the data member QVector3D Qt3DRender::Render::Transform::m_scale
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render9Transform7m_scale(
    Qt3DRender::Render::Transform *self,
    const QVector3D *value) {
  self->m_scale = *value;
}

//  reads the data member QVector3D
//      Qt3DRender::Render::Transform::m_translation
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_10Qt3DRender6Render9Transform13m_translation(
    Qt3DRender::Render::Transform *self) {
  return &self->m_translation;
}

//  writes the data member QVector3D
//      Qt3DRender::Render::Transform::m_translation
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render9Transform13m_translation(
    Qt3DRender::Render::Transform *self,
    const QVector3D *value) {
  self->m_translation = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

//  Qt3DRender::Render::Transform::Transform()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Transform *ritual_ZN10Qt3DRender6Render9TransformC1Ev() {
  return new Qt3DRender::Render::Transform();
}

//  void Qt3DRender::Render::Transform::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render9Transform7cleanupEv(
    Qt3DRender::Render::Transform *self) {
  self->cleanup();
}

//  Matrix4x4 Qt3DRender::Render::Transform::transformMatrix() const
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_ZNK10Qt3DRender6Render9Transform15transformMatrixEv(
    const Qt3DRender::Render::Transform *self) {
  return new QMatrix4x4([](const auto &value) -> QMatrix4x4 {
    if constexpr (std::is_same_v<
        std::decay_t<decltype(value)>, QMatrix4x4>) {
      return value;
    } else {
      return value.toQMatrix4x4();
    }
  }(self->transformMatrix()));
}

//  QVector3D Qt3DRender::Render::Transform::scale() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK10Qt3DRender6Render9Transform5scaleEv(
    const Qt3DRender::Render::Transform *self) {
  return new QVector3D(self->scale());
}

//  QQuaternion Qt3DRender::Render::Transform::rotation() const
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_ZNK10Qt3DRender6Render9Transform8rotationEv(
    const Qt3DRender::Render::Transform *self) {
  return new QQuaternion(self->rotation());
}

//  QVector3D Qt3DRender::Render::Transform::translation() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK10Qt3DRender6Render9Transform11translationEv(
    const Qt3DRender::Render::Transform *self) {
  return new QVector3D(self->translation());
}

//  void Qt3DRender::Render::Transform::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render9Transform16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::Transform *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->syncFromFrontEnd(frontEnd, firstTime);
}

//  void Qt3DRender::Render::Transform::updateMatrix()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render9Transform12updateMatrixEv(
    Qt3DRender::Render::Transform *self) {
  self->updateMatrix();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::Transform, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_Transform() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::Transform>());
}
