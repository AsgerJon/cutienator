//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmesh_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgmesh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGMesh::RuntimeMeshData::TargetAttribute::~TargetAttribute()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSSGMesh15RuntimeMeshData15TargetAttributeD1Ev(
    QSSGMesh::RuntimeMeshData::TargetAttribute *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGMesh::RuntimeMeshData::TargetAttribute::TargetAttribute()
extern "C" Q_DECL_EXPORT
QSSGMesh::RuntimeMeshData::TargetAttribute *ritual_ZN8QSSGMesh15RuntimeMeshData15TargetAttributeC1Ev() {
  return new QSSGMesh::RuntimeMeshData::TargetAttribute();
}

//  QSSGMesh::RuntimeMeshData::TargetAttribute::TargetAttribute(const
//      QSSGMesh::RuntimeMeshData::TargetAttribute &other)
extern "C" Q_DECL_EXPORT
QSSGMesh::RuntimeMeshData::TargetAttribute *ritual_ZN8QSSGMesh15RuntimeMeshData15TargetAttributeC1ERKS1_(
    const QSSGMesh::RuntimeMeshData::TargetAttribute *other) {
  return new QSSGMesh::RuntimeMeshData::TargetAttribute(*other);
}

//  reads the data member Attribute
//      QSSGMesh::RuntimeMeshData::TargetAttribute::attr
extern "C" Q_DECL_EXPORT
QSSGMesh::RuntimeMeshData::Attribute *ritual_get_8QSSGMesh15RuntimeMeshData15TargetAttribute4attr(
    QSSGMesh::RuntimeMeshData::TargetAttribute *self) {
  return &self->attr;
}

//  writes the data member Attribute
//      QSSGMesh::RuntimeMeshData::TargetAttribute::attr
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh15RuntimeMeshData15TargetAttribute4attr(
    QSSGMesh::RuntimeMeshData::TargetAttribute *self,
    const QSSGMesh::RuntimeMeshData::Attribute *value) {
  self->attr = *value;
}

//  reads the data member int
//      QSSGMesh::RuntimeMeshData::TargetAttribute::targetId
extern "C" Q_DECL_EXPORT
int ritual_get_8QSSGMesh15RuntimeMeshData15TargetAttribute8targetId(
    QSSGMesh::RuntimeMeshData::TargetAttribute *self) {
  return self->targetId;
}

//  writes the data member int
//      QSSGMesh::RuntimeMeshData::TargetAttribute::targetId
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh15RuntimeMeshData15TargetAttribute8targetId(
    QSSGMesh::RuntimeMeshData::TargetAttribute *self,
    int value) {
  self->targetId = value;
}

//  reads the data member int
//      QSSGMesh::RuntimeMeshData::TargetAttribute::stride
extern "C" Q_DECL_EXPORT
int ritual_get_8QSSGMesh15RuntimeMeshData15TargetAttribute6stride(
    QSSGMesh::RuntimeMeshData::TargetAttribute *self) {
  return self->stride;
}

//  writes the data member int
//      QSSGMesh::RuntimeMeshData::TargetAttribute::stride
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh15RuntimeMeshData15TargetAttribute6stride(
    QSSGMesh::RuntimeMeshData::TargetAttribute *self,
    int value) {
  self->stride = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGMesh::RuntimeMeshData::TargetAttribute, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGMesh_RuntimeMeshData_TargetAttribute() {
  return new QMetaType(QMetaType::fromType<QSSGMesh::RuntimeMeshData::TargetAttribute>());
}
