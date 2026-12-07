//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4sparsearray_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4sparsearray_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4sparsearray_p.h>
#include <stdlib.h>
#ifdef QT_QMAP_DEBUG
# include <QtCore/qstring.h>
# include <QtCore/qvector.h>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/jsruntime/qv4sparsearray.cpp, line 15, as _ZNK3QV415SparseArrayNode8nextNodeEv
namespace QV4 {
inline const SparseArrayNode *SparseArrayNode::nextNode() const
{
    const SparseArrayNode *n = this;
    if (n->right) {
        n = n->right;
        while (n->left)
            n = n->left;
    } else {
        const SparseArrayNode *y = n->parent();
        while (y && n == y->right) {
            n = y;
            y = n->parent();
        }
        n = y;
    }
    return n;
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4sparsearray.cpp, line 33, as _ZNK3QV415SparseArrayNode12previousNodeEv
namespace QV4 {
inline const SparseArrayNode *SparseArrayNode::previousNode() const
{
    const SparseArrayNode *n = this;
    if (n->left) {
        n = n->left;
        while (n->right)
            n = n->right;
    } else {
        const SparseArrayNode *y = n->parent();
        while (y && n == y->left) {
            n = y;
            y = n->parent();
        }
        n = y;
    }
    return n;
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4sparsearray.cpp, line 51, as _ZNK3QV415SparseArrayNode4copyEPNS_11SparseArrayE
namespace QV4 {
inline SparseArrayNode *SparseArrayNode::copy(SparseArray *d) const
{
    SparseArrayNode *n = d->createNode(size_left, nullptr, false);
    n->value = value;
    n->setColor(color());
    if (left) {
        n->left = left->copy(d);
        n->left->setParent(n);
    } else {
        n->left = nullptr;
    }
    if (right) {
        n->right = right->copy(d);
        n->right->setParent(n);
    } else {
        n->right = nullptr;
    }
    return n;
}
}  // namespace QV4
//  -----------------------------------------------------------------------

//  const SparseArrayNode *QV4::SparseArrayNode::nextNode() const
extern "C" Q_DECL_EXPORT
const QV4::SparseArrayNode *ritual_ZNK3QV415SparseArrayNode8nextNodeEv(
    const QV4::SparseArrayNode *self) {
  return self->nextNode();
}

//  SparseArrayNode *QV4::SparseArrayNode::nextNode()
extern "C" Q_DECL_EXPORT
QV4::SparseArrayNode *ritual_ZN3QV415SparseArrayNode8nextNodeEv(
    QV4::SparseArrayNode *self) {
  return self->nextNode();
}

//  const SparseArrayNode *QV4::SparseArrayNode::previousNode() const
extern "C" Q_DECL_EXPORT
const QV4::SparseArrayNode *ritual_ZNK3QV415SparseArrayNode12previousNodeEv(
    const QV4::SparseArrayNode *self) {
  return self->previousNode();
}

//  SparseArrayNode *QV4::SparseArrayNode::previousNode()
extern "C" Q_DECL_EXPORT
QV4::SparseArrayNode *ritual_ZN3QV415SparseArrayNode12previousNodeEv(
    QV4::SparseArrayNode *self) {
  return self->previousNode();
}

//  Color QV4::SparseArrayNode::color() const
extern "C" Q_DECL_EXPORT
QV4::SparseArrayNode::Color ritual_ZNK3QV415SparseArrayNode5colorEv(
    const QV4::SparseArrayNode *self) {
  return self->color();
}

//  void QV4::SparseArrayNode::setColor(Color c)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV415SparseArrayNode8setColorENS0_5ColorE(
    QV4::SparseArrayNode *self,
    QV4::SparseArrayNode::Color c) {
  self->setColor(c);
}

//  SparseArrayNode *QV4::SparseArrayNode::parent() const
extern "C" Q_DECL_EXPORT
QV4::SparseArrayNode *ritual_ZNK3QV415SparseArrayNode6parentEv(
    const QV4::SparseArrayNode *self) {
  return self->parent();
}

//  void QV4::SparseArrayNode::setParent(SparseArrayNode *pp)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV415SparseArrayNode9setParentEPS0_(
    QV4::SparseArrayNode *self,
    QV4::SparseArrayNode *pp) {
  self->setParent(pp);
}

//  uint QV4::SparseArrayNode::key() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK3QV415SparseArrayNode3keyEv(
    const QV4::SparseArrayNode *self) {
  return self->key();
}

//  SparseArrayNode *QV4::SparseArrayNode::copy(SparseArray *d) const
extern "C" Q_DECL_EXPORT
QV4::SparseArrayNode *ritual_ZNK3QV415SparseArrayNode4copyEPNS_11SparseArrayE(
    const QV4::SparseArrayNode *self,
    QV4::SparseArray *d) {
  return self->copy(d);
}

//  SparseArrayNode *QV4::SparseArrayNode::lowerBound(uint key)
extern "C" Q_DECL_EXPORT
QV4::SparseArrayNode *ritual_ZN3QV415SparseArrayNode10lowerBoundEj(
    QV4::SparseArrayNode *self,
    uint key) {
  return self->lowerBound(key);
}

//  SparseArrayNode *QV4::SparseArrayNode::upperBound(uint key)
extern "C" Q_DECL_EXPORT
QV4::SparseArrayNode *ritual_ZN3QV415SparseArrayNode10upperBoundEj(
    QV4::SparseArrayNode *self,
    uint key) {
  return self->upperBound(key);
}

//  QV4::SparseArrayNode::~SparseArrayNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV415SparseArrayNodeD1Ev(QV4::SparseArrayNode *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::SparseArrayNode::SparseArrayNode()
extern "C" Q_DECL_EXPORT
QV4::SparseArrayNode *ritual_ZN3QV415SparseArrayNodeC1Ev() {
  return new QV4::SparseArrayNode();
}

//  QV4::SparseArrayNode::SparseArrayNode(const QV4::SparseArrayNode &other)
extern "C" Q_DECL_EXPORT
QV4::SparseArrayNode *ritual_ZN3QV415SparseArrayNodeC1ERKS0_(
    const QV4::SparseArrayNode *other) {
  return new QV4::SparseArrayNode(*other);
}

//  reads the data member quintptr QV4::SparseArrayNode::p
extern "C" Q_DECL_EXPORT
quintptr ritual_get_3QV415SparseArrayNode1p(QV4::SparseArrayNode *self) {
  return self->p;
}

//  writes the data member quintptr QV4::SparseArrayNode::p
extern "C" Q_DECL_EXPORT
void ritual_set_3QV415SparseArrayNode1p(
    QV4::SparseArrayNode *self,
    quintptr value) {
  self->p = value;
}

//  reads the data member SparseArrayNode * QV4::SparseArrayNode::left
extern "C" Q_DECL_EXPORT
QV4::SparseArrayNode *ritual_get_3QV415SparseArrayNode4left(
    QV4::SparseArrayNode *self) {
  return self->left;
}

//  writes the data member SparseArrayNode * QV4::SparseArrayNode::left
extern "C" Q_DECL_EXPORT
void ritual_set_3QV415SparseArrayNode4left(
    QV4::SparseArrayNode *self,
    QV4::SparseArrayNode *value) {
  self->left = value;
}

//  reads the data member SparseArrayNode * QV4::SparseArrayNode::right
extern "C" Q_DECL_EXPORT
QV4::SparseArrayNode *ritual_get_3QV415SparseArrayNode5right(
    QV4::SparseArrayNode *self) {
  return self->right;
}

//  writes the data member SparseArrayNode * QV4::SparseArrayNode::right
extern "C" Q_DECL_EXPORT
void ritual_set_3QV415SparseArrayNode5right(
    QV4::SparseArrayNode *self,
    QV4::SparseArrayNode *value) {
  self->right = value;
}

//  reads the data member uint QV4::SparseArrayNode::size_left
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV415SparseArrayNode9size_left(QV4::SparseArrayNode *self) {
  return self->size_left;
}

//  writes the data member uint QV4::SparseArrayNode::size_left
extern "C" Q_DECL_EXPORT
void ritual_set_3QV415SparseArrayNode9size_left(
    QV4::SparseArrayNode *self,
    uint value) {
  self->size_left = value;
}

//  reads the data member uint QV4::SparseArrayNode::value
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV415SparseArrayNode5value(QV4::SparseArrayNode *self) {
  return self->value;
}

//  writes the data member uint QV4::SparseArrayNode::value
extern "C" Q_DECL_EXPORT
void ritual_set_3QV415SparseArrayNode5value(
    QV4::SparseArrayNode *self,
    uint value) {
  self->value = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::SparseArrayNode, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_SparseArrayNode() {
  return new QMetaType(QMetaType::fromType<QV4::SparseArrayNode>());
}
