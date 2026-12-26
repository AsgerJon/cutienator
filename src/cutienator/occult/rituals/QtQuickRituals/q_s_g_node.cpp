//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qsgnode.h, Qt 6.12.0. Edited by hand on 2026-12-22 (the ledger's
//  P215): the Cute++ class tells Python of its end, and the rituals of the
//  children of a node pass over a 'CuteSceneMark'; see cute_scene_ends.cpp.
//  Edited by hand on 2026-12-23 (the ledger's P247):
//  ritual_cute_node_is_named; see bin/dev_tooling/by_hand.txt.
//  Edited by hand on 2026-12-26 (the ledger's P343): the types a QDebug asks.
#include <QtCore/qset.h>
#include <iterator>
#include <QtQuick/QtQuick>
#include <QtQuick/qsgnode.h>
#include <cstring>
#include <typeinfo>
#include <QtCore/qdebug.h>
#include <QtCore/qmetatype.h>

//  Tells Python that an object of the scene graph goes; written by hand in
//  cute_scene_ends.cpp.
void cuteSceneEnd(const void *object);

//  The child that tells of the end of a node Qt made; see there.
bool cuteIsSceneMark(const QSGNode *node);
QSGNode *cuteTakeSceneMark(QSGNode *node);

//  A QSGNode that Python can take functions over in. Every QSGNode
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQSGNodeCall0)(const void *, int *);
typedef void (*CuteQSGNodeCall1)(const void *, int *);
class CuteQSGNode : public QSGNode {
public:
  using QSGNode::QSGNode;
  void *taken[2] = {};
  ~CuteQSGNode() override { cuteSceneEnd(this); }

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
  QSGNode *mark = cuteTakeSceneMark(self);
  self->removeAllChildNodes();
  if (mark) self->appendChildNode(mark);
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
  QSGNode *mark = cuteTakeSceneMark(self);
  self->reparentChildNodesTo(newParent);
  if (mark) self->appendChildNode(mark);
}

//  int QSGNode::childCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QSGNode10childCountEv(const QSGNode *self) {
  int count = self->childCount();
  for (const QSGNode *each = self->firstChild(); each;
       each = each->nextSibling()) {
    if (cuteIsSceneMark(each)) --count;
  }
  return count;
}

//  QSGNode *QSGNode::childAtIndex(int i) const
extern "C" Q_DECL_EXPORT
QSGNode *ritual_ZNK7QSGNode12childAtIndexEi(const QSGNode *self, int i) {
  for (QSGNode *each = self->firstChild(); each;
       each = each->nextSibling()) {
    if (!cuteIsSceneMark(each) && i-- == 0) return each;
  }
  return nullptr;
}

//  QSGNode *QSGNode::firstChild() const
extern "C" Q_DECL_EXPORT
QSGNode *ritual_ZNK7QSGNode10firstChildEv(const QSGNode *self) {
  QSGNode *found = self->firstChild();
  while (found && cuteIsSceneMark(found)) found = found->nextSibling();
  return found;
}

//  QSGNode *QSGNode::lastChild() const
extern "C" Q_DECL_EXPORT
QSGNode *ritual_ZNK7QSGNode9lastChildEv(const QSGNode *self) {
  QSGNode *found = self->lastChild();
  while (found && cuteIsSceneMark(found)) found = found->previousSibling();
  return found;
}

//  QSGNode *QSGNode::nextSibling() const
extern "C" Q_DECL_EXPORT
QSGNode *ritual_ZNK7QSGNode11nextSiblingEv(const QSGNode *self) {
  QSGNode *found = self->nextSibling();
  while (found && cuteIsSceneMark(found)) found = found->nextSibling();
  return found;
}

//  QSGNode *QSGNode::previousSibling() const
extern "C" Q_DECL_EXPORT
QSGNode *ritual_ZNK7QSGNode15previousSiblingEv(const QSGNode *self) {
  QSGNode *found = self->previousSibling();
  while (found && cuteIsSceneMark(found)) found = found->previousSibling();
  return found;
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

//  the QMetaAssociation of QSet<QSGNode *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_qset_meta_association_QSGNode_ptr() {
  return new QMetaAssociation(
      QMetaAssociation::fromContainer<QSet<QSGNode *>>());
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

//  Written by hand on 2026-12-23 (the ledger's P247), for QSGNode._isNamed:
//  whether the name of the class of a node has a word in it. An item that
//  paints reads the node it is handed as one of a class of its own, which no
//  header shows.
extern "C" Q_DECL_EXPORT
bool ritual_cute_node_is_named(const QSGNode *self, const char *word) {
  return std::strstr(typeid(*self).name(), word) != nullptr;
}

//  An address of a QSGNode and its QMetaType, with the operator Qt
//      writes one into a QDebug by: QMetaType knows none for an address
//      itself. By hand on 2026-12-26 (the ledger's P343).
struct CuteSaidQSGNode {
  QSGNode *one;
};

QDebug operator<<(QDebug debug, const CuteSaidQSGNode &said) {
  return debug << said.one;
}

extern "C" Q_DECL_EXPORT
QMetaType *ritual_address_type_QSGNode() {
  return new QMetaType(QMetaType::fromType<CuteSaidQSGNode>());
}
