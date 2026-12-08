//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmesh_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgmesh_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QSSGMesh::Mesh::Subset>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGMesh::Mesh::Subset> *ritual_list_make_QSSGMesh__Mesh__Subset() {
  return new QList<QSSGMesh::Mesh::Subset>();
}

//  void QList<QSSGMesh::Mesh::Subset>::append(const QSSGMesh::Mesh::Subset
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGMesh__Mesh__Subset(
    QList<QSSGMesh::Mesh::Subset> *self,
    const QSSGMesh::Mesh::Subset *element) {
  self->append(*element);
}

//  qsizetype QList<QSSGMesh::Mesh::Subset>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGMesh__Mesh__Subset(
    const QList<QSSGMesh::Mesh::Subset> *self) {
  return self->size();
}

//  const QSSGMesh::Mesh::Subset &QList<QSSGMesh::Mesh::Subset>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::Subset *ritual_list_at_QSSGMesh__Mesh__Subset(
    const QList<QSSGMesh::Mesh::Subset> *self,
    long long index) {
  return new QSSGMesh::Mesh::Subset(self->at(index));
}

//  QList<QSSGMesh::Mesh::Subset>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGMesh__Mesh__Subset(
    QList<QSSGMesh::Mesh::Subset> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGMesh::Mesh::Subset, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGMesh_Mesh_Subset() {
  return new QMetaType(QMetaType::fromType<QSSGMesh::Mesh::Subset>());
}

//  the QMetaType of QList<QSSGMesh::Mesh::Subset>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGMesh__Mesh__Subset() {
  return new QMetaType(QMetaType::fromType<QList<QSSGMesh::Mesh::Subset>>());
}

//  the QMetaSequence of QList<QSSGMesh::Mesh::Subset>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGMesh__Mesh__Subset() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGMesh::Mesh::Subset>>());
}
