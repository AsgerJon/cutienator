//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicktextedit_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktextedit_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdebug.h>

//  QQuickTextEditPrivate::Node::Node(int startPos, QSGInternalTextNode
//      *node)
extern "C" Q_DECL_EXPORT
QQuickTextEditPrivate::Node *ritual_ZN21QQuickTextEditPrivate4NodeC1EiP19QSGInternalTextNode(
    int startPos,
    QSGInternalTextNode *node) {
  return new QQuickTextEditPrivate::Node(startPos, node);
}

//  QSGInternalTextNode *QQuickTextEditPrivate::Node::textNode() const
extern "C" Q_DECL_EXPORT
QSGInternalTextNode *ritual_ZNK21QQuickTextEditPrivate4Node8textNodeEv(
    const QQuickTextEditPrivate::Node *self) {
  return self->textNode();
}

//  void QQuickTextEditPrivate::Node::moveStartPos(int delta)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTextEditPrivate4Node12moveStartPosEi(
    QQuickTextEditPrivate::Node *self,
    int delta) {
  self->moveStartPos(delta);
}

//  int QQuickTextEditPrivate::Node::startPos() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QQuickTextEditPrivate4Node8startPosEv(
    const QQuickTextEditPrivate::Node *self) {
  return self->startPos();
}

//  void QQuickTextEditPrivate::Node::setDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTextEditPrivate4Node8setDirtyEv(
    QQuickTextEditPrivate::Node *self) {
  self->setDirty();
}

//  bool QQuickTextEditPrivate::Node::dirty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QQuickTextEditPrivate4Node5dirtyEv(
    const QQuickTextEditPrivate::Node *self) {
  return self->dirty();
}

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug operator<<(QDebug a0, const Node &a1)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRKN21QQuickTextEditPrivate4NodeE(
    const QDebug *a0,
    const QQuickTextEditPrivate::Node *a1) {
  return new QDebug(operator<<(*a0, *a1));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

//  QQuickTextEditPrivate::Node::~Node()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTextEditPrivate4NodeD1Ev(
    QQuickTextEditPrivate::Node *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QQuickTextEditPrivate::Node::Node(const QQuickTextEditPrivate::Node
//      &other)
extern "C" Q_DECL_EXPORT
QQuickTextEditPrivate::Node *ritual_ZN21QQuickTextEditPrivate4NodeC1ERKS0_(
    const QQuickTextEditPrivate::Node *other) {
  return new QQuickTextEditPrivate::Node(*other);
}

//  reads the data member QSGInternalTextNode *
//      QQuickTextEditPrivate::Node::m_node
extern "C" Q_DECL_EXPORT
QSGInternalTextNode *ritual_get_21QQuickTextEditPrivate4Node6m_node(
    QQuickTextEditPrivate::Node *self) {
  return self->m_node;
}

//  writes the data member QSGInternalTextNode *
//      QQuickTextEditPrivate::Node::m_node
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate4Node6m_node(
    QQuickTextEditPrivate::Node *self,
    QSGInternalTextNode *value) {
  self->m_node = value;
}

//  reads the data member int QQuickTextEditPrivate::Node::m_startPos
extern "C" Q_DECL_EXPORT
int ritual_get_21QQuickTextEditPrivate4Node10m_startPos(
    QQuickTextEditPrivate::Node *self) {
  return self->m_startPos;
}

//  writes the data member int QQuickTextEditPrivate::Node::m_startPos
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate4Node10m_startPos(
    QQuickTextEditPrivate::Node *self,
    int value) {
  self->m_startPos = value;
}

//  reads the data member bool QQuickTextEditPrivate::Node::m_dirty
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextEditPrivate4Node7m_dirty(
    QQuickTextEditPrivate::Node *self) {
  return self->m_dirty;
}

//  writes the data member bool QQuickTextEditPrivate::Node::m_dirty
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate4Node7m_dirty(
    QQuickTextEditPrivate::Node *self,
    bool value) {
  self->m_dirty = value;
}

//  QList<QQuickTextEditPrivate::Node>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickTextEditPrivate::Node> *ritual_list_make_QQuickTextEditPrivate__Node() {
  return new QList<QQuickTextEditPrivate::Node>();
}

//  void QList<QQuickTextEditPrivate::Node>::append(const
//      QQuickTextEditPrivate::Node &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickTextEditPrivate__Node(
    QList<QQuickTextEditPrivate::Node> *self,
    const QQuickTextEditPrivate::Node *element) {
  self->append(*element);
}

//  qsizetype QList<QQuickTextEditPrivate::Node>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickTextEditPrivate__Node(
    const QList<QQuickTextEditPrivate::Node> *self) {
  return self->size();
}

//  const QQuickTextEditPrivate::Node
//      &QList<QQuickTextEditPrivate::Node>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuickTextEditPrivate::Node *ritual_list_at_QQuickTextEditPrivate__Node(
    const QList<QQuickTextEditPrivate::Node> *self,
    long long index) {
  return new QQuickTextEditPrivate::Node(self->at(index));
}

//  QList<QQuickTextEditPrivate::Node>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickTextEditPrivate__Node(
    QList<QQuickTextEditPrivate::Node> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickTextEditPrivate::Node, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickTextEditPrivate_Node() {
  return new QMetaType(QMetaType::fromType<QQuickTextEditPrivate::Node>());
}

//  the QMetaType of QList<QQuickTextEditPrivate::Node>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickTextEditPrivate__Node() {
  return new QMetaType(QMetaType::fromType<QList<QQuickTextEditPrivate::Node>>());
}

//  the QMetaSequence of QList<QQuickTextEditPrivate::Node>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickTextEditPrivate__Node() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickTextEditPrivate::Node>>());
}
