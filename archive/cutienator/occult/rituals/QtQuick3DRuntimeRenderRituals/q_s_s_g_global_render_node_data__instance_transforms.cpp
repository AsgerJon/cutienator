//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderdata_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGGlobalRenderNodeData::InstanceTransforms::~InstanceTransforms()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSSGGlobalRenderNodeData18InstanceTransformsD1Ev(
    QSSGGlobalRenderNodeData::InstanceTransforms *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qmatrix4x4.h>

//  QSSGGlobalRenderNodeData::InstanceTransforms::InstanceTransforms()
extern "C" Q_DECL_EXPORT
QSSGGlobalRenderNodeData::InstanceTransforms *ritual_ZN24QSSGGlobalRenderNodeData18InstanceTransformsC1Ev() {
  return new QSSGGlobalRenderNodeData::InstanceTransforms();
}

//  QSSGGlobalRenderNodeData::InstanceTransforms::InstanceTransforms(const
//      QSSGGlobalRenderNodeData::InstanceTransforms &other)
extern "C" Q_DECL_EXPORT
QSSGGlobalRenderNodeData::InstanceTransforms *ritual_ZN24QSSGGlobalRenderNodeData18InstanceTransformsC1ERKS0_(
    const QSSGGlobalRenderNodeData::InstanceTransforms *other) {
  return new QSSGGlobalRenderNodeData::InstanceTransforms(*other);
}

//  reads the data member QMatrix4x4
//      QSSGGlobalRenderNodeData::InstanceTransforms::local
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_24QSSGGlobalRenderNodeData18InstanceTransforms5local(
    QSSGGlobalRenderNodeData::InstanceTransforms *self) {
  return &self->local;
}

//  writes the data member QMatrix4x4
//      QSSGGlobalRenderNodeData::InstanceTransforms::local
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGGlobalRenderNodeData18InstanceTransforms5local(
    QSSGGlobalRenderNodeData::InstanceTransforms *self,
    const QMatrix4x4 *value) {
  self->local = *value;
}

//  reads the data member QMatrix4x4
//      QSSGGlobalRenderNodeData::InstanceTransforms::global
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_24QSSGGlobalRenderNodeData18InstanceTransforms6global(
    QSSGGlobalRenderNodeData::InstanceTransforms *self) {
  return &self->global;
}

//  writes the data member QMatrix4x4
//      QSSGGlobalRenderNodeData::InstanceTransforms::global
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGGlobalRenderNodeData18InstanceTransforms6global(
    QSSGGlobalRenderNodeData::InstanceTransforms *self,
    const QMatrix4x4 *value) {
  self->global = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGGlobalRenderNodeData::InstanceTransforms, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGGlobalRenderNodeData_InstanceTransforms() {
  return new QMetaType(QMetaType::fromType<QSSGGlobalRenderNodeData::InstanceTransforms>());
}
