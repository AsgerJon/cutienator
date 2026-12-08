//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmesh_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgmesh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  int QSSGMesh::RuntimeMeshData::Attribute::componentCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK8QSSGMesh15RuntimeMeshData9Attribute14componentCountEv(
    const QSSGMesh::RuntimeMeshData::Attribute *self) {
  return self->componentCount();
}

//  QSSGMesh::RuntimeMeshData::Attribute::~Attribute()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSSGMesh15RuntimeMeshData9AttributeD1Ev(
    QSSGMesh::RuntimeMeshData::Attribute *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGMesh::RuntimeMeshData::Attribute::Attribute()
extern "C" Q_DECL_EXPORT
QSSGMesh::RuntimeMeshData::Attribute *ritual_ZN8QSSGMesh15RuntimeMeshData9AttributeC1Ev() {
  return new QSSGMesh::RuntimeMeshData::Attribute();
}

//  QSSGMesh::RuntimeMeshData::Attribute::Attribute(const
//      QSSGMesh::RuntimeMeshData::Attribute &other)
extern "C" Q_DECL_EXPORT
QSSGMesh::RuntimeMeshData::Attribute *ritual_ZN8QSSGMesh15RuntimeMeshData9AttributeC1ERKS1_(
    const QSSGMesh::RuntimeMeshData::Attribute *other) {
  return new QSSGMesh::RuntimeMeshData::Attribute(*other);
}

//  reads the data member Semantic
//      QSSGMesh::RuntimeMeshData::Attribute::semantic
extern "C" Q_DECL_EXPORT
QSSGMesh::RuntimeMeshData::Attribute::Semantic ritual_get_8QSSGMesh15RuntimeMeshData9Attribute8semantic(
    QSSGMesh::RuntimeMeshData::Attribute *self) {
  return self->semantic;
}

//  writes the data member Semantic
//      QSSGMesh::RuntimeMeshData::Attribute::semantic
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh15RuntimeMeshData9Attribute8semantic(
    QSSGMesh::RuntimeMeshData::Attribute *self,
    QSSGMesh::RuntimeMeshData::Attribute::Semantic value) {
  self->semantic = value;
}

//  reads the data member Mesh::ComponentType
//      QSSGMesh::RuntimeMeshData::Attribute::componentType
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::ComponentType ritual_get_8QSSGMesh15RuntimeMeshData9Attribute13componentType(
    QSSGMesh::RuntimeMeshData::Attribute *self) {
  return self->componentType;
}

//  writes the data member Mesh::ComponentType
//      QSSGMesh::RuntimeMeshData::Attribute::componentType
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh15RuntimeMeshData9Attribute13componentType(
    QSSGMesh::RuntimeMeshData::Attribute *self,
    QSSGMesh::Mesh::ComponentType value) {
  self->componentType = value;
}

//  reads the data member int QSSGMesh::RuntimeMeshData::Attribute::offset
extern "C" Q_DECL_EXPORT
int ritual_get_8QSSGMesh15RuntimeMeshData9Attribute6offset(
    QSSGMesh::RuntimeMeshData::Attribute *self) {
  return self->offset;
}

//  writes the data member int QSSGMesh::RuntimeMeshData::Attribute::offset
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh15RuntimeMeshData9Attribute6offset(
    QSSGMesh::RuntimeMeshData::Attribute *self,
    int value) {
  self->offset = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGMesh::RuntimeMeshData::Attribute, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGMesh_RuntimeMeshData_Attribute() {
  return new QMetaType(QMetaType::fromType<QSSGMesh::RuntimeMeshData::Attribute>());
}
