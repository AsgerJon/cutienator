//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DAssetUtils/private/qtquick3dassetutilsglobal_p.h>
#include <QtQuick3DAssetUtils/QtQuick3DAssetUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DAssetUtils/private/qssgscenedesc_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGSceneDesc::Skeleton::Skeleton()
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Skeleton *ritual_ZN13QSSGSceneDesc8SkeletonC1Ev() {
  return new QSSGSceneDesc::Skeleton();
}

//  QSSGSceneDesc::Skeleton::~Skeleton()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSSGSceneDesc8SkeletonD1Ev(QSSGSceneDesc::Skeleton *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGSceneDesc::Skeleton::Skeleton(const QSSGSceneDesc::Skeleton &other)
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Skeleton *ritual_ZN13QSSGSceneDesc8SkeletonC1ERKS0_(
    const QSSGSceneDesc::Skeleton *other) {
  return new QSSGSceneDesc::Skeleton(*other);
}

//  reads the data member size_t QSSGSceneDesc::Skeleton::maxIndex
extern "C" Q_DECL_EXPORT
size_t ritual_get_13QSSGSceneDesc8Skeleton8maxIndex(
    QSSGSceneDesc::Skeleton *self) {
  return self->maxIndex;
}

//  writes the data member size_t QSSGSceneDesc::Skeleton::maxIndex
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc8Skeleton8maxIndex(
    QSSGSceneDesc::Skeleton *self,
    size_t value) {
  self->maxIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGSceneDesc::Skeleton, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGSceneDesc_Skeleton() {
  return new QMetaType(QMetaType::fromType<QSSGSceneDesc::Skeleton>());
}
