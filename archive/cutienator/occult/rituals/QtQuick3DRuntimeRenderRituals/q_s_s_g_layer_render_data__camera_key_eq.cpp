//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QSSGLayerRenderData::CameraKeyEq::operator()(const CameraKey &a,
//      const CameraKey &b) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QSSGLayerRenderData11CameraKeyEqclERKSt4pairIPK16QSSGRenderCamerajES7_(
    const QSSGLayerRenderData::CameraKeyEq *self,
    const QSSGLayerRenderData::CameraKey *a,
    const QSSGLayerRenderData::CameraKey *b) {
  return self->operator()(*a, *b);
}

//  QSSGLayerRenderData::CameraKeyEq::CameraKeyEq()
extern "C" Q_DECL_EXPORT
QSSGLayerRenderData::CameraKeyEq *ritual_ZN19QSSGLayerRenderData11CameraKeyEqC1Ev() {
  return new QSSGLayerRenderData::CameraKeyEq();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSSGLayerRenderData::CameraKeyEq::~CameraKeyEq()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGLayerRenderData11CameraKeyEqD1Ev(
    QSSGLayerRenderData::CameraKeyEq *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGLayerRenderData::CameraKeyEq, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGLayerRenderData_CameraKeyEq() {
  return new QMetaType(QMetaType::fromType<QSSGLayerRenderData::CameraKeyEq>());
}
