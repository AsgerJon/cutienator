//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qsgnode.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qset.h>
#include <iterator>
#include <QtQuick/QtQuick>
#include <QtQuick/qsgnode.h>
#include <cstring>

//  A QSGNode that Python can take functions over in. Every QSGNode
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQSGNodeCall0)(const void *, int *);
typedef void (*CuteQSGNodeCall1)(const void *, int *);
class CuteQSGNode : public QSGNode {
public:
  using QSGNode::QSGNode;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK7QSGNode16isSubtreeBlockedEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QSGNode10preprocessEv")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  bool QSGNode::isSubtreeBlocked() const
  bool isSubtreeBlocked() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSGNodeCall0 call = reinterpret_cast<CuteQSGNodeCall0>(taken[0]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSGNode::isSubtreeBlocked();
  }

  //  void QSGNode::preprocess()
  void preprocess() override {
    if (taken[1]) {
      int handled = 0;
      CuteQSGNodeCall1 call = reinterpret_cast<CuteQSGNodeCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QSGNode::preprocess();
  }
};

//  QSGNode::QSGNode()
extern "C" Q_DECL_EXPORT
QSGNode *ritual_ZN7QSGNodeC1Ev() {
  return new CuteQSGNode();
}

//  QSGNode::~QSGNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSGNodeD1Ev(QSGNode *self) {
  delete self;
}

//  QSGNode *QSGNode::parent() const
extern "C" Q_DECL_EXPORT
QSGNode *ritual_ZNK7QSGNode6parentEv(const QSGNode *self) {
  return self->parent();
}

//  void QSGNode::removeChildNode(QSGNode *node)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSGNode15removeChildNodeEPS_(QSGNode *self, QSGNode *node) {
  self->removeChildNode(node);
}

//  void QSGNode::removeAllChildNodes()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSGNode19removeAllChildNodesEv(QSGNode *self) {
  self->removeAllChildNodes();
}

//  void QSGNode::prependChildNode(QSGNode *node)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSGNode16prependChildNodeEPS_(QSGNode *self, QSGNode *node) {
  self->prependChildNode(node);
}

//  void QSGNode::appendChildNode(QSGNode *node)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSGNode15appendChildNodeEPS_(QSGNode *self, QSGNode *node) {
  self->appendChildNode(node);
}

//  void QSGNode::insertChildNodeBefore(QSGNode *node, QSGNode *before)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSGNode21insertChildNodeBeforeEPS_S0_(
    QSGNode *self,
    QSGNode *node,
    QSGNode *before) {
  self->insertChildNodeBefore(node, before);
}

//  void QSGNode::insertChildNodeAfter(QSGNode *node, QSGNode *after)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSGNode20insertChildNodeAfterEPS_S0_(
    QSGNode *self,
    QSGNode *node,
    QSGNode *after) {
  self->insertChildNodeAfter(node, after);
}

//  void QSGNode::reparentChildNodesTo(QSGNode *newParent)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSGNode20reparentChildNodesToEPS_(
    QSGNode *self,
    QSGNode *newParent) {
  self->reparentChildNodesTo(newParent);
}

//  int QSGNode::childCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QSGNode10childCountEv(const QSGNode *self) {
  return self->childCount();
}

//  QSGNode *QSGNode::childAtIndex(int i) const
extern "C" Q_DECL_EXPORT
QSGNode *ritual_ZNK7QSGNode12childAtIndexEi(const QSGNode *self, int i) {
  return self->childAtIndex(i);
}

//  QSGNode *QSGNode::firstChild() const
extern "C" Q_DECL_EXPORT
QSGNode *ritual_ZNK7QSGNode10firstChildEv(const QSGNode *self) {
  return self->firstChild();
}

//  QSGNode *QSGNode::lastChild() const
extern "C" Q_DECL_EXPORT
QSGNode *ritual_ZNK7QSGNode9lastChildEv(const QSGNode *self) {
  return self->lastChild();
}

//  QSGNode *QSGNode::nextSibling() const
extern "C" Q_DECL_EXPORT
QSGNode *ritual_ZNK7QSGNode11nextSiblingEv(const QSGNode *self) {
  return self->nextSibling();
}

//  QSGNode *QSGNode::previousSibling() const
extern "C" Q_DECL_EXPORT
QSGNode *ritual_ZNK7QSGNode15previousSiblingEv(const QSGNode *self) {
  return self->previousSibling();
}

