//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmesh_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgmesh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGMesh::AssetVertexEntry::~AssetVertexEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSSGMesh16AssetVertexEntryD1Ev(
    QSSGMesh::AssetVertexEntry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  QSSGMesh::AssetVertexEntry::AssetVertexEntry()
extern "C" Q_DECL_EXPORT
QSSGMesh::AssetVertexEntry *ritual_ZN8QSSGMesh16AssetVertexEntryC1Ev() {
  return new QSSGMesh::AssetVertexEntry();
}

//  QSSGMesh::AssetVertexEntry::AssetVertexEntry(const
//      QSSGMesh::AssetVertexEntry &other)
extern "C" Q_DECL_EXPORT
QSSGMesh::AssetVertexEntry *ritual_ZN8QSSGMesh16AssetVertexEntryC1ERKS0_(
    const QSSGMesh::AssetVertexEntry *other) {
  return new QSSGMesh::AssetVertexEntry(*other);
}

//  reads the data member QByteArray QSSGMesh::AssetVertexEntry::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_8QSSGMesh16AssetVertexEntry4name(
    QSSGMesh::AssetVertexEntry *self) {
  return &self->name;
}

//  writes the data member QByteArray QSSGMesh::AssetVertexEntry::name
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh16AssetVertexEntry4name(
    QSSGMesh::AssetVertexEntry *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member QByteArray QSSGMesh::AssetVertexEntry::data
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_8QSSGMesh16AssetVertexEntry4data(
    QSSGMesh::AssetVertexEntry *self) {
  return &self->data;
}

//  writes the data member QByteArray QSSGMesh::AssetVertexEntry::data
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh16AssetVertexEntry4data(
    QSSGMesh::AssetVertexEntry *self,
    const QByteArray *value) {
  self->data = *value;
}

//  reads the data member Mesh::ComponentType
//      QSSGMesh::AssetVertexEntry::componentType
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::ComponentType ritual_get_8QSSGMesh16AssetVertexEntry13componentType(
    QSSGMesh::AssetVertexEntry *self) {
  return self->componentType;
}

//  writes the data member Mesh::ComponentType
//      QSSGMesh::AssetVertexEntry::componentType
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh16AssetVertexEntry13componentType(
    QSSGMesh::AssetVertexEntry *self,
    QSSGMesh::Mesh::ComponentType value) {
  self->componentType = value;
}

//  reads the data member quint32 QSSGMesh::AssetVertexEntry::componentCount
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QSSGMesh16AssetVertexEntry14componentCount(
    QSSGMesh::AssetVertexEntry *self) {
  return self->componentCount;
}

//  writes the data member quint32 QSSGMesh::AssetVertexEntry::componentCount
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh16AssetVertexEntry14componentCount(
    QSSGMesh::AssetVertexEntry *self,
    quint32 value) {
  self->componentCount = value;
}

//  reads the data member qint32 QSSGMesh::AssetVertexEntry::morphTargetId
extern "C" Q_DECL_EXPORT
qint32 ritual_get_8QSSGMesh16AssetVertexEntry13morphTargetId(
    QSSGMesh::AssetVertexEntry *self) {
  return self->morphTargetId;
}

//  writes the data member qint32 QSSGMesh::AssetVertexEntry::morphTargetId
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh16AssetVertexEntry13morphTargetId(
    QSSGMesh::AssetVertexEntry *self,
    qint32 value) {
  self->morphTargetId = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<QSSGMesh::AssetVertexEntry>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGMesh::AssetVertexEntry> *ritual_list_make_QSSGMesh__AssetVertexEntry() {
  return new QList<QSSGMesh::AssetVertexEntry>();
}

//  void QList<QSSGMesh::AssetVertexEntry>::append(const
//      QSSGMesh::AssetVertexEntry &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGMesh__AssetVertexEntry(
    QList<QSSGMesh::AssetVertexEntry> *self,
    const QSSGMesh::AssetVertexEntry *element) {
  self->append(*element);
}

//  qsizetype QList<QSSGMesh::AssetVertexEntry>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGMesh__AssetVertexEntry(
    const QList<QSSGMesh::AssetVertexEntry> *self) {
  return self->size();
}

//  const QSSGMesh::AssetVertexEntry
//      &QList<QSSGMesh::AssetVertexEntry>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSSGMesh::AssetVertexEntry *ritual_list_at_QSSGMesh__AssetVertexEntry(
    const QList<QSSGMesh::AssetVertexEntry> *self,
    long long index) {
  return new QSSGMesh::AssetVertexEntry(self->at(index));
}

//  QList<QSSGMesh::AssetVertexEntry>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGMesh__AssetVertexEntry(
    QList<QSSGMesh::AssetVertexEntry> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGMesh::AssetVertexEntry, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGMesh_AssetVertexEntry() {
  return new QMetaType(QMetaType::fromType<QSSGMesh::AssetVertexEntry>());
}

//  the QMetaType of QList<QSSGMesh::AssetVertexEntry>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGMesh__AssetVertexEntry() {
  return new QMetaType(QMetaType::fromType<QList<QSSGMesh::AssetVertexEntry>>());
}

//  the QMetaSequence of QList<QSSGMesh::AssetVertexEntry>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGMesh__AssetVertexEntry() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGMesh::AssetVertexEntry>>());
}
