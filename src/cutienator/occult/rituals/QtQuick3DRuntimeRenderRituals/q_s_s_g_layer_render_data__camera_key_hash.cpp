//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  std::size_t QSSGLayerRenderData::CameraKeyHash::operator()(const
//      CameraKey &k) const
extern "C" Q_DECL_EXPORT
std::size_t ritual_ZNK19QSSGLayerRenderData13CameraKeyHashclERKSt4pairIPK16QSSGRenderCamerajE(
    const QSSGLayerRenderData::CameraKeyHash *self,
    const QSSGLayerRenderData::CameraKey *k) {
  return self->operator()(*k);
}

//  QSSGLayerRenderData::CameraKeyHash::CameraKeyHash()
extern "C" Q_DECL_EXPORT
QSSGLayerRenderData::CameraKeyHash *ritual_ZN19QSSGLayerRenderData13CameraKeyHashC1Ev() {
  return new QSSGLayerRenderData::CameraKeyHash();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSSGLayerRenderData::CameraKeyHash::~CameraKeyHash()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGLayerRenderData13CameraKeyHashD1Ev(
    QSSGLayerRenderData::CameraKeyHash *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGLayerRenderData::CameraKeyHash, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGLayerRenderData_CameraKeyHash() {
  return new QMetaType(QMetaType::fromType<QSSGLayerRenderData::CameraKeyHash>());
}
