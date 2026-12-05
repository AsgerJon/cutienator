//  Written by dev_tooling.RitualGenerator from the records of QtQuickTimelin
//  eBlendTrees/6.12.0/QtQuickTimelineBlendTrees/private/qblendtreenode_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtQuickTimelineBlendTrees/QtQuickTimelineBlendTrees>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTimelineBlendTrees/6.12.0/QtQuickTimelineBlendTrees/private/qblendtreenode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  const QMetaObject *QBlendTreeNode::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14QBlendTreeNode10metaObjectEv(
    const QBlendTreeNode *self) {
  return self->metaObject();
}

//  void *QBlendTreeNode::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14QBlendTreeNode11qt_metacastEPKc(
    QBlendTreeNode *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QBlendTreeNode::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QBlendTreeNode11qt_metacallEN11QMetaObject4CallEiPPv(
    QBlendTreeNode *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QBlendTreeNode::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QBlendTreeNode2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QBlendTreeNode::tr(s, c, n));
}

//  void QBlendTreeNode::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBlendTreeNode24qt_qmlMarker_uncreatableEv(
    QBlendTreeNode *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QBlendTreeNode::QBlendTreeNode(QObject *parent)
extern "C" Q_DECL_EXPORT
QBlendTreeNode *ritual_ZN14QBlendTreeNodeC1EP7QObject(QObject *parent) {
  return new QBlendTreeNode(parent);
}

//  const QHash<QQmlProperty, QVariant> &QBlendTreeNode::frameData()
extern "C" Q_DECL_EXPORT
const QHash<QQmlProperty, QVariant> *ritual_ZN14QBlendTreeNode9frameDataEv(
    QBlendTreeNode *self) {
  return &(self->frameData());
}

//  bool QBlendTreeNode::outputEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QBlendTreeNode13outputEnabledEv(
    const QBlendTreeNode *self) {
  return self->outputEnabled();
}

//  void QBlendTreeNode::setOutputEnabled(bool isOutputEnabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBlendTreeNode16setOutputEnabledEb(
    QBlendTreeNode *self,
    bool isOutputEnabled) {
  self->setOutputEnabled(isOutputEnabled);
}

//  void QBlendTreeNode::frameDataChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBlendTreeNode16frameDataChangedEv(QBlendTreeNode *self) {
  self->frameDataChanged();
}

//  void QBlendTreeNode::outputEnabledChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBlendTreeNode20outputEnabledChangedEv(
    QBlendTreeNode *self) {
  self->outputEnabledChanged();
}

//  void QBlendTreeNode::handleFrameDataChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBlendTreeNode22handleFrameDataChangedEv(
    QBlendTreeNode *self) {
  self->handleFrameDataChanged();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool QBlendTreeNode::m_outputEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_14QBlendTreeNode15m_outputEnabled(QBlendTreeNode *self) {
  return self->m_outputEnabled;
}

//  writes the data member bool QBlendTreeNode::m_outputEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_14QBlendTreeNode15m_outputEnabled(
    QBlendTreeNode *self,
    bool value) {
  self->m_outputEnabled = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQml/QtQml>
#include <QtQml/qqmlproperty.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QHash<QQmlProperty, QVariant>
//      QBlendTreeNode::m_frameData
extern "C" Q_DECL_EXPORT
QHash<QQmlProperty, QVariant> *ritual_get_14QBlendTreeNode11m_frameData(
    QBlendTreeNode *self) {
  return &self->m_frameData;
}

//  writes the data member QHash<QQmlProperty, QVariant>
//      QBlendTreeNode::m_frameData
extern "C" Q_DECL_EXPORT
void ritual_set_14QBlendTreeNode11m_frameData(
    QBlendTreeNode *self,
    const QHash<QQmlProperty, QVariant> *value) {
  self->m_frameData = *value;
}
