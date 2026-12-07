//  Written by dev_tooling.RitualGenerator from the records of QtQuickParticl
//  es/6.12.0/QtQuickParticles/private/qquickparticlesystem_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuickParticles/private/qtquickparticlesglobal_p.h>
#include <QtQuickParticles/QtQuickParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickParticles/private/qquickparticlesystem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickParticleDataHeapNode::~QQuickParticleDataHeapNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickParticleDataHeapNodeD1Ev(
    QQuickParticleDataHeapNode *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QQuickParticleDataHeapNode::QQuickParticleDataHeapNode()
extern "C" Q_DECL_EXPORT
QQuickParticleDataHeapNode *ritual_ZN26QQuickParticleDataHeapNodeC1Ev() {
  return new QQuickParticleDataHeapNode();
}

//  QQuickParticleDataHeapNode::QQuickParticleDataHeapNode(const
//      QQuickParticleDataHeapNode &other)
extern "C" Q_DECL_EXPORT
QQuickParticleDataHeapNode *ritual_ZN26QQuickParticleDataHeapNodeC1ERKS_(
    const QQuickParticleDataHeapNode *other) {
  return new QQuickParticleDataHeapNode(*other);
}

//  reads the data member int QQuickParticleDataHeapNode::time
extern "C" Q_DECL_EXPORT
int ritual_get_26QQuickParticleDataHeapNode4time(
    QQuickParticleDataHeapNode *self) {
  return self->time;
}

//  writes the data member int QQuickParticleDataHeapNode::time
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickParticleDataHeapNode4time(
    QQuickParticleDataHeapNode *self,
    int value) {
  self->time = value;
}

//  QList<QQuickParticleDataHeapNode>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickParticleDataHeapNode> *ritual_list_make_QQuickParticleDataHeapNode() {
  return new QList<QQuickParticleDataHeapNode>();
}

//  void QList<QQuickParticleDataHeapNode>::append(const
//      QQuickParticleDataHeapNode &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickParticleDataHeapNode(
    QList<QQuickParticleDataHeapNode> *self,
    const QQuickParticleDataHeapNode *element) {
  self->append(*element);
}

//  qsizetype QList<QQuickParticleDataHeapNode>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickParticleDataHeapNode(
    const QList<QQuickParticleDataHeapNode> *self) {
  return self->size();
}

//  const QQuickParticleDataHeapNode
//      &QList<QQuickParticleDataHeapNode>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuickParticleDataHeapNode *ritual_list_at_QQuickParticleDataHeapNode(
    const QList<QQuickParticleDataHeapNode> *self,
    long long index) {
  return new QQuickParticleDataHeapNode(self->at(index));
}

//  QList<QQuickParticleDataHeapNode>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickParticleDataHeapNode(
    QList<QQuickParticleDataHeapNode> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QSet<QQuickParticleData *>
//      QQuickParticleDataHeapNode::data
extern "C" Q_DECL_EXPORT
QSet<QQuickParticleData *> *ritual_get_26QQuickParticleDataHeapNode4data(
    QQuickParticleDataHeapNode *self) {
  return &self->data;
}

//  writes the data member QSet<QQuickParticleData *>
//      QQuickParticleDataHeapNode::data
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickParticleDataHeapNode4data(
    QQuickParticleDataHeapNode *self,
    const QSet<QQuickParticleData *> *value) {
  self->data = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickParticleDataHeapNode, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickParticleDataHeapNode() {
  return new QMetaType(QMetaType::fromType<QQuickParticleDataHeapNode>());
}

//  the QMetaType of QList<QQuickParticleDataHeapNode>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickParticleDataHeapNode() {
  return new QMetaType(QMetaType::fromType<QList<QQuickParticleDataHeapNode>>());
}

//  the QMetaSequence of QList<QQuickParticleDataHeapNode>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickParticleDataHeapNode() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickParticleDataHeapNode>>());
}
