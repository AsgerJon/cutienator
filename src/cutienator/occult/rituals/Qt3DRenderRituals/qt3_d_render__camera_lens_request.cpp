//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qcameralens_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qcameralens_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool Qt3DRender::CameraLensRequest::operator bool() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender17CameraLensRequestcvbEv(
    const Qt3DRender::CameraLensRequest *self) {
  return self->operator bool();
}

//  Qt3DRender::CameraLensRequest::~CameraLensRequest()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17CameraLensRequestD1Ev(
    Qt3DRender::CameraLensRequest *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>

//  Qt3DRender::CameraLensRequest::CameraLensRequest()
extern "C" Q_DECL_EXPORT
Qt3DRender::CameraLensRequest *ritual_ZN10Qt3DRender17CameraLensRequestC1Ev() {
  return new Qt3DRender::CameraLensRequest();
}

//  Qt3DRender::CameraLensRequest::CameraLensRequest(const
//      Qt3DRender::CameraLensRequest &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::CameraLensRequest *ritual_ZN10Qt3DRender17CameraLensRequestC1ERKS0_(
    const Qt3DRender::CameraLensRequest *other) {
  return new Qt3DRender::CameraLensRequest(*other);
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::CameraLensRequest::requestId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender17CameraLensRequest9requestId(
    Qt3DRender::CameraLensRequest *self) {
  return &self->requestId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::CameraLensRequest::requestId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17CameraLensRequest9requestId(
    Qt3DRender::CameraLensRequest *self,
    const Qt3DCore::QNodeId *value) {
  self->requestId = *value;
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::CameraLensRequest::cameraId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender17CameraLensRequest8cameraId(
    Qt3DRender::CameraLensRequest *self) {
  return &self->cameraId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::CameraLensRequest::cameraId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17CameraLensRequest8cameraId(
    Qt3DRender::CameraLensRequest *self,
    const Qt3DCore::QNodeId *value) {
  self->cameraId = *value;
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::CameraLensRequest::entityId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender17CameraLensRequest8entityId(
    Qt3DRender::CameraLensRequest *self) {
  return &self->entityId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::CameraLensRequest::entityId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17CameraLensRequest8entityId(
    Qt3DRender::CameraLensRequest *self,
    const Qt3DCore::QNodeId *value) {
  self->entityId = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::CameraLensRequest, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_CameraLensRequest() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::CameraLensRequest>());
}
