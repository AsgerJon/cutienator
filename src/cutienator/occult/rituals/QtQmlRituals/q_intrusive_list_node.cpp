//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qintrusivelist_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qintrusivelist_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QIntrusiveListNode::~QIntrusiveListNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QIntrusiveListNodeD1Ev(QIntrusiveListNode *self) {
  delete self;
}

//  void QIntrusiveListNode::remove()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QIntrusiveListNode6removeEv(QIntrusiveListNode *self) {
  self->remove();
}

//  bool QIntrusiveListNode::isInList() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QIntrusiveListNode8isInListEv(
    const QIntrusiveListNode *self) {
  return self->isInList();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QIntrusiveListNode::QIntrusiveListNode()
extern "C" Q_DECL_EXPORT
QIntrusiveListNode *ritual_ZN18QIntrusiveListNodeC1Ev() {
  return new QIntrusiveListNode();
}

//  QIntrusiveListNode::QIntrusiveListNode(const QIntrusiveListNode &other)
extern "C" Q_DECL_EXPORT
QIntrusiveListNode *ritual_ZN18QIntrusiveListNodeC1ERKS_(
    const QIntrusiveListNode *other) {
  return new QIntrusiveListNode(*other);
}

//  reads the data member QIntrusiveListNode * QIntrusiveListNode::_next
extern "C" Q_DECL_EXPORT
QIntrusiveListNode *ritual_get_18QIntrusiveListNode5_next(
    QIntrusiveListNode *self) {
  return self->_next;
}

//  writes the data member QIntrusiveListNode * QIntrusiveListNode::_next
extern "C" Q_DECL_EXPORT
void ritual_set_18QIntrusiveListNode5_next(
    QIntrusiveListNode *self,
    QIntrusiveListNode *value) {
  self->_next = value;
}

//  reads the data member QIntrusiveListNode ** QIntrusiveListNode::_prev
extern "C" Q_DECL_EXPORT
QIntrusiveListNode **ritual_get_18QIntrusiveListNode5_prev(
    QIntrusiveListNode *self) {
  return self->_prev;
}

//  writes the data member QIntrusiveListNode ** QIntrusiveListNode::_prev
extern "C" Q_DECL_EXPORT
void ritual_set_18QIntrusiveListNode5_prev(
    QIntrusiveListNode *self,
    QIntrusiveListNode **value) {
  self->_prev = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QIntrusiveListNode, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QIntrusiveListNode() {
  return new QMetaType(QMetaType::fromType<QIntrusiveListNode>());
}
