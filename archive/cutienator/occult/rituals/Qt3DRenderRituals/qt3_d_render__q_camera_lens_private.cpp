//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qcameralens_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qcameralens_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#include <QtGui/qvectornd.h>

//  Qt3DRender::QCameraLensPrivate::QCameraLensPrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QCameraLensPrivate *ritual_ZN10Qt3DRender18QCameraLensPrivateC1Ev() {
  return new Qt3DRender::QCameraLensPrivate();
}

//  void Qt3DRender::QCameraLensPrivate::updateProjectionMatrix()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender18QCameraLensPrivate22updateProjectionMatrixEv(
    Qt3DRender::QCameraLensPrivate *self) {
  self->updateProjectionMatrix();
}

//  QCameraLens *Qt3DRender::QCameraLensPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QCameraLens *ritual_ZN10Qt3DRender18QCameraLensPrivate6q_funcEv(
    Qt3DRender::QCameraLensPrivate *self) {
  return self->q_func();
}

//  const QCameraLens *Qt3DRender::QCameraLensPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QCameraLens *ritual_ZNK10Qt3DRender18QCameraLensPrivate6q_funcEv(
    const Qt3DRender::QCameraLensPrivate *self) {
  return self->q_func();
}

//  void
//      Qt3DRender::QCameraLensPrivate::processViewAllResult(Qt3DCore::QNodeI
//      d requestId, const QVector3D &center, float radius)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender18QCameraLensPrivate20processViewAllResultEN8Qt3DCore7QNodeIdERK9QVector3Df(
    Qt3DRender::QCameraLensPrivate *self,
    const Qt3DCore::QNodeId *requestId,
    const QVector3D *center,
    float radius) {
  self->processViewAllResult(*requestId, *center, radius);
}

//  void Qt3DRender::QCameraLensPrivate::updatePerpectiveProjection()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender18QCameraLensPrivate26updatePerpectiveProjectionEv(
    Qt3DRender::QCameraLensPrivate *self) {
  self->updatePerpectiveProjection();
}

//  void Qt3DRender::QCameraLensPrivate::updateOrthographicProjection()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender18QCameraLensPrivate28updateOrthographicProjectionEv(
    Qt3DRender::QCameraLensPrivate *self) {
  self->updateOrthographicProjection();
}

