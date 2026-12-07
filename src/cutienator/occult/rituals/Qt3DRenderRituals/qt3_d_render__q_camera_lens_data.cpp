//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qcameralens_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qcameralens_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::QCameraLensData::~QCameraLensData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender15QCameraLensDataD1Ev(
    Qt3DRender::QCameraLensData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qmatrix4x4.h>

//  Qt3DRender::QCameraLensData::QCameraLensData()
extern "C" Q_DECL_EXPORT
Qt3DRender::QCameraLensData *ritual_ZN10Qt3DRender15QCameraLensDataC1Ev() {
  return new Qt3DRender::QCameraLensData();
}

//  Qt3DRender::QCameraLensData::QCameraLensData(const
//      Qt3DRender::QCameraLensData &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QCameraLensData *ritual_ZN10Qt3DRender15QCameraLensDataC1ERKS0_(
    const Qt3DRender::QCameraLensData *other) {
  return new Qt3DRender::QCameraLensData(*other);
}

//  reads the data member QMatrix4x4
//      Qt3DRender::QCameraLensData::projectionMatrix
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_10Qt3DRender15QCameraLensData16projectionMatrix(
    Qt3DRender::QCameraLensData *self) {
  return &self->projectionMatrix;
}

//  writes the data member QMatrix4x4
//      Qt3DRender::QCameraLensData::projectionMatrix
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15QCameraLensData16projectionMatrix(
    Qt3DRender::QCameraLensData *self,
    const QMatrix4x4 *value) {
  self->projectionMatrix = *value;
}

//  reads the data member float Qt3DRender::QCameraLensData::exposure
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender15QCameraLensData8exposure(
    Qt3DRender::QCameraLensData *self) {
  return self->exposure;
}

//  writes the data member float Qt3DRender::QCameraLensData::exposure
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15QCameraLensData8exposure(
    Qt3DRender::QCameraLensData *self,
    float value) {
  self->exposure = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QCameraLensData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QCameraLensData() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QCameraLensData>());
}
