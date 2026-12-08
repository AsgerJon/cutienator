//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qset.h>
#include <iterator>
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgbatchrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Node *QSGBatchRenderer::Node::parent() const
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Node *ritual_ZNK16QSGBatchRenderer4Node6parentEv(
    const QSGBatchRenderer::Node *self) {
  return self->parent();
}

//  void QSGBatchRenderer::Node::append(Node *child)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer4Node6appendEPS0_(
    QSGBatchRenderer::Node *self,
    QSGBatchRenderer::Node *child) {
  self->append(child);
}

//  void QSGBatchRenderer::Node::remove(Node *child)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer4Node6removeEPS0_(
    QSGBatchRenderer::Node *self,
    QSGBatchRenderer::Node *child) {
  self->remove(child);
}

//  Node *QSGBatchRenderer::Node::firstChild() const
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Node *ritual_ZNK16QSGBatchRenderer4Node10firstChildEv(
    const QSGBatchRenderer::Node *self) {
  return self->firstChild();
}

//  Node *QSGBatchRenderer::Node::sibling() const
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Node *ritual_ZNK16QSGBatchRenderer4Node7siblingEv(
    const QSGBatchRenderer::Node *self) {
  return self->sibling();
}

//  void QSGBatchRenderer::Node::setParent(Node *p)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer4Node9setParentEPS0_(
    QSGBatchRenderer::Node *self,
    QSGBatchRenderer::Node *p) {
  self->setParent(p);
}

//  bool QSGBatchRenderer::Node::hasChild(Node *child) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QSGBatchRenderer4Node8hasChildEPS0_(
    const QSGBatchRenderer::Node *self,
    QSGBatchRenderer::Node *child) {
  return self->hasChild(child);
}

//  QSGNode::NodeType QSGBatchRenderer::Node::type() const
extern "C" Q_DECL_EXPORT
QSGNode::NodeType ritual_ZNK16QSGBatchRenderer4Node4typeEv(
    const QSGBatchRenderer::Node *self) {
  return self->type();
}

//  Element *QSGBatchRenderer::Node::element() const
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Element *ritual_ZNK16QSGBatchRenderer4Node7elementEv(
    const QSGBatchRenderer::Node *self) {
  return self->element();
}

//  RenderNodeElement *QSGBatchRenderer::Node::renderNodeElement() const
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::RenderNodeElement *ritual_ZNK16QSGBatchRenderer4Node17renderNodeElementEv(
    const QSGBatchRenderer::Node *self) {
  return self->renderNodeElement();
}

//  ClipBatchRootInfo *QSGBatchRenderer::Node::clipInfo() const
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::ClipBatchRootInfo *ritual_ZNK16QSGBatchRenderer4Node8clipInfoEv(
    const QSGBatchRenderer::Node *self) {
  return self->clipInfo();
}

//  BatchRootInfo *QSGBatchRenderer::Node::rootInfo() const
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::BatchRootInfo *ritual_ZNK16QSGBatchRenderer4Node8rootInfoEv(
    const QSGBatchRenderer::Node *self) {
  return self->rootInfo();
}

//  QSGBatchRenderer::Node::~Node()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer4NodeD1Ev(QSGBatchRenderer::Node *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGBatchRenderer::Node::Node()
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Node *ritual_ZN16QSGBatchRenderer4NodeC1Ev() {
  return new QSGBatchRenderer::Node();
}

//  QSGBatchRenderer::Node::Node(const QSGBatchRenderer::Node &other)
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Node *ritual_ZN16QSGBatchRenderer4NodeC1ERKS0_(
    const QSGBatchRenderer::Node *other) {
  return new QSGBatchRenderer::Node(*other);
}

//  reads the data member QSGNode * QSGBatchRenderer::Node::sgNode
extern "C" Q_DECL_EXPORT
QSGNode *ritual_get_16QSGBatchRenderer4Node6sgNode(
    QSGBatchRenderer::Node *self) {
  return self->sgNode;
}

//  writes the data member QSGNode * QSGBatchRenderer::Node::sgNode
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer4Node6sgNode(
    QSGBatchRenderer::Node *self,
    QSGNode *value) {
  self->sgNode = value;
}

//  reads the data member void * QSGBatchRenderer::Node::data
extern "C" Q_DECL_EXPORT
void *ritual_get_16QSGBatchRenderer4Node4data(QSGBatchRenderer::Node *self) {
  return self->data;
}

//  writes the data member void * QSGBatchRenderer::Node::data
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer4Node4data(
    QSGBatchRenderer::Node *self,
    void *value) {
  self->data = value;
}

//  reads the data member Node * QSGBatchRenderer::Node::m_parent
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Node *ritual_get_16QSGBatchRenderer4Node8m_parent(
    QSGBatchRenderer::Node *self) {
  return self->m_parent;
}

//  writes the data member Node * QSGBatchRenderer::Node::m_parent
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer4Node8m_parent(
    QSGBatchRenderer::Node *self,
    QSGBatchRenderer::Node *value) {
  self->m_parent = value;
}

