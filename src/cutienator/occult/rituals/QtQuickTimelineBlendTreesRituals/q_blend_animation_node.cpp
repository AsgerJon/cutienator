//  Written by dev_tooling.RitualGenerator from the records of QtQuickTimelin
//  eBlendTrees/6.12.0/QtQuickTimelineBlendTrees/private/qblendanimationnode_
//  p.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtQuickTimelineBlendTrees/QtQuickTimelineBlendTrees>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTimelineBlendTrees/6.12.0/QtQuickTimelineBlendTrees/private/qblendanimationnode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  const QMetaObject *QBlendAnimationNode::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19QBlendAnimationNode10metaObjectEv(
    const QBlendAnimationNode *self) {
  return self->metaObject();
}

//  void *QBlendAnimationNode::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19QBlendAnimationNode11qt_metacastEPKc(
    QBlendAnimationNode *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QBlendAnimationNode::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QBlendAnimationNode11qt_metacallEN11QMetaObject4CallEiPPv(
    QBlendAnimationNode *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QBlendAnimationNode::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19QBlendAnimationNode2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QBlendAnimationNode::tr(s, c, n));
}

//  QBlendAnimationNode::QBlendAnimationNode(QObject *parent)
extern "C" Q_DECL_EXPORT
QBlendAnimationNode *ritual_ZN19QBlendAnimationNodeC1EP7QObject(
    QObject *parent) {
  return new QBlendAnimationNode(parent);
}

//  QBlendTreeNode *QBlendAnimationNode::source1() const
extern "C" Q_DECL_EXPORT
QBlendTreeNode *ritual_ZNK19QBlendAnimationNode7source1Ev(
    const QBlendAnimationNode *self) {
  return self->source1();
}

//  void QBlendAnimationNode::setSource1(QBlendTreeNode *newSource1)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QBlendAnimationNode10setSource1EP14QBlendTreeNode(
    QBlendAnimationNode *self,
    QBlendTreeNode *newSource1) {
  self->setSource1(newSource1);
}

//  QBlendTreeNode *QBlendAnimationNode::source2() const
extern "C" Q_DECL_EXPORT
QBlendTreeNode *ritual_ZNK19QBlendAnimationNode7source2Ev(
    const QBlendAnimationNode *self) {
  return self->source2();
}

//  void QBlendAnimationNode::setSource2(QBlendTreeNode *newSource2)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QBlendAnimationNode10setSource2EP14QBlendTreeNode(
    QBlendAnimationNode *self,
    QBlendTreeNode *newSource2) {
  self->setSource2(newSource2);
}

//  qreal QBlendAnimationNode::weight() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK19QBlendAnimationNode6weightEv(
    const QBlendAnimationNode *self) {
  return self->weight();
}

//  void QBlendAnimationNode::setWeight(qreal newWeight)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QBlendAnimationNode9setWeightEd(
    QBlendAnimationNode *self,
    qreal newWeight) {
  self->setWeight(newWeight);
}

//  void QBlendAnimationNode::handleInputFrameDataChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QBlendAnimationNode27handleInputFrameDataChangedEv(
    QBlendAnimationNode *self) {
  self->handleInputFrameDataChanged();
}

//  void QBlendAnimationNode::source1Changed()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QBlendAnimationNode14source1ChangedEv(
    QBlendAnimationNode *self) {
  self->source1Changed();
}

//  void QBlendAnimationNode::source2Changed()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QBlendAnimationNode14source2ChangedEv(
    QBlendAnimationNode *self) {
  self->source2Changed();
}