//  NodeType QSGNode::type() const
extern "C" Q_DECL_EXPORT
QSGNode::NodeType ritual_ZNK7QSGNode4typeEv(const QSGNode *self) {
  return self->type();
}

//  void QSGNode::clearDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSGNode10clearDirtyEv(QSGNode *self) {
  self->clearDirty();
}

//  void QSGNode::markDirty(DirtyState bits)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSGNode9markDirtyE6QFlagsINS_13DirtyStateBitEE(
    QSGNode *self,
    int bits) {
  self->markDirty(QFlags<QSGNode::DirtyStateBit>::fromInt(bits));
}

//  DirtyState QSGNode::dirtyState() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QSGNode10dirtyStateEv(const QSGNode *self) {
  return static_cast<int>(self->dirtyState().toInt());
}

//  bool QSGNode::isSubtreeBlocked() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QSGNode16isSubtreeBlockedEv(const QSGNode *self) {
  return self->isSubtreeBlocked();
}

//  Flags QSGNode::flags() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QSGNode5flagsEv(const QSGNode *self) {
  return static_cast<int>(self->flags().toInt());
}

//  void QSGNode::setFlag(Flag a0, bool a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSGNode7setFlagENS_4FlagEb(
    QSGNode *self,
    QSGNode::Flag a0,
    bool a1) {
  self->setFlag(a0, a1);
}

//  void QSGNode::setFlags(Flags a0, bool a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSGNode8setFlagsE6QFlagsINS_4FlagEEb(
    QSGNode *self,
    int a0,
    bool a1) {
  self->setFlags(QFlags<QSGNode::Flag>::fromInt(a0), a1);
}

//  void QSGNode::preprocess()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSGNode10preprocessEv(QSGNode *self) {
  self->preprocess();
}

//  QSGNode::QSGNode(NodeType type)
extern "C" Q_DECL_EXPORT
QSGNode *ritual_ZN7QSGNodeC1ENS_8NodeTypeE(QSGNode::NodeType type) {
  return new CuteQSGNode(type);
}

//  QSGNode::QSGNode(QSGNodePrivate &dd, NodeType type)
extern "C" Q_DECL_EXPORT
QSGNode *ritual_ZN7QSGNodeC1ER14QSGNodePrivateNS_8NodeTypeE(
    QSGNodePrivate *dd,
    QSGNode::NodeType type) {
  return new CuteQSGNode(*dd, type);
}

//  void QSGNode::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSGNode4initEv(QSGNode *self) {
  self->init();
}

//  void QSGNode::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSGNode7destroyEv(QSGNode *self) {
  self->destroy();
}

//  a Python function taken by a CuteQSGNode, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSGNode(QSGNode *self, const char *key, void *call) {
  return static_cast<CuteQSGNode *>(self)->take(key, call);
}

//  bool QSGNode::isSubtreeBlocked() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK7QSGNode16isSubtreeBlockedEv(const QSGNode *self) {
  return self->QSGNode::isSubtreeBlocked();
}

//  void QSGNode::preprocess()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QSGNode10preprocessEv(QSGNode *self) {
  self->QSGNode::preprocess();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member QSGNode * QSGNode::m_parent
extern "C" Q_DECL_EXPORT
QSGNode *ritual_get_7QSGNode8m_parent(QSGNode *self) {
  return self->m_parent;
}

//  writes the data member QSGNode * QSGNode::m_parent
extern "C" Q_DECL_EXPORT
void ritual_set_7QSGNode8m_parent(QSGNode *self, QSGNode *value) {
  self->m_parent = value;
}

//  reads the data member NodeType QSGNode::m_type
extern "C" Q_DECL_EXPORT
QSGNode::NodeType ritual_get_7QSGNode6m_type(QSGNode *self) {
  return self->m_type;
}

//  writes the data member NodeType QSGNode::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_7QSGNode6m_type(QSGNode *self, QSGNode::NodeType value) {
  self->m_type = value;
}

//  reads the data member QSGNode * QSGNode::m_firstChild
extern "C" Q_DECL_EXPORT
QSGNode *ritual_get_7QSGNode12m_firstChild(QSGNode *self) {
  return self->m_firstChild;
}

//  writes the data member QSGNode * QSGNode::m_firstChild
extern "C" Q_DECL_EXPORT
void ritual_set_7QSGNode12m_firstChild(QSGNode *self, QSGNode *value) {
  self->m_firstChild = value;
}