//  void Qt3DRender::QCameraLensPrivate::updateFrustumProjection()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender18QCameraLensPrivate23updateFrustumProjectionEv(
    Qt3DRender::QCameraLensPrivate *self) {
  self->updateFrustumProjection();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qmatrix4x4.h>

//  reads the data member QCameraLens::ProjectionType
//      Qt3DRender::QCameraLensPrivate::m_projectionType
extern "C" Q_DECL_EXPORT
Qt3DRender::QCameraLens::ProjectionType ritual_get_10Qt3DRender18QCameraLensPrivate16m_projectionType(
    Qt3DRender::QCameraLensPrivate *self) {
  return self->m_projectionType;
}

//  writes the data member QCameraLens::ProjectionType
//      Qt3DRender::QCameraLensPrivate::m_projectionType
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender18QCameraLensPrivate16m_projectionType(
    Qt3DRender::QCameraLensPrivate *self,
    Qt3DRender::QCameraLens::ProjectionType value) {
  self->m_projectionType = value;
}

//  reads the data member float Qt3DRender::QCameraLensPrivate::m_nearPlane
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender18QCameraLensPrivate11m_nearPlane(
    Qt3DRender::QCameraLensPrivate *self) {
  return self->m_nearPlane;
}

//  writes the data member float Qt3DRender::QCameraLensPrivate::m_nearPlane
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender18QCameraLensPrivate11m_nearPlane(
    Qt3DRender::QCameraLensPrivate *self,
    float value) {
  self->m_nearPlane = value;
}

//  reads the data member float Qt3DRender::QCameraLensPrivate::m_farPlane
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender18QCameraLensPrivate10m_farPlane(
    Qt3DRender::QCameraLensPrivate *self) {
  return self->m_farPlane;
}

//  writes the data member float Qt3DRender::QCameraLensPrivate::m_farPlane
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender18QCameraLensPrivate10m_farPlane(
    Qt3DRender::QCameraLensPrivate *self,
    float value) {
  self->m_farPlane = value;
}

//  reads the data member float Qt3DRender::QCameraLensPrivate::m_fieldOfView
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender18QCameraLensPrivate13m_fieldOfView(
    Qt3DRender::QCameraLensPrivate *self) {
  return self->m_fieldOfView;
}

//  writes the data member float
//      Qt3DRender::QCameraLensPrivate::m_fieldOfView
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender18QCameraLensPrivate13m_fieldOfView(
    Qt3DRender::QCameraLensPrivate *self,
    float value) {
  self->m_fieldOfView = value;
}

//  reads the data member float Qt3DRender::QCameraLensPrivate::m_aspectRatio
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender18QCameraLensPrivate13m_aspectRatio(
    Qt3DRender::QCameraLensPrivate *self) {
  return self->m_aspectRatio;
}

//  writes the data member float
//      Qt3DRender::QCameraLensPrivate::m_aspectRatio
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender18QCameraLensPrivate13m_aspectRatio(
    Qt3DRender::QCameraLensPrivate *self,
    float value) {
  self->m_aspectRatio = value;
}

//  reads the data member float Qt3DRender::QCameraLensPrivate::m_left
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender18QCameraLensPrivate6m_left(
    Qt3DRender::QCameraLensPrivate *self) {
  return self->m_left;
}

//  writes the data member float Qt3DRender::QCameraLensPrivate::m_left
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender18QCameraLensPrivate6m_left(
    Qt3DRender::QCameraLensPrivate *self,
    float value) {
  self->m_left = value;
}

//  reads the data member float Qt3DRender::QCameraLensPrivate::m_right
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender18QCameraLensPrivate7m_right(
    Qt3DRender::QCameraLensPrivate *self) {
  return self->m_right;
}

//  writes the data member float Qt3DRender::QCameraLensPrivate::m_right
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender18QCameraLensPrivate7m_right(
    Qt3DRender::QCameraLensPrivate *self,
    float value) {
  self->m_right = value;
}

//  reads the data member float Qt3DRender::QCameraLensPrivate::m_bottom
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender18QCameraLensPrivate8m_bottom(
    Qt3DRender::QCameraLensPrivate *self) {
  return self->m_bottom;
}

//  writes the data member float Qt3DRender::QCameraLensPrivate::m_bottom
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender18QCameraLensPrivate8m_bottom(
    Qt3DRender::QCameraLensPrivate *self,
    float value) {
  self->m_bottom = value;
}

//  reads the data member float Qt3DRender::QCameraLensPrivate::m_top
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender18QCameraLensPrivate5m_top(
    Qt3DRender::QCameraLensPrivate *self) {
  return self->m_top;
}

//  writes the data member float Qt3DRender::QCameraLensPrivate::m_top
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender18QCameraLensPrivate5m_top(
    Qt3DRender::QCameraLensPrivate *self,
    float value) {
  self->m_top = value;
}

//  reads the data member QMatrix4x4
//      Qt3DRender::QCameraLensPrivate::m_projectionMatrix
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_10Qt3DRender18QCameraLensPrivate18m_projectionMatrix(
    Qt3DRender::QCameraLensPrivate *self) {
  return &self->m_projectionMatrix;
}

//  writes the data member QMatrix4x4
//      Qt3DRender::QCameraLensPrivate::m_projectionMatrix
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender18QCameraLensPrivate18m_projectionMatrix(
    Qt3DRender::QCameraLensPrivate *self,
    const QMatrix4x4 *value) {
  self->m_projectionMatrix = *value;
}

//  reads the data member float Qt3DRender::QCameraLensPrivate::m_exposure
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender18QCameraLensPrivate10m_exposure(
    Qt3DRender::QCameraLensPrivate *self) {
  return self->m_exposure;
}

//  writes the data member float Qt3DRender::QCameraLensPrivate::m_exposure
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender18QCameraLensPrivate10m_exposure(
    Qt3DRender::QCameraLensPrivate *self,
    float value) {
  self->m_exposure = value;
}

//  reads the data member CameraLensRequest
//      Qt3DRender::QCameraLensPrivate::m_pendingViewAllRequest
extern "C" Q_DECL_EXPORT
Qt3DRender::CameraLensRequest *ritual_get_10Qt3DRender18QCameraLensPrivate23m_pendingViewAllRequest(
    Qt3DRender::QCameraLensPrivate *self) {
  return &self->m_pendingViewAllRequest;
}

//  writes the data member CameraLensRequest
//      Qt3DRender::QCameraLensPrivate::m_pendingViewAllRequest
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender18QCameraLensPrivate23m_pendingViewAllRequest(
    Qt3DRender::QCameraLensPrivate *self,
    const Qt3DRender::CameraLensRequest *value) {
  self->m_pendingViewAllRequest = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QCameraLensPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QCameraLensPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QCameraLensPrivate>());
}
