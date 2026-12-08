//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGLayerRenderData::NodeCollection::NodeCollection()
extern "C" Q_DECL_EXPORT
QSSGLayerRenderData::NodeCollection *ritual_ZN19QSSGLayerRenderData14NodeCollectionC1Ev() {
  return new QSSGLayerRenderData::NodeCollection();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGLayerRenderData::NodeCollection, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGLayerRenderData_NodeCollection() {
  return new QMetaType(QMetaType::fromType<QSSGLayerRenderData::NodeCollection>());
}
