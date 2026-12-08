//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmeshbvh_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgmeshbvh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGMeshBVHNode::Handle::Handle()
extern "C" Q_DECL_EXPORT
QSSGMeshBVHNode::Handle *ritual_ZN15QSSGMeshBVHNode6HandleC1Ev() {
  return new QSSGMeshBVHNode::Handle();
}

//  bool QSSGMeshBVHNode::Handle::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSSGMeshBVHNode6Handle6isNullEv(
    const QSSGMeshBVHNode::Handle *self) {
  return self->isNull();
}

//  const QSSGMeshBVHNode *QSSGMeshBVHNode::Handle::operator const
//      QSSGMeshBVHNode *() const
extern "C" Q_DECL_EXPORT
const QSSGMeshBVHNode *ritual_ZNK15QSSGMeshBVHNode6HandlecvPKS_Ev(
    const QSSGMeshBVHNode::Handle *self) {
  return self->operator const QSSGMeshBVHNode *();
}

//  QSSGMeshBVHNode *QSSGMeshBVHNode::Handle::operator->() const
extern "C" Q_DECL_EXPORT
QSSGMeshBVHNode *ritual_ZNK15QSSGMeshBVHNode6HandleptEv(
    const QSSGMeshBVHNode::Handle *self) {
  return self->operator->();
}

//  QSSGMeshBVHNode::Handle::Handle(QSSGMeshBVH *owner, size_t idx)
extern "C" Q_DECL_EXPORT
QSSGMeshBVHNode::Handle *ritual_ZN15QSSGMeshBVHNode6HandleC1EP11QSSGMeshBVHm(
    QSSGMeshBVH *owner,
    size_t idx) {
  return new QSSGMeshBVHNode::Handle(owner, idx);
}

//  QSSGMeshBVHNode::Handle::~Handle()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSSGMeshBVHNode6HandleD1Ev(QSSGMeshBVHNode::Handle *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGMeshBVHNode::Handle::Handle(const QSSGMeshBVHNode::Handle &other)
extern "C" Q_DECL_EXPORT
QSSGMeshBVHNode::Handle *ritual_ZN15QSSGMeshBVHNode6HandleC1ERKS0_(
    const QSSGMeshBVHNode::Handle *other) {
  return new QSSGMeshBVHNode::Handle(*other);
}

//  reads the data member QSSGMeshBVH * QSSGMeshBVHNode::Handle::m_owner
extern "C" Q_DECL_EXPORT
QSSGMeshBVH *ritual_get_15QSSGMeshBVHNode6Handle7m_owner(
    QSSGMeshBVHNode::Handle *self) {
  return self->m_owner;
}

//  writes the data member QSSGMeshBVH * QSSGMeshBVHNode::Handle::m_owner
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGMeshBVHNode6Handle7m_owner(
    QSSGMeshBVHNode::Handle *self,
    QSSGMeshBVH *value) {
  self->m_owner = value;
}

//  reads the data member size_t QSSGMeshBVHNode::Handle::m_idx
extern "C" Q_DECL_EXPORT
size_t ritual_get_15QSSGMeshBVHNode6Handle5m_idx(
    QSSGMeshBVHNode::Handle *self) {
  return self->m_idx;
}

//  writes the data member size_t QSSGMeshBVHNode::Handle::m_idx
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGMeshBVHNode6Handle5m_idx(
    QSSGMeshBVHNode::Handle *self,
    size_t value) {
  self->m_idx = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGMeshBVHNode::Handle, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGMeshBVHNode_Handle() {
  return new QMetaType(QMetaType::fromType<QSSGMeshBVHNode::Handle>());
}
