//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmesh_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgmesh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QSSGMesh::MeshInternal::MultiMeshInfo::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QSSGMesh12MeshInternal13MultiMeshInfo7isValidEv(
    const QSSGMesh::MeshInternal::MultiMeshInfo *self) {
  return self->isValid();
}

//  MultiMeshInfo QSSGMesh::MeshInternal::MultiMeshInfo::withDefaults()
extern "C" Q_DECL_EXPORT
QSSGMesh::MeshInternal::MultiMeshInfo *ritual_ZN8QSSGMesh12MeshInternal13MultiMeshInfo12withDefaultsEv() {
  return new QSSGMesh::MeshInternal::MultiMeshInfo(
      QSSGMesh::MeshInternal::MultiMeshInfo::withDefaults());
}

//  QSSGMesh::MeshInternal::MultiMeshInfo::~MultiMeshInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSSGMesh12MeshInternal13MultiMeshInfoD1Ev(
    QSSGMesh::MeshInternal::MultiMeshInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGMesh::MeshInternal::MultiMeshInfo::MultiMeshInfo()
extern "C" Q_DECL_EXPORT
QSSGMesh::MeshInternal::MultiMeshInfo *ritual_ZN8QSSGMesh12MeshInternal13MultiMeshInfoC1Ev() {
  return new QSSGMesh::MeshInternal::MultiMeshInfo();
}

//  QSSGMesh::MeshInternal::MultiMeshInfo::MultiMeshInfo(const
//      QSSGMesh::MeshInternal::MultiMeshInfo &other)
extern "C" Q_DECL_EXPORT
QSSGMesh::MeshInternal::MultiMeshInfo *ritual_ZN8QSSGMesh12MeshInternal13MultiMeshInfoC1ERKS1_(
    const QSSGMesh::MeshInternal::MultiMeshInfo *other) {
  return new QSSGMesh::MeshInternal::MultiMeshInfo(*other);
}

//  reads the data member quint32
//      QSSGMesh::MeshInternal::MultiMeshInfo::fileId
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QSSGMesh12MeshInternal13MultiMeshInfo6fileId(
    QSSGMesh::MeshInternal::MultiMeshInfo *self) {
  return self->fileId;
}

//  writes the data member quint32
//      QSSGMesh::MeshInternal::MultiMeshInfo::fileId
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh12MeshInternal13MultiMeshInfo6fileId(
    QSSGMesh::MeshInternal::MultiMeshInfo *self,
    quint32 value) {
  self->fileId = value;
}

//  reads the data member quint32
//      QSSGMesh::MeshInternal::MultiMeshInfo::fileVersion
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QSSGMesh12MeshInternal13MultiMeshInfo11fileVersion(
    QSSGMesh::MeshInternal::MultiMeshInfo *self) {
  return self->fileVersion;
}

//  writes the data member quint32
//      QSSGMesh::MeshInternal::MultiMeshInfo::fileVersion
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh12MeshInternal13MultiMeshInfo11fileVersion(
    QSSGMesh::MeshInternal::MultiMeshInfo *self,
    quint32 value) {
  self->fileVersion = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGMesh::MeshInternal::MultiMeshInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGMesh_MeshInternal_MultiMeshInfo() {
  return new QMetaType(QMetaType::fromType<QSSGMesh::MeshInternal::MultiMeshInfo>());
}
