//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmesh_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgmesh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QSSGMesh::RuntimeMeshData::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSSGMesh15RuntimeMeshData5clearEv(
    QSSGMesh::RuntimeMeshData *self) {
  self->clear();
}

//  void QSSGMesh::RuntimeMeshData::clearVertexAndIndex()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSSGMesh15RuntimeMeshData19clearVertexAndIndexEv(
    QSSGMesh::RuntimeMeshData *self) {
  self->clearVertexAndIndex();
}

//  void QSSGMesh::RuntimeMeshData::clearTarget()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSSGMesh15RuntimeMeshData11clearTargetEv(
    QSSGMesh::RuntimeMeshData *self) {
  self->clearTarget();
}

//  QSSGMesh::RuntimeMeshData::~RuntimeMeshData()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSSGMesh15RuntimeMeshDataD1Ev(
    QSSGMesh::RuntimeMeshData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QSSGMesh::RuntimeMeshData::RuntimeMeshData()
extern "C" Q_DECL_EXPORT
QSSGMesh::RuntimeMeshData *ritual_ZN8QSSGMesh15RuntimeMeshDataC1Ev() {
  return new QSSGMesh::RuntimeMeshData();
}

//  QSSGMesh::RuntimeMeshData::RuntimeMeshData(const
//      QSSGMesh::RuntimeMeshData &other)
extern "C" Q_DECL_EXPORT
QSSGMesh::RuntimeMeshData *ritual_ZN8QSSGMesh15RuntimeMeshDataC1ERKS0_(
    const QSSGMesh::RuntimeMeshData *other) {
  return new QSSGMesh::RuntimeMeshData(*other);
}

//  reads the data member QByteArray
//      QSSGMesh::RuntimeMeshData::m_vertexBuffer
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_8QSSGMesh15RuntimeMeshData14m_vertexBuffer(
    QSSGMesh::RuntimeMeshData *self) {
  return &self->m_vertexBuffer;
}

//  writes the data member QByteArray
//      QSSGMesh::RuntimeMeshData::m_vertexBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh15RuntimeMeshData14m_vertexBuffer(
    QSSGMesh::RuntimeMeshData *self,
    const QByteArray *value) {
  self->m_vertexBuffer = *value;
}

//  reads the data member QByteArray QSSGMesh::RuntimeMeshData::m_indexBuffer
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_8QSSGMesh15RuntimeMeshData13m_indexBuffer(
    QSSGMesh::RuntimeMeshData *self) {
  return &self->m_indexBuffer;
}

//  writes the data member QByteArray
//      QSSGMesh::RuntimeMeshData::m_indexBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh15RuntimeMeshData13m_indexBuffer(
    QSSGMesh::RuntimeMeshData *self,
    const QByteArray *value) {
  self->m_indexBuffer = *value;
}

//  reads the data member QByteArray
//      QSSGMesh::RuntimeMeshData::m_targetBuffer
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_8QSSGMesh15RuntimeMeshData14m_targetBuffer(
    QSSGMesh::RuntimeMeshData *self) {
  return &self->m_targetBuffer;
}

//  writes the data member QByteArray
//      QSSGMesh::RuntimeMeshData::m_targetBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh15RuntimeMeshData14m_targetBuffer(
    QSSGMesh::RuntimeMeshData *self,
    const QByteArray *value) {
  self->m_targetBuffer = *value;
}

//  reads the data member QVector<Mesh::Subset>
//      QSSGMesh::RuntimeMeshData::m_subsets
extern "C" Q_DECL_EXPORT
QList<QSSGMesh::Mesh::Subset> *ritual_get_8QSSGMesh15RuntimeMeshData9m_subsets(
    QSSGMesh::RuntimeMeshData *self) {
  return &self->m_subsets;
}

//  writes the data member QVector<Mesh::Subset>
//      QSSGMesh::RuntimeMeshData::m_subsets
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh15RuntimeMeshData9m_subsets(
    QSSGMesh::RuntimeMeshData *self,
    const QList<QSSGMesh::Mesh::Subset> *value) {
  self->m_subsets = *value;
}

//  reads the data member int QSSGMesh::RuntimeMeshData::m_attributeCount
extern "C" Q_DECL_EXPORT
int ritual_get_8QSSGMesh15RuntimeMeshData16m_attributeCount(
    QSSGMesh::RuntimeMeshData *self) {
  return self->m_attributeCount;
}

//  writes the data member int QSSGMesh::RuntimeMeshData::m_attributeCount
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh15RuntimeMeshData16m_attributeCount(
    QSSGMesh::RuntimeMeshData *self,
    int value) {
  self->m_attributeCount = value;
}

//  reads the data member int
//      QSSGMesh::RuntimeMeshData::m_targetAttributeCount
extern "C" Q_DECL_EXPORT
int ritual_get_8QSSGMesh15RuntimeMeshData22m_targetAttributeCount(
    QSSGMesh::RuntimeMeshData *self) {
  return self->m_targetAttributeCount;
}

//  writes the data member int
//      QSSGMesh::RuntimeMeshData::m_targetAttributeCount
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh15RuntimeMeshData22m_targetAttributeCount(
    QSSGMesh::RuntimeMeshData *self,
    int value) {
  self->m_targetAttributeCount = value;
}

//  reads the data member Mesh::DrawMode
//      QSSGMesh::RuntimeMeshData::m_primitiveType
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::DrawMode ritual_get_8QSSGMesh15RuntimeMeshData15m_primitiveType(
    QSSGMesh::RuntimeMeshData *self) {
  return self->m_primitiveType;
}

//  writes the data member Mesh::DrawMode
//      QSSGMesh::RuntimeMeshData::m_primitiveType
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh15RuntimeMeshData15m_primitiveType(
    QSSGMesh::RuntimeMeshData *self,
    QSSGMesh::Mesh::DrawMode value) {
  self->m_primitiveType = value;
}

//  reads the data member int QSSGMesh::RuntimeMeshData::m_stride
extern "C" Q_DECL_EXPORT
int ritual_get_8QSSGMesh15RuntimeMeshData8m_stride(
    QSSGMesh::RuntimeMeshData *self) {
  return self->m_stride;
}

//  writes the data member int QSSGMesh::RuntimeMeshData::m_stride
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh15RuntimeMeshData8m_stride(
    QSSGMesh::RuntimeMeshData *self,
    int value) {
  self->m_stride = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGMesh::RuntimeMeshData, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGMesh_RuntimeMeshData() {
  return new QMetaType(QMetaType::fromType<QSSGMesh::RuntimeMeshData>());
}
