//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendergeometry_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendergeometry_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderGeometry::Attribute::~Attribute()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGRenderGeometry9AttributeD1Ev(
    QSSGRenderGeometry::Attribute *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRenderGeometry::Attribute::Attribute()
extern "C" Q_DECL_EXPORT
QSSGRenderGeometry::Attribute *ritual_ZN18QSSGRenderGeometry9AttributeC1Ev() {
  return new QSSGRenderGeometry::Attribute();
}

//  QSSGRenderGeometry::Attribute::Attribute(const
//      QSSGRenderGeometry::Attribute &other)
extern "C" Q_DECL_EXPORT
QSSGRenderGeometry::Attribute *ritual_ZN18QSSGRenderGeometry9AttributeC1ERKS0_(
    const QSSGRenderGeometry::Attribute *other) {
  return new QSSGRenderGeometry::Attribute(*other);
}

//  reads the data member QSSGMesh::RuntimeMeshData::Attribute::Semantic
//      QSSGRenderGeometry::Attribute::semantic
extern "C" Q_DECL_EXPORT
QSSGMesh::RuntimeMeshData::Attribute::Semantic ritual_get_18QSSGRenderGeometry9Attribute8semantic(
    QSSGRenderGeometry::Attribute *self) {
  return self->semantic;
}

//  writes the data member QSSGMesh::RuntimeMeshData::Attribute::Semantic
//      QSSGRenderGeometry::Attribute::semantic
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderGeometry9Attribute8semantic(
    QSSGRenderGeometry::Attribute *self,
    QSSGMesh::RuntimeMeshData::Attribute::Semantic value) {
  self->semantic = value;
}

//  reads the data member int QSSGRenderGeometry::Attribute::offset
extern "C" Q_DECL_EXPORT
int ritual_get_18QSSGRenderGeometry9Attribute6offset(
    QSSGRenderGeometry::Attribute *self) {
  return self->offset;
}

//  writes the data member int QSSGRenderGeometry::Attribute::offset
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderGeometry9Attribute6offset(
    QSSGRenderGeometry::Attribute *self,
    int value) {
  self->offset = value;
}

//  reads the data member QSSGMesh::Mesh::ComponentType
//      QSSGRenderGeometry::Attribute::componentType
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::ComponentType ritual_get_18QSSGRenderGeometry9Attribute13componentType(
    QSSGRenderGeometry::Attribute *self) {
  return self->componentType;
}

//  writes the data member QSSGMesh::Mesh::ComponentType
//      QSSGRenderGeometry::Attribute::componentType
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderGeometry9Attribute13componentType(
    QSSGRenderGeometry::Attribute *self,
    QSSGMesh::Mesh::ComponentType value) {
  self->componentType = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderGeometry::Attribute, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderGeometry_Attribute() {
  return new QMetaType(QMetaType::fromType<QSSGRenderGeometry::Attribute>());
}
