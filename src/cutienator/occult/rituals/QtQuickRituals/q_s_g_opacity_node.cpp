//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qsgnode.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick/QtQuick>
#include <QtQuick/qsgnode.h>
#include <cstring>

//  A QSGOpacityNode that Python can take functions over in. Every QSGOpacityNode
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQSGOpacityNodeCall0)(const void *, int *);
typedef void (*CuteQSGOpacityNodeCall1)(const void *, int *);
class CuteQSGOpacityNode : public QSGOpacityNode {
public:
  using QSGOpacityNode::QSGOpacityNode;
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

  //  bool QSGOpacityNode::isSubtreeBlocked() const
  bool isSubtreeBlocked() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSGOpacityNodeCall0 call = reinterpret_cast<CuteQSGOpacityNodeCall0>(taken[0]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSGOpacityNode::isSubtreeBlocked();
  }

  //  void QSGNode::preprocess()
  void preprocess() override {
    if (taken[1]) {
      int handled = 0;
      CuteQSGOpacityNodeCall1 call = reinterpret_cast<CuteQSGOpacityNodeCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QSGNode::preprocess();
  }
};

//  QSGOpacityNode::QSGOpacityNode()
extern "C" Q_DECL_EXPORT
QSGOpacityNode *ritual_ZN14QSGOpacityNodeC1Ev() {
  return new CuteQSGOpacityNode();
}

//  QSGOpacityNode::~QSGOpacityNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSGOpacityNodeD1Ev(QSGOpacityNode *self) {
  delete self;
}

//  void QSGOpacityNode::setOpacity(qreal opacity)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSGOpacityNode10setOpacityEd(
    QSGOpacityNode *self,
    qreal opacity) {
  self->setOpacity(opacity);
}

//  qreal QSGOpacityNode::opacity() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14QSGOpacityNode7opacityEv(const QSGOpacityNode *self) {
  return self->opacity();
}

//  void QSGOpacityNode::setCombinedOpacity(qreal opacity)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSGOpacityNode18setCombinedOpacityEd(
    QSGOpacityNode *self,
    qreal opacity) {
  self->setCombinedOpacity(opacity);
}

//  qreal QSGOpacityNode::combinedOpacity() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14QSGOpacityNode15combinedOpacityEv(
    const QSGOpacityNode *self) {
  return self->combinedOpacity();
}

//  bool QSGOpacityNode::isSubtreeBlocked() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QSGOpacityNode16isSubtreeBlockedEv(
    const QSGOpacityNode *self) {
  return self->isSubtreeBlocked();
}

//  a Python function taken by a CuteQSGOpacityNode, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSGOpacityNode(
    QSGOpacityNode *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSGOpacityNode *>(self)->take(key, call);
}

//  bool QSGOpacityNode::isSubtreeBlocked() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK14QSGOpacityNode16isSubtreeBlockedEv(
    const QSGOpacityNode *self) {
  return self->QSGOpacityNode::isSubtreeBlocked();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member qreal QSGOpacityNode::m_opacity
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QSGOpacityNode9m_opacity(QSGOpacityNode *self) {
  return self->m_opacity;
}

//  writes the data member qreal QSGOpacityNode::m_opacity
extern "C" Q_DECL_EXPORT
void ritual_set_14QSGOpacityNode9m_opacity(
    QSGOpacityNode *self,
    qreal value) {
  self->m_opacity = value;
}

//  reads the data member qreal QSGOpacityNode::m_combined_opacity
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QSGOpacityNode18m_combined_opacity(QSGOpacityNode *self) {
  return self->m_combined_opacity;
}

//  writes the data member qreal QSGOpacityNode::m_combined_opacity
extern "C" Q_DECL_EXPORT
void ritual_set_14QSGOpacityNode18m_combined_opacity(
    QSGOpacityNode *self,
    qreal value) {
  self->m_combined_opacity = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGOpacityNode, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGOpacityNode() {
  return new QMetaType(QMetaType::fromType<QSGOpacityNode>());
}
