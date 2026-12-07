//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qrendersettings_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qrendersettings_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::QRenderSettingsData::~QRenderSettingsData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender19QRenderSettingsDataD1Ev(
    Qt3DRender::QRenderSettingsData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>

//  Qt3DRender::QRenderSettingsData::QRenderSettingsData()
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderSettingsData *ritual_ZN10Qt3DRender19QRenderSettingsDataC1Ev() {
  return new Qt3DRender::QRenderSettingsData();
}

//  Qt3DRender::QRenderSettingsData::QRenderSettingsData(const
//      Qt3DRender::QRenderSettingsData &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderSettingsData *ritual_ZN10Qt3DRender19QRenderSettingsDataC1ERKS0_(
    const Qt3DRender::QRenderSettingsData *other) {
  return new Qt3DRender::QRenderSettingsData(*other);
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::QRenderSettingsData::activeFrameGraphId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender19QRenderSettingsData18activeFrameGraphId(
    Qt3DRender::QRenderSettingsData *self) {
  return &self->activeFrameGraphId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::QRenderSettingsData::activeFrameGraphId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender19QRenderSettingsData18activeFrameGraphId(
    Qt3DRender::QRenderSettingsData *self,
    const Qt3DCore::QNodeId *value) {
  self->activeFrameGraphId = *value;
}

//  reads the data member QRenderSettings::RenderPolicy
//      Qt3DRender::QRenderSettingsData::renderPolicy
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderSettings::RenderPolicy ritual_get_10Qt3DRender19QRenderSettingsData12renderPolicy(
    Qt3DRender::QRenderSettingsData *self) {
  return self->renderPolicy;
}

//  writes the data member QRenderSettings::RenderPolicy
//      Qt3DRender::QRenderSettingsData::renderPolicy
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender19QRenderSettingsData12renderPolicy(
    Qt3DRender::QRenderSettingsData *self,
    Qt3DRender::QRenderSettings::RenderPolicy value) {
  self->renderPolicy = value;
}

//  reads the data member QPickingSettings::PickMethod
//      Qt3DRender::QRenderSettingsData::pickMethod
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickingSettings::PickMethod ritual_get_10Qt3DRender19QRenderSettingsData10pickMethod(
    Qt3DRender::QRenderSettingsData *self) {
  return self->pickMethod;
}

//  writes the data member QPickingSettings::PickMethod
//      Qt3DRender::QRenderSettingsData::pickMethod
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender19QRenderSettingsData10pickMethod(
    Qt3DRender::QRenderSettingsData *self,
    Qt3DRender::QPickingSettings::PickMethod value) {
  self->pickMethod = value;
}

//  reads the data member QPickingSettings::PickResultMode
//      Qt3DRender::QRenderSettingsData::pickResultMode
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickingSettings::PickResultMode ritual_get_10Qt3DRender19QRenderSettingsData14pickResultMode(
    Qt3DRender::QRenderSettingsData *self) {
  return self->pickResultMode;
}

//  writes the data member QPickingSettings::PickResultMode
//      Qt3DRender::QRenderSettingsData::pickResultMode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender19QRenderSettingsData14pickResultMode(
    Qt3DRender::QRenderSettingsData *self,
    Qt3DRender::QPickingSettings::PickResultMode value) {
  self->pickResultMode = value;
}

//  reads the data member QPickingSettings::FaceOrientationPickingMode
//      Qt3DRender::QRenderSettingsData::faceOrientationPickingMode
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickingSettings::FaceOrientationPickingMode ritual_get_10Qt3DRender19QRenderSettingsData26faceOrientationPickingMode(
    Qt3DRender::QRenderSettingsData *self) {
  return self->faceOrientationPickingMode;
}

//  writes the data member QPickingSettings::FaceOrientationPickingMode
//      Qt3DRender::QRenderSettingsData::faceOrientationPickingMode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender19QRenderSettingsData26faceOrientationPickingMode(
    Qt3DRender::QRenderSettingsData *self,
    Qt3DRender::QPickingSettings::FaceOrientationPickingMode value) {
  self->faceOrientationPickingMode = value;
}

//  reads the data member float
//      Qt3DRender::QRenderSettingsData::pickWorldSpaceTolerance
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender19QRenderSettingsData23pickWorldSpaceTolerance(
    Qt3DRender::QRenderSettingsData *self) {
  return self->pickWorldSpaceTolerance;
}

//  writes the data member float
//      Qt3DRender::QRenderSettingsData::pickWorldSpaceTolerance
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender19QRenderSettingsData23pickWorldSpaceTolerance(
    Qt3DRender::QRenderSettingsData *self,
    float value) {
  self->pickWorldSpaceTolerance = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QRenderSettingsData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QRenderSettingsData() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QRenderSettingsData>());
}
