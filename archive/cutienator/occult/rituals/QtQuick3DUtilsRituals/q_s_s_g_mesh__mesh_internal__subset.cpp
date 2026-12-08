//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmesh_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgmesh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Mesh::Subset QSSGMesh::MeshInternal::Subset::toMeshSubset() const
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::Subset *ritual_ZNK8QSSGMesh12MeshInternal6Subset12toMeshSubsetEv(
    const QSSGMesh::MeshInternal::Subset *self) {
  return new QSSGMesh::Mesh::Subset(self->toMeshSubset());
}

//  QSSGMesh::MeshInternal::Subset::~Subset()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSSGMesh12MeshInternal6SubsetD1Ev(
    QSSGMesh::MeshInternal::Subset *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qsize.h>

//  QSSGMesh::MeshInternal::Subset::Subset()
extern "C" Q_DECL_EXPORT
QSSGMesh::MeshInternal::Subset *ritual_ZN8QSSGMesh12MeshInternal6SubsetC1Ev() {
  return new QSSGMesh::MeshInternal::Subset();
}

//  QSSGMesh::MeshInternal::Subset::Subset(const
//      QSSGMesh::MeshInternal::Subset &other)
extern "C" Q_DECL_EXPORT
QSSGMesh::MeshInternal::Subset *ritual_ZN8QSSGMesh12MeshInternal6SubsetC1ERKS1_(
    const QSSGMesh::MeshInternal::Subset *other) {
  return new QSSGMesh::MeshInternal::Subset(*other);
}

//  reads the data member QByteArray
//      QSSGMesh::MeshInternal::Subset::rawNameUtf16
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_8QSSGMesh12MeshInternal6Subset12rawNameUtf16(
    QSSGMesh::MeshInternal::Subset *self) {
  return &self->rawNameUtf16;
}

//  writes the data member QByteArray
//      QSSGMesh::MeshInternal::Subset::rawNameUtf16
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh12MeshInternal6Subset12rawNameUtf16(
    QSSGMesh::MeshInternal::Subset *self,
    const QByteArray *value) {
  self->rawNameUtf16 = *value;
}

//  reads the data member quint32 QSSGMesh::MeshInternal::Subset::nameLength
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QSSGMesh12MeshInternal6Subset10nameLength(
    QSSGMesh::MeshInternal::Subset *self) {
  return self->nameLength;
}

//  writes the data member quint32 QSSGMesh::MeshInternal::Subset::nameLength
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh12MeshInternal6Subset10nameLength(
    QSSGMesh::MeshInternal::Subset *self,
    quint32 value) {
  self->nameLength = value;
}

//  reads the data member Mesh::SubsetBounds
//      QSSGMesh::MeshInternal::Subset::bounds
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::SubsetBounds *ritual_get_8QSSGMesh12MeshInternal6Subset6bounds(
    QSSGMesh::MeshInternal::Subset *self) {
  return &self->bounds;
}

//  writes the data member Mesh::SubsetBounds
//      QSSGMesh::MeshInternal::Subset::bounds
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh12MeshInternal6Subset6bounds(
    QSSGMesh::MeshInternal::Subset *self,
    const QSSGMesh::Mesh::SubsetBounds *value) {
  self->bounds = *value;
}

//  reads the data member quint32 QSSGMesh::MeshInternal::Subset::offset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QSSGMesh12MeshInternal6Subset6offset(
    QSSGMesh::MeshInternal::Subset *self) {
  return self->offset;
}

//  writes the data member quint32 QSSGMesh::MeshInternal::Subset::offset
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh12MeshInternal6Subset6offset(
    QSSGMesh::MeshInternal::Subset *self,
    quint32 value) {
  self->offset = value;
}

//  reads the data member quint32 QSSGMesh::MeshInternal::Subset::count
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QSSGMesh12MeshInternal6Subset5count(
    QSSGMesh::MeshInternal::Subset *self) {
  return self->count;
}

//  writes the data member quint32 QSSGMesh::MeshInternal::Subset::count
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh12MeshInternal6Subset5count(
    QSSGMesh::MeshInternal::Subset *self,
    quint32 value) {
  self->count = value;
}

//  reads the data member QSize
//      QSSGMesh::MeshInternal::Subset::lightmapSizeHint
extern "C" Q_DECL_EXPORT
QSize *ritual_get_8QSSGMesh12MeshInternal6Subset16lightmapSizeHint(
    QSSGMesh::MeshInternal::Subset *self) {
  return &self->lightmapSizeHint;
}

//  writes the data member QSize
//      QSSGMesh::MeshInternal::Subset::lightmapSizeHint
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh12MeshInternal6Subset16lightmapSizeHint(
    QSSGMesh::MeshInternal::Subset *self,
    const QSize *value) {
  self->lightmapSizeHint = *value;
}

//  reads the data member quint32 QSSGMesh::MeshInternal::Subset::lodCount
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QSSGMesh12MeshInternal6Subset8lodCount(
    QSSGMesh::MeshInternal::Subset *self) {
  return self->lodCount;
}

//  writes the data member quint32 QSSGMesh::MeshInternal::Subset::lodCount
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh12MeshInternal6Subset8lodCount(
    QSSGMesh::MeshInternal::Subset *self,
    quint32 value) {
  self->lodCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGMesh::MeshInternal::Subset, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGMesh_MeshInternal_Subset() {
  return new QMetaType(QMetaType::fromType<QSSGMesh::MeshInternal::Subset>());
}
