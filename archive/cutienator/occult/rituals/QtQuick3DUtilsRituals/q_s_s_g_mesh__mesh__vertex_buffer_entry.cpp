//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmesh_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgmesh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderVertexBufferEntry
//      QSSGMesh::Mesh::VertexBufferEntry::toRenderVertexBufferEntry() const
extern "C" Q_DECL_EXPORT
QSSGRenderVertexBufferEntry *ritual_ZNK8QSSGMesh4Mesh17VertexBufferEntry25toRenderVertexBufferEntryEv(
    const QSSGMesh::Mesh::VertexBufferEntry *self) {
  return new QSSGRenderVertexBufferEntry(self->toRenderVertexBufferEntry());
}

//  QSSGMesh::Mesh::VertexBufferEntry::~VertexBufferEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSSGMesh4Mesh17VertexBufferEntryD1Ev(
    QSSGMesh::Mesh::VertexBufferEntry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  QSSGMesh::Mesh::VertexBufferEntry::VertexBufferEntry()
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::VertexBufferEntry *ritual_ZN8QSSGMesh4Mesh17VertexBufferEntryC1Ev() {
  return new QSSGMesh::Mesh::VertexBufferEntry();
}

//  QSSGMesh::Mesh::VertexBufferEntry::VertexBufferEntry(const
//      QSSGMesh::Mesh::VertexBufferEntry &other)
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::VertexBufferEntry *ritual_ZN8QSSGMesh4Mesh17VertexBufferEntryC1ERKS1_(
    const QSSGMesh::Mesh::VertexBufferEntry *other) {
  return new QSSGMesh::Mesh::VertexBufferEntry(*other);
}

//  reads the data member ComponentType
//      QSSGMesh::Mesh::VertexBufferEntry::componentType
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::ComponentType ritual_get_8QSSGMesh4Mesh17VertexBufferEntry13componentType(
    QSSGMesh::Mesh::VertexBufferEntry *self) {
  return self->componentType;
}

//  writes the data member ComponentType
//      QSSGMesh::Mesh::VertexBufferEntry::componentType
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh4Mesh17VertexBufferEntry13componentType(
    QSSGMesh::Mesh::VertexBufferEntry *self,
    QSSGMesh::Mesh::ComponentType value) {
  self->componentType = value;
}

//  reads the data member quint32
//      QSSGMesh::Mesh::VertexBufferEntry::componentCount
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QSSGMesh4Mesh17VertexBufferEntry14componentCount(
    QSSGMesh::Mesh::VertexBufferEntry *self) {
  return self->componentCount;
}

//  writes the data member quint32
//      QSSGMesh::Mesh::VertexBufferEntry::componentCount
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh4Mesh17VertexBufferEntry14componentCount(
    QSSGMesh::Mesh::VertexBufferEntry *self,
    quint32 value) {
  self->componentCount = value;
}

//  reads the data member quint32 QSSGMesh::Mesh::VertexBufferEntry::offset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QSSGMesh4Mesh17VertexBufferEntry6offset(
    QSSGMesh::Mesh::VertexBufferEntry *self) {
  return self->offset;
}

//  writes the data member quint32 QSSGMesh::Mesh::VertexBufferEntry::offset
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh4Mesh17VertexBufferEntry6offset(
    QSSGMesh::Mesh::VertexBufferEntry *self,
    quint32 value) {
  self->offset = value;
}

//  reads the data member QByteArray QSSGMesh::Mesh::VertexBufferEntry::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_8QSSGMesh4Mesh17VertexBufferEntry4name(
    QSSGMesh::Mesh::VertexBufferEntry *self) {
  return &self->name;
}

//  writes the data member QByteArray QSSGMesh::Mesh::VertexBufferEntry::name
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh4Mesh17VertexBufferEntry4name(
    QSSGMesh::Mesh::VertexBufferEntry *self,
    const QByteArray *value) {
  self->name = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<QSSGMesh::Mesh::VertexBufferEntry>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGMesh::Mesh::VertexBufferEntry> *ritual_list_make_QSSGMesh__Mesh__VertexBufferEntry() {
  return new QList<QSSGMesh::Mesh::VertexBufferEntry>();
}

//  void QList<QSSGMesh::Mesh::VertexBufferEntry>::append(const
//      QSSGMesh::Mesh::VertexBufferEntry &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGMesh__Mesh__VertexBufferEntry(
    QList<QSSGMesh::Mesh::VertexBufferEntry> *self,
    const QSSGMesh::Mesh::VertexBufferEntry *element) {
  self->append(*element);
}

//  qsizetype QList<QSSGMesh::Mesh::VertexBufferEntry>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGMesh__Mesh__VertexBufferEntry(
    const QList<QSSGMesh::Mesh::VertexBufferEntry> *self) {
  return self->size();
}

//  const QSSGMesh::Mesh::VertexBufferEntry
//      &QList<QSSGMesh::Mesh::VertexBufferEntry>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::VertexBufferEntry *ritual_list_at_QSSGMesh__Mesh__VertexBufferEntry(
    const QList<QSSGMesh::Mesh::VertexBufferEntry> *self,
    long long index) {
  return new QSSGMesh::Mesh::VertexBufferEntry(self->at(index));
}

//  QList<QSSGMesh::Mesh::VertexBufferEntry>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGMesh__Mesh__VertexBufferEntry(
    QList<QSSGMesh::Mesh::VertexBufferEntry> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGMesh::Mesh::VertexBufferEntry, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGMesh_Mesh_VertexBufferEntry() {
  return new QMetaType(QMetaType::fromType<QSSGMesh::Mesh::VertexBufferEntry>());
}

//  the QMetaType of QList<QSSGMesh::Mesh::VertexBufferEntry>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGMesh__Mesh__VertexBufferEntry() {
  return new QMetaType(QMetaType::fromType<QList<QSSGMesh::Mesh::VertexBufferEntry>>());
}

//  the QMetaSequence of QList<QSSGMesh::Mesh::VertexBufferEntry>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGMesh__Mesh__VertexBufferEntry() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGMesh::Mesh::VertexBufferEntry>>());
}
