//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmesh_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgmesh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGMesh::Mesh::IndexBuffer::~IndexBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSSGMesh4Mesh11IndexBufferD1Ev(
    QSSGMesh::Mesh::IndexBuffer *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  QSSGMesh::Mesh::IndexBuffer::IndexBuffer()
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::IndexBuffer *ritual_ZN8QSSGMesh4Mesh11IndexBufferC1Ev() {
  return new QSSGMesh::Mesh::IndexBuffer();
}

//  QSSGMesh::Mesh::IndexBuffer::IndexBuffer(const
//      QSSGMesh::Mesh::IndexBuffer &other)
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::IndexBuffer *ritual_ZN8QSSGMesh4Mesh11IndexBufferC1ERKS1_(
    const QSSGMesh::Mesh::IndexBuffer *other) {
  return new QSSGMesh::Mesh::IndexBuffer(*other);
}

//  reads the data member ComponentType
//      QSSGMesh::Mesh::IndexBuffer::componentType
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::ComponentType ritual_get_8QSSGMesh4Mesh11IndexBuffer13componentType(
    QSSGMesh::Mesh::IndexBuffer *self) {
  return self->componentType;
}

//  writes the data member ComponentType
//      QSSGMesh::Mesh::IndexBuffer::componentType
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh4Mesh11IndexBuffer13componentType(
    QSSGMesh::Mesh::IndexBuffer *self,
    QSSGMesh::Mesh::ComponentType value) {
  self->componentType = value;
}

//  reads the data member QByteArray QSSGMesh::Mesh::IndexBuffer::data
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_8QSSGMesh4Mesh11IndexBuffer4data(
    QSSGMesh::Mesh::IndexBuffer *self) {
  return &self->data;
}

//  writes the data member QByteArray QSSGMesh::Mesh::IndexBuffer::data
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh4Mesh11IndexBuffer4data(
    QSSGMesh::Mesh::IndexBuffer *self,
    const QByteArray *value) {
  self->data = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGMesh::Mesh::IndexBuffer, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGMesh_Mesh_IndexBuffer() {
  return new QMetaType(QMetaType::fromType<QSSGMesh::Mesh::IndexBuffer>());
}
