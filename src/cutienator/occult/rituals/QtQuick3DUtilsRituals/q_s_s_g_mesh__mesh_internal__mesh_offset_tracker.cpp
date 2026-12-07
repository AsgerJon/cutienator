//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmesh_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgmesh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGMesh::MeshInternal::MeshOffsetTracker::MeshOffsetTracker(int offset)
extern "C" Q_DECL_EXPORT
QSSGMesh::MeshInternal::MeshOffsetTracker *ritual_ZN8QSSGMesh12MeshInternal17MeshOffsetTrackerC1Ei(
    int offset) {
  return new QSSGMesh::MeshInternal::MeshOffsetTracker(offset);
}

//  int QSSGMesh::MeshInternal::MeshOffsetTracker::offset()
extern "C" Q_DECL_EXPORT
int ritual_ZN8QSSGMesh12MeshInternal17MeshOffsetTracker6offsetEv(
    QSSGMesh::MeshInternal::MeshOffsetTracker *self) {
  return self->offset();
}

//  quint32 QSSGMesh::MeshInternal::MeshOffsetTracker::alignedAdvance(int
//      advanceAmount)
extern "C" Q_DECL_EXPORT
quint32 ritual_ZN8QSSGMesh12MeshInternal17MeshOffsetTracker14alignedAdvanceEi(
    QSSGMesh::MeshInternal::MeshOffsetTracker *self,
    int advanceAmount) {
  return self->alignedAdvance(advanceAmount);
}

//  void QSSGMesh::MeshInternal::MeshOffsetTracker::advance(int
//      advanceAmount)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSSGMesh12MeshInternal17MeshOffsetTracker7advanceEi(
    QSSGMesh::MeshInternal::MeshOffsetTracker *self,
    int advanceAmount) {
  self->advance(advanceAmount);
}

//  QSSGMesh::MeshInternal::MeshOffsetTracker::~MeshOffsetTracker()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSSGMesh12MeshInternal17MeshOffsetTrackerD1Ev(
    QSSGMesh::MeshInternal::MeshOffsetTracker *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGMesh::MeshInternal::MeshOffsetTracker::MeshOffsetTracker(const
//      QSSGMesh::MeshInternal::MeshOffsetTracker &other)
extern "C" Q_DECL_EXPORT
QSSGMesh::MeshInternal::MeshOffsetTracker *ritual_ZN8QSSGMesh12MeshInternal17MeshOffsetTrackerC1ERKS1_(
    const QSSGMesh::MeshInternal::MeshOffsetTracker *other) {
  return new QSSGMesh::MeshInternal::MeshOffsetTracker(*other);
}

//  reads the data member quint32
//      QSSGMesh::MeshInternal::MeshOffsetTracker::startOffset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QSSGMesh12MeshInternal17MeshOffsetTracker11startOffset(
    QSSGMesh::MeshInternal::MeshOffsetTracker *self) {
  return self->startOffset;
}

//  writes the data member quint32
//      QSSGMesh::MeshInternal::MeshOffsetTracker::startOffset
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh12MeshInternal17MeshOffsetTracker11startOffset(
    QSSGMesh::MeshInternal::MeshOffsetTracker *self,
    quint32 value) {
  self->startOffset = value;
}

//  reads the data member quint32
//      QSSGMesh::MeshInternal::MeshOffsetTracker::byteCounter
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QSSGMesh12MeshInternal17MeshOffsetTracker11byteCounter(
    QSSGMesh::MeshInternal::MeshOffsetTracker *self) {
  return self->byteCounter;
}

//  writes the data member quint32
//      QSSGMesh::MeshInternal::MeshOffsetTracker::byteCounter
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh12MeshInternal17MeshOffsetTracker11byteCounter(
    QSSGMesh::MeshInternal::MeshOffsetTracker *self,
    quint32 value) {
  self->byteCounter = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGMesh::MeshInternal::MeshOffsetTracker, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGMesh_MeshInternal_MeshOffsetTracker() {
  return new QMetaType(QMetaType::fromType<QSSGMesh::MeshInternal::MeshOffsetTracker>());
}
