//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DAssetUtils/private/qtquick3dassetutilsglobal_p.h>
#include <QtQuick3DAssetUtils/QtQuick3DAssetUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DAssetUtils/private/qssgscenedesc_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>

//  QSSGSceneDesc::Mesh::Mesh(QByteArray name, qsizetype index)
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Mesh *ritual_ZN13QSSGSceneDesc4MeshC1E10QByteArrayx(
    const QByteArray *name,
    qsizetype index) {
  return new QSSGSceneDesc::Mesh(*name, index);
}

//  QSSGSceneDesc::Mesh::~Mesh()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSSGSceneDesc4MeshD1Ev(QSSGSceneDesc::Mesh *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGSceneDesc::Mesh::Mesh(const QSSGSceneDesc::Mesh &other)
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Mesh *ritual_ZN13QSSGSceneDesc4MeshC1ERKS0_(
    const QSSGSceneDesc::Mesh *other) {
  return new QSSGSceneDesc::Mesh(*other);
}

//  reads the data member qsizetype QSSGSceneDesc::Mesh::idx
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_13QSSGSceneDesc4Mesh3idx(QSSGSceneDesc::Mesh *self) {
  return self->idx;
}

//  writes the data member qsizetype QSSGSceneDesc::Mesh::idx
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc4Mesh3idx(
    QSSGSceneDesc::Mesh *self,
    qsizetype value) {
  self->idx = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGSceneDesc::Mesh, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGSceneDesc_Mesh() {
  return new QMetaType(QMetaType::fromType<QSSGSceneDesc::Mesh>());
}
