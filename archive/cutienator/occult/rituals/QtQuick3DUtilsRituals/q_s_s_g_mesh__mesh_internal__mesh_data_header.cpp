//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmesh_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgmesh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  MeshDataHeader QSSGMesh::MeshInternal::MeshDataHeader::withDefaults()
extern "C" Q_DECL_EXPORT
QSSGMesh::MeshInternal::MeshDataHeader *ritual_ZN8QSSGMesh12MeshInternal14MeshDataHeader12withDefaultsEv() {
  return new QSSGMesh::MeshInternal::MeshDataHeader(
      QSSGMesh::MeshInternal::MeshDataHeader::withDefaults());
}

//  bool QSSGMesh::MeshInternal::MeshDataHeader::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QSSGMesh12MeshInternal14MeshDataHeader7isValidEv(
    const QSSGMesh::MeshInternal::MeshDataHeader *self) {
  return self->isValid();
}

//  bool QSSGMesh::MeshInternal::MeshDataHeader::hasLightmapSizeHint() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QSSGMesh12MeshInternal14MeshDataHeader19hasLightmapSizeHintEv(
    const QSSGMesh::MeshInternal::MeshDataHeader *self) {
  return self->hasLightmapSizeHint();
}

//  bool QSSGMesh::MeshInternal::MeshDataHeader::hasLodDataHint() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QSSGMesh12MeshInternal14MeshDataHeader14hasLodDataHintEv(
    const QSSGMesh::MeshInternal::MeshDataHeader *self) {
  return self->hasLodDataHint();
}

//  bool QSSGMesh::MeshInternal::MeshDataHeader::hasSeparateTargetBuffer()
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QSSGMesh12MeshInternal14MeshDataHeader23hasSeparateTargetBufferEv(
    const QSSGMesh::MeshInternal::MeshDataHeader *self) {
  return self->hasSeparateTargetBuffer();
}

//  QSSGMesh::MeshInternal::MeshDataHeader::~MeshDataHeader()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSSGMesh12MeshInternal14MeshDataHeaderD1Ev(
    QSSGMesh::MeshInternal::MeshDataHeader *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGMesh::MeshInternal::MeshDataHeader::MeshDataHeader()
extern "C" Q_DECL_EXPORT
QSSGMesh::MeshInternal::MeshDataHeader *ritual_ZN8QSSGMesh12MeshInternal14MeshDataHeaderC1Ev() {
  return new QSSGMesh::MeshInternal::MeshDataHeader();
}

//  QSSGMesh::MeshInternal::MeshDataHeader::MeshDataHeader(const
//      QSSGMesh::MeshInternal::MeshDataHeader &other)
extern "C" Q_DECL_EXPORT
QSSGMesh::MeshInternal::MeshDataHeader *ritual_ZN8QSSGMesh12MeshInternal14MeshDataHeaderC1ERKS1_(
    const QSSGMesh::MeshInternal::MeshDataHeader *other) {
  return new QSSGMesh::MeshInternal::MeshDataHeader(*other);
}

//  reads the data member quint32
//      QSSGMesh::MeshInternal::MeshDataHeader::fileId
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QSSGMesh12MeshInternal14MeshDataHeader6fileId(
    QSSGMesh::MeshInternal::MeshDataHeader *self) {
  return self->fileId;
}

//  writes the data member quint32
//      QSSGMesh::MeshInternal::MeshDataHeader::fileId
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh12MeshInternal14MeshDataHeader6fileId(
    QSSGMesh::MeshInternal::MeshDataHeader *self,
    quint32 value) {
  self->fileId = value;
}

//  reads the data member quint16
//      QSSGMesh::MeshInternal::MeshDataHeader::fileVersion
extern "C" Q_DECL_EXPORT
quint16 ritual_get_8QSSGMesh12MeshInternal14MeshDataHeader11fileVersion(
    QSSGMesh::MeshInternal::MeshDataHeader *self) {
  return self->fileVersion;
}

//  writes the data member quint16
//      QSSGMesh::MeshInternal::MeshDataHeader::fileVersion
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh12MeshInternal14MeshDataHeader11fileVersion(
    QSSGMesh::MeshInternal::MeshDataHeader *self,
    quint16 value) {
  self->fileVersion = value;
}

//  reads the data member quint16
//      QSSGMesh::MeshInternal::MeshDataHeader::flags
extern "C" Q_DECL_EXPORT
quint16 ritual_get_8QSSGMesh12MeshInternal14MeshDataHeader5flags(
    QSSGMesh::MeshInternal::MeshDataHeader *self) {
  return self->flags;
}

//  writes the data member quint16
//      QSSGMesh::MeshInternal::MeshDataHeader::flags
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh12MeshInternal14MeshDataHeader5flags(
    QSSGMesh::MeshInternal::MeshDataHeader *self,
    quint16 value) {
  self->flags = value;
}

//  reads the data member quint32
//      QSSGMesh::MeshInternal::MeshDataHeader::sizeInBytes
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QSSGMesh12MeshInternal14MeshDataHeader11sizeInBytes(
    QSSGMesh::MeshInternal::MeshDataHeader *self) {
  return self->sizeInBytes;
}

//  writes the data member quint32
//      QSSGMesh::MeshInternal::MeshDataHeader::sizeInBytes
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh12MeshInternal14MeshDataHeader11sizeInBytes(
    QSSGMesh::MeshInternal::MeshDataHeader *self,
    quint32 value) {
  self->sizeInBytes = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGMesh::MeshInternal::MeshDataHeader, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGMesh_MeshInternal_MeshDataHeader() {
  return new QMetaType(QMetaType::fromType<QSSGMesh::MeshInternal::MeshDataHeader>());
}
