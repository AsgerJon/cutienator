//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsginternaltextnode_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsginternaltextnode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGInternalTextNode::RecycleBin::RecycleBin()
extern "C" Q_DECL_EXPORT
QSGInternalTextNode::RecycleBin *ritual_ZN19QSGInternalTextNode10RecycleBinC1Ev() {
  return new QSGInternalTextNode::RecycleBin();
}

//  QSGInternalTextNode::RecycleBin::~RecycleBin()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSGInternalTextNode10RecycleBinD1Ev(
    QSGInternalTextNode::RecycleBin *self) {
  delete self;
}

//  QSGVisitableNode
//      *QSGInternalTextNode::RecycleBin::takeNextReusableNode(NodeType type)
extern "C" Q_DECL_EXPORT
QSGVisitableNode *ritual_ZN19QSGInternalTextNode10RecycleBin20takeNextReusableNodeENS0_8NodeTypeE(
    QSGInternalTextNode::RecycleBin *self,
    QSGInternalTextNode::RecycleBin::NodeType type) {
  return self->takeNextReusableNode(type);
}

//  void QSGInternalTextNode::RecycleBin::stopReusing()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSGInternalTextNode10RecycleBin11stopReusingEv(
    QSGInternalTextNode::RecycleBin *self) {
  self->stopReusing();
}

//  const UnusedNode
//      *QSGInternalTextNode::RecycleBin::peekNextReusableNode(NodeType type)
extern "C" Q_DECL_EXPORT
const QSGInternalTextNode::RecycleBin::UnusedNode *ritual_ZN19QSGInternalTextNode10RecycleBin20peekNextReusableNodeENS0_8NodeTypeE(
    QSGInternalTextNode::RecycleBin *self,
    QSGInternalTextNode::RecycleBin::NodeType type) {
  return self->peekNextReusableNode(type);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick/qsgtexture.h>
#include <QtCore/qlist.h>

//  reads the data member qsizetype
//      QSGInternalTextNode::RecycleBin::reusedNodes
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_19QSGInternalTextNode10RecycleBin11reusedNodes(
    QSGInternalTextNode::RecycleBin *self) {
  return self->reusedNodes;
}

//  writes the data member qsizetype
//      QSGInternalTextNode::RecycleBin::reusedNodes
extern "C" Q_DECL_EXPORT
void ritual_set_19QSGInternalTextNode10RecycleBin11reusedNodes(
    QSGInternalTextNode::RecycleBin *self,
    qsizetype value) {
  self->reusedNodes = value;
}

//  reads the data member bool QSGInternalTextNode::RecycleBin::reuseStopped
extern "C" Q_DECL_EXPORT
bool ritual_get_19QSGInternalTextNode10RecycleBin12reuseStopped(
    QSGInternalTextNode::RecycleBin *self) {
  return self->reuseStopped;
}

//  writes the data member bool QSGInternalTextNode::RecycleBin::reuseStopped
extern "C" Q_DECL_EXPORT
void ritual_set_19QSGInternalTextNode10RecycleBin12reuseStopped(
    QSGInternalTextNode::RecycleBin *self,
    bool value) {
  self->reuseStopped = value;
}

//  reads the data member QList<QSGTexture *>
//      QSGInternalTextNode::RecycleBin::unusedTextures
extern "C" Q_DECL_EXPORT
QList<QSGTexture *> *ritual_get_19QSGInternalTextNode10RecycleBin14unusedTextures(
    QSGInternalTextNode::RecycleBin *self) {
  return &self->unusedTextures;
}

//  writes the data member QList<QSGTexture *>
//      QSGInternalTextNode::RecycleBin::unusedTextures
extern "C" Q_DECL_EXPORT
void ritual_set_19QSGInternalTextNode10RecycleBin14unusedTextures(
    QSGInternalTextNode::RecycleBin *self,
    const QList<QSGTexture *> *value) {
  self->unusedTextures = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGInternalTextNode::RecycleBin, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGInternalTextNode_RecycleBin() {
  return new QMetaType(QMetaType::fromType<QSGInternalTextNode::RecycleBin>());
}
