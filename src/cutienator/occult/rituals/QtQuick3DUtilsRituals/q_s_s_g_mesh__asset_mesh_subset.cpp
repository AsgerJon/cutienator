//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmesh_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgmesh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGMesh::AssetMeshSubset::~AssetMeshSubset()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSSGMesh15AssetMeshSubsetD1Ev(
    QSSGMesh::AssetMeshSubset *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QSSGMesh::AssetMeshSubset::AssetMeshSubset()
extern "C" Q_DECL_EXPORT
QSSGMesh::AssetMeshSubset *ritual_ZN8QSSGMesh15AssetMeshSubsetC1Ev() {
  return new QSSGMesh::AssetMeshSubset();
}

//  QSSGMesh::AssetMeshSubset::AssetMeshSubset(const
//      QSSGMesh::AssetMeshSubset &other)
extern "C" Q_DECL_EXPORT
QSSGMesh::AssetMeshSubset *ritual_ZN8QSSGMesh15AssetMeshSubsetC1ERKS0_(
    const QSSGMesh::AssetMeshSubset *other) {
  return new QSSGMesh::AssetMeshSubset(*other);
}

//  reads the data member QString QSSGMesh::AssetMeshSubset::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_8QSSGMesh15AssetMeshSubset4name(
    QSSGMesh::AssetMeshSubset *self) {
  return new QString(self->name);
}

//  writes the data member QString QSSGMesh::AssetMeshSubset::name
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh15AssetMeshSubset4name(
    QSSGMesh::AssetMeshSubset *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member quint32 QSSGMesh::AssetMeshSubset::count
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QSSGMesh15AssetMeshSubset5count(
    QSSGMesh::AssetMeshSubset *self) {
  return self->count;
}

//  writes the data member quint32 QSSGMesh::AssetMeshSubset::count
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh15AssetMeshSubset5count(
    QSSGMesh::AssetMeshSubset *self,
    quint32 value) {
  self->count = value;
}

//  reads the data member quint32 QSSGMesh::AssetMeshSubset::offset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QSSGMesh15AssetMeshSubset6offset(
    QSSGMesh::AssetMeshSubset *self) {
  return self->offset;
}

//  writes the data member quint32 QSSGMesh::AssetMeshSubset::offset
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh15AssetMeshSubset6offset(
    QSSGMesh::AssetMeshSubset *self,
    quint32 value) {
  self->offset = value;
}

//  reads the data member quint32
//      QSSGMesh::AssetMeshSubset::boundsPositionEntryIndex
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QSSGMesh15AssetMeshSubset24boundsPositionEntryIndex(
    QSSGMesh::AssetMeshSubset *self) {
  return self->boundsPositionEntryIndex;
}

//  writes the data member quint32
//      QSSGMesh::AssetMeshSubset::boundsPositionEntryIndex
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh15AssetMeshSubset24boundsPositionEntryIndex(
    QSSGMesh::AssetMeshSubset *self,
    quint32 value) {
  self->boundsPositionEntryIndex = value;
}

//  reads the data member quint32 QSSGMesh::AssetMeshSubset::lightmapWidth
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QSSGMesh15AssetMeshSubset13lightmapWidth(
    QSSGMesh::AssetMeshSubset *self) {
  return self->lightmapWidth;
}

//  writes the data member quint32 QSSGMesh::AssetMeshSubset::lightmapWidth
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh15AssetMeshSubset13lightmapWidth(
    QSSGMesh::AssetMeshSubset *self,
    quint32 value) {
  self->lightmapWidth = value;
}

//  reads the data member quint32 QSSGMesh::AssetMeshSubset::lightmapHeight
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QSSGMesh15AssetMeshSubset14lightmapHeight(
    QSSGMesh::AssetMeshSubset *self) {
  return self->lightmapHeight;
}

//  writes the data member quint32 QSSGMesh::AssetMeshSubset::lightmapHeight
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh15AssetMeshSubset14lightmapHeight(
    QSSGMesh::AssetMeshSubset *self,
    quint32 value) {
  self->lightmapHeight = value;
}

//  reads the data member QVector<Mesh::Lod> QSSGMesh::AssetMeshSubset::lods
extern "C" Q_DECL_EXPORT
QList<QSSGMesh::Mesh::Lod> *ritual_get_8QSSGMesh15AssetMeshSubset4lods(
    QSSGMesh::AssetMeshSubset *self) {
  return &self->lods;
}

//  writes the data member QVector<Mesh::Lod> QSSGMesh::AssetMeshSubset::lods
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh15AssetMeshSubset4lods(
    QSSGMesh::AssetMeshSubset *self,
    const QList<QSSGMesh::Mesh::Lod> *value) {
  self->lods = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QSSGMesh::AssetMeshSubset>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGMesh::AssetMeshSubset> *ritual_list_make_QSSGMesh__AssetMeshSubset() {
  return new QList<QSSGMesh::AssetMeshSubset>();
}

//  void QList<QSSGMesh::AssetMeshSubset>::append(const
//      QSSGMesh::AssetMeshSubset &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGMesh__AssetMeshSubset(
    QList<QSSGMesh::AssetMeshSubset> *self,
    const QSSGMesh::AssetMeshSubset *element) {
  self->append(*element);
}

//  qsizetype QList<QSSGMesh::AssetMeshSubset>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGMesh__AssetMeshSubset(
    const QList<QSSGMesh::AssetMeshSubset> *self) {
  return self->size();
}

//  const QSSGMesh::AssetMeshSubset
//      &QList<QSSGMesh::AssetMeshSubset>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSSGMesh::AssetMeshSubset *ritual_list_at_QSSGMesh__AssetMeshSubset(
    const QList<QSSGMesh::AssetMeshSubset> *self,
    long long index) {
  return new QSSGMesh::AssetMeshSubset(self->at(index));
}

//  QList<QSSGMesh::AssetMeshSubset>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGMesh__AssetMeshSubset(
    QList<QSSGMesh::AssetMeshSubset> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGMesh::AssetMeshSubset, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGMesh_AssetMeshSubset() {
  return new QMetaType(QMetaType::fromType<QSSGMesh::AssetMeshSubset>());
}

//  the QMetaType of QList<QSSGMesh::AssetMeshSubset>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGMesh__AssetMeshSubset() {
  return new QMetaType(QMetaType::fromType<QList<QSSGMesh::AssetMeshSubset>>());
}

//  the QMetaSequence of QList<QSSGMesh::AssetMeshSubset>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGMesh__AssetMeshSubset() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGMesh::AssetMeshSubset>>());
}
