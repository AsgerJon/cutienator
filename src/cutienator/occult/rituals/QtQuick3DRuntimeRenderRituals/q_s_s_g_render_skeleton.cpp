//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderskeleton_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderskeleton_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderSkeleton::QSSGRenderSkeleton()
extern "C" Q_DECL_EXPORT
QSSGRenderSkeleton *ritual_ZN18QSSGRenderSkeletonC1Ev() {
  return new QSSGRenderSkeleton();
}

//  QSSGRenderSkeleton::~QSSGRenderSkeleton()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGRenderSkeletonD1Ev(QSSGRenderSkeleton *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  reads the data member int QSSGRenderSkeleton::maxIndex
extern "C" Q_DECL_EXPORT
int ritual_get_18QSSGRenderSkeleton8maxIndex(QSSGRenderSkeleton *self) {
  return self->maxIndex;
}

//  writes the data member int QSSGRenderSkeleton::maxIndex
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderSkeleton8maxIndex(
    QSSGRenderSkeleton *self,
    int value) {
  self->maxIndex = value;
}

//  reads the data member bool QSSGRenderSkeleton::boneTransformsDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_18QSSGRenderSkeleton19boneTransformsDirty(
    QSSGRenderSkeleton *self) {
  return self->boneTransformsDirty;
}

//  writes the data member bool QSSGRenderSkeleton::boneTransformsDirty
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderSkeleton19boneTransformsDirty(
    QSSGRenderSkeleton *self,
    bool value) {
  self->boneTransformsDirty = value;
}

//  reads the data member bool QSSGRenderSkeleton::skinningDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_18QSSGRenderSkeleton13skinningDirty(
    QSSGRenderSkeleton *self) {
  return self->skinningDirty;
}

//  writes the data member bool QSSGRenderSkeleton::skinningDirty
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderSkeleton13skinningDirty(
    QSSGRenderSkeleton *self,
    bool value) {
  self->skinningDirty = value;
}

//  reads the data member bool QSSGRenderSkeleton::containsNonJointNodes
extern "C" Q_DECL_EXPORT
bool ritual_get_18QSSGRenderSkeleton21containsNonJointNodes(
    QSSGRenderSkeleton *self) {
  return self->containsNonJointNodes;
}

//  writes the data member bool QSSGRenderSkeleton::containsNonJointNodes
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderSkeleton21containsNonJointNodes(
    QSSGRenderSkeleton *self,
    bool value) {
  self->containsNonJointNodes = value;
}

//  reads the data member QByteArray QSSGRenderSkeleton::boneData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_18QSSGRenderSkeleton8boneData(
    QSSGRenderSkeleton *self) {
  return &self->boneData;
}

//  writes the data member QByteArray QSSGRenderSkeleton::boneData
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderSkeleton8boneData(
    QSSGRenderSkeleton *self,
    const QByteArray *value) {
  self->boneData = *value;
}

//  reads the data member quint32 QSSGRenderSkeleton::boneCount
extern "C" Q_DECL_EXPORT
quint32 ritual_get_18QSSGRenderSkeleton9boneCount(QSSGRenderSkeleton *self) {
  return self->boneCount;
}

//  writes the data member quint32 QSSGRenderSkeleton::boneCount
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderSkeleton9boneCount(
    QSSGRenderSkeleton *self,
    quint32 value) {
  self->boneCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderSkeleton, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderSkeleton() {
  return new QMetaType(QMetaType::fromType<QSSGRenderSkeleton>());
}
