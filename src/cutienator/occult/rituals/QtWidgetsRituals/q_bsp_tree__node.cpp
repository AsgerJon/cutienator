//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qbsptree_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(itemviews)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qbsptree_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QBspTree::Node::Node()
extern "C" Q_DECL_EXPORT
QBspTree::Node *ritual_ZN8QBspTree4NodeC1Ev() {
  return new QBspTree::Node();
}

//  QBspTree::Node::~Node()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QBspTree4NodeD1Ev(QBspTree::Node *self) {
  delete self;
}

#endif  // QT_CONFIG(itemviews)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(itemviews)
#include <QtCore/qlist.h>

//  QBspTree::Node::Node(const QBspTree::Node &other)
extern "C" Q_DECL_EXPORT
QBspTree::Node *ritual_ZN8QBspTree4NodeC1ERKS0_(
    const QBspTree::Node *other) {
  return new QBspTree::Node(*other);
}

//  reads the data member int QBspTree::Node::pos
extern "C" Q_DECL_EXPORT
int ritual_get_8QBspTree4Node3pos(QBspTree::Node *self) {
  return self->pos;
}

//  writes the data member int QBspTree::Node::pos
extern "C" Q_DECL_EXPORT
void ritual_set_8QBspTree4Node3pos(QBspTree::Node *self, int value) {
  self->pos = value;
}

//  reads the data member Type QBspTree::Node::type
extern "C" Q_DECL_EXPORT
QBspTree::Node::Type ritual_get_8QBspTree4Node4type(QBspTree::Node *self) {
  return self->type;
}

//  writes the data member Type QBspTree::Node::type
extern "C" Q_DECL_EXPORT
void ritual_set_8QBspTree4Node4type(
    QBspTree::Node *self,
    QBspTree::Node::Type value) {
  self->type = value;
}

//  QList<QBspTree::Node>::QList()
extern "C" Q_DECL_EXPORT
QList<QBspTree::Node> *ritual_list_make_QBspTree__Node() {
  return new QList<QBspTree::Node>();
}

//  void QList<QBspTree::Node>::append(const QBspTree::Node &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QBspTree__Node(
    QList<QBspTree::Node> *self,
    const QBspTree::Node *element) {
  self->append(*element);
}

//  qsizetype QList<QBspTree::Node>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QBspTree__Node(
    const QList<QBspTree::Node> *self) {
  return self->size();
}

//  const QBspTree::Node &QList<QBspTree::Node>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QBspTree::Node *ritual_list_at_QBspTree__Node(
    const QList<QBspTree::Node> *self,
    long long index) {
  return new QBspTree::Node(self->at(index));
}

//  QList<QBspTree::Node>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QBspTree__Node(QList<QBspTree::Node> *self) {
  delete self;
}

#endif  // QT_CONFIG(itemviews)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(itemviews)

//  the QMetaType of QBspTree::Node, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBspTree_Node() {
  return new QMetaType(QMetaType::fromType<QBspTree::Node>());
}

//  the QMetaType of QList<QBspTree::Node>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QBspTree__Node() {
  return new QMetaType(QMetaType::fromType<QList<QBspTree::Node>>());
}

//  the QMetaSequence of QList<QBspTree::Node>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QBspTree__Node() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QBspTree::Node>>());
}

#endif  // QT_CONFIG(itemviews)