//  void QBlendAnimationNode::weightChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QBlendAnimationNode13weightChangedEv(
    QBlendAnimationNode *self) {
  self->weightChanged();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qobjectdefs.h>

//  reads the data member QBlendTreeNode * QBlendAnimationNode::m_source1
extern "C" Q_DECL_EXPORT
QBlendTreeNode *ritual_get_19QBlendAnimationNode9m_source1(
    QBlendAnimationNode *self) {
  return self->m_source1;
}

//  writes the data member QBlendTreeNode * QBlendAnimationNode::m_source1
extern "C" Q_DECL_EXPORT
void ritual_set_19QBlendAnimationNode9m_source1(
    QBlendAnimationNode *self,
    QBlendTreeNode *value) {
  self->m_source1 = value;
}

//  reads the data member QBlendTreeNode * QBlendAnimationNode::m_source2
extern "C" Q_DECL_EXPORT
QBlendTreeNode *ritual_get_19QBlendAnimationNode9m_source2(
    QBlendAnimationNode *self) {
  return self->m_source2;
}

//  writes the data member QBlendTreeNode * QBlendAnimationNode::m_source2
extern "C" Q_DECL_EXPORT
void ritual_set_19QBlendAnimationNode9m_source2(
    QBlendAnimationNode *self,
    QBlendTreeNode *value) {
  self->m_source2 = value;
}

//  reads the data member qreal QBlendAnimationNode::m_weight
extern "C" Q_DECL_EXPORT
qreal ritual_get_19QBlendAnimationNode8m_weight(QBlendAnimationNode *self) {
  return self->m_weight;
}

//  writes the data member qreal QBlendAnimationNode::m_weight
extern "C" Q_DECL_EXPORT
void ritual_set_19QBlendAnimationNode8m_weight(
    QBlendAnimationNode *self,
    qreal value) {
  self->m_weight = value;
}

//  reads the data member QMetaObject::Connection
//      QBlendAnimationNode::m_source1OutputConnection
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_19QBlendAnimationNode25m_source1OutputConnection(
    QBlendAnimationNode *self) {
  return &self->m_source1OutputConnection;
}

//  writes the data member QMetaObject::Connection
//      QBlendAnimationNode::m_source1OutputConnection
extern "C" Q_DECL_EXPORT
void ritual_set_19QBlendAnimationNode25m_source1OutputConnection(
    QBlendAnimationNode *self,
    const QMetaObject::Connection *value) {
  self->m_source1OutputConnection = *value;
}

//  reads the data member QMetaObject::Connection
//      QBlendAnimationNode::m_source2OutputConnection
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_19QBlendAnimationNode25m_source2OutputConnection(
    QBlendAnimationNode *self) {
  return &self->m_source2OutputConnection;
}

//  writes the data member QMetaObject::Connection
//      QBlendAnimationNode::m_source2OutputConnection
extern "C" Q_DECL_EXPORT
void ritual_set_19QBlendAnimationNode25m_source2OutputConnection(
    QBlendAnimationNode *self,
    const QMetaObject::Connection *value) {
  self->m_source2OutputConnection = *value;
}

//  reads the data member QMetaObject::Connection
//      QBlendAnimationNode::m_source1DestroyedConnection
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_19QBlendAnimationNode28m_source1DestroyedConnection(
    QBlendAnimationNode *self) {
  return &self->m_source1DestroyedConnection;
}

//  writes the data member QMetaObject::Connection
//      QBlendAnimationNode::m_source1DestroyedConnection
extern "C" Q_DECL_EXPORT
void ritual_set_19QBlendAnimationNode28m_source1DestroyedConnection(
    QBlendAnimationNode *self,
    const QMetaObject::Connection *value) {
  self->m_source1DestroyedConnection = *value;
}

//  reads the data member QMetaObject::Connection
//      QBlendAnimationNode::m_source2DestroyedConnection
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_19QBlendAnimationNode28m_source2DestroyedConnection(
    QBlendAnimationNode *self) {
  return &self->m_source2DestroyedConnection;
}

//  writes the data member QMetaObject::Connection
//      QBlendAnimationNode::m_source2DestroyedConnection
extern "C" Q_DECL_EXPORT
void ritual_set_19QBlendAnimationNode28m_source2DestroyedConnection(
    QBlendAnimationNode *self,
    const QMetaObject::Connection *value) {
  self->m_source2DestroyedConnection = *value;
}
