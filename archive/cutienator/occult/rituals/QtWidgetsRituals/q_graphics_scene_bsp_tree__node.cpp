//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qgraphicsscene_bsp_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qgraphicsscene_bsp_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGraphicsSceneBspTree::Node::~Node()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGraphicsSceneBspTree4NodeD1Ev(
    QGraphicsSceneBspTree::Node *self) {
  delete self;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtCore/qlist.h>

//  QGraphicsSceneBspTree::Node::Node()
extern "C" Q_DECL_EXPORT
QGraphicsSceneBspTree::Node *ritual_ZN21QGraphicsSceneBspTree4NodeC1Ev() {
  return new QGraphicsSceneBspTree::Node();
}

//  QGraphicsSceneBspTree::Node::Node(const QGraphicsSceneBspTree::Node
//      &other)
extern "C" Q_DECL_EXPORT
QGraphicsSceneBspTree::Node *ritual_ZN21QGraphicsSceneBspTree4NodeC1ERKS0_(
    const QGraphicsSceneBspTree::Node *other) {
  return new QGraphicsSceneBspTree::Node(*other);
}

//  reads the data member Type QGraphicsSceneBspTree::Node::type
extern "C" Q_DECL_EXPORT
QGraphicsSceneBspTree::Node::Type ritual_get_21QGraphicsSceneBspTree4Node4type(
    QGraphicsSceneBspTree::Node *self) {
  return self->type;
}

//  writes the data member Type QGraphicsSceneBspTree::Node::type
extern "C" Q_DECL_EXPORT
void ritual_set_21QGraphicsSceneBspTree4Node4type(
    QGraphicsSceneBspTree::Node *self,
    QGraphicsSceneBspTree::Node::Type value) {
  self->type = value;
}

//  QList<QGraphicsSceneBspTree::Node>::QList()
extern "C" Q_DECL_EXPORT
QList<QGraphicsSceneBspTree::Node> *ritual_list_make_QGraphicsSceneBspTree__Node() {
  return new QList<QGraphicsSceneBspTree::Node>();
}

//  void QList<QGraphicsSceneBspTree::Node>::append(const
//      QGraphicsSceneBspTree::Node &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QGraphicsSceneBspTree__Node(
    QList<QGraphicsSceneBspTree::Node> *self,
    const QGraphicsSceneBspTree::Node *element) {
  self->append(*element);
}

//  qsizetype QList<QGraphicsSceneBspTree::Node>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QGraphicsSceneBspTree__Node(
    const QList<QGraphicsSceneBspTree::Node> *self) {
  return self->size();
}

//  const QGraphicsSceneBspTree::Node
//      &QList<QGraphicsSceneBspTree::Node>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QGraphicsSceneBspTree::Node *ritual_list_at_QGraphicsSceneBspTree__Node(
    const QList<QGraphicsSceneBspTree::Node> *self,
    long long index) {
  return new QGraphicsSceneBspTree::Node(self->at(index));
}

//  QList<QGraphicsSceneBspTree::Node>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QGraphicsSceneBspTree__Node(
    QList<QGraphicsSceneBspTree::Node> *self) {
  delete self;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  the QMetaType of QGraphicsSceneBspTree::Node, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGraphicsSceneBspTree_Node() {
  return new QMetaType(QMetaType::fromType<QGraphicsSceneBspTree::Node>());
}

//  the QMetaType of QList<QGraphicsSceneBspTree::Node>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QGraphicsSceneBspTree__Node() {
  return new QMetaType(QMetaType::fromType<QList<QGraphicsSceneBspTree::Node>>());
}

//  the QMetaSequence of QList<QGraphicsSceneBspTree::Node>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QGraphicsSceneBspTree__Node() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QGraphicsSceneBspTree::Node>>());
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
