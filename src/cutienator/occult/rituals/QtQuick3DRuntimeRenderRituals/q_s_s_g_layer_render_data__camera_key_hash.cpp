//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h>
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
