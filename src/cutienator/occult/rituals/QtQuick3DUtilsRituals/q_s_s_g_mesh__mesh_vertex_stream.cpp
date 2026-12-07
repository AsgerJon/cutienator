//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmesh_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgmesh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGMesh::MeshVertexStream::~MeshVertexStream()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSSGMesh16MeshVertexStreamD1Ev(
    QSSGMesh::MeshVertexStream *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGMesh::MeshVertexStream::MeshVertexStream()
extern "C" Q_DECL_EXPORT
QSSGMesh::MeshVertexStream *ritual_ZN8QSSGMesh16MeshVertexStreamC1Ev() {
  return new QSSGMesh::MeshVertexStream();
}

//  QSSGMesh::MeshVertexStream::MeshVertexStream(const
//      QSSGMesh::MeshVertexStream &other)
extern "C" Q_DECL_EXPORT
QSSGMesh::MeshVertexStream *ritual_ZN8QSSGMesh16MeshVertexStreamC1ERKS0_(
    const QSSGMesh::MeshVertexStream *other) {
  return new QSSGMesh::MeshVertexStream(*other);
}

//  reads the data member const void * QSSGMesh::MeshVertexStream::data
extern "C" Q_DECL_EXPORT
const void *ritual_get_8QSSGMesh16MeshVertexStream4data(
    QSSGMesh::MeshVertexStream *self) {
  return self->data;
}

//  writes the data member const void * QSSGMesh::MeshVertexStream::data
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh16MeshVertexStream4data(
    QSSGMesh::MeshVertexStream *self,
    const void *value) {
  self->data = value;
}

//  reads the data member size_t QSSGMesh::MeshVertexStream::elementSize
extern "C" Q_DECL_EXPORT
size_t ritual_get_8QSSGMesh16MeshVertexStream11elementSize(
    QSSGMesh::MeshVertexStream *self) {
  return self->elementSize;
}

//  writes the data member size_t QSSGMesh::MeshVertexStream::elementSize
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh16MeshVertexStream11elementSize(
    QSSGMesh::MeshVertexStream *self,
    size_t value) {
  self->elementSize = value;
}

//  reads the data member size_t QSSGMesh::MeshVertexStream::stride
extern "C" Q_DECL_EXPORT
size_t ritual_get_8QSSGMesh16MeshVertexStream6stride(
    QSSGMesh::MeshVertexStream *self) {
  return self->stride;
}

//  writes the data member size_t QSSGMesh::MeshVertexStream::stride
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh16MeshVertexStream6stride(
    QSSGMesh::MeshVertexStream *self,
    size_t value) {
  self->stride = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGMesh::MeshVertexStream, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGMesh_MeshVertexStream() {
  return new QMetaType(QMetaType::fromType<QSSGMesh::MeshVertexStream>());
}