//  reads the data member QSGNode * QSGNode::m_lastChild
extern "C" Q_DECL_EXPORT
QSGNode *ritual_get_7QSGNode11m_lastChild(QSGNode *self) {
  return self->m_lastChild;
}

//  writes the data member QSGNode * QSGNode::m_lastChild
extern "C" Q_DECL_EXPORT
void ritual_set_7QSGNode11m_lastChild(QSGNode *self, QSGNode *value) {
  self->m_lastChild = value;
}

//  reads the data member QSGNode * QSGNode::m_nextSibling
extern "C" Q_DECL_EXPORT
QSGNode *ritual_get_7QSGNode13m_nextSibling(QSGNode *self) {
  return self->m_nextSibling;
}

//  writes the data member QSGNode * QSGNode::m_nextSibling
extern "C" Q_DECL_EXPORT
void ritual_set_7QSGNode13m_nextSibling(QSGNode *self, QSGNode *value) {
  self->m_nextSibling = value;
}

//  reads the data member QSGNode * QSGNode::m_previousSibling
extern "C" Q_DECL_EXPORT
QSGNode *ritual_get_7QSGNode17m_previousSibling(QSGNode *self) {
  return self->m_previousSibling;
}

//  writes the data member QSGNode * QSGNode::m_previousSibling
extern "C" Q_DECL_EXPORT
void ritual_set_7QSGNode17m_previousSibling(QSGNode *self, QSGNode *value) {
  self->m_previousSibling = value;
}

//  reads the data member int QSGNode::m_subtreeRenderableCount
extern "C" Q_DECL_EXPORT
int ritual_get_7QSGNode24m_subtreeRenderableCount(QSGNode *self) {
  return self->m_subtreeRenderableCount;
}

//  writes the data member int QSGNode::m_subtreeRenderableCount
extern "C" Q_DECL_EXPORT
void ritual_set_7QSGNode24m_subtreeRenderableCount(
    QSGNode *self,
    int value) {
  self->m_subtreeRenderableCount = value;
}

//  reads the data member Flags QSGNode::m_nodeFlags
extern "C" Q_DECL_EXPORT
int ritual_get_7QSGNode11m_nodeFlags(QSGNode *self) {
  return static_cast<int>(self->m_nodeFlags.toInt());
}

//  writes the data member Flags QSGNode::m_nodeFlags
extern "C" Q_DECL_EXPORT
void ritual_set_7QSGNode11m_nodeFlags(QSGNode *self, int value) {
  self->m_nodeFlags = QFlags<QSGNode::Flag>::fromInt(value);
}

//  QList<QSGNode *>::QList()
extern "C" Q_DECL_EXPORT
QList<QSGNode *> *ritual_list_make_QSGNode_ptr() {
  return new QList<QSGNode *>();
}

//  void QList<QSGNode *>::append(const QSGNode * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSGNode_ptr(QList<QSGNode *> *self, QSGNode *element) {
  self->append(element);
}

//  qsizetype QList<QSGNode *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSGNode_ptr(const QList<QSGNode *> *self) {
  return self->size();
}

//  const QSGNode * &QList<QSGNode *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSGNode *ritual_list_at_QSGNode_ptr(
    const QList<QSGNode *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QSGNode *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSGNode_ptr(QList<QSGNode *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSet<QSGNode *>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QSGNode *> *ritual_qset_make_QSGNode_ptr() {
  return new QSet<QSGNode *>();
}

//  void QSet<QSGNode *>::insert(const QSGNode * &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QSGNode_ptr(QSet<QSGNode *> *self, QSGNode *element) {
  self->insert(element);
}

//  qsizetype QSet<QSGNode *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QSGNode_ptr(const QSet<QSGNode *> *self) {
  return self->size();
}

//  const QSGNode * &QSet<QSGNode *>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QSGNode *ritual_qset_at_QSGNode_ptr(
    const QSet<QSGNode *> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<QSGNode *>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QSGNode_ptr(QSet<QSGNode *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGNode, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGNode() {
  return new QMetaType(QMetaType::fromType<QSGNode>());
}

//  the QMetaType of QSet<QSGNode *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QSGNode_ptr() {
  return new QMetaType(QMetaType::fromType<QSet<QSGNode *>>());
}

//  the QMetaSequence of QSet<QSGNode *>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QSGNode_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QSGNode *>>());
}

//  the QMetaType of QList<QSGNode *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSGNode_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QSGNode *>>());
}

//  the QMetaSequence of QList<QSGNode *>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSGNode_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSGNode *>>());
}
