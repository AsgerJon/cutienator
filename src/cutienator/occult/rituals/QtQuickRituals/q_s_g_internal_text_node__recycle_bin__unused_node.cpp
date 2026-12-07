//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsginternaltextnode_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsginternaltextnode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGInternalTextNode::RecycleBin::UnusedNode::~UnusedNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSGInternalTextNode10RecycleBin10UnusedNodeD1Ev(
    QSGInternalTextNode::RecycleBin::UnusedNode *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGInternalTextNode::RecycleBin::UnusedNode::UnusedNode()
extern "C" Q_DECL_EXPORT
QSGInternalTextNode::RecycleBin::UnusedNode *ritual_ZN19QSGInternalTextNode10RecycleBin10UnusedNodeC1Ev() {
  return new QSGInternalTextNode::RecycleBin::UnusedNode();
}

//  QSGInternalTextNode::RecycleBin::UnusedNode::UnusedNode(const
//      QSGInternalTextNode::RecycleBin::UnusedNode &other)
extern "C" Q_DECL_EXPORT
QSGInternalTextNode::RecycleBin::UnusedNode *ritual_ZN19QSGInternalTextNode10RecycleBin10UnusedNodeC1ERKS1_(
    const QSGInternalTextNode::RecycleBin::UnusedNode *other) {
  return new QSGInternalTextNode::RecycleBin::UnusedNode(*other);
}

//  reads the data member QSGVisitableNode *
//      QSGInternalTextNode::RecycleBin::UnusedNode::node
extern "C" Q_DECL_EXPORT
QSGVisitableNode *ritual_get_19QSGInternalTextNode10RecycleBin10UnusedNode4node(
    QSGInternalTextNode::RecycleBin::UnusedNode *self) {
  return self->node;
}

//  writes the data member QSGVisitableNode *
//      QSGInternalTextNode::RecycleBin::UnusedNode::node
extern "C" Q_DECL_EXPORT
void ritual_set_19QSGInternalTextNode10RecycleBin10UnusedNode4node(
    QSGInternalTextNode::RecycleBin::UnusedNode *self,
    QSGVisitableNode *value) {
  self->node = value;
}

//  reads the data member NodeType
//      QSGInternalTextNode::RecycleBin::UnusedNode::type
extern "C" Q_DECL_EXPORT
QSGInternalTextNode::RecycleBin::NodeType ritual_get_19QSGInternalTextNode10RecycleBin10UnusedNode4type(
    QSGInternalTextNode::RecycleBin::UnusedNode *self) {
  return self->type;
}

//  writes the data member NodeType
//      QSGInternalTextNode::RecycleBin::UnusedNode::type
extern "C" Q_DECL_EXPORT
void ritual_set_19QSGInternalTextNode10RecycleBin10UnusedNode4type(
    QSGInternalTextNode::RecycleBin::UnusedNode *self,
    QSGInternalTextNode::RecycleBin::NodeType value) {
  self->type = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGInternalTextNode::RecycleBin::UnusedNode, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGInternalTextNode_RecycleBin_UnusedNode() {
  return new QMetaType(QMetaType::fromType<QSGInternalTextNode::RecycleBin::UnusedNode>());
}
