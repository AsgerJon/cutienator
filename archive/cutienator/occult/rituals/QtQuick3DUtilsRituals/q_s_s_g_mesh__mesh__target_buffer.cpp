//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmesh_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgmesh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGMesh::Mesh::TargetBuffer::~TargetBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSSGMesh4Mesh12TargetBufferD1Ev(
    QSSGMesh::Mesh::TargetBuffer *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QSSGMesh::Mesh::TargetBuffer::TargetBuffer()
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::TargetBuffer *ritual_ZN8QSSGMesh4Mesh12TargetBufferC1Ev() {
  return new QSSGMesh::Mesh::TargetBuffer();
}

//  QSSGMesh::Mesh::TargetBuffer::TargetBuffer(const
//      QSSGMesh::Mesh::TargetBuffer &other)
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::TargetBuffer *ritual_ZN8QSSGMesh4Mesh12TargetBufferC1ERKS1_(
    const QSSGMesh::Mesh::TargetBuffer *other) {
  return new QSSGMesh::Mesh::TargetBuffer(*other);
}

//  reads the data member quint32 QSSGMesh::Mesh::TargetBuffer::numTargets
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QSSGMesh4Mesh12TargetBuffer10numTargets(
    QSSGMesh::Mesh::TargetBuffer *self) {
  return self->numTargets;
}

//  writes the data member quint32 QSSGMesh::Mesh::TargetBuffer::numTargets
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh4Mesh12TargetBuffer10numTargets(
    QSSGMesh::Mesh::TargetBuffer *self,
    quint32 value) {
  self->numTargets = value;
}

//  reads the data member QVector<VertexBufferEntry>
//      QSSGMesh::Mesh::TargetBuffer::entries
extern "C" Q_DECL_EXPORT
QList<QSSGMesh::Mesh::VertexBufferEntry> *ritual_get_8QSSGMesh4Mesh12TargetBuffer7entries(
    QSSGMesh::Mesh::TargetBuffer *self) {
  return &self->entries;
}

//  writes the data member QVector<VertexBufferEntry>
//      QSSGMesh::Mesh::TargetBuffer::entries
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh4Mesh12TargetBuffer7entries(
    QSSGMesh::Mesh::TargetBuffer *self,
    const QList<QSSGMesh::Mesh::VertexBufferEntry> *value) {
  self->entries = *value;
}

//  reads the data member QByteArray QSSGMesh::Mesh::TargetBuffer::data
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_8QSSGMesh4Mesh12TargetBuffer4data(
    QSSGMesh::Mesh::TargetBuffer *self) {
  return &self->data;
}

//  writes the data member QByteArray QSSGMesh::Mesh::TargetBuffer::data
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh4Mesh12TargetBuffer4data(
    QSSGMesh::Mesh::TargetBuffer *self,
    const QByteArray *value) {
  self->data = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGMesh::Mesh::TargetBuffer, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGMesh_Mesh_TargetBuffer() {
  return new QMetaType(QMetaType::fromType<QSSGMesh::Mesh::TargetBuffer>());
}
