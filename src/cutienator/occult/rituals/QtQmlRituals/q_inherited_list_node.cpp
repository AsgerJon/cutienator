//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qdoubleendedlist_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qdoubleendedlist_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QInheritedListNode::~QInheritedListNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QInheritedListNodeD1Ev(QInheritedListNode *self) {
  delete self;
}

//  bool QInheritedListNode::isInList() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QInheritedListNode8isInListEv(
    const QInheritedListNode *self) {
  return self->isInList();
}

//  void QInheritedListNode::remove()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QInheritedListNode6removeEv(QInheritedListNode *self) {
  self->remove();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QInheritedListNode::QInheritedListNode()
extern "C" Q_DECL_EXPORT
QInheritedListNode *ritual_ZN18QInheritedListNodeC1Ev() {
  return new QInheritedListNode();
}

//  QInheritedListNode::QInheritedListNode(const QInheritedListNode &other)
extern "C" Q_DECL_EXPORT
QInheritedListNode *ritual_ZN18QInheritedListNodeC1ERKS_(
    const QInheritedListNode *other) {
  return new QInheritedListNode(*other);
}

//  reads the data member QInheritedListNode * QInheritedListNode::m_next
extern "C" Q_DECL_EXPORT
QInheritedListNode *ritual_get_18QInheritedListNode6m_next(
    QInheritedListNode *self) {
  return self->m_next;
}

//  writes the data member QInheritedListNode * QInheritedListNode::m_next
extern "C" Q_DECL_EXPORT
void ritual_set_18QInheritedListNode6m_next(
    QInheritedListNode *self,
    QInheritedListNode *value) {
  self->m_next = value;
}

//  reads the data member QInheritedListNode * QInheritedListNode::m_prev
extern "C" Q_DECL_EXPORT
QInheritedListNode *ritual_get_18QInheritedListNode6m_prev(
    QInheritedListNode *self) {
  return self->m_prev;
}

//  writes the data member QInheritedListNode * QInheritedListNode::m_prev
extern "C" Q_DECL_EXPORT
void ritual_set_18QInheritedListNode6m_prev(
    QInheritedListNode *self,
    QInheritedListNode *value) {
  self->m_prev = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QInheritedListNode, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QInheritedListNode() {
  return new QMetaType(QMetaType::fromType<QInheritedListNode>());
}
