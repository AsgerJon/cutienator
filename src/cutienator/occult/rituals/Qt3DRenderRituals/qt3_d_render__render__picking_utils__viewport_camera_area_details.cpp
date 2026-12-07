//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/pickboundingvolumeutils_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/pickboundingvolumeutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::~ViewportCam
//      eraAreaDetails()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDetailsD1Ev(
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <QtCore/qlist.h>

//  Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::ViewportCame
//      raAreaDetails()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails *ritual_ZN10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDetailsC1Ev() {
  return new Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails();
}

//  Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::ViewportCame
//      raAreaDetails(const
//      Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails *ritual_ZN10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDetailsC1ERKS2_(
    const Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails *other) {
  return new Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails(
      *other);
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::cameraId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDetails8cameraId(
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails *self) {
  return &self->cameraId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::cameraId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDetails8cameraId(
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails *self,
    const Qt3DCore::QNodeId *value) {
  self->cameraId = *value;
}

//  reads the data member Qt3DCore::QNodeId Qt3DRender::Render::PickingUtils:
//      :ViewportCameraAreaDetails::viewportNodeId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDetails14viewportNodeId(
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails *self) {
  return &self->viewportNodeId;
}

//  writes the data member Qt3DCore::QNodeId Qt3DRender::Render::PickingUtils
//      ::ViewportCameraAreaDetails::viewportNodeId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDetails14viewportNodeId(
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails *self,
    const Qt3DCore::QNodeId *value) {
  self->viewportNodeId = *value;
}

//  reads the data member QRectF
//      Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::viewport
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDetails8viewport(
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails *self) {
  return &self->viewport;
}

//  writes the data member QRectF
//      Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::viewport
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDetails8viewport(
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails *self,
    const QRectF *value) {
  self->viewport = *value;
}

//  reads the data member QSize
//      Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::area
extern "C" Q_DECL_EXPORT
QSize *ritual_get_10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDetails4area(
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails *self) {
  return &self->area;
}

//  writes the data member QSize
//      Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::area
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDetails4area(
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails *self,
    const QSize *value) {
  self->area = *value;
}

//  reads the data member QSurface *
//      Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::surface
extern "C" Q_DECL_EXPORT
QSurface *ritual_get_10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDetails7surface(
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails *self) {
  return self->surface;
}

//  writes the data member QSurface *
//      Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::surface
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDetails7surface(
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails *self,
    QSurface *value) {
  self->surface = value;
}

//  reads the data member Qt3DCore::QNodeIdVector Qt3DRender::Render::Picking
//      Utils::ViewportCameraAreaDetails::layersFilters
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_get_10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDetails13layersFilters(
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails *self) {
  return &self->layersFilters;
}

//  writes the data member Qt3DCore::QNodeIdVector Qt3DRender::Render::Pickin
//      gUtils::ViewportCameraAreaDetails::layersFilters
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDetails13layersFilters(
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails *self,
    const QList<Qt3DCore::QNodeId> *value) {
  self->layersFilters = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of
//      Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_PickingUtils_ViewportCameraAreaDetails() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails>());
}
