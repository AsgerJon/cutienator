//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qrecursionwatcher_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qrecursionwatcher_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRecursionNode::QRecursionNode()
extern "C" Q_DECL_EXPORT
QRecursionNode *ritual_ZN14QRecursionNodeC1Ev() {
  return new QRecursionNode();
}

//  QRecursionNode::~QRecursionNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QRecursionNodeD1Ev(QRecursionNode *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRecursionNode::QRecursionNode(const QRecursionNode &other)
extern "C" Q_DECL_EXPORT
QRecursionNode *ritual_ZN14QRecursionNodeC1ERKS_(
    const QRecursionNode *other) {
  return new QRecursionNode(*other);
}
