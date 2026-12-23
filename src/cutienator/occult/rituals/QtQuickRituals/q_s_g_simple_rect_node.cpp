//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qsgsimplerectnode.h, Qt 6.12.0. Edited by hand on 2026-12-22 (the
//  ledger's P215): the Cute++ class tells Python of its end.
#include <QtQuick/QtQuick>
#include <QtQuick/qsgsimplerectnode.h>
#include <QtCore/qrect.h>
#include <QtGui/qcolor.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  Tells Python that an object of the scene graph goes; written by hand in
//  cute_scene_ends.cpp.
void cuteSceneEndOf(QSGBasicGeometryNode *node);

//  A QSGSimpleRectNode that Python can take functions over in. Every QSGSimpleRectNode
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQSGSimpleRectNodeCall0)(const void *, int *);
typedef void (*CuteQSGSimpleRectNodeCall1)(const void *, int *);
class CuteQSGSimpleRectNode : public QSGSimpleRectNode {
public:
  using QSGSimpleRectNode::QSGSimpleRectNode;
  void *taken[2] = {};
  ~CuteQSGSimpleRectNode() override { cuteSceneEndOf(this); }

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
      CuteQSGSimpleRectNodeCall0 cuteCall = reinterpret_cast<CuteQSGSimpleRectNodeCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSGNode::isSubtreeBlocked();
  }

  //  void QSGNode::preprocess()
  void preprocess() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSGSimpleRectNodeCall1 cuteCall = reinterpret_cast<CuteQSGSimpleRectNodeCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGNode::preprocess();
  }
};

//  QSGSimpleRectNode::QSGSimpleRectNode(const QRectF &rect, const QColor
//      &color)
extern "C" Q_DECL_EXPORT
QSGSimpleRectNode *ritual_ZN17QSGSimpleRectNodeC1ERK6QRectFRK6QColor(
    const QRectF *rect,
    const QColor *color) {
  return new CuteQSGSimpleRectNode(*rect, *color);
}

//  QSGSimpleRectNode::QSGSimpleRectNode()
extern "C" Q_DECL_EXPORT
QSGSimpleRectNode *ritual_ZN17QSGSimpleRectNodeC1Ev() {
  return new CuteQSGSimpleRectNode();
}

//  void QSGSimpleRectNode::setRect(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSGSimpleRectNode7setRectERK6QRectF(
    QSGSimpleRectNode *self,
    const QRectF *rect) {
  self->setRect(*rect);
}

//  void QSGSimpleRectNode::setRect(qreal x, qreal y, qreal w, qreal h)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSGSimpleRectNode7setRectEdddd(
    QSGSimpleRectNode *self,
    qreal x,
    qreal y,
    qreal w,
    qreal h) {
  self->setRect(x, y, w, h);
}

//  QRectF QSGSimpleRectNode::rect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK17QSGSimpleRectNode4rectEv(const QSGSimpleRectNode *self) {
  return new QRectF(self->rect());
}

//  void QSGSimpleRectNode::setColor(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSGSimpleRectNode8setColorERK6QColor(
    QSGSimpleRectNode *self,
    const QColor *color) {
  self->setColor(*color);
}

//  QColor QSGSimpleRectNode::color() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK17QSGSimpleRectNode5colorEv(
    const QSGSimpleRectNode *self) {
  return new QColor(self->color());
}

//  a Python function taken by a CuteQSGSimpleRectNode, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSGSimpleRectNode(
    QSGSimpleRectNode *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSGSimpleRectNode *>(self)->take(key, call);
}

//  the QMetaType of QSGSimpleRectNode, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGSimpleRectNode() {
  return new QMetaType(QMetaType::fromType<QSGSimpleRectNode>());
}
