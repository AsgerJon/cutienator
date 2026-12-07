//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmeshbvh_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgmeshbvh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGMeshBVHNode::~QSSGMeshBVHNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSSGMeshBVHNodeD1Ev(QSSGMeshBVHNode *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DUtils/private/qssgbounds3_p.h>

//  QSSGMeshBVHNode::QSSGMeshBVHNode()
extern "C" Q_DECL_EXPORT
QSSGMeshBVHNode *ritual_ZN15QSSGMeshBVHNodeC1Ev() {
  return new QSSGMeshBVHNode();
}

//  QSSGMeshBVHNode::QSSGMeshBVHNode(const QSSGMeshBVHNode &other)
extern "C" Q_DECL_EXPORT
QSSGMeshBVHNode *ritual_ZN15QSSGMeshBVHNodeC1ERKS_(
    const QSSGMeshBVHNode *other) {
  return new QSSGMeshBVHNode(*other);
}

//  reads the data member Handle QSSGMeshBVHNode::left
extern "C" Q_DECL_EXPORT
QSSGMeshBVHNode::Handle *ritual_get_15QSSGMeshBVHNode4left(
    QSSGMeshBVHNode *self) {
  return &self->left;
}

//  writes the data member Handle QSSGMeshBVHNode::left
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGMeshBVHNode4left(
    QSSGMeshBVHNode *self,
    const QSSGMeshBVHNode::Handle *value) {
  self->left = *value;
}

//  reads the data member Handle QSSGMeshBVHNode::right
extern "C" Q_DECL_EXPORT
QSSGMeshBVHNode::Handle *ritual_get_15QSSGMeshBVHNode5right(
    QSSGMeshBVHNode *self) {
  return &self->right;
}

//  writes the data member Handle QSSGMeshBVHNode::right
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGMeshBVHNode5right(
    QSSGMeshBVHNode *self,
    const QSSGMeshBVHNode::Handle *value) {
  self->right = *value;
}

//  reads the data member QSSGBounds3 QSSGMeshBVHNode::boundingData
extern "C" Q_DECL_EXPORT
QSSGBounds3 *ritual_get_15QSSGMeshBVHNode12boundingData(
    QSSGMeshBVHNode *self) {
  return &self->boundingData;
}

//  writes the data member QSSGBounds3 QSSGMeshBVHNode::boundingData
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGMeshBVHNode12boundingData(
    QSSGMeshBVHNode *self,
    const QSSGBounds3 *value) {
  self->boundingData = *value;
}

//  reads the data member int QSSGMeshBVHNode::offset
extern "C" Q_DECL_EXPORT
int ritual_get_15QSSGMeshBVHNode6offset(QSSGMeshBVHNode *self) {
  return self->offset;
}

//  writes the data member int QSSGMeshBVHNode::offset
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGMeshBVHNode6offset(QSSGMeshBVHNode *self, int value) {
  self->offset = value;
}

//  reads the data member int QSSGMeshBVHNode::count
extern "C" Q_DECL_EXPORT
int ritual_get_15QSSGMeshBVHNode5count(QSSGMeshBVHNode *self) {
  return self->count;
}

//  writes the data member int QSSGMeshBVHNode::count
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGMeshBVHNode5count(QSSGMeshBVHNode *self, int value) {
  self->count = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGMeshBVHNode, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGMeshBVHNode() {
  return new QMetaType(QMetaType::fromType<QSSGMeshBVHNode>());
}
