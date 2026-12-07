//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>

//  QSSGLayerRenderData::SavedRenderState::SavedRenderState()
extern "C" Q_DECL_EXPORT
QSSGLayerRenderData::SavedRenderState *ritual_ZN19QSSGLayerRenderData16SavedRenderStateC1Ev() {
  return new QSSGLayerRenderData::SavedRenderState();
}

//  reads the data member QRect
//      QSSGLayerRenderData::SavedRenderState::viewport
extern "C" Q_DECL_EXPORT
QRect *ritual_get_19QSSGLayerRenderData16SavedRenderState8viewport(
    QSSGLayerRenderData::SavedRenderState *self) {
  return &self->viewport;
}

//  writes the data member QRect
//      QSSGLayerRenderData::SavedRenderState::viewport
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGLayerRenderData16SavedRenderState8viewport(
    QSSGLayerRenderData::SavedRenderState *self,
    const QRect *value) {
  self->viewport = *value;
}

//  reads the data member QRect
//      QSSGLayerRenderData::SavedRenderState::scissorRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_19QSSGLayerRenderData16SavedRenderState11scissorRect(
    QSSGLayerRenderData::SavedRenderState *self) {
  return &self->scissorRect;
}

//  writes the data member QRect
//      QSSGLayerRenderData::SavedRenderState::scissorRect
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGLayerRenderData16SavedRenderState11scissorRect(
    QSSGLayerRenderData::SavedRenderState *self,
    const QRect *value) {
  self->scissorRect = *value;
}

//  reads the data member float QSSGLayerRenderData::SavedRenderState::dpr
extern "C" Q_DECL_EXPORT
float ritual_get_19QSSGLayerRenderData16SavedRenderState3dpr(
    QSSGLayerRenderData::SavedRenderState *self) {
  return self->dpr;
}

//  writes the data member float QSSGLayerRenderData::SavedRenderState::dpr
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGLayerRenderData16SavedRenderState3dpr(
    QSSGLayerRenderData::SavedRenderState *self,
    float value) {
  self->dpr = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSSGLayerRenderData::SavedRenderState::~SavedRenderState()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGLayerRenderData16SavedRenderStateD1Ev(
    QSSGLayerRenderData::SavedRenderState *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGLayerRenderData::SavedRenderState, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGLayerRenderData_SavedRenderState() {
  return new QMetaType(QMetaType::fromType<QSSGLayerRenderData::SavedRenderState>());
}