//  reads the data member Node * QSGBatchRenderer::Node::m_child
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Node *ritual_get_16QSGBatchRenderer4Node7m_child(
    QSGBatchRenderer::Node *self) {
  return self->m_child;
}

//  writes the data member Node * QSGBatchRenderer::Node::m_child
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer4Node7m_child(
    QSGBatchRenderer::Node *self,
    QSGBatchRenderer::Node *value) {
  self->m_child = value;
}

//  reads the data member Node * QSGBatchRenderer::Node::m_next
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Node *ritual_get_16QSGBatchRenderer4Node6m_next(
    QSGBatchRenderer::Node *self) {
  return self->m_next;
}

//  writes the data member Node * QSGBatchRenderer::Node::m_next
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer4Node6m_next(
    QSGBatchRenderer::Node *self,
    QSGBatchRenderer::Node *value) {
  self->m_next = value;
}

//  reads the data member Node * QSGBatchRenderer::Node::m_prev
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Node *ritual_get_16QSGBatchRenderer4Node6m_prev(
    QSGBatchRenderer::Node *self) {
  return self->m_prev;
}

//  writes the data member Node * QSGBatchRenderer::Node::m_prev
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer4Node6m_prev(
    QSGBatchRenderer::Node *self,
    QSGBatchRenderer::Node *value) {
  self->m_prev = value;
}

//  reads the data member QSGNode::DirtyState
//      QSGBatchRenderer::Node::dirtyState
extern "C" Q_DECL_EXPORT
int ritual_get_16QSGBatchRenderer4Node10dirtyState(
    QSGBatchRenderer::Node *self) {
  return static_cast<int>(self->dirtyState.toInt());
}

//  writes the data member QSGNode::DirtyState
//      QSGBatchRenderer::Node::dirtyState
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer4Node10dirtyState(
    QSGBatchRenderer::Node *self,
    int value) {
  self->dirtyState = QFlags<QSGNode::DirtyStateBit>::fromInt(value);
}

//  reads the data member uint QSGBatchRenderer::Node::isOpaque
extern "C" Q_DECL_EXPORT
uint ritual_get_16QSGBatchRenderer4Node8isOpaque(
    QSGBatchRenderer::Node *self) {
  return self->isOpaque;
}

//  writes the data member uint QSGBatchRenderer::Node::isOpaque
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer4Node8isOpaque(
    QSGBatchRenderer::Node *self,
    uint value) {
  self->isOpaque = value;
}

//  reads the data member uint QSGBatchRenderer::Node::isBatchRoot
extern "C" Q_DECL_EXPORT
uint ritual_get_16QSGBatchRenderer4Node11isBatchRoot(
    QSGBatchRenderer::Node *self) {
  return self->isBatchRoot;
}

//  writes the data member uint QSGBatchRenderer::Node::isBatchRoot
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer4Node11isBatchRoot(
    QSGBatchRenderer::Node *self,
    uint value) {
  self->isBatchRoot = value;
}

//  reads the data member uint QSGBatchRenderer::Node::becameBatchRoot
extern "C" Q_DECL_EXPORT
uint ritual_get_16QSGBatchRenderer4Node15becameBatchRoot(
    QSGBatchRenderer::Node *self) {
  return self->becameBatchRoot;
}

//  writes the data member uint QSGBatchRenderer::Node::becameBatchRoot
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer4Node15becameBatchRoot(
    QSGBatchRenderer::Node *self,
    uint value) {
  self->becameBatchRoot = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSet<QSGBatchRenderer::Node *>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QSGBatchRenderer::Node *> *ritual_qset_make_QSGBatchRenderer__Node_ptr() {
  return new QSet<QSGBatchRenderer::Node *>();
}

//  void QSet<QSGBatchRenderer::Node *>::insert(const QSGBatchRenderer::Node
//      * &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QSGBatchRenderer__Node_ptr(
    QSet<QSGBatchRenderer::Node *> *self,
    QSGBatchRenderer::Node *element) {
  self->insert(element);
}

//  qsizetype QSet<QSGBatchRenderer::Node *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QSGBatchRenderer__Node_ptr(
    const QSet<QSGBatchRenderer::Node *> *self) {
  return self->size();
}

//  const QSGBatchRenderer::Node * &QSet<QSGBatchRenderer::Node
//      *>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Node *ritual_qset_at_QSGBatchRenderer__Node_ptr(
    const QSet<QSGBatchRenderer::Node *> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<QSGBatchRenderer::Node *>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QSGBatchRenderer__Node_ptr(
    QSet<QSGBatchRenderer::Node *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGBatchRenderer::Node, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGBatchRenderer_Node() {
  return new QMetaType(QMetaType::fromType<QSGBatchRenderer::Node>());
}

//  the QMetaType of QSet<QSGBatchRenderer::Node *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QSGBatchRenderer__Node_ptr() {
  return new QMetaType(QMetaType::fromType<QSet<QSGBatchRenderer::Node *>>());
}

//  the QMetaSequence of QSet<QSGBatchRenderer::Node *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QSGBatchRenderer__Node_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QSGBatchRenderer::Node *>>());
}
