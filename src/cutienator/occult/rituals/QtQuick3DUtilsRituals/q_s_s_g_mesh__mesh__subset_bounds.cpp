//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmesh_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgmesh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGMesh::Mesh::SubsetBounds::~SubsetBounds()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSSGMesh4Mesh12SubsetBoundsD1Ev(
    QSSGMesh::Mesh::SubsetBounds *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>

//  QSSGMesh::Mesh::SubsetBounds::SubsetBounds()
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::SubsetBounds *ritual_ZN8QSSGMesh4Mesh12SubsetBoundsC1Ev() {
  return new QSSGMesh::Mesh::SubsetBounds();
}

//  QSSGMesh::Mesh::SubsetBounds::SubsetBounds(const
//      QSSGMesh::Mesh::SubsetBounds &other)
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::SubsetBounds *ritual_ZN8QSSGMesh4Mesh12SubsetBoundsC1ERKS1_(
    const QSSGMesh::Mesh::SubsetBounds *other) {
  return new QSSGMesh::Mesh::SubsetBounds(*other);
}

//  reads the data member QVector3D QSSGMesh::Mesh::SubsetBounds::min
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8QSSGMesh4Mesh12SubsetBounds3min(
    QSSGMesh::Mesh::SubsetBounds *self) {
  return &self->min;
}

//  writes the data member QVector3D QSSGMesh::Mesh::SubsetBounds::min
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh4Mesh12SubsetBounds3min(
    QSSGMesh::Mesh::SubsetBounds *self,
    const QVector3D *value) {
  self->min = *value;
}

//  reads the data member QVector3D QSSGMesh::Mesh::SubsetBounds::max
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8QSSGMesh4Mesh12SubsetBounds3max(
    QSSGMesh::Mesh::SubsetBounds *self) {
  return &self->max;
}

//  writes the data member QVector3D QSSGMesh::Mesh::SubsetBounds::max
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh4Mesh12SubsetBounds3max(
    QSSGMesh::Mesh::SubsetBounds *self,
    const QVector3D *value) {
  self->max = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGMesh::Mesh::SubsetBounds, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGMesh_Mesh_SubsetBounds() {
  return new QMetaType(QMetaType::fromType<QSSGMesh::Mesh::SubsetBounds>());
}
