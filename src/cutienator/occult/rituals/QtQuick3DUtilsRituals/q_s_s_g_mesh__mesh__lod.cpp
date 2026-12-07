//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmesh_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgmesh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGMesh::Mesh::Lod::~Lod()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSSGMesh4Mesh3LodD1Ev(QSSGMesh::Mesh::Lod *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGMesh::Mesh::Lod::Lod()
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::Lod *ritual_ZN8QSSGMesh4Mesh3LodC1Ev() {
  return new QSSGMesh::Mesh::Lod();
}

//  QSSGMesh::Mesh::Lod::Lod(const QSSGMesh::Mesh::Lod &other)
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::Lod *ritual_ZN8QSSGMesh4Mesh3LodC1ERKS1_(
    const QSSGMesh::Mesh::Lod *other) {
  return new QSSGMesh::Mesh::Lod(*other);
}

//  reads the data member quint32 QSSGMesh::Mesh::Lod::count
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QSSGMesh4Mesh3Lod5count(QSSGMesh::Mesh::Lod *self) {
  return self->count;
}

//  writes the data member quint32 QSSGMesh::Mesh::Lod::count
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh4Mesh3Lod5count(
    QSSGMesh::Mesh::Lod *self,
    quint32 value) {
  self->count = value;
}

//  reads the data member quint32 QSSGMesh::Mesh::Lod::offset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QSSGMesh4Mesh3Lod6offset(QSSGMesh::Mesh::Lod *self) {
  return self->offset;
}

//  writes the data member quint32 QSSGMesh::Mesh::Lod::offset
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh4Mesh3Lod6offset(
    QSSGMesh::Mesh::Lod *self,
    quint32 value) {
  self->offset = value;
}

//  reads the data member float QSSGMesh::Mesh::Lod::distance
extern "C" Q_DECL_EXPORT
float ritual_get_8QSSGMesh4Mesh3Lod8distance(QSSGMesh::Mesh::Lod *self) {
  return self->distance;
}

//  writes the data member float QSSGMesh::Mesh::Lod::distance
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh4Mesh3Lod8distance(
    QSSGMesh::Mesh::Lod *self,
    float value) {
  self->distance = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<QSSGMesh::Mesh::Lod>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGMesh::Mesh::Lod> *ritual_list_make_QSSGMesh__Mesh__Lod() {
  return new QList<QSSGMesh::Mesh::Lod>();
}

//  void QList<QSSGMesh::Mesh::Lod>::append(const QSSGMesh::Mesh::Lod &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGMesh__Mesh__Lod(
    QList<QSSGMesh::Mesh::Lod> *self,
    const QSSGMesh::Mesh::Lod *element) {
  self->append(*element);
}

//  qsizetype QList<QSSGMesh::Mesh::Lod>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGMesh__Mesh__Lod(
    const QList<QSSGMesh::Mesh::Lod> *self) {
  return self->size();
}

//  const QSSGMesh::Mesh::Lod &QList<QSSGMesh::Mesh::Lod>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::Lod *ritual_list_at_QSSGMesh__Mesh__Lod(
    const QList<QSSGMesh::Mesh::Lod> *self,
    long long index) {
  return new QSSGMesh::Mesh::Lod(self->at(index));
}

//  QList<QSSGMesh::Mesh::Lod>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGMesh__Mesh__Lod(QList<QSSGMesh::Mesh::Lod> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGMesh::Mesh::Lod, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGMesh_Mesh_Lod() {
  return new QMetaType(QMetaType::fromType<QSSGMesh::Mesh::Lod>());
}

//  the QMetaType of QList<QSSGMesh::Mesh::Lod>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGMesh__Mesh__Lod() {
  return new QMetaType(QMetaType::fromType<QList<QSSGMesh::Mesh::Lod>>());
}

//  the QMetaSequence of QList<QSSGMesh::Mesh::Lod>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGMesh__Mesh__Lod() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGMesh::Mesh::Lod>>());
}
