//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmesh_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmesh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGMesh::Mesh::Subset::~Subset()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSSGMesh4Mesh6SubsetD1Ev(QSSGMesh::Mesh::Subset *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qlist.h>

//  QSSGMesh::Mesh::Subset::Subset()
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::Subset *ritual_ZN8QSSGMesh4Mesh6SubsetC1Ev() {
  return new QSSGMesh::Mesh::Subset();
}

//  QSSGMesh::Mesh::Subset::Subset(const QSSGMesh::Mesh::Subset &other)
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::Subset *ritual_ZN8QSSGMesh4Mesh6SubsetC1ERKS1_(
    const QSSGMesh::Mesh::Subset *other) {
  return new QSSGMesh::Mesh::Subset(*other);
}

//  reads the data member QString QSSGMesh::Mesh::Subset::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_8QSSGMesh4Mesh6Subset4name(
    QSSGMesh::Mesh::Subset *self) {
  return new QString(self->name);
}

//  writes the data member QString QSSGMesh::Mesh::Subset::name
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh4Mesh6Subset4name(
    QSSGMesh::Mesh::Subset *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member SubsetBounds QSSGMesh::Mesh::Subset::bounds
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::SubsetBounds *ritual_get_8QSSGMesh4Mesh6Subset6bounds(
    QSSGMesh::Mesh::Subset *self) {
  return &self->bounds;
}

//  writes the data member SubsetBounds QSSGMesh::Mesh::Subset::bounds
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh4Mesh6Subset6bounds(
    QSSGMesh::Mesh::Subset *self,
    const QSSGMesh::Mesh::SubsetBounds *value) {
  self->bounds = *value;
}

//  reads the data member quint32 QSSGMesh::Mesh::Subset::count
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QSSGMesh4Mesh6Subset5count(
    QSSGMesh::Mesh::Subset *self) {
  return self->count;
}

//  writes the data member quint32 QSSGMesh::Mesh::Subset::count
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh4Mesh6Subset5count(
    QSSGMesh::Mesh::Subset *self,
    quint32 value) {
  self->count = value;
}

//  reads the data member quint32 QSSGMesh::Mesh::Subset::offset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QSSGMesh4Mesh6Subset6offset(
    QSSGMesh::Mesh::Subset *self) {
  return self->offset;
}

//  writes the data member quint32 QSSGMesh::Mesh::Subset::offset
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh4Mesh6Subset6offset(
    QSSGMesh::Mesh::Subset *self,
    quint32 value) {
  self->offset = value;
}

//  reads the data member QSize QSSGMesh::Mesh::Subset::lightmapSizeHint
extern "C" Q_DECL_EXPORT
QSize *ritual_get_8QSSGMesh4Mesh6Subset16lightmapSizeHint(
    QSSGMesh::Mesh::Subset *self) {
  return &self->lightmapSizeHint;
}

//  writes the data member QSize QSSGMesh::Mesh::Subset::lightmapSizeHint
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh4Mesh6Subset16lightmapSizeHint(
    QSSGMesh::Mesh::Subset *self,
    const QSize *value) {
  self->lightmapSizeHint = *value;
}

//  reads the data member QVector<Lod> QSSGMesh::Mesh::Subset::lods
extern "C" Q_DECL_EXPORT
QList<QSSGMesh::Mesh::Lod> *ritual_get_8QSSGMesh4Mesh6Subset4lods(
    QSSGMesh::Mesh::Subset *self) {
  return &self->lods;
}

//  writes the data member QVector<Lod> QSSGMesh::Mesh::Subset::lods
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh4Mesh6Subset4lods(
    QSSGMesh::Mesh::Subset *self,
    const QList<QSSGMesh::Mesh::Lod> *value) {
  self->lods = *value;
}
