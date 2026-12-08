//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qrendercapture_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qrendercapture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::RenderCaptureData::~RenderCaptureData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17RenderCaptureDataD1Ev(
    Qt3DRender::RenderCaptureData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qimage.h>

//  Qt3DRender::RenderCaptureData::RenderCaptureData()
extern "C" Q_DECL_EXPORT
Qt3DRender::RenderCaptureData *ritual_ZN10Qt3DRender17RenderCaptureDataC1Ev() {
  return new Qt3DRender::RenderCaptureData();
}

//  Qt3DRender::RenderCaptureData::RenderCaptureData(const
//      Qt3DRender::RenderCaptureData &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::RenderCaptureData *ritual_ZN10Qt3DRender17RenderCaptureDataC1ERKS0_(
    const Qt3DRender::RenderCaptureData *other) {
  return new Qt3DRender::RenderCaptureData(*other);
}

//  reads the data member QImage Qt3DRender::RenderCaptureData::image
extern "C" Q_DECL_EXPORT
QImage *ritual_get_10Qt3DRender17RenderCaptureData5image(
    Qt3DRender::RenderCaptureData *self) {
  return &self->image;
}

//  writes the data member QImage Qt3DRender::RenderCaptureData::image
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17RenderCaptureData5image(
    Qt3DRender::RenderCaptureData *self,
    const QImage *value) {
  self->image = *value;
}

//  reads the data member int Qt3DRender::RenderCaptureData::captureId
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender17RenderCaptureData9captureId(
    Qt3DRender::RenderCaptureData *self) {
  return self->captureId;
}

//  writes the data member int Qt3DRender::RenderCaptureData::captureId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17RenderCaptureData9captureId(
    Qt3DRender::RenderCaptureData *self,
    int value) {
  self->captureId = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::RenderCaptureData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_RenderCaptureData() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::RenderCaptureData>());
}
