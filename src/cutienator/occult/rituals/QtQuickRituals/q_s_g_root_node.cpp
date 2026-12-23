//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qsgnode.h, Qt 6.12.0. Edited by hand on 2026-12-22 (the ledger's
//  P215): the Cute++ class tells Python of its end.
#include <QtQuick/QtQuick>
#include <QtQuick/qsgnode.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  Tells Python that an object of the scene graph goes; written by hand in
//  cute_scene_ends.cpp.
void cuteSceneEnd(const void *object);

//  A QSGRootNode that Python can take functions over in. Every QSGRootNode
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQSGRootNodeCall0)(const void *, int *);
typedef void (*CuteQSGRootNodeCall1)(const void *, int *);
class CuteQSGRootNode : public QSGRootNode {
public:
  using QSGRootNode::QSGRootNode;
  void *taken[2] = {};
  ~CuteQSGRootNode() override { cuteSceneEnd(this); }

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
      int cuteHandled = 0;
      CuteQSGRootNodeCall0 cuteCall = reinterpret_cast<CuteQSGRootNodeCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSGNode::isSubtreeBlocked();
  }

  //  void QSGNode::preprocess()
  void preprocess() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSGRootNodeCall1 cuteCall = reinterpret_cast<CuteQSGRootNodeCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGNode::preprocess();
  }
};

//  QSGRootNode::QSGRootNode()
extern "C" Q_DECL_EXPORT
QSGRootNode *ritual_ZN11QSGRootNodeC1Ev() {
  return new CuteQSGRootNode();
}

//  QSGRootNode::~QSGRootNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGRootNodeD1Ev(QSGRootNode *self) {
  delete self;
}

//  a Python function taken by a CuteQSGRootNode, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSGRootNode(
    QSGRootNode *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSGRootNode *>(self)->take(key, call);
}

//  the QMetaType of QSGRootNode, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGRootNode() {
  return new QMetaType(QMetaType::fromType<QSGRootNode>());
}
