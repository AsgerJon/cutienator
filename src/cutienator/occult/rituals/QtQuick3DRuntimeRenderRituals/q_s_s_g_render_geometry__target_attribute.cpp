//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendergeometry_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendergeometry_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderGeometry::TargetAttribute::~TargetAttribute()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGRenderGeometry15TargetAttributeD1Ev(
    QSSGRenderGeometry::TargetAttribute *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRenderGeometry::TargetAttribute::TargetAttribute()
extern "C" Q_DECL_EXPORT
QSSGRenderGeometry::TargetAttribute *ritual_ZN18QSSGRenderGeometry15TargetAttributeC1Ev() {
  return new QSSGRenderGeometry::TargetAttribute();
}

//  QSSGRenderGeometry::TargetAttribute::TargetAttribute(const
//      QSSGRenderGeometry::TargetAttribute &other)
extern "C" Q_DECL_EXPORT
QSSGRenderGeometry::TargetAttribute *ritual_ZN18QSSGRenderGeometry15TargetAttributeC1ERKS0_(
    const QSSGRenderGeometry::TargetAttribute *other) {
  return new QSSGRenderGeometry::TargetAttribute(*other);
}

//  reads the data member quint32
//      QSSGRenderGeometry::TargetAttribute::targetId
extern "C" Q_DECL_EXPORT
quint32 ritual_get_18QSSGRenderGeometry15TargetAttribute8targetId(
    QSSGRenderGeometry::TargetAttribute *self) {
  return self->targetId;
}

//  writes the data member quint32
//      QSSGRenderGeometry::TargetAttribute::targetId
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderGeometry15TargetAttribute8targetId(
    QSSGRenderGeometry::TargetAttribute *self,
    quint32 value) {
  self->targetId = value;
}

//  reads the data member Attribute QSSGRenderGeometry::TargetAttribute::attr
extern "C" Q_DECL_EXPORT
QSSGRenderGeometry::Attribute *ritual_get_18QSSGRenderGeometry15TargetAttribute4attr(
    QSSGRenderGeometry::TargetAttribute *self) {
  return &self->attr;
}

//  writes the data member Attribute
//      QSSGRenderGeometry::TargetAttribute::attr
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderGeometry15TargetAttribute4attr(
    QSSGRenderGeometry::TargetAttribute *self,
    const QSSGRenderGeometry::Attribute *value) {
  self->attr = *value;
}

//  reads the data member int QSSGRenderGeometry::TargetAttribute::stride
extern "C" Q_DECL_EXPORT
int ritual_get_18QSSGRenderGeometry15TargetAttribute6stride(
    QSSGRenderGeometry::TargetAttribute *self) {
  return self->stride;
}

//  writes the data member int QSSGRenderGeometry::TargetAttribute::stride
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderGeometry15TargetAttribute6stride(
    QSSGRenderGeometry::TargetAttribute *self,
    int value) {
  self->stride = value;
}
